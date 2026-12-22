"""Reviews screen (COM55 62.77-65.40 s), v1.3: the English caption is fixed while the screenshots scroll beneath it. The v1.2 fill
copied picture from other frames by homography and tore the review text around the caption (user, 2026-12-22: "a weird glitch
happening around the text here"). Now: caption mask = pixels constant through the shot (letters + outline), filled from THIS frame only
(white where the page is white, Telea elsewhere) - nothing moves, so nothing tears. python edit/revfill2.py [t ...] (test) | save"""
import sys, json, numpy as np, cv2
sys.path.insert(0, "edit"); import revfill as R
def fill_all(F):
    M = R.capmask(F) > 0; out = []
    for f in F:
        b = f.copy(); band = b[R.Y0:R.Y1]; m = M[R.Y0:R.Y1].astype(np.uint8)
        white = cv2.dilate(((band.min(2) > 238) & ~M[R.Y0:R.Y1]).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
        ip = cv2.inpaint(np.ascontiguousarray(band), m, 4, cv2.INPAINT_TELEA)
        mw = (m > 0) & white                                              # on white paper: plain white, the sharpest possible fill
        ip[mw] = 255
        out.append(ip)
    return R.A, out
if __name__ == "__main__":
    F = R.frames(); a, out = fill_all(F)
    if sys.argv[1:] == ["save"]:
        meta = json.load(open("build/cb/meta.json")); C = np.load("build/cb/clean.npy", mmap_mode="r+")
        for k, b in enumerate(out):
            i = a + k - meta["F0"]
            if 0 <= i < meta["N"]: C[i] = b[:, meta["X0"]:meta["X0"] + C.shape[2]]
        C.flush(); print("reviews frames written", len(out)); sys.exit()
    from PIL import Image; rows = []
    for t in map(float, sys.argv[1:]):
        i = int(round(t * 30)) - a; rows.append(np.hstack([F[i][R.Y0:R.Y1], out[i]]))
    Image.fromarray(np.vstack(rows)).resize((1080, (R.Y1 - R.Y0) * len(rows) // 2)).save("build/revfill2_test.jpg")
