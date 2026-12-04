"""COM391 builder (Case B of spanish_translation.md): the English master retimed scene by scene to the Spanish VO, Spanish captions drawn over the English ones.
    python edit/build.py plan            -> build/plan.json (time map, caption chunks) + a printed table
    python edit/build.py render body     -> build/seg_body.mp4   (B01 .. end card, shared by all hooks)
    python edit/build.py render H1|H2|H3 -> build/seg_<hook>.mp4 (hook opening only)"""
import json, os, re, subprocess, sys, unicodedata
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(__file__)); from rows import ROWS, HOOKS, TAKES, END_CARD, STICKER, LOWER_THIRD
from make_vo_es_num import NUM
FPS, W, H = 30, 1080, 1920
SRC = "reference/COM320_H1_EN.mp4"
LEAD, TAKE_GAP, END_HOLD = 0.12, 0.30, 5.0
SRC_END = 227.50                       # English VO ends 227.42; end card follows
HARD = {"B03": "gen/D_B03.mp4", "B23": "gen/D_B23.mp4"}   # full-screen doctor shots, regenerated lip-synced to the Spanish take
LO, HI = 0.72, 1.12                    # video speed limits per row (1/1.39 slow .. 1.12 fast)
FONT = "edit/fonts/Montserrat-Bold.ttf"; FS = 74
norm = lambda x: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", x.lower()).encode("ascii", "ignore").decode())
EN = {r[0]: r[1] for r in ROWS}; ORDER = [r[0] for r in ROWS]
def en_end(k):
    i = ORDER.index(k); return ROWS[i + 1][1] if i + 1 < len(ROWS) else SRC_END

# ---------- display tokens (numbers back to the script's spelling) ----------
DISP = {"60 %": "60%"}
def display_tokens(words):
    out = []; i = 0
    while i < len(words):
        hit = None
        for key, val in NUM.items():
            vt = val.split(); seg = words[i:i + len(vt)]
            if len(seg) == len(vt) and [norm(w["w"]) for w in seg] == [norm(v) for v in vt]:
                tail = re.search(r"[.,?!:;]+$", seg[-1]["w"]); kd = DISP.get(key, key)
                parts = kd.split() if key in ("45 minutos", "30 días") else [kd]
                if len(parts) == 1: out.append({"w": kd + (tail.group(0) if tail else ""), "s": seg[0]["s"], "e": seg[-1]["e"]})
                else:
                    mid = seg[-2]["e"]; out.append({"w": parts[0], "s": seg[0]["s"], "e": mid}); out.append({"w": parts[1] + (tail.group(0) if tail else ""), "s": seg[-1]["s"], "e": seg[-1]["e"]})
                hit = len(vt); break
        if hit: i += hit
        else: out.append(dict(words[i])); i += 1
    return out
def chunks(tokens, maxc=20, maxw=4):
    ch = []; cur = []
    for t in tokens:
        txt = " ".join(x["w"] for x in cur + [t])
        if cur and (len(txt) > maxc or len(cur) >= maxw): ch.append(cur); cur = []
        cur.append(t)
        if re.search(r"[.?!]$", t["w"]) or (re.search(r"[,:;]$", t["w"]) and len(" ".join(x["w"] for x in cur)) >= 9): ch.append(cur); cur = []
    if cur: ch.append(cur)
    WEAK = {"a", "de", "del", "el", "la", "los", "las", "y", "que", "en", "con", "lo", "un", "una", "por", "para", "se", "te", "al", "o", "su", "sus", "no", "es", "ya"}
    for i in range(len(ch) - 1):
        while len(ch[i]) > 1 and ch[i][-1]["w"].lower() in WEAK: ch[i + 1].insert(0, ch[i].pop())
    # no one-short-word orphans: merge into the previous chunk when it still fits two lines
    m = []
    for c in ch:
        t = " ".join(x["w"] for x in c)
        if m and len(t) <= 5 and len(" ".join(x["w"] for x in m[-1])) + len(t) < 30 and not re.search(r"[.?!]$", m[-1][-1]["w"]): m[-1] = m[-1] + c
        else: m.append(c)
    return m
def clean(t): return re.sub(r"[.,;:]+$", "", t)

# ---------- plan ----------
def plan(hook):
    T = json.load(open("build/vo_t.json")); seq = [hook, "A", "B03", "N", "O", "K", "R", "S", "B23", "C1", "C2", "C3", "F"]
    t = 0.10; rows = []; audio = []
    for take in seq:
        audio.append({"take": take, "at": round(t, 3)})
        for k in TAKES[take]:
            ws = T[take]["rows"][k]; rows.append({"row": k, "take": take, "s": t + ws[0]["s"], "words": [{"w": w["w"], "s": round(t + w["s"], 3), "e": round(t + w["e"], 3)} for w in ws]})
        t += T[take]["dur"] + TAKE_GAP
    vo_end = t - TAKE_GAP
    # row boundaries: midway through the pause before the row's first word
    for i, r in enumerate(rows):
        r["o0"] = 0.0 if i == 0 else round((rows[i - 1]["words"][-1]["e"] + r["words"][0]["s"]) / 2, 3)
    for i, r in enumerate(rows): r["o1"] = rows[i + 1]["o0"] if i + 1 < len(rows) else round(vo_end + 0.25, 3)
    # time map
    cur = None
    for i, r in enumerate(rows):
        k = r["row"]; d = r["o1"] - r["o0"]
        if k in ("H1", "H2", "H3"): r["kind"] = "hook"; r["src0"], r["src1"] = 0.0, 2.867; cur = None; continue
        if k in HARD: r["kind"] = "doc"; cur = None; continue
        if cur is None: cur = EN[k]
        nxt = rows[i + 1]["row"] if i + 1 < len(rows) else None
        last = nxt is None or nxt in HARD
        want = (en_end(k) - cur) / d
        sp = min(max(want, 0.60 if last else LO), 1.30 if last else HI)
        r["kind"] = "src"; r["src0"] = round(cur, 3); r["src1"] = round(min(cur + sp * d, en_end(k) if last else 1e9), 3); r["speed"] = round(sp, 3); r["ideal"] = round(want, 3)
        r["freeze"] = round(max(0, d - (r["src1"] - r["src0"]) / sp), 2) if last else 0
        cur = r["src1"]
        if last: cur = None
    # captions
    for r in rows:
        r["chunks"] = []
        ch = chunks(display_tokens(r["words"]))
        for j, c in enumerate(ch):
            s = c[0]["s"] - 0.04 if j else max(r["o0"], c[0]["s"] - 0.10); e = ch[j + 1][0]["s"] - 0.04 if j + 1 < len(ch) else min(r["o1"], c[-1]["e"] + 0.35)
            r["chunks"].append({"t": clean(" ".join(x["w"] for x in c)), "s": round(s, 3), "e": round(e, 3)})
    return {"hook": hook, "rows": rows, "audio": audio, "vo_end": round(vo_end, 3), "end_card": round(vo_end + 0.25, 3), "dur": round(vo_end + 0.25 + END_HOLD, 3)}

if __name__ == "__main__" and sys.argv[1] == "plan":
    for h in sys.argv[2:] or ["H1"]:
        P = plan(h); json.dump(P, open(f"build/plan_{h}.json", "w"), ensure_ascii=False, indent=1)
        print(h, "duration", P["dur"], "VO ends", P["vo_end"])
        for r in P["rows"]:
            print(f'{r["row"]:4s} out {r["o0"]:7.2f}-{r["o1"]:7.2f} ({r["o1"]-r["o0"]:5.2f}s) ', (f'src {r["src0"]:7.2f}-{r["src1"]:7.2f} speed {r["speed"]:.2f} (ideal {r["ideal"]:.2f}) drift {r["src1"]-en_end(r["row"]):+.2f} freeze {r["freeze"]}' if r["kind"] == "src" else r["kind"]), "|", " / ".join(c["t"] for c in r["chunks"])[:150])

# ================= render =================
def load_ocr(tag="H1"):
    """English caption label per scanned frame: OCR lines that read like the voiceover at that moment, plus their neighbouring lines."""
    import difflib
    o = {int(f): v for f, v in json.load(open(f"build/ref/{tag}_ocr.json")).items()}
    w = json.load(open(f"build/ref/{tag}_words.json")); rect = {}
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
            a = max(cand); ay = (a[2] + a[4]) / 2      # anchor = longest matched line; a second caption line sits within ~100 px of it (keeps logos like HOKA on a shoe out)
            keep = [c for c in cand + geo if abs((c[2] + c[4]) / 2 - ay) < 125]
            rect[f] = [min(c[1] for c in keep) - 34, min(c[2] for c in keep) - 26, max(c[3] for c in keep) + 34, max(c[4] for c in keep) + 26]
    return rect
_shot = None
def shot(f):
    global _shot
    if _shot is None:
        import bisect; cuts = json.load(open("build/ref/H1_cuts.json")); _shot = lambda g: bisect.bisect_right(cuts, g)
    return _shot(f)
def en_rect(rect, f):
    """label at source frame f: the nearest scanned frame's box inside the same shot (a label never carries across a cut), widened by same-shot neighbours at the same height"""
    sh = shot(f)
    b = next((rect[g] for g in (f, f + 1, f - 1, f + 2, f - 2, f + 3, f + 4) if g in rect and shot(g) == sh), None)
    if b is None: return None
    b = b[:]; cy = (b[1] + b[3]) / 2
    for g in range(f - 3, f + 5):
        r = rect.get(g)
        if r and shot(g) == sh and abs((r[1] + r[3]) / 2 - cy) < 70: b = [min(b[0], r[0]), min(b[1], r[1]), max(b[2], r[2]), max(b[3], r[3])]
    return b
_font = {}
def font(n, s):
    if (n, s) not in _font: _font[(n, s)] = ImageFont.truetype(f"edit/fonts/{n}.ttf", s)
    return _font[(n, s)]
def wrap(text, f, maxw=900):
    d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    if d.textlength(text, font=f) <= maxw or " " not in text: return [text]
    ws = text.split(); best = None
    for i in range(1, len(ws)):
        a, b = " ".join(ws[:i]), " ".join(ws[i:]); sc = abs(d.textlength(a, font=f) - d.textlength(b, font=f))
        if best is None or sc < best[0]: best = (sc, [a, b])
    return best[1]
def text_box(text, fs=FS, two=False):
    f = font("Montserrat-Bold", fs); lines = wrap(text, f, 10 if two else 900); d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    w = max(d.textlength(l, font=f) for l in lines); lh = int(fs * 1.16)
    return lines, f, w + 56, lh * len(lines) + 40, lh
def draw_caption(img, text, box):
    """box = area the white label must cover (already includes the English label, if any)."""
    lines, f, tw, th, lh = text_box(text, two=(box[3] - box[1]) > 190 and len(text) > 9); d = ImageDraw.Draw(img)
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    x0, y0, x1, y1 = min(box[0], cx - tw / 2), min(box[1], cy - th / 2), max(box[2], cx + tw / 2), max(box[3], cy + th / 2)
    x0, x1 = max(8, x0), min(W - 8, x1)
    d.rounded_rectangle((x0, y0, x1, y1), 20, fill=(255, 255, 255))
    y = cy - lh * len(lines) / 2
    for l in lines:
        b = d.textbbox((0, 0), l, font=f); d.text(((x0 + x1) / 2 - (b[2] + b[0]) / 2, y + (lh - (b[3] - b[1])) / 2 - b[1]), l, font=f, fill=(0, 0, 0)); y += lh

class Reader:
    """sequential frame reader (monotonic requests), frames as PIL RGB 1080x1920"""
    def __init__(self, path, start=0.0, vf=None):
        self.i = -1; self.cur = None; self.start = start
        cmd = ["ffmpeg", "-v", "error", "-ss", f"{start:.4f}", "-i", path, "-vf", vf or f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
        self.p = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=W * H * 3)
    def get(self, idx):
        while self.i < idx:
            b = self.p.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            self.cur = b; self.i += 1
        return Image.frombuffer("RGB", (W, H), self.cur, "raw", "RGB", 0, 1).copy()
    def close(self): self.p.kill()

def lower_third(img, a):
    if a <= 0: return
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); f1 = font("Montserrat-ExtraBold", 66); f2 = font("Montserrat-ExtraBold", 34)
    d.text((34, 1052), LOWER_THIRD[0], font=f1, fill=(255, 255, 255, 255), stroke_width=3, stroke_fill=(60, 60, 60, 160))
    wbar = d.textlength(LOWER_THIRD[1], font=f2) + 36; d.rectangle((30, 1146, 30 + wbar, 1200), fill=(22, 105, 185, 255)); d.text((48, 1152), LOWER_THIRD[1], font=f2, fill=(255, 255, 255, 255))
    if a < 1: ov.putalpha(ov.getchannel("A").point(lambda v: int(v * a)))
    img.paste(ov, (0, 0), ov)

def sticker(img, k):
    """k = seconds since the sticker appeared"""
    s = max(0.08, min(1.0, k / 0.20)); s = s * (1.18 - 0.18 * s) if s < 1 else 1.0
    ov = Image.new("RGBA", (W, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); l1, l2 = STICKER.split("\n")
    f1 = font("Montserrat-Black", 250); f2 = font("Montserrat-Black", 128)
    for txt, f, y in ((l1, f1, 40), (l2, f2, 330)):
        b = d.textbbox((0, 0), txt, font=f, stroke_width=14); d.text((W / 2 - (b[2] + b[0]) / 2, y - b[1] + 14), txt, font=f, fill=(0, 0, 0, 255), stroke_width=14, stroke_fill=(255, 255, 255, 255))
    if k > 0.9:   # red ribbon, like the original's FREE SHIPPING ribbon
        rb = Image.new("RGBA", (520, 84), (214, 24, 32, 255)); rd = ImageDraw.Draw(rb); f3 = font("Montserrat-ExtraBold", 50); t = END_CARD["badges"][1].replace("\n", " ")
        b = rd.textbbox((0, 0), t, font=f3); rd.text((260 - (b[2] + b[0]) / 2, 42 - (b[3] + b[1]) / 2), t, font=f3, fill="white"); rb = rb.rotate(-38, expand=True, resample=Image.BICUBIC)
        a = min(1.0, (k - 0.9) / 0.15); rb.putalpha(rb.getchannel("A").point(lambda v: int(v * a))); ov.paste(rb, (W - rb.width + 60, -40), rb)
    if s != 1.0:
        n = ov.resize((int(W * s), int(700 * s)), Image.BICUBIC); ov = Image.new("RGBA", (W, 700), (0, 0, 0, 0)); ov.paste(n, ((W - n.width) // 2, (700 - n.height) // 2), n)
    img.paste(ov, (0, 560), ov)

def encoder(out):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                             "-pix_fmt", "yuv420p", "-g", "60", "-video_track_timescale", "15360", "-movflags", "+faststart", out], stdin=subprocess.PIPE)

# Skechers wordmark fragments left readable in the original (its editor blurred the S marks only): source time span -> boxes to blur (skechers_blur.md)
SKX = [((129.867, 130.833), [(330, 1100, 510, 1225), (835, 1070, 940, 1180)]), ((130.833, 131.600), [(0, 715, 185, 855), (100, 490, 200, 620)])]
def skx(img, st):
    import cv2
    for (a, b), boxes in SKX:
        if a <= st < b:
            for x0, y0, x1, y1 in boxes:
                reg = np.array(img.crop((x0, y0, x1, y1))); h, w = reg.shape[:2]
                small = cv2.resize(cv2.resize(reg, (max(2, w // 14), max(2, h // 14))), (w, h), interpolation=cv2.INTER_LINEAR); bl = cv2.GaussianBlur(small, (0, 0), 7)
                m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).ellipse((2, 2, w - 3, h - 3), fill=255); m = m.filter(ImageFilter.GaussianBlur(8))
                img.paste(Image.fromarray(bl), (x0, y0), m)
NEW_HOOKS = {"H2": (("h2a", "h2b"), "pero"), "H3": (("h3a", "h3b"), "aprovechar")}   # new opening b-roll (two shots; second starts on the cue word)
STICKER_SRC = (211.86, 213.96)     # English "40% OFF" sticker on the blurred shot (measured from the OCR scan)

def render(part, hook="H1"):
    P = json.load(open(f"build/plan_{hook}.json")); rect = load_ocr(); rows = P["rows"]
    body0 = rows[1]["o0"]; t0, t1 = (0.0, body0) if part != "body" else (body0, P["dur"])
    enc = encoder(f"build/seg_{part}.mp4"); n0, n1 = round(t0 * FPS), round(t1 * FPS)
    src = None; docs = {}; card = Image.open("build/endcard_es.png").convert("RGB"); last = None; pos = (540, 1400); stick_bg = None; stick_t0 = None
    hook_b = Reader("gen/D_H1.mp4") if part == "H1" else None
    for n in range(n0, n1):
        t = n / FPS
        if t >= P["end_card"]:
            a = min(1.0, (t - P["end_card"]) / 0.2); z = 1 + 0.02 * (t - P["end_card"]) / END_HOLD
            c = card.resize((int(W * z), int(H * z)), Image.BICUBIC); c = c.crop(((c.width - W) // 2, (c.height - H) // 2, (c.width - W) // 2 + W, (c.height - H) // 2 + H))
            img = Image.blend(last, c, a) if a < 1 else c; enc.stdin.write(img.tobytes()); continue
        r = next(x for x in rows if x["o0"] <= t < x["o1"]) if t < rows[-1]["o1"] else rows[-1]
        E = None
        if part in NEW_HOOKS:
            (ca, cb), cue = NEW_HOOKS[part]; tc = next(w["s"] for w in r["words"] if norm(w["w"]) == cue) - 0.08
            if "a" not in docs: docs["a"] = Reader(f"gen/{ca}.mp4", start=0.8); docs["b"] = Reader(f"gen/{cb}.mp4", start=1.3)
            img = docs["a"].get(n) if t < tc else docs["b"].get(round((t - tc) * FPS)); pos = (540, 1400)
        elif r["kind"] == "doc":
            k = r["row"]
            if k not in docs: docs[k] = Reader(HARD[k])
            img = docs[k].get(max(0, round((t - (r["words"][0]["s"] - 0.02)) * FPS)))
            if k == "B03": lower_third(img, min(1.0, (t - r["o0"]) / 0.3, max(0.0, (r["o0"] + 3.2 - t) / 0.3)))
            cy = 1410 if k == "B03" else 1660; E = None; pos = (540, cy)
        else:
            st = r["src0"] + (t - r["o0"]) * (r["src1"] - r["src0"]) / (r["o1"] - r["o0"]) if r["kind"] == "hook" else min(r["src1"] - 1 / FPS, r["src0"] + (t - r["o0"]) * r["speed"])
            f = int(st * FPS + 1e-6)
            if src is None: base = f; src = Reader(SRC, start=base / FPS, vf=f"scale={W}:{H}")
            img = src.get(f - base); E = en_rect(rect, f); skx(img, f / FPS)
            if STICKER_SRC[0] - 0.35 <= st <= STICKER_SRC[1]:
                if st < STICKER_SRC[0]:
                    stick_bg = img.copy()
                    if E: _blank(stick_bg, E)       # last clean (unblurred) frames of the shot
                else:
                    if stick_t0 is None: stick_t0 = t
                    k = t - stick_t0; bg = stick_bg.filter(ImageFilter.GaussianBlur(26 * min(1.0, k / 0.15 + 0.3)))
                    img = bg; sticker(img, k); E = None
            if part == "H1" and hook_b is not None:      # Spanish-speaking doctor in a window over the English-speaking cut-out
                d = hook_b.get(round(max(0, t - (r["words"][0]["s"] - 0.02)) * FPS)); win = d.crop((90, 120, 990, 1560)).resize((450, 720), Image.BICUBIC)
                m = Image.new("L", (450, 720), 0); ImageDraw.Draw(m).rounded_rectangle((-40, 0, 449, 800), 36, fill=255)
                brd = Image.new("L", (462, 732), 0); ImageDraw.Draw(brd).rounded_rectangle((-40, 0, 461, 800), 42, fill=255)
                img.paste((255, 255, 255), (0, 1188), brd); img.paste(win, (0, 1200), m)
        ch = next((c for c in r["chunks"] if c["s"] <= t < c["e"]), None)
        if E: pos = ((E[0] + E[2]) / 2, (E[1] + E[3]) / 2)
        if ch:
            # stable label per chunk: cover every English label seen (same position cluster) while this chunk is up
            key = (r["row"], ch["s"], round(pos[1] / 24))
            if key not in _cover:
                boxes = []
                if (r["kind"] == "src" or r["kind"] == "hook") and part not in NEW_HOOKS:
                    for m in range(round(ch["s"] * FPS), round(ch["e"] * FPS)):
                        tt = m / FPS
                        if not (r["o0"] <= tt < r["o1"]): continue
                        s2 = r["src0"] + (tt - r["o0"]) * ((r["src1"] - r["src0"]) / (r["o1"] - r["o0"]) if r["kind"] == "hook" else r["speed"]); e2 = en_rect(rect, int(s2 * FPS + 1e-6))
                        if e2 and abs((e2[1] + e2[3]) / 2 - pos[1]) < 110: boxes.append(e2)
                _cover[key] = [min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)] if boxes else [pos[0] - 1, pos[1] - 1, pos[0] + 1, pos[1] + 1]
            cv = _cover[key]
            if E and abs((E[1] + E[3]) / 2 - (cv[1] + cv[3]) / 2) < 110: cv = [min(cv[0], E[0]), min(cv[1], E[1]), max(cv[2], E[2]), max(cv[3], E[3])]
            draw_caption(img, ch["t"], cv)
        elif E:
            draw_caption(img, "", E) if False else _blank(img, E)
        last = img; enc.stdin.write(img.tobytes())
        if (n - n0) % 600 == 0: print(part, f"{t:.1f}s", flush=True)
    enc.stdin.close(); enc.wait(); print("wrote", f"build/seg_{part}.mp4", flush=True)
_cover = {}
def _blank(img, E):
    """English label on screen while no Spanish chunk is up (a pause): blur it away instead of leaving English text."""
    x0, y0, x1, y1 = [int(max(0, v)) for v in E]; x1, y1 = min(W, x1), min(H, y1)
    reg = np.array(img.crop((x0, y0, x1, y1))); import cv2
    m = np.full(reg.shape[:2], 255, np.uint8); m[:6], m[-6:], m[:, :6], m[:, -6:] = 0, 0, 0, 0
    img.paste(Image.fromarray(cv2.GaussianBlur(cv2.inpaint(reg, m, 5, cv2.INPAINT_TELEA), (0, 0), 9)), (x0, y0))

if __name__ == "__main__" and sys.argv[1] == "render":
    render(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "H1")
