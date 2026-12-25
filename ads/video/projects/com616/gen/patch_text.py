"""Remove the fake subtitles kling draws on the coat (house_style: Lip-sync models can draw fake subtitles into a clip).
For each clip with text in build/lip/text.json: find the frames where dark strokes sit in the text box, take a clean plate from the frames just before
(median), follow the coat with a sub-pixel shift (phase correlation on the ring around the box) and blend the plate over the box with a feathered edge.
    python gen/patch_text.py [ids...]  -> build/lip/clean/<id>.mp4 (CRF 12, 30 fps, audio dropped: the edit uses the VO take)"""
import sys, json, os, subprocess, numpy as np, cv2
D = "build/lip"; T = json.load(open(f"{D}/text.json")); os.makedirs(f"{D}/clean", exist_ok=True)
for n in sys.argv[1:] or [k for k, v in T.items() if v["texts"]]:
    tx = T[n]["texts"]
    if not tx: continue
    f = f"{D}/{n}.mp4"; w, h = 720, 1280
    fr = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout, np.uint8).reshape(-1, h, w, 3).copy()
    x0, y0, x1, y1 = max(0, min(t[1] for t in tx) - 26), max(0, min(t[2] for t in tx) - 22), min(w, max(t[3] for t in tx) + 26), min(h, max(t[4] for t in tx) + 22)
    def ink(im):                                   # dark stroke pixels in the box: darker than the blurred coat around them
        g = cv2.cvtColor(im[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32); return float(((cv2.blur(g, (41, 41)) - g) > 40).mean())
    e = np.array([ink(x) for x in fr]); base = np.percentile(e, 5); on = e > base + 0.004
    idx = np.where(on)[0]; a, b = int(idx.min()), int(idx.max())
    if a < 6:                                      # text from the first frames: take the plate after it ends, if it ends
        pl = list(range(b + 3, min(len(fr), b + 18)))
    else: pl = list(range(max(0, a - 16), a - 2))
    if len(pl) < 3: print(n, "NO CLEAN FRAMES", a, b); continue
    plate = np.median(fr[pl], axis=0).astype(np.float32)
    R = 70; rx0, ry0, rx1, ry1 = max(0, x0 - R), max(0, y0 - R), min(w, x1 + R), min(h, y1 + R)
    ring = np.ones((ry1 - ry0, rx1 - rx0), np.float32); ring[y0 - ry0:y1 - ry0, x0 - rx0:x1 - rx0] = 0
    pg = cv2.cvtColor(plate[ry0:ry1, rx0:rx1].astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
    m = np.zeros((h, w), np.float32); m[y0:y1, x0:x1] = 1; m = cv2.GaussianBlur(m, (0, 0), 7)[..., None]
    win = cv2.createHanningWindow((rx1 - rx0, ry1 - ry0), cv2.CV_32F); sh = []
    for i in range(max(0, a - 4), min(len(fr), b + 5)):
        g = cv2.cvtColor(fr[i][ry0:ry1, rx0:rx1], cv2.COLOR_BGR2GRAY).astype(np.float32)
        (dx, dy), _ = cv2.phaseCorrelate(pg * ring, g * ring, win); dx, dy = float(np.clip(dx, -12, 12)), float(np.clip(dy, -12, 12)); sh.append((dx, dy))
        k = (i - (a - 4)) / 4 if i < a else ((b + 4 - i) / 4 if i > b else 1.0)
        moved = cv2.warpAffine(plate, np.float32([[1, 0, dx], [0, 1, dy]]), (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        gain = (fr[i][ry0:ry1, rx0:rx1].astype(np.float32) * ring[..., None]).sum((0, 1)) / ((moved[ry0:ry1, rx0:rx1] * ring[..., None]).sum((0, 1)) + 1e-6)
        fr[i] = np.clip(fr[i] * (1 - m * k) + moved * gain * m * k, 0, 255).astype(np.uint8)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-pix_fmt", "yuv420p", f"{D}/clean/{n}.mp4"], stdin=subprocess.PIPE)
    p.stdin.write(fr.tobytes()); p.stdin.close(); p.wait()
    s = np.array(sh); print(n, "box", (x0, y0, x1, y1), "text frames", a, b, "plate", pl[0], pl[-1], "max shift", np.abs(s).max(0).round(1), flush=True)
