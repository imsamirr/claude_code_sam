"""Per-frame English caption box. For every (caption state, shot) group the caption is found again by OCR on the group's middle frame
(a caption that runs across a cut can sit at another height in the second shot), grown to its white box on every frame, and the
10th/90th percentile box of the group is the cover. Groups under 3 frames (the SRT's +-1 frame at a cut) take the box of the
neighbouring frames of the same shot. -> reference/boxes.json {"box": [per source frame], "state": [...]}"""
import json, sys, re, bisect, difflib, cv2, numpy as np
from rapidocr_onnxruntime import RapidOCR
sys.path.insert(0, "edit"); from capbox import grow
S = json.load(open("reference/states.json")); cuts = S["cuts"]; N = S["n"]; ST = S["states"]; ocr = RapidOCR()
cap = cv2.VideoCapture("reference/COM494_H3_final.mp4"); st = [None] * N
for s in ST:
    for f in range(s["f0"], min(N, s["f1"])): st[f] = s["k"]
def frame(i):
    cap.set(cv2.CAP_PROP_POS_FRAMES, i); ok, f = cap.read(); return f
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
def find(img, text):
    res, _ = ocr(img); cand = []
    for box, txt, sc in (res or []):
        n = norm(txt); b = np.array(box); h = b[:, 1].max() - b[:, 1].min()
        if len(n) < 2 or h < 45 or h > 130: continue
        m = difflib.SequenceMatcher(None, n, norm(text), autojunk=False).find_longest_match(0, len(n), 0, len(norm(text))).size
        if m >= max(3, 0.7 * len(n)): cand.append((m, b[:, 0].min(), b[:, 1].min(), b[:, 0].max(), b[:, 1].max()))
    if not cand: return None
    cand.sort(reverse=True); a = cand[0]; keep = [c for c in cand if abs((c[2] + c[4]) / 2 - (a[2] + a[4]) / 2) < 130]    # the caption = the best line and the line stacked on it
    return [int(min(c[1] for c in keep)), int(min(c[2] for c in keep)), int(max(c[3] for c in keep)), int(max(c[4] for c in keep))]
grp = {}
for f in range(N):
    if st[f] is not None and st[f] >= 2 and st[f] != 119: grp.setdefault((st[f], bisect.bisect_right(cuts, f)), []).append(f)
box = [None] * N; miss = []
for (k, sh), fs in sorted(grp.items()):
    if len(fs) < 3: continue
    tb = find(frame(fs[len(fs) // 2]), ST[k]["text"]) or find(frame(fs[len(fs) // 3]), ST[k]["text"])
    if tb is None: miss.append((k, sh, len(fs), ST[k]["text"])); continue
    raw = [grow(frame(f), tb) for f in fs[::2]]
    b = [int(np.percentile([r[0] for r in raw], 10)), int(np.percentile([r[1] for r in raw], 10)), int(np.percentile([r[2] for r in raw], 90)), int(np.percentile([r[3] for r in raw], 90))]
    for f in fs: box[f] = b
for (k, sh), fs in grp.items():                                         # short groups: the neighbour's box inside the same shot
    if len(fs) >= 3: continue
    for f in fs:
        for g in (f - 1, f - 2, f + 1, f + 2, f - 3, f + 3):
            if 0 <= g < N and box[g] and bisect.bisect_right(cuts, g) == sh: box[f] = box[g]; break
json.dump(dict(box=box, state=st), open("reference/boxes.json", "w"))
print(len(grp), "groups; not found:", miss)
