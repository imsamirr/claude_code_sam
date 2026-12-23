"""Text gate: OCR the master at 2 fps; list every text box that is not one of our captions (matched by words) or the end card.
python edit/ocr_master.py H1 -> qa/ocr_H1.txt"""
import sys, json, re, subprocess, numpy as np, collections
from rapidocr_onnxruntime import RapidOCR
h = sys.argv[1]; f = f"out/COM538_{h}_raw.mp4" if __import__("os").path.exists(f"out/COM538_{h}_raw.mp4") else f"out/COM538_{h}_final.mp4"
shots = json.load(open(f"build/{h}_shots.json")); end = next(s["t"] for s in shots if s["src"] == "END")
caps = set(); norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
for l in open(f"out/COM538_{h}.srt").read().split("\n\n"):
    p = l.strip().split("\n")
    if len(p) >= 3: caps.update(norm(w) for w in " ".join(p[2:]).split())
ocr = RapidOCR(); W, H = 540, 960; found = collections.defaultdict(list)
raw = subprocess.Popen(["ffmpeg", "-v", "error", "-t", f"{end:.2f}", "-i", f, "-vf", f"fps=2,scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
i = 0
while True:
    b = raw.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    res, _ = ocr(np.frombuffer(b, np.uint8).reshape(H, W, 3))
    for box, t, c in (res or []):
        if float(c) < 0.7: continue
        ws = [norm(w) for w in t.split()]; y = box[0][1] * 2
        if all(w in caps or w == "" for w in ws) and 1330 < y < 1600: continue
        sh = next(s for s in reversed(shots) if s["t"] <= i / 2 + 0.01)
        found[(sh["src"].split("/")[-1], t)].append(round(i / 2, 1))
    i += 1
with open(f"qa/ocr_{h}.txt", "w") as o:
    for (src, t), ts in sorted(found.items(), key=lambda x: x[1][0]): o.write(f"{ts[0]:6.1f}s x{len(ts):<3} {src[:40]:40s} {t}\n")
print(open(f"qa/ocr_{h}.txt").read())
