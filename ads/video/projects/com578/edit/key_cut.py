"""Green (#00B140) Kie cut-outs -> tight RGBA PNGs with spill removed and specks dropped. python edit/key_cut.py"""
import numpy as np, cv2
from PIL import Image
import sys
for k in (sys.argv[1:] or ("hoka", "nb", "brooks", "cw", "vionic", "orthofeet")):
    a = np.asarray(Image.open(f"stock/clean/g_{k}.png").convert("RGB")).astype(np.int32); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    green = (g > 90) & (g > r + 40) & (g > b + 30)
    m = (~green).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m); keep = [i for i in range(1, n) if st[i, 4] > 0.02 * st[1:, 4].max()]
    m = np.isin(lab, keep).astype(np.uint8) * 255
    ff = m.copy(); mm = np.zeros((m.shape[0] + 2, m.shape[1] + 2), np.uint8); cv2.floodFill(ff, mm, (0, 0), 255); m = m | cv2.bitwise_not(ff)
    m = cv2.erode(m, np.ones((3, 3), np.uint8)); m = cv2.GaussianBlur(m, (3, 3), 0)
    o = a.copy(); sp = o[..., 1] > (o[..., 0] + o[..., 2]) // 2; o[..., 1][sp] = ((o[..., 0] + o[..., 2]) // 2)[sp]   # spill
    ys, xs = np.where(m > 20); rgba = np.dstack([o, m]).astype(np.uint8)[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    Image.fromarray(rgba).save(f"stock/clean/{k}2.png"); print(k, rgba.shape)
