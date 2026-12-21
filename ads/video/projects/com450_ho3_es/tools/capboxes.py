"""Per-frame boxes of the English captions drawn on the footage (no label) -> <k>/build/capboxes.json {frame: [[x0,y0,x1,y1],...]}
OCR (every 2nd frame) boxes inside the caption band, minus boxes that sit on a white label (scorecard pills) or are footage text
(FOOT regions). Each frame gets the union of the OCR boxes of the OCR'd frames within +-2 (catches pops between samples).
    python capboxes.py <k>"""
import json, glob, sys, subprocess
import numpy as np
k = sys.argv[1]; W, H = 720, 1280
CFG = {"vid1": dict(y0=895, y1=1075, foot=[]), "vid2": dict(y0=880, y1=1110, foot=[])}[k]
o = {}
for p in glob.glob(f"{k}/build/ocr_*.json"): o.update({int(f): v for f, v in json.load(open(p)).items()})
n = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f"{k}/reference/ORIGINAL_EN.mp4"], capture_output=True, text=True).stdout)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"{k}/reference/ORIGINAL_EN.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
raw = {}
for i in range(n):
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    if i in o: raw[i] = np.frombuffer(b, np.uint8).reshape(H, W, 3)
def on_label(img, x0, y0, x1, y1):
    ring = np.concatenate([img[max(0, y0 - 6):y0 - 2, x0:x1].reshape(-1, 3), img[y1 + 2:y1 + 6, x0:x1].reshape(-1, 3)])
    return len(ring) and (ring.min(1) > 210).mean() > 0.7
ocrb = {}
for f, L in o.items():
    B = []
    for x0, y0, x1, y1, t, s in L:
        cy = (y0 + y1) / 2
        if s < 0.5 or not (CFG["y0"] < cy < CFG["y1"]) or (y1 - y0) > 90: continue
        x0, y0, x1, y1 = map(int, (x0, y0, x1, y1))
        if f in raw and on_label(raw[f], x0, y0, x1, y1): continue
        B.append([x0, y0, x1, y1])
    ocrb[f] = B
out = {}
for i in range(n):
    B = [b for j in range(i - 2, i + 3) for b in ocrb.get(j, [])]
    if B: out[i] = B
json.dump(out, open(f"{k}/build/capboxes.json", "w"))
print(k, n, "frames;", len(out), "with caption boxes")
