"""Every kling/ai-avatar-standard clip came back with fake subtitles (or a caption banner) drawn on the lower coat; OCR found only some of them.
Fix for all clips: the coat below the chest (clip y >= 800, where nothing moves: measured shift < 1 px) is replaced with a clean plate, aligned to each frame
by phase correlation on the band just above it (y 690-780) and gain-matched, with a soft edge at y 785-815. Plate = the clip's own first frames when they are
clean, otherwise the keyframe the clips were generated from.
    python gen/patch_coat.py [ids...]  -> build/lip/clean/<id>.mp4 (CRF 12, 30 fps)"""
import sys, os, glob, subprocess, numpy as np, cv2
D = "build/lip"; os.makedirs(f"{D}/clean", exist_ok=True); w, h = 720, 1280; Y0, Y1, TOP = 690, 780, 800
K = cv2.resize(cv2.imread("gen/doc/D1_key_1080.jpg"), (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
def strokes(im):
    g = cv2.cvtColor(np.clip(im, 0, 255).astype(np.uint8)[TOP:1200, 60:660], cv2.COLOR_BGR2GRAY).astype(np.float32); return float((np.abs(cv2.blur(g, (31, 31)) - g) > 28).mean())
ramp = np.clip((np.arange(h) - 785) / 30.0, 0, 1).astype(np.float32)[:, None, None]
win = cv2.createHanningWindow((w, Y1 - Y0), cv2.CV_32F)
for n in sys.argv[1:] or sorted(os.path.basename(f)[:-4] for f in glob.glob(f"{D}/*_0?.mp4")):
    fr = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{D}/{n}.mp4", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout, np.uint8).reshape(-1, h, w, 3)
    own = np.median(fr[3:12], axis=0).astype(np.float32); so, sk = strokes(own), strokes(K)
    plate, which = (own, "own first frames") if so < sk + 0.004 else (K, "keyframe")
    pg = cv2.cvtColor(plate[Y0:Y1].astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32); out = np.empty_like(fr); sh = []; before = after = 0.0
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-pix_fmt", "yuv420p", f"{D}/clean/{n}.mp4"], stdin=subprocess.PIPE)
    for f in fr:                                   # pass 1: the torso's sway, measured on the band above the patch (response ~0.6), then smoothed over 5 frames
        g = cv2.cvtColor(f[Y0:Y1], cv2.COLOR_BGR2GRAY).astype(np.float32); (dx, dy), _ = cv2.phaseCorrelate(pg, g, win); sh.append((np.clip(dx, -24, 24), np.clip(dy, -24, 24)))
    sh = np.array(sh, np.float32); sm = np.stack([np.convolve(np.pad(sh[:, k], 2, mode="edge"), np.ones(5) / 5, "valid") for k in (0, 1)], 1)
    for i, f in enumerate(fr):
        dx, dy = float(sm[i, 0]), float(sm[i, 1])
        mv = cv2.warpAffine(plate, np.float32([[1, 0, dx], [0, 1, dy]]), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        gain = f[Y0:Y1].astype(np.float32).mean((0, 1)) / (mv[Y0:Y1].mean((0, 1)) + 1e-6)
        o = np.clip(f * (1 - ramp) + mv * gain * ramp, 0, 255).astype(np.uint8); p.stdin.write(o.tobytes())
        if i % 30 == 15: before = max(before, strokes(f)); after = max(after, strokes(o))
        if i % 30 == 15:                               # seam check: mismatch between the frame and the moved plate in the 30 px just above the patch (should be small)
            seam = float(np.abs(f[755:785].astype(np.float32) - mv[755:785] * gain).mean()); worst = max(locals().get("worst", 0), seam)
    p.stdin.close(); p.wait(); s = np.abs(np.array(sh))
    print(n, "plate:", which, f"(own {so:.4f} key {sk:.4f})", "max shift", s.max(0).round(2), "stroke share before", round(before, 4), "after", round(after, 4), "worst seam diff", round(worst, 1), flush=True); del worst
