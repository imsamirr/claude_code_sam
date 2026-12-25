"""Generated-asset gate for the lip-sync clips: python gen/lipcheck.py [ids...]
 - ffprobe (30 fps, bitrate), length against the segment audio
 - fake text drawn by the model (OCR at 2 fps): boxes + time range -> build/lip/text.json
 - frame-difference jump scan (diff > 4x the clip median and > 8)
 - a second person at the side edges: fraction of non-green pixels in a 100 px strip at each side above the shoulders"""
import sys, json, glob, os, subprocess, numpy as np, cv2
from rapidocr_onnxruntime import RapidOCR
ocr = RapidOCR(); D = "build/lip"; ids = sys.argv[1:] or sorted(os.path.basename(f)[:-4] for f in glob.glob(f"{D}/*_0?.mp4")); out = {}
for n in ids:
    f = f"{D}/{n}.mp4"; pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate,bit_rate,nb_frames", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().split(",")
    w, h = int(pr[0]), int(pr[1]); raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3); g = fr[:, ::4, ::4].astype(np.int16)
    d = np.abs(np.diff(g, axis=0)).mean((1, 2, 3)); med = float(np.median(d)); jumps = [(int(i + 1), round(float(x), 1)) for i, x in enumerate(d) if x > 4 * med and x > 8]
    texts = []
    for i in range(0, len(fr), 15):
        res, _ = ocr(fr[i])
        for box, txt, conf in res or []:
            if float(conf) < 0.5 or len(txt.strip()) < 3: continue
            xs = [p[0] for p in box]; ys = [p[1] for p in box]; texts.append((i, int(min(xs)), int(min(ys)), int(max(xs)), int(max(ys)), txt))
    edge = []
    for i in range(0, len(fr), 30):
        b, gg, r = fr[i][:400, :, 0].astype(int), fr[i][:400, :, 1].astype(int), fr[i][:400, :, 2].astype(int); notg = (gg - np.maximum(r, b)) < 40
        edge.append(max(notg[:, :100].mean(), notg[:, -100:].mean()))
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{D}/{n}.wav"], capture_output=True, text=True).stdout)
    out[n] = dict(probe=pr, frames=len(fr), audio=round(dur, 2), jumps=jumps, texts=texts, edge=round(float(max(edge)), 3))
    print(n, pr[2], f"{int(pr[3]) // 1000}kbps", len(fr), "frames vs audio", round(dur * 30), "| jumps", jumps[:4], "| text", sorted({t[5] for t in texts})[:3], [min(t[0] for t in texts), max(t[0] for t in texts), min(t[1] for t in texts), min(t[2] for t in texts), max(t[3] for t in texts), max(t[4] for t in texts)] if texts else "", "| edge", out[n]["edge"], flush=True)
old = json.load(open(f"{D}/text.json")) if os.path.exists(f"{D}/text.json") else {}; old.update(out); json.dump(old, open(f"{D}/text.json", "w"))
