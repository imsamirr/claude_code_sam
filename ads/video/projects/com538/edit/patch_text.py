"""Cover text the lip-sync model burned into a clip, using a clean plate from the clip's own first second (static camera, static region).
python edit/patch_text.py gen/doc/hH3a.mp4 x0 y0 x1 y1   (box in source pixels; original kept as *_raw.mp4)"""
import subprocess, sys, os, numpy as np
p = sys.argv[1]; x0, y0, x1, y1 = map(int, sys.argv[2:6]); raw = p.replace(".mp4", "_raw.mp4")
if not os.path.exists(raw): os.rename(p, raw)
W, H = 1072, 1920
f = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", raw, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout, np.uint8).reshape(-1, H, W, 3)
plate = np.median(f[:30], axis=0).astype(np.float32)
m = np.zeros((H, W), np.float32); m[y0:y1, x0:x1] = 1
k = 25; ker = np.ones(k) / k
for ax in (0, 1): m = np.apply_along_axis(lambda v: np.convolve(v, ker, "same"), ax, m)
m = m[..., None]
out = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-i", raw, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "copy", p], stdin=subprocess.PIPE)
for i, fr in enumerate(f):
    a = m * min(1.0, max(0.0, (i - 24) / 6))          # plate fades in over frames 24-30, before the text appears at ~35
    out.stdin.write((fr * (1 - a) + plate * a).astype(np.uint8).tobytes())
out.stdin.close(); out.wait(); print(p, len(f), "frames patched")
