"""OCR every 2nd frame of the English original at half size -> build/ref/H1_ocr_<k>.json  {frame: [[x0,y0,x1,y1,text,score],...]} (full-res coords).
    python edit/ocr_ref.py <worker k> <n workers>"""
import sys, json, subprocess, numpy as np
from rapidocr_onnxruntime import RapidOCR
k, n = int(sys.argv[1]), int(sys.argv[2]); SRC = sys.argv[3] if len(sys.argv) > 3 else "reference/COM320_H1_EN.mp4"; TAG = sys.argv[4] if len(sys.argv) > 4 else "H1"
W, H = 540, 960; ocr = RapidOCR()
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", SRC, "-vf", f"select='not(mod(n\\,2))',scale={W}:{H}", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
out = {}; i = 0
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    f = i * 2; i += 1
    if (i - 1) % n != k: continue
    res, _ = ocr(np.frombuffer(b, np.uint8).reshape(H, W, 3))
    out[f] = [[min(q[0] for q in box) * 2, min(q[1] for q in box) * 2, max(q[0] for q in box) * 2, max(q[1] for q in box) * 2, t, round(float(s), 2)] for box, t, s in (res or [])]
    if len(out) % 200 == 0: json.dump(out, open(f"build/ref/{TAG}_ocr_{k}.json", "w")); print(k, f, flush=True)
json.dump(out, open(f"build/ref/{TAG}_ocr_{k}.json", "w")); print(k, "done", flush=True)
