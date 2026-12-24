"""Caption states of the original: one row per burned-in caption (SRT of COM494 H3 = its caption list), with the
frame range checked on the picture, the text bbox (OCR) and the white box bbox. -> reference/capstates.json"""
import re, json, cv2, numpy as np, difflib
from rapidocr_onnxruntime import RapidOCR
R = "reference/COM494_H3_final.mp4"; ocr = RapidOCR()
def srt(p):
    out = []
    for b in open(p, encoding="utf-8").read().strip().split("\n\n"):
        l = b.split("\n"); m = re.findall(r"(\d+):(\d+):(\d+),(\d+)", l[1])
        t = [int(h) * 3600 + int(mi) * 60 + int(s) + int(ms) / 1000 for h, mi, s, ms in m]
        out.append((t[0], t[1], " ".join(l[2:])))
    return out
cap = cv2.VideoCapture(R)
def frame(i):
    cap.set(cv2.CAP_PROP_POS_FRAMES, i); ok, f = cap.read(); return f
def norm(s): return re.sub(r"[^a-z0-9]", "", s.lower())
S = srt("reference/COM494_H3.srt"); out = []
for k, (t0, t1, text) in enumerate(S):
    f0, f1 = round(t0 * 30), round(t1 * 30); fm = (f0 + f1) // 2; img = frame(fm)
    res, _ = ocr(img); best = []
    for box, txt, sc in (res or []):
        n = norm(txt)
        if len(n) >= 2 and (n in norm(text) or difflib.SequenceMatcher(None, n, norm(text)).find_longest_match().size >= max(3, int(len(n) * .7))):
            b = np.array(box); best.append((b[:, 0].min(), b[:, 1].min(), b[:, 0].max(), b[:, 1].max(), txt))
    if not best: out.append(dict(k=k, f0=f0, f1=f1, text=text, miss=True)); print("MISS", k, text); continue
    # keep the cluster of lines closest together (caption = 1-2 stacked lines)
    best.sort(key=lambda b: b[1]); tb = [min(b[0] for b in best), min(b[1] for b in best), max(b[2] for b in best), max(b[3] for b in best)]
    x0, y0, x1, y1 = [int(v) for v in tb]
    white = (img.min(axis=2) > 232).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(white, 8)
    ids = set(np.unique(lab[y0:y1, x0:x1])) - {0}; bx = [x0, y0, x1, y1]
    for i in ids:
        x, y, w, h, a = st[i]
        if a > 3000 and h < 330: bx = [min(bx[0], x), min(bx[1], y), max(bx[2], x + w), max(bx[3], y + h)]
    out.append(dict(k=k, f0=f0, f1=f1, text=text, tb=[x0, y0, x1, y1], box=[int(v) for v in bx], lines=[b[4] for b in best]))
if __name__ == "__main__": json.dump(out, open("reference/capstates.json", "w"), indent=0)
print(len(out), sum(1 for o in out if o.get("miss")))
