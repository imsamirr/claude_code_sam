"""Fine jump-cut finder for one source clip (30 fps, same detector as qa_cuts.py): python edit/finecuts.py <file> <from s> <to s>
Prints the continuous stretches inside the window, so an in-point can be placed clear of a creator's jump cut or flash frame."""
import subprocess, sys
import numpy as np
def stretches(f, a, b):
    w, h = 96, 170
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", str(a), "-t", str(b - a), "-i", f, "-vf", f"fps=30,scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    F = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).astype(np.float32); n = len(F); g = F.mean(3)
    d = np.abs(np.diff(g, axis=0)).mean((1, 2))
    H = np.array([np.concatenate([np.histogram(x[..., c], 16, (0, 256))[0] for c in range(3)]) for x in F]).astype(np.float32)
    hd = np.array([1 - np.corrcoef(H[i], H[i + 1])[0, 1] for i in range(n - 1)])
    sc = d / (np.median(d) + 1e-3) + 40 * np.nan_to_num(hd)
    cuts = [i + 1 for i in range(n - 1) if sc[i] > 7 and sc[i] == sc[max(0, i - 2):i + 3].max()]
    bl = [i for i in range(n) if g[i].mean() < 8]
    e = [0] + cuts + [n]
    return [(round(a + e[i] / 30, 2), round(a + e[i + 1] / 30, 2)) for i in range(len(e) - 1) if e[i + 1] - e[i] >= 30], [round(a + i / 30, 2) for i in bl]
if __name__ == "__main__":
    s, bl = stretches(sys.argv[1], float(sys.argv[2]), float(sys.argv[3])); print("stretches >= 1 s:", s); print("black frames:", bl)
