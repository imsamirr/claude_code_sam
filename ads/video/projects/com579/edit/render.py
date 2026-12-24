"""Picture for one version: python edit/render.py H1 [--frames t1,t2,...]  -> out/COM579_<V>_video.mp4 (1080x1920, 30 fps) + out/COM579_<V>.srt
Source frames are the original's (720x1280) in the plan's order; the English labels are covered by the Spanish ones on the same
caption states (same place, same face TikTok Sans ExtraBold, 1.2x the original's 52 px), any English label edge a Spanish label does not
cover is filled from the frame itself; then the frame is enlarged to 1080x1920 and the Spanish text is drawn at full resolution."""
import sys, os, json, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__)); import card as CARD
V = sys.argv[1]; ONLY = [float(x) for x in sys.argv[sys.argv.index("--frames") + 1].split(",")] if "--frames" in sys.argv else None
PL = json.load(open(f"build/plan_{V}.json")); ST = json.load(open("reference/states.json"))["states"]; MK = np.load("build/pillmasks.npz")
REF = "reference/COM472_H1_atria.mp4"; FPS = 30; W, H = 1080, 1920; S = 1.5

TITF = "build/fonts/OpenSanswght800.ttf"
state_of = {}
for s in ST:
    for f in range(s["first"], s["last"] + 1): state_of[f] = s["id"]
MASK = {int(k): MK[k] for k in MK.files}
def state_at(f, fr):
    if f in state_of: return state_of[f]
    for d in (-1, 1, -2, 2):
        k = state_of.get(f + d)
        if k is not None:
            m = MASK[k]; mn = fr.min(axis=2)[m]
            if ((mn > 222) | (mn < 110)).mean() > 0.85: return k
    return None
def wrap(text, lines_en):
    w = lambda t: CAPF.getlength(t)
    words = text.split()
    if w(text) <= MAXW and (lines_en == 1 or len(words) < 2 or w(text) < 520): return [text]
    best = None
    for n in (2, 3):
        if n > len(words): break
        # all splits into n lines, most balanced
        import itertools
        for cut in itertools.combinations(range(1, len(words)), n - 1):
            ls = [" ".join(words[a:b]) for a, b in zip((0,) + cut, cut + (len(words),))]; mx = max(w(l) for l in ls)
            bad = sum(l.split()[-1].lower().strip(",.") in ("de", "la", "el", "y", "que", "en", "con", "por", "para", "a", "su", "tu", "los", "las", "un", "una", "no", "se", "más") for l in ls[:-1])
            sc = mx + 200 * bad
            if mx <= MAXW and (best is None or sc < best[0]): best = (sc, ls)
        if best: return best[1]
    return [text]
PILLS = {}; ALLOC = "--alloc" in sys.argv
BAD = set("de la el los las y que en con por para a su tu un una no se más mis al del".split())
KS = [1.2, 1.14, 1.26, 1.08, 1.32]   # caption size against the original's 78 px: 1.2x is the rule; a caption may sit between 1.08x and 1.32x when that is what covers the English label under it
FONTS = {k: ImageFont.truetype("../../fonts/TikTokSans-800.ttf", int(round(78 * k))) for k in KS}
def geo(k): return int(25 * k), int(round(118.5 * k)), int(round(80 * k)), int(16 * k)   # side padding, one-line height, line pitch, corner radius (the original's, scaled)
def pill(text, cover, cy720):
    """Spanish label for one caption. Every layout (1-3 lines, every break, the block centred on the English label or with one line
    sitting on it, five sizes around 1.2x) is scored by how much of the English label(s) it leaves uncovered; a line's box may then
    grow up to 36 px a side."""
    key = (text, tuple(cover))
    if key in PILLS: return PILLS[key]
    import itertools
    E = np.zeros((1280, 720), np.uint8)
    for c in cover: E |= MASK[c].astype(np.uint8)
    E = cv2.resize(E, (W, H), interpolation=cv2.INTER_NEAREST) > 0
    ys = np.where(E.any(axis=1))[0]; ey0, ey1 = (ys[0], ys[-1] + 1) if len(ys) else (int(cy720 * S) - 59, int(cy720 * S) + 59); ecy = (ey0 + ey1) / 2
    n_en = max(ST[c]["lines"] for c in cover) if cover else 1
    words = text.split(); best = None
    R0, R1 = max(0, ey0 - 4), min(H, ey1 + 4); ER = E[R0:R1]
    def rects(ls, y0, k, grow=None):
        px, lh, pt, _ = geo(k); out = []
        for i, l in enumerate(ls):
            tw = FONTS[k].getlength(l); g = grow[i] if grow else (0, 0); out.append((int(W / 2 - tw / 2 - px - g[0]), int(y0 + i * pt), int(W / 2 + tw / 2 + px + g[1]), int(y0 + i * pt + lh)))
        return out
    def left(rs):
        m = ER.copy()
        for x0, y0, x1, y1 in rs: m[max(0, y0 + 3 - R0):max(0, y1 - 3 - R0), max(0, x0 + 3):x1 - 3] = False
        return int(m.sum())
    def grown(ls, y0, k):
        grow = []
        for (x0, ya, x1, yb) in rects(ls, y0, k):
            rows = E[max(0, ya + 3):yb - 3]; cols = np.where(rows.any(axis=0))[0]
            grow.append((int(min(36, max(0, x0 + 3 - cols[0]))), int(min(36, max(0, cols[-1] + 1 - (x1 - 3))))) if len(cols) else (0, 0))
        return grow
    for k in KS:
        px, lh, pt, _ = geo(k); wl = FONTS[k].getlength; maxw = 1000 - 2 * px
        for n in (1, 2, 3):
            if n > len(words): break
            for cut in itertools.combinations(range(1, len(words)), n - 1):
                ls = [" ".join(words[a:b]) for a, b in zip((0,) + cut, cut + (len(words),))]
                if max(wl(l) for l in ls) > maxw: continue
                h = lh + pt * (n - 1); bad = sum(l.split()[-1].lower().strip(",.") in BAD for l in ls[:-1])
                for y0 in sorted({ecy - h / 2} | {ecy - lh / 2 - j * pt for j in range(n)}):
                    y0 = max(20, min(H - h - 20, y0)); g = grown(ls, y0, k); lf = left(rects(ls, y0, k, g))
                    sc = lf + 6000 * max(0, n - n_en) + 30000 * (n > 2) + 2500 * bad + 5000 * (n > 1 and min(wl(l) for l in ls) < 0.3 * max(wl(l) for l in ls)) + 3 * abs(y0 + h / 2 - ecy) + 25000 * abs(k - 1.2) + 4 * sum(a + b for a, b in g)
                    if best is None or sc < best[0]: best = (sc, ls, y0, k, g, lf)
    if best is None: best = (0, [text], ecy - geo(1.2)[1] / 2, 1.2, [(0, 0)], 0)
    sc, ls, y0, k, grow, lf = best; n = len(ls); px, lh, pt, rad = geo(k); rs = rects(ls, y0, k, grow); h = lh + pt * (n - 1); y0 = int(y0)
    if ALLOC: PILLS[key] = (None, y0, None, ls, lf, grow, k, sc); return PILLS[key]
    a = Image.new("L", (W, H), 0); ad = ImageDraw.Draw(a)
    for r_ in rs: ad.rounded_rectangle(r_, rad, fill=255)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); im.paste((255, 255, 255, 255), mask=a); d = ImageDraw.Draw(im)
    for i, l in enumerate(ls): d.text((W / 2 + (grow[i][1] - grow[i][0]) / 2, rs[i][1] + lh / 2 - 2), l, font=FONTS[k], fill=(8, 8, 8, 255), anchor="mm")
    arr = np.array(im)[y0:y0 + h + 2].copy(); m720 = cv2.resize(np.array(a), (720, 1280), interpolation=cv2.INTER_AREA) > 250
    PILLS[key] = (arr, y0, m720, ls, lf, grow, k, sc); return PILLS[key]
# ---- title (hook): the original's two white boxes, black line + red line
def title_layer():
    l1, l2 = PL["title"]["lines"]
    b1 = [46 * S, 556 * S, 674 * S, 620 * S]; b2 = [130 * S, 606 * S, 590 * S, 660 * S]   # the original's two boxes (measured on its label mask)
    size = 20
    while ImageFont.truetype(TITF, size + 1).getlength("IF YOU'RE A BIGGER WOMAN") <= (b1[2] - b1[0]) - 2 * 27: size += 1
    f = ImageFont.truetype(TITF, size); im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if V != "H1":   # no English underneath: the boxes hug the Spanish with the original's padding
        for b, l in ((b1, l1), (b2, l2)):
            tw = f.getlength(l); b[0], b[2] = W / 2 - tw / 2 - 27, W / 2 + tw / 2 + 27
    else:           # over the English title: line 1 is set to fill the English box
        while f.getlength(l1) < (b1[2] - b1[0]) - 2 * 30: size += 1; f = ImageFont.truetype(TITF, size)
    d.rounded_rectangle(b1, 14, fill=(255, 255, 255, 255)); d.rounded_rectangle(b2, 14, fill=(255, 255, 255, 255))
    d.text(((b1[0] + b1[2]) / 2, (b1[1] + b1[3]) / 2 - 3), l1, font=f, fill=(10, 10, 10, 255), anchor="mm")
    d.text(((b2[0] + b2[2]) / 2, (b2[1] + b2[3]) / 2 - 2), l2, font=f, fill=(222, 20, 40, 255), anchor="mm")
    arr = np.array(im); m720 = cv2.resize(arr[..., 3], (720, 1280), interpolation=cv2.INTER_AREA) > 250
    return arr, m720
TIT, TITM = title_layer()
# ---- offer graphic on the P7c shot (the original's "60% OFF" + "FREE SHIPPING" ribbon, in Spanish with the brief's evergreen offer)
def offer_layers():
    big = ImageFont.truetype("../../fonts/Montserrat-900.ttf", 300); sm = ImageFont.truetype("../../fonts/Montserrat-900.ttf", 84)
    im = Image.new("RGBA", (W, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for dx in range(-14, 15, 2):
        for dy in range(-14, 15, 2):
            if dx * dx + dy * dy <= 200:
                d.text((W / 2 - 40 + dx, 290 + dy), "40%", font=big, fill="white", anchor="mm"); d.text((130 + dx, 95 + dy), "HASTA", font=sm, fill="white", anchor="lm"); d.text((930 + dx, 420 + dy), "OFF", font=sm, fill="white", anchor="rm")
    d.text((W / 2 - 40, 290), "40%", font=big, fill=(8, 8, 8), anchor="mm"); d.text((130, 95), "HASTA", font=sm, fill=(8, 8, 8), anchor="lm"); d.text((930, 420), "OFF", font=sm, fill=(8, 8, 8), anchor="rm")
    rb = Image.new("RGBA", (560, 96), (0, 0, 0, 0)); rd = ImageDraw.Draw(rb); rd.rectangle((0, 0, 559, 95), fill=(222, 20, 40, 255)); rd.text((280, 46), "ENVÍO GRATIS", font=ImageFont.truetype("../../fonts/Montserrat-800.ttf", 58), fill="white", anchor="mm")
    rb = rb.rotate(-38, expand=True, resample=Image.BICUBIC)
    return im, rb
OFFER, RIBBON = offer_layers(); CARDIM = np.array(CARD.build().convert("RGB"))[..., ::-1]
def over(fr, rgba, x, y):
    h, w = rgba.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    src = rgba[y0 - y:y1 - y, x0 - x:x1 - x]; a = src[..., 3:4].astype(np.float32) / 255; fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1] * (1 - a) + src[..., 2::-1] * a).astype(np.uint8)
# ---- source access
class Ref:
    def __init__(s): s.cap = cv2.VideoCapture(REF); s.i = -1; s.f = None; s.cache = {}
    def get(s, n):
        if n in s.cache: return s.cache[n]
        if n < s.i: s.cap.set(cv2.CAP_PROP_POS_FRAMES, n); s.i = n - 1
        while s.i < n: ok, s.f = s.cap.read(); s.i += 1
        if 3500 <= n <= 3540: s.cache[n] = s.f
        return s.f
REFV = Ref()
hookN = int(round(PL["hook_len"] * FPS)); N = int(round(PL["total"] * FPS))
hook_frames = None
if os.path.exists(f"build/hook_{V}.mp4"):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"build/hook_{V}.mp4", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    hook_frames = np.frombuffer(raw, np.uint8).reshape(-1, 1280, 720, 3)
def source(n):
    """output frame n -> (720p BGR frame or None for the card, source frame index for the caption state, piece)"""
    t = n / FPS
    if n < hookN:
        p = next(p for p in PL["hook"] if p["t0"] <= t + 1e-6 < p["t1"] or p is PL["hook"][-1])
        src = int(min(p["b"] - 1, p["a"] + (t - p["t0"]) / p["n"] * (p["b"] - p["a"])))
        fr = hook_frames[min(n, len(hook_frames) - 1)] if hook_frames is not None else REFV.get(src)
        return fr, src, p
    tb = t - PL["hook_len"]; p = next((p for p in PL["body"] if p["t0"] <= tb + 1e-6 < p["t1"]), PL["body"][-1])
    if p["kind"] == "card": return None, None, p
    if p["kind"] == "pingpong":
        k = int((tb - p["t0"]) * FPS); L = p["b"] - p["a"]; c = k % (2 * L - 2); src = p["a"] + (c if c < L else 2 * L - 2 - c)
    else: src = int(min(p["b"] - 1, p["a"] + (tb - p["t0"]) / (p["t1"] - p["t0"]) * (p["b"] - p["a"])))
    return REFV.get(src), src, p
HOOKCAPS = [c for c in PL["caps"] if c["t0"] < PL["hook_len"] - 1e-6]
BODYCAP = {c["state"]: c for c in PL["caps"] if c["t0"] >= PL["hook_len"] - 1e-6 and not c.get("pp")}
K3 = np.ones((3, 3), np.uint8); K5 = np.ones((5, 5), np.uint8); LEFT = {}
def blur_sk(fr):   # the Skechers box logo behind the hands (original 9.43-10.77 s): only Skechers logos are blurred
    x0, y0, x1, y1 = 0, 255, 140, 395; roi = fr[y0:y1, x0:x1]; b = cv2.GaussianBlur(roi, (0, 0), 11)
    m = np.zeros(roi.shape[:2], np.float32); cv2.ellipse(m, (55, 70), (80, 62), 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 7)[..., None]
    fr[y0:y1, x0:x1] = (roi * (1 - m) + b * m).astype(np.uint8)
def frame(n):
    t = n / FPS; fr, src, p = source(n)
    if fr is None:
        k = (t - PL["hook_len"] - p["t0"]); a = min(1, k / 0.3); z = 1.06 - 0.06 * min(1, k / 0.45)
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, z); c = cv2.warpAffine(CARDIM, M, (W, H), borderMode=cv2.BORDER_REPLICATE)
        if a < 1: c = (c * a + 247 * (1 - a)).astype(np.uint8)
        return c
    fr = fr.copy()
    if 283 <= src <= 322: blur_sk(fr)
    title = PL["title"]["t0"] <= t < PL["title"]["t1"] - 1e-6
    st = state_at(src, fr); sm = np.zeros((1280, 720), bool); pl_ = None
    # the Spanish caption follows the caption state of the source frame itself (never the clock), so a label changes on the very
    # frame the English one does; only frames with no English label fall back to the plan's times
    bytime = next((c for c in PL["caps"] if c["t0"] - 1e-6 <= t < c["t1"] - 1e-6), None)
    if p.get("kind") == "lin": cap = BODYCAP.get(st) if st is not None else None
    elif p.get("kind") == "pingpong" or st is None or st == 0: cap = bytime
    else:
        cands = [c for c in HOOKCAPS if st in c.get("cover", [c["state"]])]
        cap = min(cands, key=lambda c: 0 if c["t0"] <= t < c["t1"] else min(abs(t - c["t0"]), abs(t - c["t1"]))) if cands else bytime
    if cap:
        s = ST[cap["state"]]; cy = (s["pill"][1] + s["pill"][3]) / 2
        pl_ = pill(cap["text"], cap.get("cover", [cap["state"]]), cy); sm |= pl_[2]
    if title: sm |= TITM
    if st is not None:
        left = cv2.dilate(MASK[st].astype(np.uint8), K5) & ~cv2.erode(sm.astype(np.uint8), K3)
        if left.sum() > 40:
            LEFT[st] = max(LEFT.get(st, 0), int(left.sum()))
            fr = cv2.inpaint(fr, cv2.dilate(MASK[st].astype(np.uint8), np.ones((9, 9), np.uint8)), 5, cv2.INPAINT_TELEA)   # the whole English label is unknown, so the fill borrows only real picture; the Spanish label then covers the middle
    big = cv2.resize(fr, (W, H), interpolation=cv2.INTER_LANCZOS4); big = cv2.addWeighted(big, 1.35, cv2.GaussianBlur(big, (0, 0), 1.6), -0.35, 0)
    if p.get("kind") == "pingpong":
        tb = t - PL["hook_len"]
        if tb >= p["offer_at"]:
            k = tb - p["offer_at"]; z = min(1, 0.6 + 0.4 * k / 0.12) if k < 0.12 else 1; o = OFFER.resize((int(W * z), int(520 * z)), Image.BICUBIC)
            over(big, np.array(o), (W - o.width) // 2, 930 - o.height // 2)
        if tb >= p["ship_at"]:
            k = tb - p["ship_at"]; sl = int(260 * max(0, 1 - k / 0.15)); over(big, np.array(RIBBON), W - RIBBON.width + 40 + sl, 640 - sl)
    if title: over(big, TIT, 0, 0)
    if pl_: over(big, pl_[0], 0, pl_[1])
    return big
if ONLY:
    os.makedirs("qa", exist_ok=True)
    for t in ONLY: cv2.imwrite(f"qa/{V}_{t:07.2f}.jpg", frame(int(t * FPS)), [cv2.IMWRITE_JPEG_QUALITY, 90])
    print("leftover px by state", LEFT)
elif "--alloc" in sys.argv:
    # per sentence: the split of the brief's words over the original's caption states that leaves the least English uncovered
    sys.argv = sys.argv[:1]; import plan as P
    res = {}
    for i, (k, a, b, text) in enumerate(P.body):
        sts = P.groups.get(i, [])
        if not sts or k in ("P1a", "P4a", "P4b", "P7c"): continue
        words = text.replace("Skechers", "Sk*chers").split(); n, m = len(words), len(sts)
        if m == 1 or n < m: continue
        def cost(x, y, s):
            t = " ".join(words[x:y]); p = pill(t, [s["id"]], 0)
            return p[7] + 4000 * (y < n and words[y - 1].lower().strip(",.") in BAD)
        INF = 1e12; best = [[INF] * (n + 1) for _ in range(m + 1)]; back = [[0] * (n + 1) for _ in range(m + 1)]; best[0][0] = 0
        for j in range(1, m + 1):
            for y in range(j, n - (m - j) + 1):
                for x in range(j - 1, y):
                    if best[j - 1][x] >= INF or y - x > 9: continue
                    c = best[j - 1][x] + cost(x, y, sts[j - 1])
                    if c < best[j][y]: best[j][y] = c; back[j][y] = x
        cuts = [n]; y = n
        for j in range(m, 0, -1): y = back[j][y]; cuts.append(y)
        cuts = cuts[::-1]; res[k] = [" ".join(words[x:y]) for x, y in zip(cuts[:-1], cuts[1:])]
        print(k, round(best[m][n]), res[k], flush=True)
    json.dump(res, open("edit/chunks_auto.json", "w"), ensure_ascii=False, indent=1)
elif V and "--layout" in sys.argv:
    tot = 0
    for c in PL["caps"]:
        s = ST[c["state"]]; p = pill(c["text"], c.get("cover", [c["state"]]), (s["pill"][1] + s["pill"][3]) / 2); tot += p[4] > 0
        print(f"{c['t0']:7.2f} {' / '.join(s['text']):38s} -> {' / '.join(p[3]):44s} left {p[4]:6d} size {p[6]} grow {p[5]}")
    ps = [pill(c["text"], c.get("cover", [c["state"]]), 0) for c in PL["caps"]]
    import collections; print("sizes used:", dict(collections.Counter(p[6] for p in ps)))
    print("captions:", len(ps), "| uncovered >1500 px:", sum(p[4] > 1500 for p in ps), "| 3 lines:", sum(len(p[3]) > 2 for p in ps), "| more lines than the English:", sum(len(p[3]) > ST[c["state"]]["lines"] for p, c in zip(ps, PL["caps"])), "| total uncovered px:", sum(p[4] for p in ps))
else:
    os.makedirs("out", exist_ok=True)
    e = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", f"out/COM579_{V}_video.mp4"], stdin=subprocess.PIPE)
    for n in range(N):
        e.stdin.write(frame(n).tobytes())
        if n % 600 == 0: print(n, "/", N, flush=True)
    e.stdin.close(); e.wait()
    json.dump(LEFT, open(f"build/leftover_{V}.json", "w")); print("leftover px by state", LEFT)
    def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")
    with open(f"out/COM579_{V}.srt", "w") as o:
        for i, c in enumerate(PL["caps"]): o.write(f"{i + 1}\n{ts(c['t0'])} --> {ts(c['t1'])}\n{c['text']}\n\n")
