"""Check 8 (spanish-ads): every place where English was removed, at full size and in motion.
    python qa_cover.py <k>  -> <k>/build/qa/cover_*.jpg (original | Spanish crops, 3 consecutive frames each) + cover.json
For each caption that sits on footage without a label (outline / dark-label styles) it measures how soft the area under the
removed English is: Laplacian energy of the Spanish frame vs the original frame in the caption box, outside both texts' letters.
A ratio well under 1 means the cover is visibly smoother than the picture that was there (a blur patch). The worst ones are tiled
for a look; white-label captions and graphics are sampled once per graphic for the same sheets."""
import json, sys, subprocess, os
import numpy as np, cv2
k = sys.argv[1]; W, H = 720, 1280
NAME = {"com454_ho3": "COM454_HO3", "seniors": "Seniors", "traveling": "Traveling"}[k]
M = f"{k}/out/SPANISH3_{NAME}_ES_final.mp4"; O = f"{k}/reference/ORIGINAL_EN.mp4"
els = json.load(open(f"{k}/build/es_elements.json")); os.makedirs(f"{k}/build/qa", exist_ok=True)
def frames(path, fs):
    sel = "+".join(f"eq(n\\,{f})" for f in fs)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"select='{sel}'", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3); return dict(zip(sorted(fs), a))
todo = [e for e in els if e["style"] != "whitebox" and e["f1"] - e["f0"] >= 6]
fs = sorted({(e["f0"] + e["f1"]) // 2 + d for e in todo for d in (-1, 0, 1)})
FO = {}; FM = {}
for i in range(0, len(fs), 150):
    FO.update(frames(O, fs[i:i + 150])); FM.update(frames(M, fs[i:i + 150]))
rows = []
for e in todo:
    f = (e["f0"] + e["f1"]) // 2
    x0, y0, x1, y1 = [int(v) for v in e["tbox"]]; x0 = max(0, x0 - 10); y0 = max(0, y0 - 10); x1 = min(W, x1 + 10); y1 = min(H, y1 + 10)
    a = FO[f][y0:y1, x0:x1]; b = FM[f][y0:y1, x0:x1]
    ga = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY).astype(np.float32); gb = cv2.cvtColor(b, cv2.COLOR_RGB2GRAY).astype(np.float32)
    changed = cv2.dilate((np.abs(a.astype(int) - b.astype(int)).max(2) > 18).astype(np.uint8), np.ones((3, 3), np.uint8))
    txt_b = cv2.dilate(((b.min(2) > 200) | (b.max(2) < 45)).astype(np.uint8), np.ones((7, 7), np.uint8))   # the Spanish letters and their outline/shadow
    reg = (changed > 0) & (txt_b == 0)                                                                 # removed English that the Spanish does not cover
    if reg.sum() < 150: rows.append({"id": e["id"], "f": f, "t": round(f / 30, 2), "uncovered_px": int(reg.sum()), "sharpness_ratio": None}); continue
    ring = cv2.dilate(reg.astype(np.uint8), np.ones((15, 15), np.uint8)).astype(bool) & ~reg & (changed == 0)
    la = np.abs(cv2.Laplacian(gb, cv2.CV_32F))
    r = float(la[reg].mean() / max(la[ring].mean(), 1e-3)) if ring.sum() > 100 else None
    rows.append({"id": e["id"], "f": f, "t": round(f / 30, 2), "uncovered_px": int(reg.sum()), "sharpness_ratio": None if r is None else round(r, 2), "text": e["es_text"]})
rows.sort(key=lambda r: (r["sharpness_ratio"] is None, r["sharpness_ratio"] if r["sharpness_ratio"] is not None else 9, -r["uncovered_px"]))
soft = [r for r in rows if r["sharpness_ratio"] is not None and r["sharpness_ratio"] < 0.45 and r["uncovered_px"] > 1500]
json.dump({"captions_on_footage": len(todo), "soft_patches": len(soft), "rows": rows}, open(f"{k}/build/qa/cover.json", "w"), ensure_ascii=False, indent=0)
# sheets of the worst 24: original | Spanish, three consecutive frames, full size
by = {e["id"]: e for e in todo}
for s in range(0, min(24, len(rows)), 6):
    tiles = []
    for r in rows[s:s + 6]:
        e = by[r["id"]]; y0 = max(0, int(e["tbox"][1]) - 30); y1 = min(H, int(e["tbox"][3]) + 30)
        row = [np.hstack([FO[r["f"] + d][y0:y1], FM[r["f"] + d][y0:y1]]) for d in (0,)] + [FM[r["f"] + d][y0:y1] for d in (1,)]
        t = np.hstack(row); t = cv2.resize(t, (W * 3, int(t.shape[0])))
        cv2.putText(t, f'{r["id"]} {r["t"]}s ratio {r["sharpness_ratio"]} px {r["uncovered_px"]}', (8, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
        tiles.append(cv2.resize(t, (W * 3, 200)))
    cv2.imwrite(f"{k}/build/qa/cover_{s // 6:02d}.jpg", cv2.cvtColor(np.vstack(tiles), cv2.COLOR_RGB2BGR))
print(k, "captions on footage", len(todo), "| soft patches (ratio<0.45, >1500 px):", len(soft), [(r["id"], r["t"], r["sharpness_ratio"]) for r in soft[:12]])
