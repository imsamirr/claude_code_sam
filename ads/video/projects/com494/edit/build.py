"""COM494 builder: the brief's VO drives the timeline; each shot of edit/edl494.py is cut hard to the next (no transitions).
    python edit/build.py plan H1          -> build/plan_H1.json + printed shot table (speed of every reference span, clip lengths)
    python edit/build.py render H1 [a b]  -> build/video_H1.mp4 (optional output time range for a test)
Captions copy the original ad: Montserrat Bold black on a white rounded box hugging the text, sentence case, 1-2 lines, ~73 % from the top (23 % while the keyed doctor is up)."""
import json, os, re, subprocess, sys, bisect, difflib
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(__file__)); import edl494 as E
FPS, W, H = 30, 1080, 1920
REF = "reference/COM320_H1_EN.mp4"; LIBM = json.load(open("build/libth/meta.json"))
LEAD, TAKE_GAP, END_HOLD, T0 = 0.07, 0.30, 5.0, 0.10
FS = 76; CAP_Y, CAP_Y_TOP = 1402, 442
PIP_S, PIP_HEAD = 0.41, 1267          # keyed doctor: scale of the 1080x1920 avatar frame; y of the top of his head (66 % from the top)
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())

# ---------------- plan ----------------
def plan(hook):
    T = json.load(open("build/vo_t.json")); t = T0; audio = []; secw = {}
    for take in (hook, "bodyA", "bodyB"):
        audio.append({"take": take, "at": round(t, 3)})
        for s, ws in T[take]["sections"].items(): secw[s] = [{"w": w["w"], "s": round(t + w["s"], 3), "e": round(t + w["e"], 3)} for w in ws]
        t += T[take]["dur"] + TAKE_GAP
    vo_end = t - TAKE_GAP; shots = []
    def find(ws, phrase, start):
        toks = [norm(x) for x in phrase.split()]
        for k in range(start, len(ws)):
            if [norm(w["w"]) for w in ws[k:k + len(toks)]] == toks: return k
        raise SystemExit(f"phrase not found: {phrase}")
    for sec, rows in [(hook, E.HOOKS[hook])] + list(E.BODY.items()):
        ws = secw[sec]; k = 0
        for phrase, src, opts in rows:
            k = find(ws, phrase, k); shots.append({"sec": sec, "w0": k, "src": src, "opts": dict(opts), "t0": round(max(0, ws[k]["s"] - LEAD), 3)})
            if "bg" in opts: shots[-1]["opts"]["bg"] = [(round(max(0, ws[find(ws, p, 0)]["s"] - LEAD), 3), s2) for p, s2 in opts["bg"]]
    shots[0]["t0"] = 0.0; end_card = round(vo_end + 0.30, 3)
    for i, s in enumerate(shots):
        s["t1"] = shots[i + 1]["t0"] if i + 1 < len(shots) else end_card
        ws = secw[s["sec"]]; nxt = shots[i + 1] if i + 1 < len(shots) and shots[i + 1]["sec"] == s["sec"] else None
        s["words"] = ws[s["w0"]:(nxt["w0"] if nxt else len(ws))]
        kind, _, arg = s["src"].partition(":"); s["kind"] = kind
        if kind == "ref":
            a, b = map(float, arg.split("-")); d = s["t1"] - s["t0"]; sp = s["opts"].get("sp") or (b - a) / d
            sp = (s["opts"]["sp"] if s["opts"].get("sp") else min(max(sp, 0.70), 1.0)) if (b - a) / d < 1 else 1.0          # never faster than the original; slow at most to 0.70x
            s["r0"], s["rb"], s["speed"], s["want"] = a, b, round(sp, 3), round((b - a) / d, 2); s["r1"] = round(a + sp * d, 3)
        # captions: 2-5 words, break on punctuation, pop on with the first word, never across a cut
        s["caps"] = []
        if "super" in s["opts"]:
            n = len(s["opts"]["super"]); d = (s["t1"] - s["t0"]) / n
            s["caps"] = [{"t": x, "s": round(s["t0"] + j * d, 3), "e": round(s["t0"] + (j + 1) * d, 3)} for j, x in enumerate(s["opts"]["super"])]
        else:
            ch = chunks(s["words"])
            for j, c in enumerate(ch):
                a = s["t0"] if j == 0 else c[0]["s"] - 0.05; b = ch[j + 1][0]["s"] - 0.05 if j + 1 < len(ch) else s["t1"]
                s["caps"].append({"t": clean(" ".join(x["w"] for x in c)), "s": round(a, 3), "e": round(b, 3)})
    return {"hook": hook, "audio": audio, "shots": shots, "vo_end": round(vo_end, 3), "end_card": end_card, "dur": round(end_card + END_HOLD, 3)}
def clean(t): return re.sub(r"[.,;:]+$", "", t)
def chunks(words, maxc=21, maxw=5):
    ch = []; cur = []
    for w in words:
        txt = " ".join(x["w"] for x in cur + [w])
        if cur and (len(txt) > 2 * maxc - 6 or len(cur) >= maxw): ch.append(cur); cur = []
        cur.append(w)
        if re.search(r"[.?!:]$", w["w"]) or (re.search(r"[,;]$", w["w"]) and len(" ".join(x["w"] for x in cur)) >= 8): ch.append(cur); cur = []
    if cur: ch.append(cur)
    WEAK = {"a", "an", "the", "and", "to", "of", "in", "on", "for", "with", "your", "you're", "at", "is", "that", "it", "it's", "they", "or", "but", "so", "as", "by"}
    for i in range(len(ch) - 1):
        while len(ch[i]) > 2 and ch[i][-1]["w"].lower() in WEAK and not re.search(r"[.,?!:;]$", ch[i][-1]["w"]): ch[i + 1].insert(0, ch[i].pop())
    m = []
    for c in ch:                                   # no one-word orphan when it fits the previous caption
        t = " ".join(x["w"] for x in c)
        if m and len(c) == 1 and len(" ".join(x["w"] for x in m[-1])) + len(t) < 2 * maxc - 3 and not re.search(r"[.?!]$", m[-1][-1]["w"]): m[-1] = m[-1] + c
        else: m.append(c)
    return m

# ---------------- drawing ----------------
_font = {}
def font(n, s):
    if (n, s) not in _font: _font[(n, s)] = ImageFont.truetype(f"edit/fonts/{n}.ttf", s)
    return _font[(n, s)]
_md = ImageDraw.Draw(Image.new("RGB", (8, 8)))
def wrap(text, f, maxw=930):
    if _md.textlength(text, font=f) <= maxw or " " not in text: return [text]
    ws = text.split(); best = None
    for i in range(1, len(ws)):
        a, b = " ".join(ws[:i]), " ".join(ws[i:]); sc = abs(_md.textlength(a, font=f) - _md.textlength(b, font=f))
        if best is None or sc < best[0]: best = (sc, [a, b])
    return best[1]
def draw_caption(img, text, cx, cy, cover=None):
    """white rounded box hugging each line (as in the original), grown only where an original caption underneath has to be covered"""
    fs = FS; f = font("Montserrat-Bold", fs); lines = wrap(text, f)
    while max(_md.textlength(l, font=f) for l in lines) > 960: fs -= 2; f = font("Montserrat-Bold", fs); lines = wrap(text, f)
    lh = int(fs * 1.22); d = ImageDraw.Draw(img); n = len(lines); y0 = cy - lh * n / 2
    if cover:                                       # one box over the old label
        tw = max(_md.textlength(l, font=f) for l in lines) + 44
        x0, x1 = min(cover[0], cx - tw / 2), max(cover[2], cx + tw / 2); a, b = min(cover[1], y0 - 12), max(cover[3], y0 + lh * n + 12)
        d.rounded_rectangle((max(6, x0), a, min(W - 6, x1), b), 18, fill=(255, 255, 255)); y0 = (a + b) / 2 - lh * n / 2
    if not cover:                                   # all boxes first, then the text (a lower box must not clip the descenders above it)
        for i, l in enumerate(lines):
            tw = _md.textlength(l, font=f); y = y0 + i * lh; d.rounded_rectangle((cx - tw / 2 - 24, y - 12, cx + tw / 2 + 24, y + lh + 12), 20, fill=(255, 255, 255))
    for i, l in enumerate(lines):
        y = y0 + i * lh; b = d.textbbox((0, 0), l, font=f); d.text((cx - (b[2] + b[0]) / 2, y + (lh - fs) / 2 - 2), l, font=f, fill=(0, 0, 0))
def lower_third(img):
    """as in the original: white name with a soft grey edge, white caps on a blue bar, left edge, just above the caption"""
    d = ImageDraw.Draw(img); f1 = font("Montserrat-ExtraBold", 96); f2 = font("Montserrat-ExtraBold", 50)
    d.text((30, 1046), E.LOWER_THIRD[0], font=f1, fill=(255, 255, 255), stroke_width=4, stroke_fill=(90, 90, 90))
    wbar = d.textlength(E.LOWER_THIRD[1], font=f2) + 40; d.rectangle((28, 1160, 28 + wbar, 1234), fill=(22, 105, 185)); d.text((48, 1168), E.LOWER_THIRD[1], font=f2, fill=(255, 255, 255))
def sticker(img, ribbon):
    ov = Image.new("RGBA", (W, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); f1 = font("Montserrat-Black", 110); f2 = font("Montserrat-Black", 186)
    for txt, f, y in ((E.STICKER[0], f1, 60), (E.STICKER[1], f2, 210)):
        b = d.textbbox((0, 0), txt, font=f, stroke_width=14); d.text((W / 2 - (b[2] + b[0]) / 2, y - b[1] + 14), txt, font=f, fill=(0, 0, 0, 255), stroke_width=14, stroke_fill=(255, 255, 255, 255))
    if ribbon:
        rb = Image.new("RGBA", (520, 84), (214, 24, 32, 255)); rd = ImageDraw.Draw(rb); f3 = font("Montserrat-ExtraBold", 50)
        b = rd.textbbox((0, 0), E.RIBBON, font=f3); rd.text((260 - (b[2] + b[0]) / 2, 42 - (b[3] + b[1]) / 2), E.RIBBON, font=f3, fill="white"); rb = rb.rotate(-38, expand=True, resample=Image.BICUBIC)
        ov.paste(rb, (W - rb.width + 60, -40), rb)
    img.paste(ov, (0, 520), ov)

# ---------------- original captions (to cover) ----------------
def load_ocr():
    o = {int(f): v for f, v in json.load(open("build/ref/H1_ocr.json")).items()}; w = json.load(open("build/ref/H1_words.json")); rect = {}
    def like(n, v):
        if len(n) >= 2 and n in v: return True
        if len(n) < 6: return False
        m = difflib.SequenceMatcher(None, n, v, autojunk=False).find_longest_match(0, len(n), 0, len(v)); return m.size >= 0.6 * len(n)
    for f, items in o.items():
        t = f / 30; v = norm("".join(x["w"] for x in w if t - 3 <= x["s"] <= t + 3)); cand = []; geo = []
        for x0, y0, x1, y1, txt, s in items:
            n = norm(txt); cx = (x0 + x1) / 2; h = y1 - y0
            if h > 125 or h < 50 or abs(cx - 540) > 260 or not n: continue
            centred = abs(cx - 540) < 70 and 150 < (y0 + y1) / 2 < 1700
            if centred: geo.append((len(n), x0, y0, x1, y1))
            if (like(n, v) and x0 > 30) or (centred and 56 <= h <= 112 and re.search(r"[\d$]", txt)): cand.append((len(n), x0, y0, x1, y1))
        if cand:
            a = max(cand); ay = (a[2] + a[4]) / 2; keep = [c for c in cand + geo if abs((c[2] + c[4]) / 2 - ay) < 125]
            rect[f] = [min(c[1] for c in keep) - 34, min(c[2] for c in keep) - 26, max(c[3] for c in keep) + 34, max(c[4] for c in keep) + 26]
    return rect
_cuts = None
def rshot(f):
    global _cuts
    if _cuts is None: _cuts = json.load(open("build/ref/H1_cuts.json"))
    return bisect.bisect_right(_cuts, f)
def en_rect(rect, f):
    sh = rshot(f); b = next((rect[g] for g in (f, f + 1, f - 1, f + 2, f - 2, f + 3, f + 4) if g in rect and rshot(g) == sh), None)
    if b is None: return None
    b = b[:]; cy = (b[1] + b[3]) / 2
    for g in range(f - 3, f + 5):
        r = rect.get(g)
        if r and rshot(g) == sh and abs((r[1] + r[3]) / 2 - cy) < 70: b = [min(b[0], r[0]), min(b[1], r[1]), max(b[2], r[2]), max(b[3], r[3])]
    return b
SKX = [((129.867, 130.833), [(330, 1100, 510, 1225), (835, 1070, 940, 1180)]), ((130.833, 131.600), [(0, 715, 185, 855), (100, 490, 200, 620)])]   # Skechers wordmark fragments the original left readable (COM391)
def skx(img, st):
    for (a, b), boxes in SKX:
        if a <= st < b:
            for x0, y0, x1, y1 in boxes:
                reg = np.array(img.crop((x0, y0, x1, y1))); h, w = reg.shape[:2]
                bl = cv2.GaussianBlur(cv2.resize(cv2.resize(reg, (max(2, w // 14), max(2, h // 14))), (w, h), interpolation=cv2.INTER_LINEAR), (0, 0), 7)
                m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).ellipse((2, 2, w - 3, h - 3), fill=255); img.paste(Image.fromarray(bl), (x0, y0), m.filter(ImageFilter.GaussianBlur(8)))
def blank(img, Er):
    x0, y0, x1, y1 = [int(max(0, v)) for v in Er]; x1, y1 = min(W, x1), min(H, y1); reg = np.array(img.crop((x0, y0, x1, y1)))
    m = np.full(reg.shape[:2], 255, np.uint8); m[:6], m[-6:], m[:, :6], m[:, -6:] = 0, 0, 0, 0
    img.paste(Image.fromarray(cv2.GaussianBlur(cv2.inpaint(reg, m, 5, cv2.INPAINT_TELEA), (0, 0), 9)), (x0, y0))

# ---------------- sources ----------------
class Reader:
    def __init__(self, path, start=0.0, size=(W, H)):
        self.i = -1; self.cur = None; self.size = size; w, h = size
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{max(0, start):.4f}", "-i", path, "-vf", f"fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, bufsize=w * h * 3)
    def get(self, idx):
        w, h = self.size
        while self.i < idx:
            b = self.p.stdout.read(w * h * 3)
            if len(b) < w * h * 3: break
            self.cur = b; self.i += 1
        return Image.frombuffer("RGB", self.size, self.cur, "raw", "RGB", 0, 1).copy()
    def close(self): self.p.kill()
def path_of(src):
    kind, _, arg = src.partition(":")
    if kind == "lib": n, t = arg.split("@"); return f"lib_tt/{LIBM[n]['f']}", float(t)
    if kind == "gen": n, t = arg.split("@"); return f"gen/scenes/{n}.mp4", float(t)
    if kind in ("doc", "green"): return f"gen/doc/{arg}.mp4", 0.0
    raise ValueError(src)
def keyed(frame):
    """green-screen avatar frame (PIL RGB) -> RGBA numpy, clean matte: g - max(r, b), largest blob only, despilled"""
    f = np.asarray(frame).astype(np.float32); r, g, b = f[..., 0], f[..., 1], f[..., 2]; d = g - np.maximum(r, b)
    a = 1 - np.clip((d - 16) / 36, 0, 1); n, lab, st, _ = cv2.connectedComponentsWithStats((a > 0.5).astype(np.uint8), 8)
    if n > 2: big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); a = a * (cv2.dilate((lab == big).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0)
    a = cv2.GaussianBlur(cv2.erode(a.astype(np.float32), np.ones((3, 3), np.uint8)), (0, 0), 1.0)
    f[..., 1] = np.minimum(g, np.maximum(r, b) + 4); return np.dstack([f, a * 255]).astype(np.uint8)

def encoder(out):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                             "-pix_fmt", "yuv420p", "-g", "60", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
def render(hook, a=None, b=None):
    P = json.load(open(f"build/plan_{hook}.json")); rect = load_ocr(); L = json.load(open("gen/doc/lines.json"))
    body0 = next(s["t0"] for s in P["shots"] if s["sec"] == "P1")
    if a == "hook": tag = f"{hook}_hook"; a, b = 0, round(body0 * FPS) / FPS
    elif a == "body": tag = "body"; a, b = round(body0 * FPS) / FPS, None
    else: tag = hook if a is None else f"{hook}_test"
    enc = encoder(f"build/video_{tag}.mp4"); n0, n1 = round((a or 0) * FPS), round((b or P["dur"]) * FPS)
    card = Image.open("build/endcard.png").convert("RGB"); at = {x["take"]: x["at"] for x in P["audio"]}
    cur = None; rd = None; bgr = {}; stick_bg = None; cover = {}
    for n in range(n0, n1):
        t = n / FPS
        if t >= P["end_card"]: enc.stdin.write(card.tobytes()); continue
        s = next(x for x in P["shots"] if x["t0"] <= t < x["t1"]); k = s["kind"]; Er = None; cy = s["opts"].get("y", CAP_Y)
        if s is not cur:
            if rd: rd.close()
            for r in bgr.values(): r[0].close()
            cur = s; rd = None; bgr = {}; stick_bg = None
        if k == "ref":
            st = min(s["r0"] + (t - s["t0"]) * s["speed"], s["rb"] - 1 / FPS); f = int(st * FPS + 1e-6)
            if rd is None: rd = Reader(REF, start=s["r0"]); s["_base"] = int(s["r0"] * FPS + 1e-6)
            img = rd.get(f - s["_base"]); skx(img, st); Er = en_rect(rect, f)
            if s["opts"].get("sticker"):
                tw = next((w["s"] for w in s["words"] if "60" in w["w"]), s["t0"] + 1.0) - 0.05
                if t < tw: stick_bg = img.copy(); (blank(stick_bg, Er) if Er else None)
                else: img = stick_bg.filter(ImageFilter.GaussianBlur(24)); sticker(img, t - tw > 0.7); Er = None; cy = None
        elif k in ("lib", "gen"):
            p, t_in = path_of(s["src"])
            z = s["opts"].get("z", 1.0); zw, zh = int(W * z / 2) * 2, int(H * z / 2) * 2
            if rd is None: rd = Reader(p, start=t_in, size=(zw, zh))
            img = rd.get(round((t - s["t0"]) * FPS * s["opts"].get("sp", 1.0)))
            if z != 1.0: x0 = (zw - W) // 2; y0 = int((zh - H) * s["opts"].get("fy", 0.5)); img = img.crop((x0, y0, x0 + W, y0 + H))    # z = zoom, fy = which part to keep (1 = bottom)
        elif k == "doc":
            name = s["src"][4:]; l = L[name]; ct = t - (at[l["take"]] + l["s0"])          # in-point from the timeline: lips stay on the words
            if rd is None: rd = Reader(f"gen/doc/{name}.mp4", start=max(0, ct)); s["_base"] = round(max(0, ct) * FPS)
            img = rd.get(round(max(0, ct) * FPS) - s["_base"])
            if s["opts"].get("lt") and t - s["t0"] < 3.2: lower_third(img)
        elif k == "green":
            name = s["src"][6:]; l = L[name]; ct = t - (at[l["take"]] + l["s0"]); bt, bsrc = ([x for x in s["opts"]["bg"] if x[0] <= t] or s["opts"]["bg"][:1])[-1]
            if bsrc not in bgr: p, t_in = path_of(bsrc); bgr[bsrc] = (Reader(p, start=t_in), n)
            r, nb = bgr[bsrc]; img = r.get(n - nb)
            if rd is None: rd = Reader(f"gen/doc/{name}.mp4", start=0)
            fg = keyed(rd.get(round(max(0, ct) * FPS))); pw, ph = round(W * PIP_S), round(H * PIP_S); fg = Image.fromarray(fg).resize((pw, ph), Image.LANCZOS)
            head = np.argmax(np.asarray(fg)[..., 3].max(1) > 128) if "_head" not in s else s["_head"]; s["_head"] = head       # locked position: measured once per hook clip
            img.paste(fg, (0, PIP_HEAD - int(head)), fg); cy = CAP_Y_TOP
        ch = next((c for c in s["caps"] if c["s"] <= t < c["e"]), None)
        if ch and cy is not None:
            cx = 540; cv_ = None
            if k == "ref":
                key = (s["t0"], ch["s"])
                if key not in cover:                 # every original label on screen while this caption is up, in this shot
                    bx = [e2 for m in range(round(max(ch["s"], s["t0"]) * FPS), round(min(ch["e"], s["t1"]) * FPS)) if (e2 := en_rect(rect, int((s["r0"] + (m / FPS - s["t0"]) * s["speed"]) * FPS + 1e-6)))]
                    if bx:                           # keep the labels at the usual caption height for this shot (drops stray OCR hits on signs and diagrams)
                        med = sorted((q[1] + q[3]) / 2 for q in bx)[len(bx) // 2]; bx = [q for q in bx if abs((q[1] + q[3]) / 2 - med) < 80 and q[3] - q[1] < 260]
                    cover[key] = [min(q[0] for q in bx), min(q[1] for q in bx), max(q[2] for q in bx), max(q[3] for q in bx)] if bx else None
                cv_ = cover[key]
                if Er and (cv_ is None or abs((Er[1] + Er[3]) / 2 - (cv_[1] + cv_[3]) / 2) >= 60): cv_ = Er      # the original moved its label inside this shot: ours follows it for those frames
                if cv_: cy = (cv_[1] + cv_[3]) / 2
            draw_caption(img, ch["t"], cx, cy, cv_)
        elif Er: blank(img, Er)
        enc.stdin.write(img.tobytes())
        if (n - n0) % 900 == 0: print(tag, f"{t:.1f}s", flush=True)
    enc.stdin.close(); enc.wait(); print("wrote", f"build/video_{tag}.mp4", flush=True)

if __name__ == "__main__":
    cmd, hook = sys.argv[1], sys.argv[2]
    if cmd == "plan":
        P = plan(hook); json.dump(P, open(f"build/plan_{hook}.json", "w"), indent=1); print(hook, "duration", P["dur"], "VO ends", P["vo_end"], "shots", len(P["shots"]))
        ds = sorted(s["t1"] - s["t0"] for s in P["shots"]); print("shot length: min %.2f median %.2f max %.2f; under 1.0 s: %d" % (ds[0], ds[len(ds) // 2], ds[-1], sum(d < 1 for d in ds)))
        for s in P["shots"]:
            d = s["t1"] - s["t0"]; extra = f'speed {s["speed"]:.2f} (span/shot {s["want"]:.2f})' if s["kind"] == "ref" else ""
            if s["kind"] in ("lib", "gen"):
                p, t_in = path_of(s["src"]); L = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout or 0) if os.path.exists(p) else -1
                extra = "MISSING" if L < 0 else ("TOO SHORT by %.2f" % (t_in + d - L) if t_in + d > L - 0.05 else "")
            print(f'{s["sec"]:3s} {s["t0"]:7.2f}-{s["t1"]:7.2f} {d:5.2f}s {s["src"]:22s} {extra:28s} | ' + " / ".join(c["t"] for c in s["caps"]))
    elif len(sys.argv) == 4: render(hook, sys.argv[3])            # "hook" or "body" (the body is the same picture for all three hooks)
    else: render(hook, *(map(float, sys.argv[3:5]) if len(sys.argv) > 4 else ()))
