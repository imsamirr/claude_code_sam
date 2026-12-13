"""Offset of each talk clip's audio vs the setup audio we sent (cross-correlation of envelopes). >0 = clip lags."""
import subprocess, numpy as np, sys, glob, os
def env(f):
    a = np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-i",f,"-f","s16le","-ac","1","-ar","8000","-"],capture_output=True).stdout, np.int16).astype(float)
    a = a[: len(a)//80*80]; e = np.abs(a).reshape(-1, 80).mean(1)  # 10 ms
    return e - e.mean()
for c in sorted(glob.glob("gen/clips/talk_*.mp4")):
    s = os.path.basename(c)[5:-4]
    ref = f"gen/setup_audio/{s}.mp3" if s != "H1_S_OTS" else "gen/test/h1_matilda.mp3"
    if not os.path.exists(ref): continue
    a, b = env(c), env(ref); n = min(len(a), len(b))
    x = np.correlate(a[:n], b[:n], "full"); lag = (np.argmax(x) - (n - 1)) * 0.01
    print(f"{s:10s} lag {lag:+.2f}s  clip {len(a)/100:.2f}s  ref {len(b)/100:.2f}s")
