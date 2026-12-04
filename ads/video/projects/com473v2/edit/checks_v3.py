"""cartoon-ads checks 1, 2, 6 on the shots of a cut (before film grain, which hides identical frames).   python edit/checks_v3.py H3"""
import os, sys, subprocess, hashlib, numpy as np
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1]); sys.path.insert(0, "edit")
import build as B
E = B.E
def frame(f, t): 
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", f, "-frames:v", "1", "-vf", "scale=180:320,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(r, dtype=np.uint8).astype(np.int16)
for h in sys.argv[1:]:
    tl = B.timeline(h); sh = B.shots(h, tl); stills = []; freezes = []; used = {}
    for k, s in enumerate(sh):
        t0, t1, spec, o, _ = s; n = round((t1 - t0) * 30); d = n / 30
        f = B.B / "shots" / (hashlib.md5(repr((spec, sorted(o.items(), key=str), n, False, E.PAINT.get(spec[1] if spec[0] == "s" else "", ""))).encode()).hexdigest()[:16] + ".mp4")
        if spec[0] != "v": stills.append((k, round(t0, 1), round(d, 2), spec)); continue
        used.setdefault(spec[1], []).append((round(spec[2], 1), round(spec[2] + d, 1)))
        a, b = frame(str(f), 0.1), frame(str(f), max(d - 0.15, 0.2)); diff = float(np.abs(a - b).mean()) if len(a) == len(b) and len(a) else -1
        fz = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(f), "-vf", "freezedetect=n=0.0008:d=0.17", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
        runs = [l.split("freeze_duration: ")[1].strip() for l in fz.splitlines() if "freeze_duration" in l]
        if diff < 1.0: stills.append((k, round(t0, 1), round(d, 2), spec, f"start/end diff {diff:.2f}"))
        if runs: freezes.append((k, round(t0, 1), spec[1], runs))
    rep = {c: v for c, v in used.items() if len(v) > 1 and any(v[i][0] < v[j][1] and v[j][0] < v[i][1] for i in range(len(v)) for j in range(i + 1, len(v)))}
    print(f"{h}: {len(sh)} shots")
    print("  static shots (cards, end card, or nothing moving):", stills)
    print("  identical-frame runs over 5 frames:", freezes)
    print("  clips used in more than one shot:", {c: v for c, v in used.items() if len(v) > 1}, "| overlapping reuse:", rep)
