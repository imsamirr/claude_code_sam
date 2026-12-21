"""Exact on/off frames and white-box rectangles of the top graphics (hook banner, offer sticker) and the scorecard pills:
white-row runs per frame inside a search window. -> <k>/build/gfx_boxes.json  python topgfx.py <k>"""
import json, sys, subprocess
import numpy as np
k = sys.argv[1]; W, H = 720, 1280
WIN = {"vid1": {"hook": (0, 300, 40, 340), "sticker": (4700, 5090, 40, 340), "pill": (1880, 3620, 860, 960)},
       "vid2": {"hook": (0, 300, 40, 360), "sticker": (2600, 3224, 40, 360)}}[k]
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"{k}/reference/ORIGINAL_EN.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
res = {g: {} for g in WIN}; i = 0
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    img = None
    for g, (f0, f1, y0, y1) in WIN.items():
        if not f0 <= i < f1: continue
        if img is None: img = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        wh = img[y0:y1].min(2) > 225
        rows = np.flatnonzero(wh.mean(1) > 0.25)
        if len(rows) < 12: continue
        # group rows into runs (one per box line), each with its x extent
        runs = np.split(rows, np.flatnonzero(np.diff(rows) > 2) + 1); boxes = []
        for r in runs:
            if len(r) < 10: continue
            cols = np.flatnonzero(wh[r[0]:r[-1] + 1].mean(0) > 0.6)
            if len(cols) < 40: continue
            boxes.append([int(cols[0]), int(r[0] + y0), int(cols[-1] + 1), int(r[-1] + y0 + 1)])
        if boxes: res[g][i] = boxes
    i += 1
out = {}
for g, d in res.items():
    fr = sorted(d)
    segs = np.split(np.array(fr), np.flatnonzero(np.diff(fr) > 3) + 1) if fr else []
    out[g] = []
    for s in segs:
        if len(s) < 6: continue
        allb = [b for f in s for b in d[int(f)]]
        u = [min(b[0] for b in allb), min(b[1] for b in allb), max(b[2] for b in allb), max(b[3] for b in allb)]
        mid = d[int(s[len(s) // 2])]
        out[g].append({"f0": int(s[0]), "f1": int(s[-1]), "union": u, "mid_boxes": mid})
        print(g, f"{s[0] / 30:.2f}-{s[-1] / 30:.2f}", "union", u, "mid", mid)
json.dump(out, open(f"{k}/build/gfx_boxes.json", "w"), indent=1)
