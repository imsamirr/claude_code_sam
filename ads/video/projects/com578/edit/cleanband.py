"""Clean plate of COM55's caption band on the b-roll and offer shots (spanish-ads step 6: no visible blur where English was removed).
For every source frame 43.50-72.63 s: the English letter mask; then the same pixels are taken from nearby frames of the SAME shot that
show a different caption (or none), moved by optical flow and accepted only where the moved frame agrees with this frame around the
letters; what is left gets a Telea fill. The reviews screen (white on white) is masked by its grey shadow and filled with white.
python edit/cleanband.py -> build/cb/clean.npy (N, BH, BW, 3) + build/cb/meta.json"""
import json, os, subprocess
import numpy as np, cv2
REF = "reference/COM55_notion.mp4"; FPS = 30; W = 1080
Y0, Y1, X0, X1 = 1270, 1510, 40, 1040; BH, BW = Y1 - Y0, X1 - X0
F0, F1 = int(43.50 * FPS), int(72.63 * FPS); N = F1 - F0
CUTS = [43.50, 44.80, 45.73, 48.03, 52.17, 54.60, 57.37, 57.67, 58.53, 59.87, 60.13, 62.77, 65.40, 66.63, 68.00, 69.47, 72.63]
REVIEWS = (62.77, 65.40)
D = "build/cb"; os.makedirs(D, exist_ok=True)

def mask(b, white_bg):
    if white_bg:
        lum = b.mean(2); sat = b.max(2).astype(int) - b.min(2)
        return cv2.dilate(((lum < 246) & (sat < 30)).astype(np.uint8), np.ones((9, 9), np.uint8))
    white = (b.min(2) > 195).astype(np.uint8); dark = (b.max(2) < 80).astype(np.uint8)
    t = white & cv2.dilate(dark, np.ones((7, 7), np.uint8))
    if t.sum() < 40: return np.zeros(b.shape[:2], np.uint8)
    t = cv2.dilate(t, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(t)                # keep the caption line: components near the band's text row
    keep = np.zeros_like(t)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if h < 90 and a > 15: keep[lab == i] = 1
    m = keep | (cv2.dilate(keep, np.ones((11, 11), np.uint8)) & (b.max(2) < 140).astype(np.uint8))   # outline / shadow
    return cv2.dilate(m, np.ones((5, 5), np.uint8), iterations=2)

raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{F0 / FPS:.4f}", "-i", REF, "-frames:v", str(N), "-vf", f"crop={BW}:{BH}:{X0}:{Y0}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
B = np.frombuffer(raw, np.uint8).reshape(-1, BH, BW, 3); N = len(B)
shot = np.searchsorted(np.array(CUTS) * FPS - F0, np.arange(N), side="right")
M = np.stack([mask(B[i], REVIEWS[0] * FPS - F0 <= i < REVIEWS[1] * FPS - F0) for i in range(N)])
G = np.stack([cv2.cvtColor(b, cv2.COLOR_RGB2GRAY) for b in B])
out = np.lib.format.open_memmap(f"{D}/clean.npy", mode="w+", dtype=np.uint8, shape=(N, BH, BW, 3))
stats = []
for i in range(N):
    b = B[i].copy(); m = M[i].astype(bool)
    if not m.any(): out[i] = b; continue
    if REVIEWS[0] * FPS - F0 <= i < REVIEWS[1] * FPS - F0:
        b[m] = 255; out[i] = b; continue
    todo = m.copy(); ring = cv2.dilate(m.astype(np.uint8), np.ones((25, 25), np.uint8)).astype(bool) & ~m
    tried = 0
    for d in sorted(range(-45, 46), key=abs):
        j = i + d
        if d == 0 or j < 0 or j >= N or shot[j] != shot[i] or not todo.any() or tried > 14: continue
        if (M[j].astype(bool) & todo).mean() > 0.8 * todo.mean(): continue     # same caption at the same place: nothing to gain
        tried += 1
        fl = cv2.calcOpticalFlowFarneback(G[i], G[j], None, 0.5, 3, 25, 3, 5, 1.2, 0)
        gx, gy = np.meshgrid(np.arange(BW, dtype=np.float32), np.arange(BH, dtype=np.float32))
        mx, my = gx + fl[..., 0], gy + fl[..., 1]
        wj = cv2.remap(B[j], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        mj = cv2.remap(M[j], mx, my, cv2.INTER_NEAREST, borderMode=cv2.BORDER_CONSTANT, borderValue=1).astype(bool)
        diff = np.abs(wj.astype(int) - b.astype(int)).mean(2)
        agree = cv2.blur((diff < 14).astype(np.float32) * ring, (41, 41)) / np.maximum(cv2.blur(ring.astype(np.float32), (41, 41)), 1e-3)
        ok = todo & ~mj & (agree > 0.75)
        b[ok] = wj[ok]; todo &= ~ok
    if todo.any():
        b = cv2.inpaint(b, cv2.dilate(todo.astype(np.uint8), np.ones((3, 3), np.uint8)), 5, cv2.INPAINT_TELEA)
    out[i] = b; stats.append(round(float(todo.sum() / max(1, m.sum())), 3))
    if i % 100 == 0: print(i, N, "left for Telea", stats[-1], flush=True)
out.flush()
json.dump({"F0": F0, "N": N, "Y0": Y0, "X0": X0, "telea_share_mean": round(float(np.mean(stats)), 3) if stats else 0}, open(f"{D}/meta.json", "w"))
print("done", N, "frames; mean share left to Telea", round(float(np.mean(stats)), 3) if stats else 0)
