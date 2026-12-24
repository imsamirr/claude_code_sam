"""COM581 picture. python edit/render.py body | hook H1|H2|H3 | card | mux H1|H2|H3 | test <H|body> <n0> <n1>
Picture = COM494 H3's own frames in the same order, each shot stretched to the Spanish (build/plan.json); Dr. Brown's shots are his own
takes re-mouthed (gen/lip/*_30.mp4). Text: every English caption box is painted white exactly where COM494 drew it and the Spanish
label (same face, box, radius; 90 px = 1.2x) is drawn on it at the same centre. Graphics rebuilt in Spanish in the same design."""
import sys, os, json, bisect, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, "edit"); import gfx; from lines import SEG
W, H, FPS = 1080, 1920, 30; REF = "reference/COM494_H3_final.mp4"
P = json.load(open("build/plan.json")); BX = json.load(open("reference/boxes.json")); BOX = BX["box"]; SP = json.load(open("edit/spans.json"))
STK = (5153, 5220)                                    # offer sticker shot (no caption in the original)
SUPER = {"H1": [("El peor error para", "Disney en Año Nuevo"), ("Los tenis para correr", "fallan en filas de 2h"), ("Probamos cuáles", "aguantan de verdad")],
         "H2": [("Que tus pies aguanten", "hasta pasar las 12"), ("Los tenis para correr", "no son para eso")],
         "H3": [("¿Hoka, On Cloud", "o Nike en Disney?"), ("Error caro",)]}
SUP_EN = {"a": [160, 333, 925, 552], "b": [160, 333, 925, 552], "c": [189, 1296, 891, 1512]}   # English supers of hook 1 (measured: edit/render.py supers)
def encoder(out):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "16",
                             "-pix_fmt", "yuv420p", "-g", "60", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
class Ref:
    def __init__(self): self.cap = cv2.VideoCapture(REF); self.i = -1; self.cur = None
    def get(self, f):
        if f == self.i: return self.cur
        if f != self.i + 1: self.cap.set(cv2.CAP_PROP_POS_FRAMES, f)
        ok, fr = self.cap.read(); self.i = f; self.cur = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB); return self.cur
def clip_frames(path, w=W, h=H):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={w}:{h}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
# ---------------- captions ----------------
STOP = {"a", "al", "de", "del", "el", "en", "la", "las", "le", "lo", "los", "más", "no", "o", "para", "por", "que", "se", "su", "sus", "te", "tu", "tus", "un", "una", "y", "ya", "es", "con", "sin", "sobre", "hasta", "cuando", "muy", "tan", "ese", "esa", "esos", "mis", "ni"}
KEEP = {("On", "Cloud"), ("Nike", "Air"), ("Air", "Max"), ("Brooks", "Ghost"), ("memory", "foam"), ("Año", "Nuevo"), ("fascia", "plantar"), ("fuegos", "artificiales"), ("concreto", "duro"), ("los", "Hoka"), ("los", "Skechers")}
def partition(ws, n, wmax, f):
    """ws into n consecutive groups: every group fits wmax, groups even in width, none ends on a function word if it can be helped"""
    import itertools
    best = None
    for cuts in itertools.combinations(range(1, len(ws)), n - 1):
        g = [" ".join(ws[i:j]) for i, j in zip((0,) + cuts, cuts + (len(ws),))]; wd = [gfx.tl(x, f) for x in g]
        cost = (sum(1 for w in wd if w > wmax) * 1e6 + (max(wd) - min(wd)) + 400 * sum(1 for x in g[:-1] if x.split()[-1].lower().strip(",.:") in STOP)
                + 3000 * sum(1 for x, y in zip(g[:-1], g[1:]) if (x.split()[-1].strip(",."), y.split()[0].strip(",.")) in KEEP))
        if best is None or cost < best[0]: best = (cost, g)
    return best[1]
def pieces(text, one_line):
    """consecutive captions for one chunk (words unchanged). one_line: the English label under it is one line high, so each Spanish
    caption is one line too (no taller box than the original's); otherwise two lines, split in two only when two lines cannot hold it."""
    f = gfx.font("Montserrat-Bold", gfx.FS); ws = text.split()
    if one_line:
        for n in range(1, len(ws) + 1):
            g = partition(ws, n, 985, f)
            if max(gfx.tl(x, f) for x in g) <= 985 or n == len(ws): return g
    if gfx.fits(text): return [text]
    for n in range(2, len(ws) + 1):
        g = partition(ws, n, 1800, f)
        if all(gfx.fits(x) for x in g): return g
    return [text]
def body_caps():
    st = P["body"]["state_t"]; ks = sorted(int(k) for k in st if int(k) >= 2); caps = []; S = json.load(open("reference/states.json"))["states"]
    for i, k in enumerate(ks):
        t0 = st[str(k)] - 0.04; t1 = (st[str(ks[i + 1])] - 0.04) if i + 1 < len(ks) else max(b for a, b, w, s in P["body"]["tok"] if s == k) + 0.25
        if k == 119: continue                               # the sticker carries these words ("con envío gratis")
        doc = any(a <= S[k]["f0"] + 2 < b for a, b in ((338, 413), (3721, 3898), (5059, 5116), (5220, 5284)))
        one = (not doc) and S[k]["box"] is not None and (S[k]["box"][3] - S[k]["box"][1]) < 175
        ps = pieces(gfx.clean(SEG[k]), one); tot = sum(len(p) for p in ps); t = t0
        for p in ps:
            d = (t1 - t0) * len(p) / tot; caps.append(dict(k=k, n0=round(t * FPS), n1=round((t + d) * FPS), text=p, one=one)); t += d
    for a, b in zip(caps[:-1], caps[1:]): a["n1"] = b["n0"] if b["n0"] - a["n1"] < 8 else a["n1"]
    return caps
def src_of(seg, n):
    return min(seg["f1"] - 1, seg["f0"] + int((n - seg["n0"]) / seg["factor"]))
def plan_caps(segs, caps):
    """per output frame: (lines, cx, cy, cover rects). Cover = the English boxes visible under this caption inside the same shot."""
    out = {}; small = []
    for c in caps:
        groups = {}
        for n in range(c["n0"], c["n1"]):
            seg = next((s for s in segs if s["n0"] <= n < s["n1"]), None)
            if seg is None or seg["kind"] == "card": continue
            if seg["kind"] == "doc": key = ("doc", seg["f0"]); b = SP[{338: "D1", 3721: "D2", 5059: "D3", 5220: "D4"}[seg["f0"]]]["rect"]; bs = [b]
            else:
                f = src_of(seg, n)
                if STK[0] <= f < STK[1]: continue
                b0 = BOX[f] or next((BOX[g] for g in (f - 1, f + 1, f - 2, f + 2) if seg["f0"] <= g < seg["f1"] and BOX[g]), None)
                bs = [b0] + [BOX[g] for g in (f - 1, f + 1) if seg["f0"] <= g < seg["f1"] and BOX[g] and abs(BOX[g][1] + BOX[g][3] - b0[1] - b0[3]) < 120] if b0 else []
                key = ("ref", seg["f0"], round(((b0[1] + b0[3]) / 2) / 90) if b0 else -1)
            groups.setdefault(key, dict(ns=[], bs=[]))
            groups[key]["ns"].append(n); groups[key]["bs"] += [tuple(b) for b in bs]
        last_cy = 1400
        for key, g in groups.items():
            bs = sorted(set(g["bs"]))
            if bs:
                u = [min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs)]; cy = (u[1] + u[3]) / 2; last_cy = cy
                two = (u[3] - u[1]) > 175
            else: u = None; cy = last_cy; two = False
            f = gfx.font("Montserrat-Bold", gfx.FS); lines = gfx.wrap(c["text"], f, 990 if c.get("one") else 900)
            if two and len(lines) == 1 and " " in c["text"] and len(c["text"]) > 12: lines = gfx.wrap(c["text"], f, 0)      # the English label is two lines: no empty white band
            lh = int(gfx.FS * 1.22); hh = lh * len(lines) / 2 + 14; cy = min(max(cy, hh + 6), H - hh - 6)
            for n in g["ns"]: out[n] = (lines, 540, cy, [u] if u else [])
            if len(g["ns"]) <= 2 and len(groups) > 1: small.append((g["ns"], g["ns"][0] == c["n0"]))
    # a caption that starts 1-2 frames before a cut (or ends 1-2 frames after one) would flash at the old shot's height:
    # those frames keep the neighbouring caption of their own shot instead
    for ns, at_start in small:
        src = ns[0] - 1 if at_start else ns[-1] + 1
        if src in out:
            for n in ns: out[n] = out[src]
    # guarantee (check 3): every frame whose source frame carries an English caption box has a Spanish label over that box
    for seg in segs:
        if seg["kind"] != "ref": continue
        for n in range(seg["n0"], seg["n1"]):
            f = src_of(seg, n); b = BOX[f]
            if not b or STK[0] <= f < STK[1]: continue
            it = out.get(n) or out.get(n - 1) or out.get(n + 1)
            if it is None: continue
            lines, cx, cy, cover = it
            if not any(c[0] <= b[0] and c[1] <= b[1] and c[2] >= b[2] and c[3] >= b[3] for c in cover):
                lh = int(gfx.FS * 1.22) * len(lines) / 2 + 14; ncy = (b[1] + b[3]) / 2
                out[n] = (lines, cx, min(max(ncy, lh + 6), H - lh - 6), [b])
            elif n not in out: out[n] = it
    return out
def put_caption(img, item, fs=None):
    lines, cx, cy, cover = item; gfx.draw_label(img, lines, cx, cy, fs or gfx.FS, cover=cover)
# ---------------- sticker ----------------
_stk = None
def en_sticker_mask():
    global _stk
    if _stk is None:
        ov = Image.new("L", (W, H), 0); t = Image.new("RGB", (W, H), (0, 0, 0)); s, r = gfx.STICKER, gfx.RIBBON
        gfx.STICKER, gfx.RIBBON = ("UP TO", "60% OFF"), "FREE SHIPPING"; gfx.sticker(t); gfx.STICKER, gfx.RIBBON = s, r
        m = (np.asarray(t).max(2) > 8).astype(np.uint8) * 255; _stk = cv2.dilate(m, np.ones((31, 31), np.uint8))
    return _stk
def restick(fr):
    """the shot is a heavily blurred product shot: fill the English sticker from its blurred surroundings (normalised blur), then draw the Spanish one in the same place"""
    m = en_sticker_mask(); keep = (m == 0).astype(np.float32); f = fr.astype(np.float32)
    num = cv2.GaussianBlur(f * keep[..., None], (0, 0), 38); den = cv2.GaussianBlur(keep, (0, 0), 38)[..., None] + 1e-4; fill = num / den
    a = cv2.GaussianBlur((m > 0).astype(np.float32), (0, 0), 6)[..., None]
    img = Image.fromarray((f * (1 - a) + fill * a).astype(np.uint8)); gfx.sticker(img); return img
# ---------------- body ----------------
def render_body(n0=None, n1=None, out="build/video_body.mp4"):
    B = P["body"]; segs = B["segs"]; caps = plan_caps(segs, body_caps()); ref = Ref(); enc = encoder(out)
    card = Image.open("build/endcard.png").convert("RGB"); lips = {}
    for n in range(n0 or 0, n1 or B["n"]):
        seg = next(s for s in segs if s["n0"] <= n < s["n1"])
        if seg["kind"] == "card": img = card.copy()
        elif seg["kind"] == "doc":
            k = {338: "D1", 3721: "D2", 5059: "D3", 5220: "D4"}[seg["f0"]]
            if k not in lips: lips = {k: clip_frames(f"gen/lip/{k}_30.mp4")}
            img = Image.fromarray(lips[k][min(n - seg["n0"], len(lips[k]) - 1)])
            if k == "D1": gfx.lower_third_bar(img)
        else:
            f = src_of(seg, n); fr = ref.get(f)
            img = restick(fr) if STK[0] <= f < STK[1] else Image.fromarray(fr)
        if n in caps: put_caption(img, caps[n])
        enc.stdin.write(img.tobytes())
    enc.stdin.close(); enc.wait()
# ---------------- hooks ----------------
def keyed(fr):
    f = fr.astype(np.float32); r, g, b = f[..., 0], f[..., 1], f[..., 2]; d = g - np.maximum(r, b)
    a = 1 - np.clip((d - 16) / 36, 0, 1); n, lab, st, _ = cv2.connectedComponentsWithStats((a > 0.5).astype(np.uint8), 8)
    if n > 2: big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); a = a * (cv2.dilate((lab == big).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0)
    a = cv2.GaussianBlur(cv2.erode(a.astype(np.float32), np.ones((3, 3), np.uint8)), (0, 0), 1.0)
    f[..., 1] = np.minimum(g, np.maximum(r, b) + 4); return f, a
def topcrop(fr):
    c = fr[0:1280, 180:900]; u = cv2.resize(c, (W, H), interpolation=cv2.INTER_LANCZOS4)
    return cv2.addWeighted(u, 1.35, cv2.GaussianBlur(u, (0, 0), 2.0), -0.35, 0)
def render_hook(h, out=None):
    hp = P[h]; segs = hp["segs"]; ref = Ref(); enc = encoder(out or f"build/video_{h}_hook.mp4"); sup = SUPER[h]; f76 = gfx.FS0
    if h == "H1":
        lip = clip_frames("build/pip_30.mp4", 480, 690); mat = np.load("build/pip_matte.npy")
    else:
        av = clip_frames(f"gen/av/{h}_30.mp4", 454, 806); navis = SP[h]["n"]
        t2 = round((hp["seg_t"][2] - 0.04) * FPS)          # second super starts with the hook's last sentence
    for n in range(hp["n"]):
        seg = next(s for s in segs if s["n0"] <= n < s["n1"]); pos = seg["f0"] + (n - seg["n0"]) / seg["factor"]; f = min(seg["f1"] - 1, int(pos)); fr = ref.get(f).copy()
        if "blend" in seg.get("crop", "") and f + 1 < seg["f1"]:
            w2 = pos - f; fr = cv2.addWeighted(fr, 1 - w2, Ref.get(ref2, f + 1), w2, 0)
        if seg.get("crop", "").startswith("top"): fr = topcrop(fr)
        if h == "H1":
            if seg["kind"] == "pip_ref":
                x, y, w, hh = SP["PIP"]["crop"]; i = min(n, len(lip) - 1); a = mat[i][..., None]
                fr[y:y + hh, x:x + w] = (fr[y:y + hh, x:x + w] * (1 - a) + lip[i] * a).astype(np.uint8)
            img = Image.fromarray(fr)
            if seg["kind"] == "pip_ref": j = 0 if f < 41 else 1; gfx.draw_label(img, sup[j], 540, 444, f76, cover=[SUP_EN["a"], SUP_EN["b"]])
            else: gfx.draw_label(img, sup[2], 540, 1402, f76, cover=[SUP_EN["c"]])
        else:
            if n < navis:
                a_fr, a = keyed(av[min(n, len(av) - 1)]); y0 = 1216; hh = H - y0; a = a[:hh, :, None]
                fr[y0:, 0:454] = (fr[y0:, 0:454] * (1 - a) + a_fr[:hh] * a).astype(np.uint8)
            img = Image.fromarray(fr)
            if n < t2: gfx.draw_label(img, sup[0], 540, 444, f76)
            elif h == "H2":
                b = BOX[f]; gfx.draw_label(img, sup[1], 540, (b[1] + b[3]) / 2 if b else 1418, f76, cover=[b] if b else None)
            else: gfx.draw_label(img, sup[1], 540, 444, f76)
        enc.stdin.write(img.tobytes())
    enc.stdin.close(); enc.wait()
ref2 = None
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "body": render_body()
    elif c == "test":
        if sys.argv[2] == "body": render_body(int(sys.argv[3]), int(sys.argv[4]), "build/test_body.mp4")
        else: ref2 = Ref(); render_hook(sys.argv[2], f"build/test_{sys.argv[2]}.mp4")
    elif c == "hook": ref2 = Ref(); render_hook(sys.argv[2])
    elif c == "caps":
        for x in body_caps(): print(x["k"], x["n0"], x["n1"], x["text"])
    elif c == "supers":
        from rapidocr_onnxruntime import RapidOCR
        sys.path.insert(0, "edit"); from capbox import grow
        o = RapidOCR(); r = Ref()
        for f in (20, 60, 110):
            fr = cv2.cvtColor(r.get(f), cv2.COLOR_RGB2BGR); res, _ = o(fr); bs = [np.array(b) for b, t, s in res if len(t) > 6 and np.array(b)[:, 1].min() > 250]
            tb = [int(min(b[:, 0].min() for b in bs)), int(min(b[:, 1].min() for b in bs)), int(max(b[:, 0].max() for b in bs)), int(max(b[:, 1].max() for b in bs))]; print(f, tb, grow(fr, tb))
