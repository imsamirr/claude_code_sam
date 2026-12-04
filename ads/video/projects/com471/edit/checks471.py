"""COM471 v3 gate 8: the measurable parts of the cartoon-ads checks on a finished cut, plus the sheets a person must look at.
python edit/checks471.py H1 -> build/checks_H1.json + build/qa/H1_*.jpg
1 stills (first vs last frame of every shot, upper 62 % = above the captions)   2 freezes (runs of identical frames > 4)   3 glitch sheets at 3 fps
4 continuity sheet (first frame of every shot, in order)   6 repeats (clip used twice)   7 product sheet (product-typed shots beside the photos)   9 caption sheet (mid frame of every shot)
13 pace, cuts (blend test), camera, shoe-subject seconds, first sight of the shoe."""
import json, subprocess, sys, statistics as st
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine4 as E, edl471v3 as D
h = sys.argv[1] if len(sys.argv) > 1 else "H1"; fin = Path(sys.argv[2]) if len(sys.argv) > 2 else E.P / "out" / f"COM471_{h}_final.mp4"
Q = E.P / "build" / "qa"; Q.mkdir(parents=True, exist_ok=True)
audio, words, off, total = E.timeline_audio(h); shots = E.build([dict(x) for x in D.shots(h)], words, total)
PROD = {s[2]: s[8] for s in D.SC.S}
w, hh = 108, 192
raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", str(fin), "-vf", f"scale={w}:{hh}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, hh, w).astype(np.float32); U = F[:, :119, :]; d1 = np.abs(U[1:] - U[:-1]).mean(axis=(1, 2))
assert abs(len(F) / 30 - total) < 0.5, f"master is {len(F) / 30:.1f} s, timeline is {total:.1f} s"
R = {"file": fin.name, "frames": len(F), "length_s": round(len(F) / 30, 1), "shots": len(shots)}
stills, freezes, per = [], [], []
for s in shots:
    a, e = s["f0"] + 1, min(len(F) - 1, s["f0"] + s["n"] - 2)
    if e - a < 3: continue
    last = s is shots[-1]
    mot = float(np.abs(U[e] - U[a]).mean()); mx = float(max(np.abs(U[k] - U[a]).mean() for k in range(a, e + 1, 3))); run = best = 0; at = None
    for i in range(a, e):
        if d1[i] < 0.05:
            run += 1
            if run > best: best, at = run, i
        else: run = 0
    per.append({"clip": s["_clip"], "t0": round(s["f0"] / 30, 2), "dur": round(s["n"] / 30, 2), "start_end_diff": round(mot, 2), "max_diff": round(mx, 2), "longest_identical_run": best})
    if mx < 1.2 and not last: stills.append((s["_clip"], round(s["f0"] / 30, 2)))
    if best > 4 and not last: freezes.append((s["_clip"], round(at / 30, 2), best))
R["1_stills"] = stills; R["2_freezes"] = freezes; R["per_shot"] = per
# cuts: blended frames
mixed = []
for s in shots[1:]:
    f = s["f0"]
    if f + 6 >= len(F) or s["fx"].get("flash"): continue
    a, b = U[f - 4], U[f + 4]; dab = np.abs(a - b).mean() + 1e-3; x = U[f]; y = U[f - 1]
    if np.abs(x - b).mean() > 0.45 * dab and np.abs(x - a).mean() > 0.45 * dab and np.abs(x - (a + b) / 2).mean() < 0.25 * dab: mixed.append(round(f / 30, 2))
R["cuts"] = {"total": len(shots) - 1, "white_flash": sum(1 for s in shots if s["fx"].get("flash")), "blended": mixed}
d = [s["n"] / 30 for s in shots[:-1]]
R["13_pace"] = {"median_s": round(st.median(d), 2), "p10": round(float(np.percentile(d, 10)), 2), "p90": round(float(np.percentile(d, 90)), 2), "under_1s_pct": round(100 * sum(x < 1 for x in d) / len(d), 1), "over_4s_pct": round(100 * sum(x > 4 for x in d) / len(d), 1),
                 "cuts_in_first_5s": [round(s["f0"] / 30, 2) for s in shots[1:] if s["f0"] / 30 < 5], "locked_camera_pct": round(100 * sum(1 for s in shots if D.SC.LOCK in next(r[6] for r in D.SC.S if r[2] == s["_clip"])) / len(shots), 1)}
SUBJ = set("p5d p5h p5i p5j p5k p5l p5m p5n p6b p6c p6d p6f p6g p6h p7b p7d p9d p9e p9f p9g".split())      # shots where our shoe is the subject of the frame
ours = [s for s in shots if s["_clip"] in SUBJ]; seen = [s for s in shots if PROD.get(s["_clip"], "").startswith(("ours", "pack", "two shoes"))]
R["shoe"] = {"our_shoe_subject_s": round(sum(s["n"] for s in ours) / 30, 1), "share_pct": round(100 * sum(s["n"] for s in ours) / len(F), 1), "first_seen_s": round(min(s["f0"] for s in seen) / 30, 1), "first_insert_s": round(min(s["f0"] for s in ours) / 30, 1), "first_insert_pct": round(100 * min(s["f0"] for s in ours) / len(F), 1)}
from collections import Counter
R["6_repeats"] = [k for k, v in Counter(s["_clip"] for s in shots).items() if v > 1]
seg = [float(np.sqrt(np.mean(audio[i:i + 480000] ** 2))) for i in range(0, len(audio) - 480000, 480000)]
def grab(t, wd=270):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(fin), "-frames:v", "1", "-vf", f"scale={wd}:{wd * 16 // 9}", "/tmp/_p471.png"]); return Image.open("/tmp/_p471.png").convert("RGB")
def sheet(items, name, cols=10, wd=270):
    hd = wd * 16 // 9; S = Image.new("RGB", (wd * cols, hd * ((len(items) + cols - 1) // cols)), "white")
    for k, (lab, im) in enumerate(items):
        dr = ImageDraw.Draw(im); dr.rectangle((0, 0, 118, 16), fill=(0, 0, 0)); dr.text((3, 2), lab, fill=(255, 255, 0)); S.paste(im, ((k % cols) * wd, (k // cols) * hd))
    S.save(Q / f"{h}_{name}.jpg", quality=84)
sheet([(f"{s['_clip']} {s['f0'] / 30:.1f}s", grab(s["f0"] / 30 + 0.07)) for s in shots], "4_first_frames")
sheet([(f"{s['_clip']} {s['f0'] / 30:.1f}s", grab(s["f0"] / 30 + s["n"] / 60)) for s in shots], "9_mid_frames_with_captions")
pr = [Image.open(E.P / f"../../../brands/comfortwear/reference/shoe_{c}.png").convert("RGB").resize((270, 480)) for c in ("navy_blue", "purple")]
sheet([("photo navy", pr[0]), ("photo purple", pr[1])] + [(f"{s['_clip']} {s['f0'] / 30:.1f}s", grab(s["f0"] / 30 + s["n"] / 60)) for s in shots if PROD.get(s["_clip"])], "7_8_product_shots")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(fin), "-vf", "fps=3,scale=180:320,tile=12x5", "-q:v", "4", str(Q / f"{h}_3_glitch_3fps_%02d.jpg")], check=True)
json.dump(R, open(E.P / "build" / f"checks_{h}.json", "w"), indent=1); print(json.dumps({k: v for k, v in R.items() if k != "per_shot"}, indent=1))
