"""1080p shoe layers, bigger than the source's (user note 2026-12-14: "the shoe style look too small ... quality needs to match"):
each shoe fitted into her chest band (720 coords: top y=615, height <= 240, width <= 480, centred at x=360; her chin is at y<=591),
built straight from the high-resolution images, never upscaled from the 720p source.
  hoka, crocs, nike, brooks: gen/shoes/clean_<n>.png (1024 px, logos restored, white background); alpha = isnet on that image
                             (gen/shoes/clean_<n>_alpha.png), holes filled
  skechers, cw:              gen/shoes/shoe_<n>.png (2K on chroma green, from COM552's Kie job; Skechers logo stays covered)
-> work/shoes/hd_<n>.png (BGRA 1080x1920)"""
import cv2, numpy as np, json, sys
sys.path.insert(0, "edit"); from comp_lib import key_green
B = json.load(open("work/shoes/bbox.json")); sift = cv2.SIFT_create(4000); bf = cv2.BFMatcher()
TOP, HMAX, WMAX, S15 = 615, 240, 480, 1.5
def from_clean(n):
    """1024 px clean image + its isnet matte (gen/shoes/clean_<n>_alpha.png), holes filled (the shoe graphics are opaque)."""
    cl = cv2.imread(f"gen/shoes/clean_{n}.png"); m = cv2.imread(f"gen/shoes/clean_{n}_alpha.png", 0)
    b = (m > 128).astype(np.uint8) * 255; ff = b.copy(); mm = np.zeros((b.shape[0] + 2, b.shape[1] + 2), np.uint8); cv2.floodFill(ff, mm, (0, 0), 255)
    solid = (b | cv2.bitwise_not(ff)) > 0
    al = np.maximum(m.astype(np.float32) / 255, solid.astype(np.float32) * (cv2.erode(solid.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0))
    return cl, al
for n in ["hoka", "crocs", "nike", "brooks", "skechers", "cw"]:
    if n in ("skechers", "cw"):
        img = cv2.imread(f"gen/shoes/shoe_{n}.png"); fg, al = key_green(img); al[al < 0.15] = 0
        m = (al > 0.5).astype(np.uint8); _, lab, st, _ = cv2.connectedComponentsWithStats(m); kk = 1 + np.argmax(st[1:, 4])
        al = al * cv2.dilate((lab == kk).astype(np.uint8), np.ones((9, 9), np.uint8))
    else:
        fg, al = from_clean(n)
    ys, xs = np.where(al > 0.5); ix0, ix1, iy0, iy1 = xs.min(), xs.max(), ys.min(), ys.max()
    k = min(WMAX / (ix1 - ix0), HMAX / (iy1 - iy0))
    M = np.float32([[k * S15, 0, (360 - k * (ix0 + ix1) / 2) * S15], [0, k * S15, (TOP - k * iy0) * S15]])
    rgb = cv2.warpAffine(fg, M, (1080, 1920), flags=cv2.INTER_AREA); a = cv2.warpAffine(al, M, (1080, 1920), flags=cv2.INTER_LINEAR)
    cv2.imwrite(f"work/shoes/hd_{n}.png", np.dstack([rgb, (a * 255).clip(0, 255).astype(np.uint8)]))
    print(n, "720-space", round((ix1 - ix0) * k), "x", round((iy1 - iy0) * k), "(source", B[n][2], "x", B[n][3], ")", "src px wide", ix1 - ix0)
