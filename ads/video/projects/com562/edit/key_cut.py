"""Chroma-green product cut-outs (Kie nano-banana-pro, gen/cut*, 2400x1792) -> stock/clean/<name>.png (RGBA, cropped, specks removed).
v4: the keying step was not in git for v1-v3; this is it.   python edit/key_cut.py"""
import numpy as np, cv2, os
from PIL import Image
os.makedirs("stock/clean", exist_ok=True)
JOBS = {"gen/cut2/hoka.png": "hoka2", "gen/cut2/nb.png": "nb2", "gen/cut2/brooks.png": "brooks2", "gen/cut2/cw.png": "cw2",
        "gen/cut/vionic_logo.png": "vionic", "gen/cut/orthofeet_logo.png": "orthofeet"}
for src, name in JOBS.items():
    a = np.asarray(Image.open(src).convert("RGB")).astype(np.float32); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    bg = a[:40, :40].reshape(-1, 3).mean(0)
    green = bg[1] > bg[0] + 40 and bg[1] > bg[2] + 40
    if green:
        d = g - np.maximum(r, b)                                    # greenness
        alpha = np.clip(1 - (d - 18) / 50, 0, 1)
    else:                                                           # flat non-green background: distance from the corner colour
        d = np.abs(a - bg).max(2); alpha = np.clip((d - 10) / 30, 0, 1)
    m = (alpha > 0.5).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m); k = 1 + np.argmax(st[1:, 4]); keep = (lab == k).astype(np.uint8)
    ff = keep.copy(); mm = np.zeros((keep.shape[0] + 2, keep.shape[1] + 2), np.uint8); cv2.floodFill(ff, mm, (0, 0), 1); inner = (ff == 0)
    # holes inside the shoe stay see-through only where they are background-coloured (lace gaps); specks outside go
    alpha = np.where(cv2.dilate(keep, np.ones((5, 5), np.uint8)) > 0, alpha, 0)
    alpha = cv2.GaussianBlur(alpha, (0, 0), 0.8)
    if green:                                                       # despill
        lim = np.maximum(r, b); a[..., 1] = np.where(g > lim, lim + (g - lim) * 0.1, g)
    ys, xs = np.where(alpha > 0.05); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    out = np.dstack([a, alpha * 255]).astype(np.uint8)[y0:y1, x0:x1]
    Image.fromarray(out, "RGBA").save(f"stock/clean/{name}.png"); print(name, out.shape, "green" if green else "flat", bg.round())

# v4 (Mica on v3: "Make the Skechers blur cleaner, as it currently looks like a smudge"): COM55's Skechers cut-out carried a burned
# grey smudge and a sharp heel badge. gen/v4/sk.png is the same shoe re-cut whole with plain mesh where the logos were (image edit),
# keyed here, then a light feathered blur exactly over the three logo places (side mark, heel badge, tongue tag): the logo stays
# hidden (user rule: Skechers only) and nothing reads as a patch (skechers_blur.md step 6).
def sk2():
    a = np.asarray(Image.open("gen/v4/sk.png").convert("RGB")).astype(np.float32); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    d = g - np.maximum(r, b); alpha = np.clip(1 - (d - 18) / 50, 0, 1)
    m = (alpha > 0.5).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(m); k = 1 + np.argmax(st[1:, 4]); keep = (lab == k).astype(np.uint8)
    alpha = cv2.GaussianBlur(np.where(cv2.dilate(keep, np.ones((5, 5), np.uint8)) > 0, alpha, 0), (0, 0), 0.8)
    lim = np.maximum(r, b); a[..., 1] = np.where(g > lim, lim + (g - lim) * 0.1, g)
    ys, xs = np.where(alpha > 0.05); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    rgb = a[y0:y1, x0:x1].astype(np.uint8); al = alpha[y0:y1, x0:x1]; h, w = al.shape
    soft = cv2.GaussianBlur(rgb, (0, 0), w / 260)
    wgt = np.zeros((h, w), np.float32)
    for cx, cy, rx, ry in ((0.50, 0.50, 0.085, 0.11), (0.115, 0.69, 0.06, 0.045), (0.42, 0.075, 0.05, 0.06)):
        e = np.zeros((h, w), np.float32); cv2.ellipse(e, (int(cx * w), int(cy * h)), (int(rx * w), int(ry * h)), 0, 0, 360, 1.0, -1)
        wgt = np.maximum(wgt, cv2.GaussianBlur(e, (0, 0), w / 110))
    rgb = (rgb * (1 - wgt[..., None]) + soft * wgt[..., None]).astype(np.uint8)
    Image.fromarray(np.dstack([rgb, (al * 255).astype(np.uint8)]), "RGBA").save("stock/clean/sk2.png"); print("sk2", rgb.shape)
sk2()
