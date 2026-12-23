"""Reference-match gate (usage_budget.md): reference vs our H1, section by section, 1 frame per 2 s in two rows -> qa/sbs_<section>.jpg; prints the numbers.
    python edit/sbs.py out/COM538_H1_final.mp4"""
import json, subprocess, sys, numpy as np, cv2
from pathlib import Path
P = Path(__file__).resolve().parent.parent; ours = sys.argv[1]
shots = json.load(open(P / "build" / "H1_shots.json")); sec_t = {}
for s in shots: sec_t.setdefault(s["anchor"].split("|")[0], s["t"])
end = next(s["t"] for s in shots if s["src"] == "END")
SEC = [("1_hook", 0, 12.5, "H1", "P1"), ("2_problem", 12.5, 47, "P1", "P3"), ("3_mechanism", 47, 91, "P3", "P4"), ("4_criteria", 91, 108, "P4", "P6"), ("5_brand", 108, 116, "P6", "P8"), ("6_close", 116, 128.2, "P8", None)]
def strip(f, a, b, w=150):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.2f}", "-t", f"{b - a:.2f}", "-i", f, "-vf", f"fps=0.5,scale={w}:{w * 16 // 9}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, w * 16 // 9, w, 3); return np.hstack(list(fr)) if len(fr) else np.zeros((w * 16 // 9, w, 3), np.uint8)
for name, ra, rb, s0, s1 in SEC:
    oa, ob = sec_t[s0], (sec_t[s1] if s1 else end + 9.9)
    r, o = strip(str(P / "reference" / "REF.mp4"), ra, rb), strip(ours, oa, ob); W = max(r.shape[1], o.shape[1])
    pad = lambda x: np.hstack([x, np.zeros((x.shape[0], W - x.shape[1], 3), np.uint8)]); lab = lambda t: cv2.putText(np.zeros((26, W, 3), np.uint8), t, (4, 19), 0, 0.6, (0, 255, 255), 1)
    cv2.imwrite(str(P / "qa" / f"sbs_{name}.jpg"), np.vstack([lab(f"REFERENCE {ra:.0f}-{rb:.0f}s"), pad(r), lab(f"OURS H1 {oa:.0f}-{ob:.0f}s"), pad(o)]))
for h in ("H1", "H2", "H3"):
    sh = json.load(open(P / "build" / f"{h}_shots.json")); d = sorted(s["d"] for s in sh if s["src"] != "END"); t1 = next(s["t"] for s in sh if s["anchor"].startswith("P1|"))
    body = [s for s in sh if s["t"] >= t1 and s["src"] != "END"]; br = sum(s["d"] for s in body if not s["src"].startswith("DOC")) / sum(s["d"] for s in body)
    hook = [s for s in sh if s["t"] < t1]; first = hook[1]["t"] if len(hook) > 1 else t1
    print(f"{h}: shots {len(d)} median {d[len(d) // 2]:.2f}s  under1.0 {sum(x < 1 for x in d) / len(d):.0%}  b-roll share of body {br:.0%}  first cut {first:.2f}s  cuts in first 10 s {sum(0 < s['t'] <= 10 for s in sh)}  longest presenter hold {max(s['d'] for s in sh if s['src'].startswith('DOC')):.1f}s  total {sh[-1]['t'] + 9.93:.1f}s")
