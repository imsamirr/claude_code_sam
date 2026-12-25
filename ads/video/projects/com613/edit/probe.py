"""Frame-level probes of the 807 master (60 fps): shot cuts and caption-change frames in a window.
python edit/probe.py <t0> <t1>  -> prints frame index (60 fps), time, picture diff, caption bbox when it changes"""
import sys, cv2, numpy as np
S = "reference/807_HOOK03.mp4"
def frames(t0, t1):
    c = cv2.VideoCapture(S); c.set(cv2.CAP_PROP_POS_MSEC, t0 * 1000)
    while True:
        i = int(c.get(cv2.CAP_PROP_POS_FRAMES)); ok, f = c.read()
        if not ok or i / 60 > t1: break
        yield i, f
def capmask(f, y0=1150, y1=1330):
    b = f[y0:y1]; return (b.min(2) > 235).astype(np.uint8)
if __name__ == "__main__":
    t0, t1 = float(sys.argv[1]), float(sys.argv[2]); prev = None; pm = None
    for i, f in frames(t0, t1):
        g = cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (108, 192)).astype(np.float32)
        m = capmask(f); ys, xs = np.nonzero(m)
        box = (xs.min(), xs.max(), ys.min() + 1150, ys.max() + 1150) if len(xs) > 200 else None
        d = float(np.abs(g - prev).mean()) if prev is not None else 0
        ch = pm is not None and (np.logical_xor(m, pm).sum() > 0.5 * max(m.sum(), pm.sum(), 1))
        if d > 18 or ch: print(i, f"{i/60:.3f}", f"diff={d:.0f}", "CAPCHANGE" if ch else "", box)
        prev, pm = g, m
