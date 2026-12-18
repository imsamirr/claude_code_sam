"""OCR the COM483 H2 master every 0.5 s (half res) -> reference/ref_ocr.json [[t, x0,y0,x1,y1 (full-res px), text, conf], ...]"""
import json, subprocess, numpy as np
from rapidocr_onnxruntime import RapidOCR
ocr = RapidOCR(); W, H = 540, 960
raw = subprocess.Popen(["ffmpeg", "-v", "error", "-i", "ref_media/COM483_H2_final.mp4", "-vf", f"fps=2,scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
out, k = [], 0
while True:
    b = raw.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    r, _ = ocr(np.frombuffer(b, np.uint8).reshape(H, W, 3))
    for box, txt, c in r or []:
        xs = [p[0] * 2 for p in box]; ys = [p[1] * 2 for p in box]
        out.append([k / 2, int(min(xs)), int(min(ys)), int(max(xs)), int(max(ys)), txt, round(float(c), 2)])
    k += 1
json.dump(out, open("reference/ref_ocr.json", "w"), ensure_ascii=False); print(k, "frames", len(out), "boxes")
