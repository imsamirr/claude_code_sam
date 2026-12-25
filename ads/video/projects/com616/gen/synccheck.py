"""Lip-sync lag per clip: mouth-area motion (frame difference around the mouth) against the segment audio's loudness envelope, cross-correlated; lag in frames (video late = +)."""
import glob, os, subprocess, numpy as np, soundfile as sf
for f in sorted(glob.glob("build/lip/*_0?.mp4")):
    n = os.path.basename(f)[:-4]
    fr = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", "crop=200:120:260:330,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout, np.uint8).reshape(-1, 120, 200).astype(np.float32)
    mo = np.abs(np.diff(fr, axis=0)).mean((1, 2)); a, sr = sf.read(f"build/lip/{n}.wav"); hop = sr // 30
    env = np.array([np.sqrt((a[i * hop:(i + 1) * hop] ** 2).mean()) for i in range(len(a) // hop)]); L = min(len(mo), len(env)); m = mo[:L] - mo[:L].mean(); e = env[:L] - env[:L].mean()
    best = max(range(-12, 13), key=lambda k: float((m[max(0, k):L + min(0, k)] * e[max(0, -k):L - max(0, k)]).sum()))
    tail = mo[len(env):].mean() / (mo[:L].mean() + 1e-6) if len(mo) > len(env) + 5 else 0
    print(n, "lag", best, "frames; motion after the audio ends vs during", round(float(tail), 2))
