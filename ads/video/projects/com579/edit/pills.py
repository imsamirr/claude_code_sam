"""Find the original's white caption pills on every frame: python edit/pills.py -> reference/pills.json
Per frame: list of line boxes [x0,y0,x1,y1] (720x1280 px) of white rounded labels holding dark text, centred on x=360."""
import cv2, json, numpy as np
cap = cv2.VideoCapture("reference/COM472_H1_atria.mp4"); out = []; i = 0
while True:
    ok, f = cap.read()
    if not ok: break
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); mn = f.min(axis=2)
    w = (mn > 238).astype(np.uint8)
    w = cv2.morphologyEx(w, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_RECT, (25, 9)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(w, 8); boxes = []
    for k in range(1, n):
        x, y, ww, hh, a = st[k]
        if not (90 <= ww <= 700 and 40 <= hh <= 220 and y > 150 and y + hh < 1260): continue
        if abs((x + ww / 2) - 360) > 40: continue
        if a < 0.80 * ww * hh: continue
        roi = g[y:y + hh, x:x + ww]; dark = (roi < 90).mean()
        if not (0.04 <= dark <= 0.45): continue
        # top/bottom rows must be white (label edge), not picture
        if (mn[y + 3, x + 12:x + ww - 12] > 225).mean() < 0.9 or (mn[y + hh - 4, x + 12:x + ww - 12] > 225).mean() < 0.9: continue
        boxes.append([int(x), int(y), int(x + ww), int(y + hh), round(float(dark), 3)])
    out.append(boxes); i += 1
json.dump(out, open("reference/pills.json", "w"))
# states
st = []; prev = None
for i, b in enumerate(out):
    key = tuple((x[0] // 6, x[1] // 6, x[2] // 6, x[3] // 6) for x in b)
    if key != prev: st.append([i, b]); prev = key
print(len(out), "frames", len(st), "state changes")
for s in st: print(s[0], round(s[0] / 30, 2), s[1])
