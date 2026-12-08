"""Shot list of a video by frame-difference peaks (64x114 gray) -> prints/json list of cut frames.
    python cuts.py <video> <out.json>"""
import sys, json, subprocess, numpy as np
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-vf", "scale=64:114", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, 114, 64).astype(np.float32)
d = np.r_[0, np.abs(np.diff(F, axis=0)).mean((1, 2))]
cuts = [i for i in range(1, len(d)) if d[i] > 18 and d[i] > 2.5 * np.median(d[max(0, i - 8):i + 8]) ]
json.dump({"n_frames": len(F), "cuts": cuts, "diff": [round(float(x), 1) for x in d]}, open(sys.argv[2], "w"))
print(sys.argv[1], len(F), "frames", len(cuts), "cuts")
