"""OCR every 6th frame of a finished cut and list caption-sized text that is not the caption the plan shows at that moment (an original label left uncovered).
    python edit/qa_leftover.py H1 -> build/qa_leftover_H1.json"""
import json, re, subprocess, sys, numpy as np
from rapidocr_onnxruntime import RapidOCR
h = sys.argv[1]; P = json.load(open(f"build/plan_{h}.json")); W, H = 540, 960; ocr = RapidOCR(); n = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"out/COM494_{h}_final.mp4", "-vf", f"select='not(mod(n\\,6))',scale={W}:{H}", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
bad = []; i = 0
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    t = i * 6 / 30; i += 1
    if t >= P["end_card"]: break
    s = next((x for x in P["shots"] if x["t0"] <= t < x["t1"]), None)
    if not s: continue
    caps = n(" ".join(c["t"] for c in s["caps"] if c["s"] - 0.25 <= t < c["e"] + 0.25))
    res, _ = ocr(np.frombuffer(b, np.uint8).reshape(H, W, 3))
    for box, txt, sc in (res or []):
        x0, y0, x1, y1 = min(q[0] for q in box) * 2, min(q[1] for q in box) * 2, max(q[0] for q in box) * 2, max(q[1] for q in box) * 2
        k = n(txt); hh = y1 - y0
        if float(sc) < 0.8 or len(k) < 4 or not (60 <= hh <= 120) or abs((x0 + x1) / 2 - 540) > 200: continue
        if k in caps or (len(k) > 5 and any(k[j:j + 5] in caps for j in range(len(k) - 4))): continue
        bad.append({"t": round(t, 2), "src": s["src"], "text": txt, "box": [int(x0), int(y0), int(x1), int(y1)], "cap": " / ".join(c["t"] for c in s["caps"])})
json.dump(bad, open(f"build/qa_leftover_{h}.json", "w"), indent=0); print(h, "suspect lines:", len(bad))
for x in bad[:60]: print(x["t"], x["src"], "|", x["text"], "| ours:", x["cap"][:60])
