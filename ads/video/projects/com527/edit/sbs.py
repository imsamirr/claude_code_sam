"""Reference-match gate (usage_budget.md): reference vs our H1, section by section, 1 frame per 2 s in two rows -> qa/sbs_<section>.jpg,
plus qa/shots_H1.tsv (one row per shot: time, type, source, caption band) for the side_by_side.md table.
    python edit/sbs.py out/COM527_H1_preview.mp4"""
import json, subprocess, sys, numpy as np, cv2
from pathlib import Path
P = Path(__file__).resolve().parent.parent; ours = sys.argv[1]
words = {}
for t in ["H1", "bodyA", "bodyB"]: words.update(json.load(open(P / "edit" / "vo3" / f"{t}_final.json"))["sections"])
shots = json.load(open(P / "build" / "H1_shots.json"))
# timeline start of each section in our H1 = first shot whose anchor is in it
sec_t = {}
for s in shots:
    sec = s["anchor"].split("|")[0]; sec_t.setdefault(sec, s["t"])
end = next(s["t"] for s in shots if s["src"] == "END")
REF = [("hook", ["H1"], 0, 12), ("P1-P2", ["P1", "P2"], 12, 24.1), ("P3", ["P3"], 24.1, 34.6), ("P4-P5", ["P4", "P5"], 34.6, 48.7),
       ("P6-P7", ["P6", "P7"], 48.7, 63.2), ("P8", ["P8"], 63.2, 71.5), ("P9-P10", ["P9", "P10"], 71.5, 90.2)]
order = ["H1", "P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "P9", "P10", "END"]
def nxt(sec): i = order.index(sec); return sec_t.get(order[i + 1], end) if i + 1 < len(order) else end
def strip(f, a, b, w=135):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.2f}", "-t", f"{b - a:.2f}", "-i", f, "-vf", f"fps=0.5,scale={w}:{w * 16 // 9}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, w * 16 // 9, w, 3)
    return np.hstack(list(fr)) if len(fr) else np.zeros((w * 16 // 9, w, 3), np.uint8)
for name, secs, ra, rb in REF:
    oa, ob = sec_t[secs[0]], nxt(secs[-1])
    r, o = strip(str(P / "reference" / "REF.mp4"), ra, rb), strip(ours, oa, ob)
    W = max(r.shape[1], o.shape[1]); pad = lambda x: np.hstack([x, np.zeros((x.shape[0], W - x.shape[1], 3), np.uint8)])
    lab = lambda t: cv2.putText(np.zeros((26, W, 3), np.uint8), t, (4, 19), 0, 0.6, (0, 255, 255), 1)
    cv2.imwrite(str(P / "qa" / f"sbs_{name}.jpg"), np.vstack([lab(f"REFERENCE {ra:.0f}-{rb:.0f}s"), pad(r), lab(f"OURS H1 {oa:.0f}-{ob:.0f}s"), pad(o)]))
cap = json.load(open(P / "build" / "cap_auto.json")) if (P / "build" / "cap_auto.json").exists() else {}
with open(P / "qa" / "shots_H1.tsv", "w") as fh:
    for s in shots:
        typ = "presenter" if s["src"].startswith("DOC") else "end card" if s["src"] == "END" else "card" if "stills" in s["src"] else "b-roll"
        fh.write(f"{s['t']}\t{s['d']}\t{typ}\t{Path(s['src']).name}\t{s['anchor']}\n")
d = [s["d"] for s in shots if s["src"] != "END"]; body = [s for s in shots if s["t"] >= sec_t["P1"] and s["src"] != "END"]
bshare = sum(s["d"] for s in body if not s["src"].startswith("DOC")) / sum(s["d"] for s in body)
print(f"shots {len(d)} median {sorted(d)[len(d) // 2]:.2f}s b-roll share of body {bshare:.0%} cards {sum('stills' in s['src'] for s in shots)}")
