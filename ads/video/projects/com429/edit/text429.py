"""COM429 caption system, modelled on the Hike reference (m1653991132852758) and the brief:
white bold uppercase geometric sans (Poppins ExtraBold), thin dark stroke + soft shadow, 1-3 words per chunk,
ONE keyword per chunk in burnt orange, centred at ~66% of frame height. Sized ~15% larger than Hike for senior eyes.
Also: super() = top-third headline in the same type (white + orange keyword), stat/price cards."""
from functools import lru_cache
from pathlib import Path
import re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = Path(__file__).resolve().parent
POP = str(HERE / "fonts" / "Poppins-ExtraBold.ttf")
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
ORANGE = (222, 128, 58)
WHITE = (255, 255, 255)
CAP_SIZE, CAP_Y = 74, 1270
STOP = set("a an the and or but of to in on at for with by is are was were be it its this that these those you your i we they she he her his my our me us them as from so if not do does did have has had will would can could just very then than there here what when how why who which all any".split())
PRIORITY = set("""assisted living independence dangerous pain heel heels arch arches foam flat dead zero bunions bunion laces arthritis stilts float
wobble wobbly orthotics plastic drawer closet shoes shoe age old trapped chair armchair kitchen bathroom daughter wheelchair hallway
nightmare hurt didn't cried support cushion rocker knit grip slip-resistant hands-free fifth first second third fourth number one two three four
60% 30 day money-back refund black friday free shipping skechers new balance hoka hokas brooks marathon furniture counter countertops mailbox
steps handrail home family ironclad risk click""".split())

def F(s): return ImageFont.truetype(POP, s)
_D = ImageDraw.Draw(Image.new("RGB", (1, 1)))
norm = lambda w: re.sub(r"[^a-z0-9%'\-]", "", w.lower())

def pick_keyword(words):
    """index of the word to highlight: priority list first, then the longest non-stopword"""
    ws = [norm(w) for w in words]
    for i, w in enumerate(ws):
        if w in PRIORITY: return i
    cand = [(len(w), -i, i) for i, w in enumerate(ws) if w and w not in STOP]
    return max(cand)[2] if cand else len(words) - 1

def _shadowed(draw_fn, W, H, blur=5, off=(0, 4), alpha=170):
    base = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(sh), (0, 0, 0, alpha), off)
    base = Image.alpha_composite(base, sh.filter(ImageFilter.GaussianBlur(blur)))
    draw_fn(ImageDraw.Draw(base), None, (0, 0)); return base

@lru_cache(maxsize=4096)
def caption(text, hi=None, size=CAP_SIZE, maxw=980):
    words = text.upper().split()
    if hi is None: hi = pick_keyword(text.split())
    f = F(size); sp = _D.textlength(" ", font=f)
    while sum(_D.textlength(w, font=f) for w in words) + sp * (len(words) - 1) > maxw and size > 40:
        size -= 2; f = F(size); sp = _D.textlength(" ", font=f)
    ws = [_D.textlength(w, font=f) for w in words]; tw = sum(ws) + sp * (len(words) - 1)
    asc, desc = f.getmetrics(); W, H = int(tw) + 40, asc + desc + 30
    def draw(d, col, off):
        x = 20 + off[0]
        for i, (w, wl) in enumerate(zip(words, ws)):
            fill = col or (ORANGE if i == hi else WHITE)
            d.text((x, 12 + off[1]), w, font=f, fill=fill, stroke_width=4, stroke_fill=col or (25, 18, 14))
            x += wl + sp
    return np.asarray(_shadowed(draw, W, H), np.float32)

@lru_cache(maxsize=256)
def super_(lines, size=70, maxw=1000, box=False):
    """top-third headline: lines tuple, words wrapped in *stars* are orange; trailing emoji rendered in colour"""
    from text376 import emoji, split_emoji
    parsed = []
    for l in lines:
        l, e = split_emoji(l); toks, on = [], False
        for t in l.split():
            st = t.startswith("*"); en = t.rstrip(".,?!:;\"'…").endswith("*") or ("*" in t[1:])
            if st: on = True
            toks.append((t.replace("*", ""), on))
            if en and (st or on): on = False
        parsed.append((toks, e))
    def lw(toks, e, f): return sum(_D.textlength(t.upper(), font=f) for t, _ in toks) + _D.textlength(" ", font=f) * (len(toks) - 1) + (emoji(e, int(f.size * 0.95)).width + 22 if e else 0)
    while max(lw(t, e, F(size)) for t, e in parsed) > maxw and size > 40: size -= 2
    f = F(size); sp = _D.textlength(" ", font=f); lh = int(size * 1.18)
    W = int(max(lw(t, e, f) for t, e in parsed)) + 60; H = lh * len(parsed) + 40
    def draw(d, col, off):
        for li, (toks, e) in enumerate(parsed):
            x = (W - lw(toks, e, f)) / 2 + off[0]; y = 18 + li * lh + off[1]
            for t, o in toks:
                d.text((x, y), t.upper(), font=f, fill=col or (ORANGE if o else WHITE), stroke_width=5, stroke_fill=col or (25, 18, 14))
                x += _D.textlength(t.upper(), font=f) + sp
    im = _shadowed(draw, W, H)
    for li, (toks, e) in enumerate(parsed):
        if e:
            g = emoji(e, int(size * 0.95)); x = (W + lw(toks, e, f)) / 2 - g.width
            im.alpha_composite(g, (int(x), 18 + li * lh + int(size * 0.12)))
    if box:
        bg = Image.new("RGBA", (W + 20, H + 20), (0, 0, 0, 0)); ImageDraw.Draw(bg).rounded_rectangle((0, 0, W + 19, H + 19), 28, fill=(15, 15, 18, 150))
        bg.alpha_composite(im, (10, 10)); im = bg
    return np.asarray(im, np.float32)

def chunks(words, max_words=3):
    """Hike rhythm: 1-3 words, break at punctuation, never orphan a short function word at the end"""
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(w); p = w["w"][-1] in ".,?!:;"
        nxt = words[i + 1]["w"] if i + 1 < len(words) else None
        if p or nxt is None or len(cur) >= max_words or (len(cur) == 2 and norm(nxt) in STOP and len(norm(nxt)) <= 3 and i + 2 < len(words) and words[i + 2]["w"][-1] in ".,?!"):
            txt = " ".join(x["w"] for x in cur)
            out.append({"s": cur[0]["s"], "e": cur[-1]["e"], "text": re.sub(r"[.,;:]$", "", txt)}); cur = []
    for a, b in zip(out, out[1:]): a["e"] = b["s"] if b["s"] - a["e"] < 0.5 else a["e"] + 0.15
    return out

@lru_cache(maxsize=64)
def note(text, size=30):
    f = F(size); w = int(_D.textlength(text, font=f)) + 30; H = size + 22
    im = Image.new("RGBA", (w, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, H - 1), 10, fill=(0, 0, 0, 120)); d.text((15, 6), text, font=f, fill=(255, 255, 255, 230))
    return np.asarray(im, np.float32)
