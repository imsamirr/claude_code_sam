"""Crude lip-sync proxy. Splits the frame into a 9x16 grid, takes each block's frame-to-frame motion (minus the frame's median block
   motion, i.e. camera/head movement) and correlates it with the audio loudness envelope. Reports the best block: r at lag 0, best r
   and its lag in frames (+ = picture late), and where the block is. A talking face gives r of roughly 0.4+ at lag within +-2 frames.
   lipsync.py video start dur"""
import sys, subprocess, numpy as np, cv2
v, ss, dur = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
cap = cv2.VideoCapture(v); fps = cap.get(cv2.CAP_PROP_FPS) or 30; cap.set(cv2.CAP_PROP_POS_MSEC, ss * 1000)
fr = []
for _ in range(int(dur * fps)):
    ok, f = cap.read()
    if not ok: break
    fr.append(cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (360, 640)).astype(np.int16))
GX, GY = 9, 16; bw, bh = 360 // GX, 640 // GY
M = np.array([[np.abs(b - a)[j * bh:(j + 1) * bh, i * bw:(i + 1) * bw].mean() for j in range(GY) for i in range(GX)] for a, b in zip(fr, fr[1:])])
M = M - np.median(M, axis=1, keepdims=True)
pcm = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-t", str(dur), "-i", v, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768; hop = 16000 / fps; n = min(len(M), int(len(a) / hop) - 1)
env = np.array([np.sqrt((a[int((i + 1) * hop):int((i + 2) * hop)] ** 2).mean()) for i in range(n)]); M = M[:n]
def r(s, l):
    p, q = (s[l:], env[:n - l]) if l >= 0 else (s[:n + l], env[-l:])
    return float(np.corrcoef(p, q)[0, 1]) if p.std() > 0 else 0
best = max(range(GX * GY), key=lambda k: max(r(M[:, k], l) for l in range(-3, 4)))
rs = {l: r(M[:, best], l) for l in range(-6, 7)}; b = max(rs, key=rs.get)
print(f"{'/'.join(v.split('/')[-2:])} {ss:.0f}s+{dur:.0f}: r0={rs[0]:.2f} best={rs[b]:.2f} at {b:+d}f, block x{best % GX} y{best // GX} of 9x16")
