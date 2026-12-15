"""Caption masks per caption STATE (fix for the v2 glitch at 0:20: OCR split "LOS NIKE AIR MAX" into word boxes and the copy mask had holes).
1. per OCR sample: words on the same line merged into one line (leftmost..rightmost), white-box test, box edges measured;
2. consecutive samples grouped into states (same line count, same rows, overlapping spans, compatible words);
3. each state's line box = median edges of its fullest reads; every frame gets its state's boxes
   (frames between two samples of different states: the state whose boxes are whiter in that frame).
-> edit/caprects.json {frame: [[L,T,R,B], ...]} in 720x1280 coords"""
import cv2, numpy as np, json, subprocess, re, unicodedata
W, H = 720, 1280; O = json.load(open("reference/ocr.json"))
norm = lambda s: set(re.sub(r"[^a-z0-9 ]", " ", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()).split())
frames = {}
p = subprocess.Popen(["ffmpeg","-v","error","-i","src/original.mp4","-f","rawvideo","-pix_fmt","bgr24","-"], stdout=subprocess.PIPE); f = 0
while True:
    b = p.stdout.read(W*H*3)
    if len(b) < W*H*3: break
    frames[f] = np.frombuffer(b, np.uint8).reshape(H, W, 3).min(axis=2); f += 1
NF = f
def boxlike(g): return ((g >= 240) | (g < 150)).mean() if g.size else 0
def edges(g, x0, y0, x1, y1):
    ok = lambda a: ((a >= 246) | (a <= 150)).mean()
    side = lambda a: (a >= 244).mean()                        # box ends are padding: white, never ink (the man's tie is dark, not white)
    band = g[y0+4:y1-4]; L = x0
    while L > max(0, x0-30) and side(band[:, L-1]) > 0.85: L -= 1
    R = x1
    while R < min(W, x1+30) and side(band[:, R]) > 0.85: R += 1
    # pull the ends in if the OCR span itself started outside the box
    while R - L > 20 and side(band[:, L]) < 0.5 and ((band[:, L] <= 150).mean() < 0.05): L += 1
    while R - L > 20 and side(band[:, R-1]) < 0.5 and ((band[:, R-1] <= 150).mean() < 0.05): R -= 1
    cols = g[:, x0+3:x1-3]; T = y0
    while T > y0-16 and ok(cols[T-1]) > 0.9: T -= 1
    B = y1
    while B < y1+16 and ok(cols[B]) > 0.9: B += 1
    return [L, T, R, B]
samples = {}
for k in sorted(int(x) for x in O):
    bx = [b for b in O[str(k)] if b[5] > 0.5 and b[1] > 860 and len(b[4].strip()) > 0]
    bx.sort(key=lambda b: (b[1] + b[3]) / 2); lines = []
    for b in bx:
        cy = (b[1] + b[3]) / 2
        for l in lines:
            if abs(l["cy"] - cy) < 0.5 * (b[3] - b[1]): l["b"].append(b); break
        else: lines.append({"cy": cy, "b": [b]})
    out = []; g = frames[k]
    for l in lines:
        x0 = int(min(b[0] for b in l["b"])); x1 = int(max(b[2] for b in l["b"])); y0 = int(min(b[1] for b in l["b"])); y1 = int(max(b[3] for b in l["b"]))
        if y1 - y0 < 25: continue
        r = edges(g, x0, y0, x1, y1)
        if boxlike(g[r[1]:r[3], r[0]:r[2]]) < 0.85: continue          # footage text, not a caption box
        out.append({"r": r, "words": norm(" ".join(b[4] for b in l["b"])), "cy": (y0 + y1) / 2})
    samples[k] = out
# group samples into states
def same(a, b):
    if len(a) != len(b) or not a: return False
    for la, lb in zip(a, b):
        if abs(la["cy"] - lb["cy"]) > 10: return False
        ov = min(la["r"][2], lb["r"][2]) - max(la["r"][0], lb["r"][0])
        if ov < 0.6 * min(la["r"][2] - la["r"][0], lb["r"][2] - lb["r"][0]): return False
        wa, wb = la["words"], lb["words"]
        if wa and wb and not (wa <= wb or wb <= wa or len(wa & wb) >= 0.6 * min(len(wa), len(wb))): return False
    return True
ks = sorted(samples); states = []
for k in ks:
    if states and same(states[-1]["s"][-1][1], samples[k]) and k - states[-1]["s"][-1][0] <= 6: states[-1]["s"].append((k, samples[k]))
    else: states.append({"s": [(k, samples[k])]})
for st in states:
    n = len(st["s"][0][1]); boxes = []
    for i in range(n):
        rs = [s[1][i]["r"] for s in st["s"] if len(s[1]) > i]
        wmax = max(r[2] - r[0] for r in rs); full = [r for r in rs if r[2] - r[0] >= wmax - 12]   # the fullest reads
        boxes.append([int(np.median([r[j] for r in full])) for j in range(4)])
    # tighten: each box = bounding box of the largest connected white region inside it (the caption box; tie/skin/b-roll can't join)
    tight = []
    for L, T, R, B in boxes:
        bb = []
        for k, _ in st["s"]:
            w = (frames[k][T:B, L:R] >= 240).astype(np.uint8)
            w = cv2.morphologyEx(w, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
            n, lab, sts, _ = cv2.connectedComponentsWithStats(w)
            if n < 2: continue
            j = 1 + np.argmax(sts[1:, cv2.CC_STAT_AREA]); x, y, ww, hh = sts[j][:4]
            if ww * hh > 0.6 * (R - L) * (B - T): bb.append([L + x, T + y, L + x + ww, T + y + hh])
        tb = [int(np.median([b[j] for b in bb])) for j in range(4)] if bb else [L, T, R, B]
        # width from this line's own middle rows only (two-line captions: line 1's white region merges with the wider line 2)
        xs = []
        for k, _ in st["s"]:
            g = frames[k]; h = tb[3] - tb[1]; band = g[tb[1] + int(0.35 * h): tb[3] - int(0.35 * h), tb[0]:tb[2]]
            ok = (band >= 240).mean(0) >= 0.45                    # white-majority columns: padding and the gaps in the text
            ok = cv2.morphologyEx(ok.astype(np.uint8)[None], cv2.MORPH_CLOSE, np.ones((1, 31), np.uint8))[0] > 0
            c = len(ok) // 2
            if not ok[c]: continue
            a = c
            while a > 0 and ok[a - 1]: a -= 1
            b = c
            while b < len(ok) - 1 and ok[b + 1]: b += 1
            xs.append((tb[0] + a, tb[0] + b + 1))
        if xs: tb[0], tb[2] = int(np.median([x[0] for x in xs])), int(np.median([x[1] for x in xs]))
        ys = []
        for k, _ in st["s"]:
            g = frames[k]; w = tb[2] - tb[0]; strip = g[tb[1]:tb[3], tb[0] + int(0.3 * w): tb[2] - int(0.3 * w)]
            ok = (strip >= 240).mean(1) >= 0.45
            ok = cv2.morphologyEx(ok.astype(np.uint8)[:, None], cv2.MORPH_CLOSE, np.ones((15, 1), np.uint8))[:, 0] > 0
            c = len(ok) // 2
            if not ok[c]: continue
            a = c
            while a > 0 and ok[a - 1]: a -= 1
            b = c
            while b < len(ok) - 1 and ok[b + 1]: b += 1
            ys.append((tb[1] + a, tb[1] + b + 1))
        if ys: tb[1], tb[3] = int(np.median([y[0] for y in ys])), int(np.median([y[1] for y in ys]))
        tight.append(tb)
    st["boxes"] = tight; st["k0"], st["k1"] = st["s"][0][0], st["s"][-1][0]
# per-frame assignment
def score(g, boxes): return np.mean([boxlike(g[T:B, L:R]) for L, T, R, B in boxes]) if boxes else 0
res = {}; si = 0
for f in range(NF):
    while si + 1 < len(states) and states[si + 1]["k0"] <= f: si += 1
    cand = [states[si]] + ([states[si + 1]] if si + 1 < len(states) and states[si]["k1"] < f < states[si + 1]["k0"] else [])
    cand = [c for c in cand if c["k0"] - 3 <= f <= c["k1"] + 3] or ([states[si]] if states[si]["k0"] <= f <= states[si]["k1"] + 3 else [])
    if not cand: continue
    def mismatch(c):      # captions are pixel-identical within a state: compare with the state's nearest sample on its own box pixels
        k = min((s[0] for s in c["s"]), key=lambda k: abs(k - f)); ref = frames[k]; m = np.zeros((H, W), bool)
        for L, T, R, B in c["boxes"]: m[T:B, L:R] = True
        m &= (ref >= 240) | (ref < 150)
        return np.abs(frames[f][m].astype(int) - ref[m].astype(int)).mean() if m.any() else 255
    best = min(cand, key=mismatch)
    if mismatch(best) < 12 and score(frames[f], best["boxes"]) >= 0.8: res[f] = best["boxes"]
json.dump(res, open("edit/caprects.json", "w"))
print("states", len(states), "frames with captions", len(res))
for st in states:
    if st["k0"] in range(560, 640) or st["k0"] in range(2400, 2440): print(st["k0"], st["k1"], st["boxes"])
