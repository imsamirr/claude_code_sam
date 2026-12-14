"""1080p shoe layers straight from the 2K cut-out images (sharper than upscaling the 720 layers), bigger than v1/v2:
each shoe fitted into the baby's chest band (top y=705, height <= 228, width <= 470 in 720 coords), centred at x=360.
-> work/shoes/hd_<name>.png (BGRA 1080x1920)"""
import cv2, numpy as np, sys
sys.path.insert(0, "edit"); from comp_lib import key_green
SRC = {"hoka": "clean_hoka", "crocs": "clean_crocs", "nike": "clean_nike", "brooks": "clean_brooks", "skechers": "shoe_skechers", "cw": "shoe_cw"}
TOP, HMAX, WMAX, S = 705, 228, 470, 1.5
for n, s in SRC.items():
    img = cv2.imread(f"gen/keys/{s}.png"); L720 = cv2.imread(f"work/shoes/{n}.png", cv2.IMREAD_UNCHANGED)
    ys, xs = np.where(L720[..., 3] > 128); lx0, lx1, ly0, ly1 = xs.min(), xs.max(), ys.min(), ys.max()
    if n == "brooks":
        # alpha from the cleaned 720 layer (mapped back onto the 2K image), colour from the 2K image
        sx = img.shape[1] / 640; M720 = np.float32([[sx, 0, -40 * sx], [0, sx, -540 * sx]])
        al = cv2.warpAffine(L720[..., 3], M720, (img.shape[1], img.shape[0]), flags=cv2.INTER_CUBIC).astype(np.float32) / 255; fg = img
    else:
        fg, al = key_green(img); al[al < 0.15] = 0
        m = (al > 0.5).astype(np.uint8); k, lab, st, _ = cv2.connectedComponentsWithStats(m); kk = 1 + np.argmax(st[1:, 4])
        al = al * cv2.dilate((lab == kk).astype(np.uint8), np.ones((9, 9), np.uint8))
    ys, xs = np.where(al > 0.5); ix0, ix1, iy0, iy1 = xs.min(), xs.max(), ys.min(), ys.max()
    w, h = ix1 - ix0, iy1 - iy0; k = min(WMAX / w, HMAX / h)          # 2K px -> 720 px
    M = np.float32([[k * S, 0, (360 - k * (ix0 + ix1) / 2) * S], [0, k * S, (TOP - k * iy0) * S]])
    rgb = cv2.warpAffine(fg, M, (1080, 1920), flags=cv2.INTER_AREA); a = cv2.warpAffine(al, M, (1080, 1920), flags=cv2.INTER_LINEAR)
    cv2.imwrite(f"work/shoes/hd_{n}.png", np.dstack([rgb, (a * 255).clip(0, 255).astype(np.uint8)]))
    print(n, "720-space size", round(w * k), "x", round(h * k), "(v2:", lx1 - lx0, "x", ly1 - ly0, ")")
