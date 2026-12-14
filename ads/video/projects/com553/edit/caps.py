"""Caption boxes of the original: white boxes with black text centred on x=360, plus the red-ink ORDER NOW pill and arrow circle (720 coords).
cap_mask(orig, red_only=False) -> uint8 mask of the elements to copy from the original."""
import cv2, numpy as np
def cap_mask(o, y0=520, y1=1180, red_only=False):
    g = o.min(axis=2); wh = np.zeros(g.shape, np.uint8); wh[y0:y1] = g[y0:y1] >= 248
    n, lab, st, _ = cv2.connectedComponentsWithStats(wh)
    m = np.zeros(g.shape, np.uint8)
    for k in range(1, n):
        x, y, w, h, a = st[k]
        if abs(x + w / 2 - 360) > 70 or w < 26 or h < 26 or h > 190 or a < 500: continue
        box = g[y:y + h, x:x + w]; ink = box < 120
        if ((box >= 236) | ink).mean() < 0.85 or ink.mean() < 0.02: continue
        sub = o[y:y + h, x:x + w].astype(int); red = ink & (sub[..., 2] - sub[..., 1] > 90)
        is_red = red.sum() > 0.5 * ink.sum()
        if not is_red and (w < 60 or h < 34 or a < 1500): continue
        if red_only and not is_red: continue
        if is_red:   # pill or circle: its own shape (rounded), slightly grown
            pts = cv2.findNonZero((lab[y:y + h, x:x + w] == k).astype(np.uint8)); hull = cv2.convexHull(pts)
            mk = np.zeros((h, w), np.uint8); cv2.fillConvexPoly(mk, hull, 1)
            m[y:y + h, x:x + w] |= cv2.dilate(mk, np.ones((5, 5), np.uint8))
        else:
            cv2.rectangle(m, (x - 3, y - 3), (x + w + 2, y + h + 2), 1, -1)
    return m

import json, os
_OCR = json.load(open("reference/ocr.json")) if os.path.exists("reference/ocr.json") else {}
def ocr_mask(o, f, red_only=False):
    """caption boxes from the OCR track (centred lines), plus the red CTA elements found by cap_mask."""
    m = cap_mask(o, red_only=True)
    if red_only: return m
    g = o.min(axis=2)
    for k in (f - f % 3, f - f % 3 + 3):
        L = [b for b in _OCR.get(str(k), []) if b[5] > 0.6 and abs((b[0] + b[2]) / 2 - 360) < 90 and len(b[4]) > 1]
        if not L: continue
        for x0, y0, x1, y1, t, s in L:
            X0, X1, Y0, Y1 = int(max(0, x0 - 18)), int(min(720, x1 + 18)), int(max(0, y0 - 26)), int(min(1280, y1 + 16))
            sub = g[Y0:Y1, X0:X1]; box = ((sub >= 236) | (sub < 130)).astype(np.uint8)
            box = cv2.morphologyEx(box, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
            n, lab, st, _ = cv2.connectedComponentsWithStats(box)
            if n < 2: continue
            kk = 1 + np.argmax(st[1:, 4]); bb = (lab == kk).astype(np.uint8)
            ff = bb.copy(); mm = np.zeros((bb.shape[0] + 2, bb.shape[1] + 2), np.uint8)
            for c in [(0, 0), (bb.shape[1] - 1, 0), (0, bb.shape[0] - 1), (bb.shape[1] - 1, bb.shape[0] - 1)]:
                if ff[c[1], c[0]] == 0: cv2.floodFill(ff, mm, c, 2)
            m[Y0:Y1, X0:X1] |= (ff != 2).astype(np.uint8)
        break
    return cv2.dilate(m, np.ones((3, 3), np.uint8))
