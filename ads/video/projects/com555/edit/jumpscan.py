"""Ledger rule (COM514 12-15): frame-difference jump scan on every lip-sync clip: any diff > 4x the clip median and > 8 = jump."""
import subprocess, sys, numpy as np
for p in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", "scale=270:480,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, 480, 270).astype(np.float32); d = np.abs(np.diff(f, axis=0)).mean((1, 2)); med = np.median(d)
    bad = [(round(i / 25, 2), round(float(x), 1)) for i, x in enumerate(d) if x > 4 * med and x > 8]
    print(p, f"frames {len(f)} median {med:.2f} max {d.max():.1f}", "JUMPS" if bad else "clean", bad[:8])
