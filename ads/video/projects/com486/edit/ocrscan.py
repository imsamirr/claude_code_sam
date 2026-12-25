"""Burned-in subtitle scan of the lip-sync clips. Kling's avatar model burned a line of garbled white subtitle glyphs (not readable by OCR) into two clips at 72-84 % of the height.
Measure: pure-white pixels (min RGB > 225) in that band, every frame; a subtitle line shows as a jump of several hundred pixels that lasts. Prints per clip the median, the maximum and the seconds above 4x the clip's quiet level.
    python edit/ocrscan.py gen/V_a.mp4 ...  -> build/whitescan.json"""
import json, subprocess, sys, numpy as np
from pathlib import Path
P = Path(__file__).resolve().parent.parent; out = {}
for f in sys.argv[1:]:
    W, H = 720, 1280; raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", f, "-vf", f"fps=10,scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    F = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3); band = F[:, int(H * 0.72):int(H * 0.84), int(W * 0.15):int(W * 0.85)]
    n = (band.min(3) > 225).sum((1, 2)); q = float(np.percentile(n, 20)); hot = n > max(150, 4 * q + 150)
    out[Path(f).stem] = {"quiet": q, "max": int(n.max()), "hot_s": round(float(hot.sum()) / 10, 1), "first_hot_s": (round(float(np.argmax(hot)) / 10, 1) if hot.any() else None)}
    print(Path(f).stem, out[Path(f).stem], flush=True)
json.dump(out, open(P / "build" / "whitescan.json", "w"), indent=1)
