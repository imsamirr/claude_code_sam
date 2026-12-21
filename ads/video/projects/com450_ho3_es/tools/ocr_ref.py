"""OCR every 2nd (or STEP-th) frame of an original at full size (720x1280) -> <k>/build/ocr_<w>.json {frame: [[x0,y0,x1,y1,text,score],...]}
    python ocr_ref.py <k> <worker> <n workers> [STEP]"""
import sys, json, subprocess, numpy as np
from rapidocr_onnxruntime import RapidOCR
k, wk, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); STEP = int(sys.argv[4]) if len(sys.argv) > 4 else 2
W, H = 720, 1280; ocr = RapidOCR()
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"{k}/reference/ORIGINAL_EN.mp4", "-vf", f"select='not(mod(n\\,{STEP}))',scale=720:1280", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
out = {}; i = 0
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    f = i * STEP; i += 1
    if (i - 1) % n != wk: continue
    res, _ = ocr(np.frombuffer(b, np.uint8).reshape(H, W, 3))
    out[f] = [[min(q[0] for q in box), min(q[1] for q in box), max(q[0] for q in box), max(q[1] for q in box), t, round(float(s), 2)] for box, t, s in (res or [])]
json.dump(out, open(f"{k}/build/ocr_{wk}.json", "w")); print(k, wk, "done", len(out), flush=True)
