"""Step 1 (spanish-ads): every English caption element of an original -> <k>/build/elements.json
    python elements.py <k>
An element = one caption on screen: {id, f0, f1 (inclusive frames), text, lines:[{text, tb:[x0,y0,x1,y1]}], box:[x0,y0,x1,y1] or None, sent}
Captions are found on the OCR of every 2nd frame (ocr_ref.py): OCR lines whose words match the voiceover said within 3 s,
grouped per frame by vertical proximity, then tracked across frames. First/last frame are refined on the odd frames by
comparing the caption area with the element's own middle frame. Static graphics (title, banners, bubble, end card) are
excluded here by CFG[k]["skip"] and handled in gfx.py."""
import json, re, sys, difflib, subprocess, unicodedata, collections, glob
import numpy as np
k = sys.argv[1]
W, H = 720, 1280
CFG = {
    # skip: list of (t0, t1, y0, y1) regions whose text is a graphic, not a caption; end: captions stop here (end card)
    "com454_ho3": {"skip": [(0, 16.4, 0, 640), (16, 20, 680, 830), (59, 60.3, 300, 860), (62.6, 63.6, 150, 300), (67.5, 71.5, 320, 440)], "end": 77.0, "style": "whitebox"},
    "seniors": {"skip": [(0, 6.28, 790, 1130), (53.3, 54.5, 400, 800), (14, 28, 160, 280), (127.3, 129.3, 780, 960), (129.8, 132.2, 800, 1010)], "end": 138.9, "style": "whitebox"},
    "traveling": {"skip": [(150.6, 153.3, 380, 860), (0, 999, 0, 760)], "end": 162.8, "style": "outline"},
}[k]
norm = lambda x: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", x.lower()).encode("ascii", "ignore").decode())
o = {}
for p in glob.glob(f"{k}/build/ocr_*.json"):
    o.update({int(f): v for f, v in json.load(open(p)).items()})
STEP = int(np.gcd.reduce(np.diff(sorted(o)))) if len(o) > 2 else 2
words = json.load(open(f"{k}/build/words.json"))
sents = json.load(open(f"{k}/build/sentences.json"))
def like_words(txt, t):
    """word-level fuzzy match: at least half of the OCR words are (nearly) words said within 3 s"""
    vw = [norm(x["w"]) for x in words if t - 3 <= x["s"] <= t + 3]
    ow = [norm(x) for x in re.split(r"[\s/]+", txt) if norm(x)]
    if not ow or not vw: return False
    hit = sum(any(a == b or (len(a) >= 3 and difflib.SequenceMatcher(None, a, b).ratio() >= 0.7) for b in vw) for a in ow)
    return hit >= max(1, 0.5 * len(ow))
def like(n, v):
    if len(n) >= 2 and n in v: return True
    if len(n) < 5: return False
    m = difflib.SequenceMatcher(None, n, v, autojunk=False).find_longest_match(0, len(n), 0, len(v))
    return m.size >= 0.6 * len(n)
def skipped(t, b):
    cy = (b[1] + b[3]) / 2
    return any(a <= t <= z and y0 <= cy <= y1 for a, z, y0, y1 in CFG["skip"])
def cap_lines(f):
    t = f / 30
    v = norm("".join(x["w"] for x in words if t - 3 <= x["s"] <= t + 3))
    L = []
    for x0, y0, x1, y1, txt, s in o.get(f, []):
        n = norm(txt); h = y1 - y0
        if not n or h < 14 or h > 115 or s < 0.6 or skipped(t, (x0, y0, x1, y1)): continue
        if like(n, v) or like_words(txt, t): L.append([x0, y0, x1, y1, txt])
    if not L: return []
    # boxes on the same text line (OCR sometimes splits a line into words) become one line
    L.sort(key=lambda l: l[0]); M = []
    for l in L:
        j = next((i for i, m in enumerate(M) if min(m[3], l[3]) - max(m[1], l[1]) > 0.6 * min(m[3] - m[1], l[3] - l[1]) and l[0] - m[2] < 60), None)
        if j is None: M.append(list(l))
        else: m = M[j]; M[j] = [min(m[0], l[0]), min(m[1], l[1]), max(m[2], l[2]), max(m[3], l[3]), m[4] + " " + l[4]]
    L = M
    # keep the biggest cluster of lines stacked within 75 px of each other
    L.sort(key=lambda l: l[1]); groups = [[L[0]]]
    for l in L[1:]:
        if l[1] - groups[-1][-1][3] < 30 and abs((l[0] + l[2]) / 2 - (groups[-1][-1][0] + groups[-1][-1][2]) / 2) < 200: groups[-1].append(l)
        else: groups.append([l])
    g = max(groups, key=lambda g: sum(len(norm(l[4])) for l in g))
    hm = max(l[3] - l[1] for l in g)
    return [l for l in g if l[3] - l[1] >= 0.5 * hm]     # page text caught next to a caption is smaller: not part of it
els = []; cur = None
for f in sorted(o):
    if f / 30 >= CFG["end"]: break
    L = cap_lines(f)
    if not L: cur = None; continue
    key = norm(" ".join(l[4] for l in L)); cy = sum((l[1] + l[3]) / 2 for l in L) / len(L)
    if cur and f - cur["fl"] <= STEP and abs(cy - cur["cy"]) < 30 and (key == cur["key"] or difflib.SequenceMatcher(None, key, cur["key"]).ratio() > 0.75):
        cur["fl"] = f; cur["obs"].append(L)
    else:
        cur = {"f0": f, "fl": f, "key": key, "cy": cy, "obs": [L]}; els.append(cur)
out = []
for e in els:
    n = collections.Counter(len(x) for x in e["obs"]).most_common(1)[0][0]; obs = [x for x in e["obs"] if len(x) == n]
    lines = [{"text": collections.Counter(x[i][4] for x in obs).most_common(1)[0][0], "tb": [float(np.median([x[i][j] for x in obs])) for j in range(4)]} for i in range(n)]
    out.append({"f0": e["f0"], "f1": e["fl"] + 1, "lines": lines, "text": " / ".join(l["text"] for l in lines), "mid": (e["f0"] + e["fl"]) // 2})
# drop 1-observation blips whose text is a substring of a neighbour
out = [e for i, e in enumerate(out) if e["f1"] - e["f0"] > 2 or len(norm(e["text"])) > 6]
# one pass over the original to grab middle frames and odd frames around boundaries
need = set()
for e in out: need |= {e["mid"]} | {e["f0"] - j for j in range(1, STEP)} | {e["f1"] + j for j in range(0, STEP - 1)}
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"{k}/reference/ORIGINAL_EN.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
fr = {}; i = 0
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    if i in need: fr[i] = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    i += 1
NF = i
def tbox(e, pad=4):
    x0 = min(l["tb"][0] for l in e["lines"]); y0 = min(l["tb"][1] for l in e["lines"]); x1 = max(l["tb"][2] for l in e["lines"]); y1 = max(l["tb"][3] for l in e["lines"])
    return [max(0, int(x0) - pad), max(0, int(y0) - pad), min(W, int(x1) + pad), min(H, int(y1) + pad)]
def white_box(img, tb):
    """grow the text box outward while the border row/column is mostly white -> the caption's white label"""
    x0, y0, x1, y1 = tb; wh = (img.min(2) > 215)
    for _ in range(40):
        moved = False
        if x0 > 0 and wh[y0:y1, x0 - 1].mean() > 0.8: x0 -= 1; moved = True
        if x1 < W - 1 and wh[y0:y1, x1].mean() > 0.8: x1 += 1; moved = True
        if y0 > 0 and wh[y0 - 1, x0:x1].mean() > 0.8: y0 -= 1; moved = True
        if y1 < H - 1 and wh[y1, x0:x1].mean() > 0.8: y1 += 1; moved = True
        if not moved: break
    return [x0, y0, x1, y1]
for e in out:
    tb = tbox(e); e["tbox"] = tb
    m = fr[e["mid"]]
    e["box"] = white_box(m, tb) if CFG["style"] == "whitebox" else None
    if CFG["style"] == "whitebox":
        # white label or outline-only text: the rows just above the first line and below the last line, over the middle half of each line
        l0, l1 = e["lines"][0]["tb"], e["lines"][-1]["tb"]
        def white(y, l):
            x0, x1 = int(l[0] + (l[2] - l[0]) * 0.25), int(l[0] + (l[2] - l[0]) * 0.75); y = int(min(H - 1, max(0, y)))
            return (m[y, x0:x1].min(1) > 215).mean()
        e["style_det"] = "whitebox" if max(white(l0[1] - 4, l0), white(l1[3] + 4, l1)) > 0.7 else "outline"
    else: e["style_det"] = CFG["style"]
    ref = m[tb[1]:tb[3], tb[0]:tb[2]].astype(float)
    same = lambda f: f in fr and 0 <= f < NF and np.abs(fr[f][tb[1]:tb[3], tb[0]:tb[2]].astype(float) - ref).mean() < 12
    for j in range(1, STEP):                  # frames before the first OCR'd one that still show this caption
        if same(e["f0"] - 1): e["f0"] -= 1
        else: break
    for j in range(0, STEP - 1):              # frames after the last OCR'd one (f1 is exclusive)
        if same(e["f1"]): e["f1"] += 1
        else: break
# keep elements from overlapping: an element ends where the next one at the same place starts
out.sort(key=lambda e: e["f0"])
for a, b in zip(out, out[1:]):
    if a["f1"] > b["f0"] and abs(a["tbox"][1] - b["tbox"][1]) < 80: a["f1"] = b["f0"]
for i, e in enumerate(out):
    e["id"] = f"E{i + 1:03d}"; t = (e["f0"] + e["f1"]) / 60
    e["sent"] = min(sents, key=lambda s: 0 if s["s"] - 0.3 <= t <= s["e"] + 0.3 else min(abs(t - s["s"]), abs(t - s["e"])))["id"]
    del e["mid"]
# caption style per element: a white label grows above and below the text; outline captions (no label) do not
# OCR every STEP frames can miss a caption's first or last frame or two (pops, dissolves): extend each by up to 2 frames,
# never into the next or previous caption at the same place
out.sort(key=lambda e: e["f0"])
for i, e in enumerate(out):
    prv = max([x["f1"] for x in out[:i] if abs(x["tbox"][1] - e["tbox"][1]) < 120] or [0])
    nxt = min([x["f0"] for x in out[i + 1:] if abs(x["tbox"][1] - e["tbox"][1]) < 120] or [10 ** 9])
    e["f0"] = max(e["f0"] - 2, prv, 0); e["f1"] = min(e["f1"] + 2, nxt)
# a caption still showing while the next shot dissolves in (OCR loses it in the blend): it lasts until the cut that ends the dissolve
HOLD = {"com454_ho3": [(2303, 2325)], "seniors": [(4116, 4173)], "traveling": [(4861, 4888)]}.get(k, [])
for e in out:
    for a, b in HOLD:
        if abs(e["f0"] - a) <= 2: e["f1"] = b
json.dump(out, open(f"{k}/build/elements.json", "w"), indent=0)
print(k, len(out), "elements;", sum(len(e["lines"]) == 2 for e in out), "two-line")
