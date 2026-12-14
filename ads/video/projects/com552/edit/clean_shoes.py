"""v2 (user rule 2026-12-14: blur ONLY Skechers): clean logo cut-outs (nano-banana restorations, gen/clean_shoes.json) fitted onto the
v1 layers' place: alpha bbox matched (width, centre), then a small masked search. Brooks: magenta key inside its v1 silhouette."""
import cv2, numpy as np, sys
sys.path.insert(0, "edit"); from comp_lib import key_green
W, H = 720, 1280
for n in ["hoka", "crocs", "nike", "brooks"]:
    old = cv2.imread(f"work/shoes/v1/{n}.png", cv2.IMREAD_UNCHANGED); oa = old[..., 3] / 255.
    img = cv2.imread(f"gen/keys/clean_{n}.png")
    if n == "brooks":
        sm = cv2.resize(img, (640, 360), interpolation=cv2.INTER_AREA).astype(int)
        mag = (sm[..., 2] > 170) & (sm[..., 0] > 170) & (sm[..., 1] < 110)
        reg = cv2.dilate((oa[540:900, 40:680] > 0.2).astype(np.uint8), np.ones((25, 25), np.uint8)) > 0
        a = (~mag & reg).astype(np.uint8); a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        k, lab, st, _ = cv2.connectedComponentsWithStats(a); a = (lab == 1 + np.argmax(st[1:, 4])).astype(np.float32)
        a = cv2.GaussianBlur(a, (3, 3), 0)
        L = np.zeros((H, W, 4), np.uint8); L[540:900, 40:680, :3] = sm.astype(np.uint8); L[540:900, 40:680, 3] = (a * 255).astype(np.uint8)
    else:
        fg, al = key_green(img); al[al < 0.15] = 0
        m = (al > 0.5).astype(np.uint8); k, lab, st, _ = cv2.connectedComponentsWithStats(m); kk = 1 + np.argmax(st[1:, 4])
        al = al * cv2.dilate((lab == kk).astype(np.uint8), np.ones((9, 9), np.uint8)); ix, iy, iw, ih = st[kk][:4]
        ys, xs = np.where(oa > 0.5); ox, oy, ow, oh = xs.min(), ys.min(), xs.max() - xs.min(), ys.max() - ys.min()
        ref = old[..., :3].astype(np.float32); best = None
        for ds in np.arange(0.97, 1.031, 0.01):
            s = ow / iw * ds
            for dx in range(-6, 7, 2):
                for dy in range(-6, 7, 2):
                    M = np.float32([[s, 0, ox + ow / 2 - s * (ix + iw / 2) + dx], [0, s, oy + oh / 2 - s * (iy + ih / 2) + dy]])
                    aa = cv2.warpAffine(al, M, (W, H)); mm = (aa > 0.9) & (oa > 0.9)
                    e = float(np.abs(cv2.warpAffine(fg, M, (W, H)).astype(np.float32)[mm] - ref[mm]).mean()) + 200 * float(((aa > 0.5) ^ (oa > 0.5)).mean() * 100)
                    if best is None or e < best[0]: best = (e, M)
        M = best[1]
        L = np.dstack([cv2.warpAffine(fg, M, (W, H), flags=cv2.INTER_AREA), (cv2.warpAffine(al, M, (W, H)) * 255).astype(np.uint8)])
    cv2.imwrite(f"work/shoes/{n}.png", L)
    na = L[..., 3] > 128; print(n, "IoU with v1 silhouette", round(float((na & (oa > 0.5)).sum() / (na | (oa > 0.5)).sum()), 3))
