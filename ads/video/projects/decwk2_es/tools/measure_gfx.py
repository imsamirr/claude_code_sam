"""Exact geometry of the original's boxed graphics: white boxes found by closing the white mask over the text (so letters don't split
a box), split into lines where the box's row extent changes; per line its box and the ink (text) rows/cols. -> build_gfx_lines.json (720 px)"""
import json, cv2, numpy as np
SPEC = {"vid1": {"hook": (90, (40, 360)), "sticker": (4800, (140, 330)), "pill5": (1950, (860, 960)), "pill3": (2760, (860, 960))},
        "vid2": {"hook": (90, (150, 380)), "sticker": (2750, (170, 330))}}
out = {}
for k, sp in SPEC.items():
    c = cv2.VideoCapture(f"{k}/reference/ORIGINAL_EN.mp4"); out[k] = {}
    for g, (f, (y0, y1)) in sp.items():
        c.set(cv2.CAP_PROP_POS_FRAMES, f); img = cv2.cvtColor(c.read()[1], cv2.COLOR_BGR2RGB)[y0:y1].astype(int)
        wh = (img.min(2) > 215).astype(np.uint8)
        ink = ((img.max(2) < 110) | ((img[..., 0] > 150) & (img[..., 1] < 90) & (img[..., 2] < 90))).astype(np.uint8)
        m = cv2.morphologyEx(wh | (ink & cv2.dilate(wh, np.ones((15, 15), np.uint8))), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
        n, lab, st, _ = cv2.connectedComponentsWithStats(m)
        comps = [i for i in range(1, n) if st[i, 2] > 120 and st[i, 3] > 20]
        res = []
        for i in comps:
            mm = lab == i; ys = np.flatnonzero(mm.any(1))
            ext = [(np.flatnonzero(mm[y])[0], np.flatnonzero(mm[y])[-1]) for y in ys]
            # split into lines where the left or right edge jumps
            cuts = [0] + [j for j in range(1, len(ext)) if abs(ext[j][0] - ext[j - 1][0]) > 6 or abs(ext[j][1] - ext[j - 1][1]) > 6] + [len(ext)]
            for a, b in zip(cuts, cuts[1:]):
                if b - a < 8: continue
                ya, yb = ys[a], ys[b - 1]; xa = int(np.median([e[0] for e in ext[a:b]])); xb = int(np.median([e[1] for e in ext[a:b]]))
                ik = ink[ya:yb + 1, xa:xb + 1]; rows = np.flatnonzero(ik.mean(1) > 0.02); cols = np.flatnonzero(ik.mean(0) > 0.02)
                res.append({"box": [xa, int(ya + y0), xb + 1, int(yb + y0 + 1)], "ink_rows": [int(rows[0] + ya + y0), int(rows[-1] + ya + y0)] if len(rows) else None,
                            "ink_cols": [int(cols[0] + xa), int(cols[-1] + xa)] if len(cols) else None})
        res.sort(key=lambda r: r["box"][1]); out[k][g] = res; print(k, g, res)
json.dump(out, open("build_gfx_lines.json", "w"), indent=1)
