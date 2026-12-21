"""Frame-difference jump scan of lip-synced clips (usage_budget generated-asset gate): flag frames whose difference is over 4x the
clip median and over 8, ignoring frame 0. python jumpscan.py <clips...>"""
import sys, subprocess, numpy as np
for p in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", "scale=180:320", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
    F = np.frombuffer(raw, np.uint8).reshape(-1, 320, 180).astype(np.float32); d = np.abs(np.diff(F, axis=0)).mean((1, 2)); med = float(np.median(d))
    bad = [(i + 1, round(float(x), 1)) for i, x in enumerate(d) if x > 4 * med and x > 8]
    print(p.split("/")[-1], len(F), "frames, median diff", round(med, 2), "flags", bad)
