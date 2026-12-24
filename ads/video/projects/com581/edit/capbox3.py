"""Patch for reference/boxes.json: where a frame holds two caption-like labels (COM494's caption and an older label under it), the
caption is the stack of lines that matches MORE of the state's words, not the single best line. Only groups whose caption moves are grown again."""
import json, sys, re, bisect, difflib, cv2, numpy as np
from rapidocr_onnxruntime import RapidOCR
sys.path.insert(0, "edit"); from capbox import grow
S = json.load(open("reference/states.json")); cuts = S["cuts"]; N = S["n"]; ST = S["states"]; ocr = RapidOCR()
B = json.load(open("reference/boxes.json")); box = B["box"]; st = B["state"]
cap = cv2.VideoCapture("reference/COM494_H3_final.mp4")
def frame(i):
    cap.set(cv2.CAP_PROP_POS_FRAMES, i); ok, f = cap.read(); return f
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
def find(img, text):
    res, _ = ocr(img); cand = []
    for bx, txt, sc in (res or []):
        n = norm(txt); b = np.array(bx); h = b[:, 1].max() - b[:, 1].min()
        if len(n) < 2 or h < 45 or h > 130: continue
        m = difflib.SequenceMatcher(None, n, norm(text), autojunk=False).find_longest_match(0, len(n), 0, len(norm(text))).size
        if m >= max(3, 0.7 * len(n)): cand.append((m, b[:, 0].min(), b[:, 1].min(), b[:, 0].max(), b[:, 1].max()))
    if not cand: return None, 0
    cl = []
    for c in sorted(cand, key=lambda c: c[2]):
        if cl and c[2] - cl[-1][-1][4] < 40: cl[-1].append(c)
        else: cl.append([c])
    keep = max(cl, key=lambda g: sum(c[0] for c in g))
    return [int(min(c[1] for c in keep)), int(min(c[2] for c in keep)), int(max(c[3] for c in keep)), int(max(c[4] for c in keep))], len(cl)
grp = {}
for f in range(N):
    if st[f] is not None and st[f] >= 2 and st[f] != 119: grp.setdefault((st[f], bisect.bisect_right(cuts, f)), []).append(f)
for (k, sh), fs in sorted(grp.items()):
    if len(fs) < 3: continue
    tb, ncl = find(frame(fs[len(fs) // 2]), ST[k]["text"]); b = box[fs[0]]
    if tb is None: continue
    inside = b and b[0] - 8 <= tb[0] and b[1] - 8 <= tb[1] and tb[2] <= b[2] + 8 and tb[3] <= b[3] + 8 and (b[3] - b[1]) < (tb[3] - tb[1]) + 150
    if ncl > 1 or not inside:
        raw = [grow(frame(f), tb) for f in fs[::3]]
        nb = [int(np.percentile([r[0] for r in raw], 10)), int(np.percentile([r[1] for r in raw], 10)), int(np.percentile([r[2] for r in raw], 90)), int(np.percentile([r[3] for r in raw], 90))]
        print("regrown", k, sh, len(fs), ST[k]["text"][:26], "labels", ncl, b, "->", nb)
        for f in fs: box[f] = nb
        for f in range(fs[0] - 2, fs[-1] + 3):                                 # short neighbours inside the same shot
            if 0 <= f < N and st[f] is not None and bisect.bisect_right(cuts, f) == sh and (st[f], sh) in grp and len(grp[(st[f], sh)]) < 3: box[f] = nb
json.dump(dict(box=box, state=st), open("reference/boxes.json", "w"))
