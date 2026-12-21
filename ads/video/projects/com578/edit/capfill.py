"""Caption removal on COM55's b-roll/offer shots (spanish-ads step 6): OCR finds each English caption box per frame; the mask is the
white letters plus their soft shadow inside that box; the fill is Telea for the low frequencies with real grain copied from the picture
right above (or below) the caption, so no smooth blob is left. Reviews screen (white on white): the shadow is masked and filled white.
python edit/capfill.py [t ...]   no args: all frames 43.50-72.63 s -> build/cb/clean.npy ; with times: a test sheet build/capfill_test.jpg"""
import sys, json, os, subprocess
import numpy as np, cv2
from rapidocr_onnxruntime import RapidOCR
REF = "reference/COM55_notion.mp4"; FPS = 30
Y0, Y1, X0, X1 = 1250, 1530, 20, 1060; BH, BW = Y1 - Y0, X1 - X0
F0, F1 = int(round(43.50 * FPS)), int(round(72.63 * FPS))
REV = (0, 0)   # the reviews screen takes the normal path (its caption sits over the review cards)
ocr = RapidOCR()

def boxes(b):
    res, _ = ocr(cv2.cvtColor(b, cv2.COLOR_RGB2BGR))
    out = []
    for poly, txt, s in (res or []):
        p = np.array(poly); x0, y0 = p.min(0); x1, y1 = p.max(0)
        if float(s) > 0.5 and (y1 - y0) < 120: out.append((int(x0), int(y0), int(x1), int(y1)))
    return out

def mask(b, white_bg, bx):
    m = np.zeros(b.shape[:2], np.uint8)
    for x0, y0, x1, y1 in bx:
        x0, y0, x1, y1 = max(0, x0 - 14), max(0, y0 - 12), min(BW, x1 + 14), min(BH, y1 + 16)
        r = b[y0:y1, x0:x1].astype(np.int32)
        if white_bg:
            mm = ((r.mean(2) < 247) & ((r.max(2) - r.min(2)) < 30)).astype(np.uint8)
        else:
            lum = r.mean(2); bl = cv2.GaussianBlur(lum.astype(np.float32), (0, 0), 9)
            white = (r.min(2) > 175) & (lum > bl + 8)
            edge = (lum < bl - 22) & (r.max(2) < 110)                                     # the letters' dark outline (white-on-light text)
            near = cv2.dilate(edge.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
            white = white | ((r.min(2) > 185) & near)
            mm = cv2.dilate((white | (edge & cv2.dilate(white.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool))).astype(np.uint8), np.ones((9, 9), np.uint8))
        m[y0:y1, x0:x1] |= mm
    return cv2.dilate(m, np.ones((3, 3), np.uint8))

def fill(b, m, white_bg):
    if not m.any(): return b
    if white_bg: o = b.copy(); o[m > 0] = 255; return o
    tel = cv2.inpaint(b, m, 7, cv2.INPAINT_TELEA).astype(np.float32)
    ys = np.where(m.any(1))[0]; h = int(ys.max() - ys.min() + 20)
    base = b.astype(np.float32) * (1 - (m > 0)[..., None]) + tel * (m > 0)[..., None]   # grain source with the English letters already removed
    up = np.roll(base, h, axis=0) if ys.min() - h >= 0 else np.roll(base, -h, axis=0)
    hf = up - cv2.GaussianBlur(up, (0, 0), 5)
    k = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2)[..., None]
    return np.clip(b * (1 - k) + (tel + hf) * k, 0, 255).astype(np.uint8)

def band(fi):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{fi / FPS:.4f}", "-i", REF, "-frames:v", "1", "-vf", f"crop={BW}:{BH}:{X0}:{Y0}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(BH, BW, 3).copy()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        rows = []
        for t in map(float, sys.argv[1:]):
            fi = int(round(t * FPS)); b = band(fi); wb = REV[0] <= fi < REV[1]; m = mask(b, wb, boxes(b))
            rows.append(np.hstack([b, fill(b, m, wb)]))
        from PIL import Image; Image.fromarray(np.vstack(rows)).resize((BW, BH * len(rows) // 2)).save("build/capfill_test.jpg"); sys.exit()
    os.makedirs("build/cb", exist_ok=True); N = F1 - F0
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{F0 / FPS:.4f}", "-i", REF, "-frames:v", str(N), "-vf", f"crop={BW}:{BH}:{X0}:{Y0}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    B = np.frombuffer(raw, np.uint8).reshape(-1, BH, BW, 3); N = len(B)
    out = np.lib.format.open_memmap("build/cb/clean.npy", mode="w+", dtype=np.uint8, shape=(N, BH, BW, 3))
    BX = [boxes(B[i]) for i in range(N)]                                 # v1.2: OCR misses a line on some frames (COM578 chair shot left "ith"),
    shot = np.searchsorted(np.array([43.50, 44.80, 45.73, 48.03, 52.17, 54.60, 57.37, 57.67, 58.53, 59.87, 62.77, 65.40, 66.63, 68.00, 69.47]) * FPS - F0, np.arange(N), side="right")
    for i in range(N):                                                   # so each frame takes the boxes of +-6 frames of the same shot
        fi = F0 + i; wb = REV[0] <= fi < REV[1]
        bx = [b for j in range(max(0, i - 6), min(N, i + 7)) if shot[j] == shot[i] for b in BX[j]]
        out[i] = fill(B[i].copy(), mask(B[i], wb, bx), wb)
        if i % 100 == 0: print(i, N, len(bx), flush=True)
    out.flush(); json.dump({"F0": F0, "N": N, "Y0": Y0, "X0": X0}, open("build/cb/meta.json", "w")); print("done", N)
