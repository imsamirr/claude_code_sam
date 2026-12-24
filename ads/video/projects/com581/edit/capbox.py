"""Refine reference/capstates.json: exact white box of each English caption (grown from the OCR text box while the edge stays white),
exact first/last frame of each state (the box content changes), exact cut frames. -> reference/states.json {states, cuts}
python edit/capbox.py"""
import json, cv2, numpy as np
R = "reference/COM494_H3_final.mp4"; C = json.load(open("reference/capstates.json"))
cap = cv2.VideoCapture(R); N = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); F = {}
def frame(i):
    cap.set(cv2.CAP_PROP_POS_FRAMES, i); ok, f = cap.read(); return f
def grow(img, tb):
    w = (img.min(axis=2) > 236); x0, y0, x1, y1 = tb; x0 = max(0, x0 - 10); x1 = min(1079, x1 + 10); y0 = max(0, y0 - 6); y1 = min(1919, y1 + 6)
    lim = (max(0, tb[0] - 330), max(0, tb[1] - 120), min(1079, tb[2] + 330), min(1919, tb[3] + 120))
    for _ in range(400):
        ch = False
        if x0 > lim[0] and w[y0:y1, x0 - 1].mean() > .965: x0 -= 1; ch = True
        if x1 < lim[2] and w[y0:y1, x1 + 1].mean() > .965: x1 += 1; ch = True
        if y0 > lim[1] and w[y0 - 1, x0:x1].mean() > .965: y0 -= 1; ch = True
        if y1 < lim[3] and w[y1 + 1, x0:x1].mean() > .965: y1 += 1; ch = True
        if not ch: break
    return [x0 - 3, y0 - 3, x1 + 4, y1 + 4]
def main():
    out = []
    for c in C:
        if c.get("miss"): out.append(dict(k=c["k"], f0=c["f0"], f1=c["f1"], text=c["text"], box=None)); continue
        bs = [grow(frame(f), c["tb"]) for f in (c["f0"] + 2, (c["f0"] + c["f1"]) // 2, c["f1"] - 3)]
        b = [int(np.median([x[i] for x in bs])) for i in range(4)]
        sp = max(max(abs(x[i] - b[i]) for x in bs) for i in range(4))
        out.append(dict(k=c["k"], f0=c["f0"], f1=c["f1"], text=c["text"], tb=c["tb"], box=b, spread=int(sp)))
    # cuts: frame i is a cut if the frame difference to i-1 is large against both neighbours
    prev = None; d = np.zeros(N); cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
    for i in range(N):
        ok, f = cap.read()
        if not ok: break
        g = cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (90, 160)).astype(np.int16)
        if prev is not None: d[i] = np.abs(g - prev).mean()
        prev = g
    cuts = [i for i in range(2, N - 1) if d[i] > 22 and d[i] > 3.2 * max(d[i - 1], d[i + 1], 1.5)]
    json.dump(dict(states=out, cuts=cuts, n=N), open("reference/states.json", "w"))
    print(len(cuts), "cuts"); print(cuts)
    for o in out:
        if o["box"] and (o["spread"] > 6 or o["box"][2] - o["box"][0] > 1040 or o["box"][3] - o["box"][1] > 260): print("CHECK", o["k"], o["text"][:25], o["tb"], o["box"], o["spread"])

if __name__ == '__main__': main()
