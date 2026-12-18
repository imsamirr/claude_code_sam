"""frame-difference jump scan (presenter_swap step 4): flag frames whose diff > 4x the clip median and > 8. python gen/jumpscan.py <mp4>..."""
import sys, subprocess, numpy as np
for f in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", f, "-vf", "scale=270:480", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
    F = np.frombuffer(raw, np.uint8).reshape(-1, 480, 270).astype(np.float32); d = np.abs(np.diff(F, axis=0)).mean((1, 2)); m = np.median(d)
    bad = [(i + 1, round(float(x), 1)) for i, x in enumerate(d) if x > 4 * m and x > 8]
    print(f.split("/")[-1], len(F), "frames, median", round(float(m), 2), "jumps:", bad)
