"""Frame-difference jump scan (ledger 2026-12-15): flag frames whose diff > 4x the clip median and > 8.  python edit/jumpscan.py clip.mp4 ..."""
import sys, subprocess, numpy as np
for p in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg","-v","error","-i",p,"-vf","scale=270:480,format=gray","-f","rawvideo","-"],capture_output=True).stdout
    f = np.frombuffer(raw,np.uint8).reshape(-1,480,270).astype(np.float32)
    d = np.abs(np.diff(f,axis=0)).mean((1,2)); med = np.median(d)
    bad = [(i+1, round(float(x),1)) for i,x in enumerate(d) if x > 4*med and x > 8]
    print(p, "frames", len(f), "median", round(float(med),2), "max", round(float(d.max()),1), "JUMPS" if bad else "clean", bad[:10])
