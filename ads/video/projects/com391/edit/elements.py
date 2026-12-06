"""Step 1 of spanish-ads: every English caption element of the original (text, lines, exact white box, first and last frame).
    python edit/elements.py  -> build/elements.json  [{id, f0, f1, text, lines:[{text, box:[x0,y0,x1,y1], tb:[text bbox]}], shot}]
Captions are OCR'd on every 2nd frame (ocr_ref.py); here they are grouped into elements, the change frame is refined on the odd frames,
and each line's white box is measured from the pixels of the element's middle frame."""
import json, re, sys, os, subprocess, difflib, bisect, unicodedata
import numpy as np
W, H, FPS = 1080, 1920, 30; SRC = "reference/COM320_H1_EN.mp4"
norm = lambda x: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", x.lower()).encode("ascii", "ignore").decode())
o = {int(f): v for f, v in json.load(open("build/ref/H1_ocr.json")).items()}
w = json.load(open("build/ref/H1_words.json")); cuts = json.load(open("build/ref/H1_cuts.json")); shot = lambda f: bisect.bisect_right(cuts, f)
def like(n, v):
    if len(n) >= 2 and n in v: return True
    if len(n) < 6: return False
    m = difflib.SequenceMatcher(None, n, v, autojunk=False).find_longest_match(0, len(n), 0, len(v))
    if m.size >= 0.6 * len(n): return True
    return any(difflib.SequenceMatcher(None, n, v[i:i + len(n) + 1]).ratio() >= 0.8 for i in range(0, max(1, len(v) - len(n)), 2))
def cap_lines(f):
    t = f / 30; v = norm("".join(x["w"] for x in w if t - 3 <= x["s"] <= t + 3)); cand = []; geo = []
    for x0, y0, x1, y1, txt, s in o.get(f, []):
        n = norm(txt); cx = (x0 + x1) / 2; h = y1 - y0
        if h > 125 or h < 50 or abs(cx - 540) > 260 or not n: continue
        centred = abs(cx - 540) < 70 and 150 < (y0 + y1) / 2 < 1700
        L = (len(n), x0, y0, x1, y1, txt)
        if centred: geo.append(L)
        if (like(n, v) and x0 > 30) or (centred and 56 <= h <= 112 and re.search(r"[\d$]", txt)): cand.append(L)
    if not cand: return []
    a = max(cand); ay = (a[2] + a[4]) / 2
    keep = {c[1:] for c in cand + geo if abs((c[2] + c[4]) / 2 - ay) < 125}
    # a second label can be on screen for a few frames (the old caption lingering while the new one is up): remembered in EXTRA
    rest = [c for c in cand if abs((c[2] + c[4]) / 2 - ay) >= 125]
    if rest:
        b = max(rest); by = (b[2] + b[4]) / 2
        EXTRA[f] = sorted({c[1:] for c in cand + geo if abs((c[2] + c[4]) / 2 - by) < 125 and abs((c[2] + c[4]) / 2 - ay) >= 125}, key=lambda c: c[1])
    return sorted(keep, key=lambda c: c[1])
EXTRA = {}
els = []; cur = None
for f in sorted(o):
    if f >= 6826: break                      # end card (its text is a graphic, handled in endcard2.py)
    L = cap_lines(f); key = norm(" ".join(l[4] for l in L))
    if not L: cur = None; continue
    cy = sum((l[1] + l[3]) / 2 for l in L) / len(L)
    if cur and f - cur["fl"] <= 2 and shot(f) == cur["shot"] and abs(cy - cur["cy"]) < 40 and (key == cur["key"] or difflib.SequenceMatcher(None, key, cur["key"]).ratio() > 0.72):
        cur["fl"] = f; cur["obs"].append(L)
    else:
        cur = {"f0": f, "fl": f, "key": key, "cy": cy, "shot": shot(f), "obs": [L]}; els.append(cur)
# representative observation: the most common line count, median boxes, most common text
import collections
for e in els:
    if not e["obs"]: continue
    n = collections.Counter(len(x) for x in e["obs"]).most_common(1)[0][0]; obs = [x for x in e["obs"] if len(x) == n]
    e["lines"] = [{"text": collections.Counter(x[i][4] for x in obs).most_common(1)[0][0], "tb": [float(np.median([x[i][j] for x in obs])) for j in range(4)]} for i in range(n)]
    e["text"] = " / ".join(l["text"] for l in e["lines"])
els = [e for e in els if e["fl"] - e["f0"] >= 2 or len(e["key"]) > 3]
# the OCR does not read the one-character caption "9" (13.5-14.2 s): added by hand, box measured from pixels like the others
els.append({"f0": 406, "fl": 424, "key": "9", "cy": 512, "shot": shot(410), "obs": [], "lines": [{"text": "9", "tb": [504.0, 478.0, 576.0, 546.0]}], "text": "9"})
els.sort(key=lambda e: e["f0"])
# ---- one pass over the original: refine change frames, measure the white boxes
need_mid = {(e["f0"] + e["fl"]) // 2: e for e in els}
bound = {}
for a, b in zip(els, els[1:]):
    if b["f0"] - a["fl"] == 2: bound[a["fl"] + 1] = (a, b)
for e in els: e["F0"], e["F1"] = e["f0"], e["fl"] + 1          # F1 exclusive
for a, b in zip(els, els[1:]):
    if b["f0"] - a["fl"] == 2: a["F1"] = b["F0"] = b["f0"]      # provisional: change on the even frame
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", SRC, "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE, bufsize=W * H)
def measure(g, tb):
    """grow the text bbox while the next row/column is white"""
    x0, y0, x1, y1 = [int(round(v)) for v in tb]; x0, y0, x1, y1 = max(1, x0), max(1, y0), min(W - 2, x1), min(H - 2, y1)
    wh = g >= 236; lim = 60; r = [x0, y0, x1, y1]; res = [None] * 4
    for side in range(4):
        v = r[side]
        for k in range(lim):
            if side == 0: line = wh[y0 + 6:y1 - 6, v - 1]
            elif side == 2: line = wh[y0 + 6:y1 - 6, v + 1]
            elif side == 1: line = wh[v - 1, x0 + 6:x1 - 6]
            else: line = wh[v + 1, x0 + 6:x1 - 6]
            if line.size == 0 or line.mean() < 0.92: res[side] = v; break
            v += -1 if side < 2 else 1
            if v <= 2 or (side in (0, 2) and v >= W - 3) or (side in (1, 3) and v >= H - 3): res[side] = v; break
        # else: ran to the limit (white background): edge not visible -> None
    return res
prev = None; f = 0
while True:
    b = p.stdout.read(W * H)
    if len(b) < W * H: break
    g = np.frombuffer(b, np.uint8).reshape(H, W)
    if f in bound:
        a, bb = bound[f]
        d = max(np.abs(g[int(l["tb"][1]):int(l["tb"][3]), int(l["tb"][0]):int(l["tb"][2])].astype(int) - prev[int(l["tb"][1]):int(l["tb"][3]), int(l["tb"][0]):int(l["tb"][2])]).mean() for l in a["lines"])
        if d < 10: a["F1"] = bb["F0"] = f + 1      # a's own label area is unchanged from the frame before: frame f still shows a
        else: a["F1"] = bb["F0"] = f              # caption changed on frame f
    if f in need_mid:
        for l in need_mid[f]["lines"]: l["box_raw"] = measure(g, l["tb"])
    prev = g.astype(int); f += 1
# lingering second labels: stretch the neighbouring element they belong to over those frames (elements may overlap in time)
for f, L in sorted(EXTRA.items()):
    key = norm(" ".join(l[4] for l in L)); cy = sum((l[1] + l[3]) / 2 for l in L) / len(L)
    near = [e for e in els if e["F0"] - 20 <= f <= e["F1"] + 20 and abs(sum((l["tb"][1] + l["tb"][3]) / 2 for l in e["lines"]) / len(e["lines"]) - cy) < 45]
    near = [e for e in near if difflib.SequenceMatcher(None, key, norm(e["text"])).ratio() > 0.6]
    if near:
        e = min(near, key=lambda e: min(abs(f - e["F0"]), abs(f - e["F1"])))
        if f >= e["F1"]: e["F1"] = f + 2
        if f < e["F0"]: e["F0"] = f - 1
    else: print("unplaced second label", f, [l[4] for l in L])
# fill box sides that could not be seen (white background) with the median padding of the lines where they could
pads = [[], [], [], []]
for e in els:
    for l in e["lines"]:
        for i in range(4):
            if l["box_raw"][i] is not None: pads[i].append(abs(l["box_raw"][i] - l["tb"][i]))
med = [float(np.median(x)) for x in pads]; print("median padding L,T,R,B", med)
out = []
for i, e in enumerate(els):
    for l in e["lines"]:
        l["box"] = [int(round(l["box_raw"][k] if l["box_raw"][k] is not None else l["tb"][k] + (-med[k] if k < 2 else med[k]))) for k in range(4)]
        l["seen"] = [v is not None for v in l["box_raw"]]; del l["box_raw"]
    out.append({"id": i, "F0": e["F0"], "F1": e["F1"], "shot": e["shot"], "text": e["text"], "lines": e["lines"]})
out[-1]["F1"] = 6828          # the last caption stays up to the frame before the end card (the OCR pass stops at 6826)
json.dump(out, open("build/elements.json", "w"), indent=0)
print(len(out), "elements;", sum(len(e["lines"]) == 2 for e in out), "two-line;", sum(len(e["lines"]) > 2 for e in out), "3+ lines")
gaps = [(round(a["F1"] / 30, 2), round(b["F0"] / 30, 2)) for a, b in zip(out, out[1:]) if b["F0"] - a["F1"] > 1]; print("gaps without a caption:", gaps)
for e in out[:14]: print(e["id"], e["F0"], e["F1"], e["text"], [l["box"] for l in e["lines"]])
