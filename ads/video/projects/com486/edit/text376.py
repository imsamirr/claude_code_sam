"""COM376 text system (measured on the winner at 1080x1920): Verdana-style bold (DejaVu Sans Bold).
caption(): black text, per-line white rounded boxes, centred ~y 1300.
hook_box(): one white rounded card, line 1 RED caps, rest black caps, mid-frame.
section(): white caps, black outline + shadow, top third.
doctor_label(): 'Dr. Moore, DPM' white/outlined + blue 'PODIATRIST PHYSICIAN' bar."""
from functools import lru_cache
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def F(s): return ImageFont.truetype(B, s)
_D = ImageDraw.Draw(Image.new("RGB", (1, 1)))
def tl(s, f, tr): return sum(_D.textlength(c, font=f) for c in s) + tr * max(0, len(s) - 1)
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
@lru_cache(maxsize=64)
def emoji(ch, px):
    """colour emoji (Noto, bitmap 109px) scaled to px; RGBA PIL image"""
    f = ImageFont.truetype(EMO, 109); im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 10), ch, font=f, embedded_color=True); im = im.crop(im.getbbox())
    return im.resize((max(1, round(im.width * px / im.height)), px), Image.LANCZOS)
def split_emoji(l):
    """'TEXT ❌' -> ('TEXT', '❌'); emoji = trailing token with no ascii letters/digits"""
    p = l.rsplit(" ", 1)
    if len(p) == 2 and not any(c.isascii() and c.isalnum() for c in p[1]) and any(ord(c) > 0x2000 for c in p[1]): return p[0], p[1]
    return l, None
def td(d, x, y, s, f, fill, tr, stroke=0, sf=None):
    for c in s:
        d.text((x, y), c, font=f, fill=fill, stroke_width=stroke, stroke_fill=sf); x += _D.textlength(c, font=f) + tr

CAP = dict(size=83, track=-3.2, padx=22, pady=8, rad=16, maxw=900)   # measured on COM376 (720p) and scaled x1.5 to 1080
def wrap(text, f, tr, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if cur and tl(t, f, tr) > maxw: lines.append(cur); cur = w
        else: cur = t
    lines += [cur] if cur else []
    if len(lines) == 2:   # balance, avoid orphans (COM376 breaks e.g. 'that soft foam / feeling' only when needed)
        ws = text.split(); best = None
        for k in range(1, len(ws)):
            a, b = " ".join(ws[:k]), " ".join(ws[k:]); m = max(tl(a, f, tr), tl(b, f, tr))
            if m <= maxw and (best is None or m < best[0] - 1): best = (m, [a, b])
        if best and len(text.split()) > 3: lines = best[1]
    return lines

@lru_cache(maxsize=2048)
def caption(text):
    c = CAP; size = c["size"]; f = F(size); lines = wrap(text, f, c["track"], c["maxw"])
    while max(tl(l, f, c["track"]) for l in lines) + 2 * c["padx"] > 0.80 * 1080 and size > 54:      # never wider than ~80 % of the frame
        size -= 3; f = F(size); lines = wrap(text, f, c["track"], c["maxw"])
    asc, desc = f.getmetrics(); lh = asc + desc - 6; pitch = lh + 2 * c["pady"] - 4
    ws = [tl(l, f, c["track"]) for l in lines]; W = int(max(ws) + 2 * c["padx"]) + 6; H = pitch * (len(lines) - 1) + lh + 2 * c["pady"] + 6
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, (l, w) in enumerate(zip(lines, ws)):
        x0 = (W - w) / 2 - c["padx"]; y0 = 3 + i * pitch
        d.rounded_rectangle((x0, y0, x0 + w + 2 * c["padx"], y0 + lh + 2 * c["pady"]), c["rad"], fill=(255, 255, 255, 255))
    for i, (l, w) in enumerate(zip(lines, ws)):
        td(d, (W - w) / 2, 3 + i * pitch + c["pady"] - 3, l, f, (0, 0, 0), c["track"])
    return np.asarray(im, np.float32)

@lru_cache(maxsize=64)
def label(text, size=44, maxw=640):
    """small hook label (user 2026-11-30: hook text small, never over the scene, 0-3 s only): one compact white card, black bold caps, <= 60 % of the frame width"""
    f = F(size); tr = -1.2; lines = wrap(text.upper(), f, tr, maxw)
    ws = [tl(l, f, tr) for l in lines]; lh = f.getmetrics()[0] + f.getmetrics()[1] - 2; W = int(max(ws)) + 44; H = lh * len(lines) + 26
    im = Image.new("RGBA", (W + 8, H + 8), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((6, 8, W + 6, H + 8), 16, fill=(0, 0, 0, 90)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(4))); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, W + 4, H + 4), 16, fill=(255, 255, 255, 255))
    for i, (l, w) in enumerate(zip(lines, ws)): td(d, 4 + (W - w) / 2, 4 + 12 + i * lh, l, f, (0, 0, 0), tr)
    return np.asarray(im, np.float32)

@lru_cache(maxsize=64)
def hook_box(red, black):
    rl = [red] if isinstance(red, str) else list(red); bl = list(black); k = 1.0
    while max([tl(l, F(int(100 * k)), -1.8) for l in rl] + [tl(l, F(int(78 * k)), -1.8) for l in bl]) > 990: k -= 0.02   # feedback: hook text bigger; card stays inside the frame
    fr, fb = F(int(100 * k)), F(int(78 * k)); tr = -1.8
    lines = [(l, fr, (232, 20, 30)) for l in rl] + [(l, fb, (0, 0, 0)) for l in bl]
    em = [split_emoji(l) for l, _, _ in lines]; lines = [(t, f, c) for (t, _), (_, f, c) in zip(em, lines)]
    ews = [(f.size * 1.05 + 20 if e else 0) for (_, e), (_, f, _) in zip(em, lines)]
    ws = [tl(l, f, tr) + ew for (l, f, _), ew in zip(lines, ews)]; W = int(max(ws)) + 44
    hs = [f.getmetrics()[0] + f.getmetrics()[1] - 8 for _, f, _ in lines]; H = sum(hs) + 26
    im = Image.new("RGBA", (W + 8, H + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, W + 4, H + 4), 20, fill=(255, 255, 255, 255)); y = 14
    for (l, f, col), w, h, (_, e), ew in zip(lines, ws, hs, em, ews):
        x0 = 4 + (W - w) / 2; td(d, x0, y - 2, l, f, col, tr)
        if e: g = emoji(e, int(f.size * 1.0)); im.alpha_composite(g, (int(x0 + w - ew + 20), int(y + (h - g.height) / 2)))
        y += h
    return np.asarray(im, np.float32)

@lru_cache(maxsize=64)
def section(lines):
    em = [split_emoji(l) for l in lines]; lines = [t for t, _ in em]; sz = 81
    while max(tl(l, F(sz), -1.4) + (sz * 1.2 if e else 0) for l, (_, e) in zip(lines, em)) > 1000: sz -= 1     # stays inside the frame
    f = F(sz); tr = -1.4; ep = int(sz * 0.98)
    ws = [tl(l, f, tr) + (ep + 18 if e else 0) for l, (_, e) in zip(lines, em)]; W = int(max(ws)) + 50; lh = int(sz * 1.06); H = lh * len(lines) + 36
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    for i, (l, w) in enumerate(zip(lines, ws)): td(ds, (W - w) / 2 + 5, 14 + i * lh + 6, l, f, (0, 0, 0, 200), tr, 6, (0, 0, 0, 200))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(4))); d = ImageDraw.Draw(im)
    for i, (l, w) in enumerate(zip(lines, ws)):
        td(d, (W - w) / 2, 14 + i * lh, l, f, (255, 255, 255), tr, 5, (0, 0, 0))
        if em[i][1]: g = emoji(em[i][1], ep); im.alpha_composite(g, (int((W + w) / 2 - g.width), 14 + i * lh + 6))
    return np.asarray(im, np.float32)

@lru_cache(maxsize=4)
def doctor_label(name="Dr. Moore, DPM", title="PODIATRIST PHYSICIAN"):
    fn, ft = F(72), F(40)
    wn, wt = tl(name, fn, -2), tl(title, ft, -0.5); W = int(max(wn, wt + 30)) + 30; H = 175
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    td(ImageDraw.Draw(sh), 18, 10, name, fn, (0, 0, 0, 220), -2, 4, (0, 0, 0, 220)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(3)))
    d = ImageDraw.Draw(im); td(d, 12, 4, name, fn, (255, 255, 255), -2, 3, (60, 60, 60))
    d.rectangle((12, 100, 12 + wt + 30, 160), fill=(20, 98, 200, 255)); td(d, 27, 108, title, ft, (255, 255, 255), -0.5)
    return np.asarray(im, np.float32)


LYR = dict(size=64, track=-1.0, maxw=930, hi=(120, 214, 255), lo=(255, 255, 255))
@lru_cache(maxsize=4096)
def lyric(text, k):
    """Song caption in the reference's style (Viasox sung ad): the sung phrase on up to two centred lines, white bold with a dark outline,
    the words already sung in light blue. k = number of words sung so far."""
    c = LYR; size = c["size"]; f = F(size); lines = wrap(text, f, c["track"], c["maxw"])
    while len(lines) > 2 and size > 46: size -= 3; f = F(size); lines = wrap(text, f, c["track"], c["maxw"])
    asc, desc = f.getmetrics(); lh = asc + desc + 6; ws = [tl(l, f, c["track"]) for l in lines]
    Wd = int(max(ws)) + 40; Hd = lh * len(lines) + 24
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); sh = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); n = 0; pos = []
    sp = _D.textlength(" ", font=f) + c["track"]
    for i, (l, w) in enumerate(zip(lines, ws)):
        x = (Wd - w) / 2; y = 10 + i * lh
        for wd in l.split():
            pos.append((x, y, wd, n < k)); n += 1; x += tl(wd, f, c["track"]) + c["track"] + sp
    for x, y, wd, on in pos: td(ds, x + 2, y + 4, wd, f, (0, 0, 0, 190), c["track"], 6, (0, 0, 0, 190))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(5))); d = ImageDraw.Draw(im)
    for x, y, wd, on in pos: td(d, x, y, wd, f, c["hi"] if on else c["lo"], c["track"], 5, (0, 0, 0))
    return np.asarray(im, np.float32)


@lru_cache(maxsize=4096)
def cap480(text, size=60):
    """COM480 caption, measured on its reference (Atria m2199408547322926): small white bold capitals, no box, soft dark shadow, one line (two when long)."""
    text = text.upper().replace("“", "").replace("”", "").replace('"', ""); f = F(size); tr = -0.5; lines = wrap(text, f, tr, 820)
    asc, desc = f.getmetrics(); lh = asc + desc + 2; ws = [tl(l, f, tr) for l in lines]; Wd = int(max(ws)) + 48; Hd = lh * len(lines) + 28
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); sh = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    for i, (l, w) in enumerate(zip(lines, ws)): td(ds, (Wd - w) / 2 + 1, 12 + i * lh + 3, l, f, (0, 0, 0, 210), tr, 5, (0, 0, 0, 210))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(5))); d = ImageDraw.Draw(im)
    for i, (l, w) in enumerate(zip(lines, ws)): td(d, (Wd - w) / 2, 12 + i * lh, l, f, (255, 255, 255), tr, 2, (30, 30, 30))
    return np.asarray(im, np.float32)

# ---- COM485: captions and end card measured on the reference (Resilia, Atria m1054536687606292):
# one white rounded pill, bold dark geometric sans, sentence case, 1-4 words, pill about 5 % of the frame height, centred at about 70 %.
MONT = str(__import__("pathlib").Path(__file__).resolve().parents[3] / "fonts" / "Montserrat-800.ttf")
MONT6 = MONT.replace("800", "600")
def FM(s, f=MONT): return ImageFont.truetype(f, s)
@lru_cache(maxsize=2048)
def cap485(text, size=54):
    text = text.replace("“", "").replace("”", "").replace('"', ""); f = FM(size); tr = -0.6
    while tl(text, f, tr) > 860 and size > 40: size -= 2; f = FM(size)
    w = tl(text, f, tr); asc, desc = f.getmetrics(); px, py = 24, 15; Wd = int(w + 2 * px) + 12; Hd = asc + desc + 2 * py + 12 - 14
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); sh = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((6, 8, Wd - 6, Hd - 4), 14, fill=(0, 0, 0, 70)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(4))); d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 6, Wd - 6, Hd - 6), 14, fill=(255, 255, 255, 255)); td(d, 6 + px, 6 + py - 9, text, f, (24, 24, 28), tr)
    return np.asarray(im, np.float32)

@lru_cache(maxsize=8)
def endcard485(lines, button):
    """End card text for the upper half of the hero picture: brand line, offer (large, purple), guarantee, HSA/FSA, button. lines = ((text, size, colour, font), ...)"""
    W_, H_ = 1000, 760; im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); d = ImageDraw.Draw(im); y = 10
    for text, size, col, font in lines:
        f = FM(size, MONT if font == "b" else MONT6)
        for l in wrap(text, f, -0.5, 940):
            w = tl(l, f, -0.5); td(d, (W_ - w) / 2, y, l, f, col, -0.5); y += int(size * 1.22)
        y += 22
    if not button: return np.asarray(im.crop((0, 0, W_, min(H_, y + 10))), np.float32)
    f = FM(46); w = tl(button, f, -0.5); bx = (W_ - w) / 2 - 44; y += 12
    d.rounded_rectangle((bx, y, bx + w + 88, y + 96), 48, fill=(122, 47, 224, 255)); td(d, bx + 44, y + 18, button, f, (255, 255, 255), -0.5)
    return np.asarray(im.crop((0, 0, W_, min(H_, y + 110))), np.float32)


# ---- COM507 (cartoon-ads gate 7): ONE caption style, white bold sentence case with a dark outline, no box, no pill (user 2026-12-03, even when the reference has pills)
@lru_cache(maxsize=2048)
def cap507(text, size=58):
    text = text.replace("\u201c", "").replace("\u201d", "").replace('"', ""); f = FM(size); tr = -0.4
    while tl(text, f, tr) > 880 and size > 42: size -= 2; f = FM(size)
    w = tl(text, f, tr); asc, desc = f.getmetrics(); Wd = int(w) + 60; Hd = asc + desc + 44
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); sh = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0))
    td(ImageDraw.Draw(sh), 30, 24, text, f, (0, 0, 0, 170), tr, 7, (0, 0, 0, 170)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(4))); d = ImageDraw.Draw(im)
    td(d, 30, 20, text, f, (255, 255, 255), tr, 5, (20, 20, 24))
    return np.asarray(im, np.float32)

def endcard507(lines):
    W_, H_ = 1000, 420; im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); sh = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); d = ImageDraw.Draw(im); ds = ImageDraw.Draw(sh); y = 20
    for text, size, col, font in lines:
        f = FM(size); w = tl(text, f, -0.5)
        td(ds, (W_ - w) / 2, y + 4, text, f, (0, 0, 0, 170), -0.5, 8, (0, 0, 0, 170)); y += int(size * 1.3)
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(5))); d = ImageDraw.Draw(im); y = 20
    for text, size, col, font in lines:
        f = FM(size); w = tl(text, f, -0.5); td(d, (W_ - w) / 2, y, text, f, col, -0.5, 6, (20, 20, 24)); y += int(size * 1.3)
    return np.asarray(im.crop((0, 0, W_, y + 30)), np.float32)

# ---------------- COM467 ----------------
@lru_cache(maxsize=2048)
def cap467(text, size=83):
    """One caption style from first frame to last: white bold sentence case, dark outline + soft shadow, no box (cartoon-ads gate 7). 83 px floor: wraps to two lines, never shrinks."""
    text = text.replace("\u201c", "").replace("\u201d", "").replace('"', ""); f = FM(size); tr = -0.6
    lines = wrap(text, f, tr, 960); asc, desc = f.getmetrics(); lh = int(size * 1.12)
    Wd = int(max(tl(l, f, tr) for l in lines)) + 70; Hd = lh * len(lines) + desc + 50
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); sh = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    for i, l in enumerate(lines): td(ds, (Wd - tl(l, f, tr)) / 2, 24 + i * lh, l, f, (0, 0, 0, 180), tr, 8, (0, 0, 0, 180))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(5))); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines): td(d, (Wd - tl(l, f, tr)) / 2, 20 + i * lh, l, f, (255, 255, 255), tr, 6, (20, 20, 24))
    return np.asarray(im, np.float32)

def cap486(text, size=83):
    """COM486 captions: the one house cartoon style (cap467): white bold sentence case, dark outline, no box."""
    text = text.replace("\u201c", "").replace("\u201d", "").replace('"', ""); f = FM(size); tr = -0.6
    lines = [l.replace("- ", "-") if not l.endswith("-") else l for l in wrap(text.replace("podiatrist-recommended", "podiatrist- recommended"), f, tr, 960)]          # the one word wider than the frame breaks at its hyphen
    lines = [l[:-1] if l.endswith(" ") else l for l in lines]; asc, desc = f.getmetrics(); lh = int(size * 1.12)
    Wd = int(max(tl(l, f, tr) for l in lines)) + 70; Hd = lh * len(lines) + desc + 50
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); sh = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    for i, l in enumerate(lines): td(ds, (Wd - tl(l, f, tr)) / 2, 24 + i * lh, l, f, (0, 0, 0, 180), tr, 8, (0, 0, 0, 180))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(5))); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines): td(d, (Wd - tl(l, f, tr)) / 2, 20 + i * lh, l, f, (255, 255, 255), tr, 6, (20, 20, 24))
    return np.asarray(im, np.float32)

def nametag467(name="BRENDA", size=96):
    """Hand-lettered name tag with a curved arrow, as the reference's 'FRANK' (10.5-12.8 s): white slanted caps, underline, arrow curving to the left toward her head."""
    f = FM(size, MONT.replace("800", "900")); w = int(tl(name, f, 1.0)); Wd, Hd = w + 260, size + 260
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); sh = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0))
    for layer, col, st in ((sh, (0, 0, 0, 170), 7), (im, (255, 255, 255, 255), 0)):
        d = ImageDraw.Draw(layer); x0, y0 = 130, 150
        td(d, x0, y0, name, f, col, 1.0, st, col)
        d.line((x0 - 4, y0 + size + 16, x0 + w + 8, y0 + size + 6), fill=col, width=9 + st)
        pts = [(x0 + w * 0.45 + 150 * math.cos(a) - 150, y0 - 20 + 110 * math.sin(a) + 0) for a in np.linspace(-0.15, -2.2, 26)]      # arc from above the word up and to the left
        d.line(pts, fill=col, width=8 + st, joint="curve"); ex, ey = pts[-1]
        d.line((ex, ey, ex + 44, ey - 4), fill=col, width=8 + st); d.line((ex, ey, ex + 10, ey - 42), fill=col, width=8 + st)
    im = Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)), im)
    im = im.transform(im.size, Image.AFFINE, (1, 0.18, -30, 0, 1, 0), resample=Image.BICUBIC).rotate(4, resample=Image.BICUBIC, expand=False)
    return np.asarray(im, np.float32)
