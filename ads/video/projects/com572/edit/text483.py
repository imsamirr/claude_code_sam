"""COM483 text, copied from the reference (COM387 H2, measured on 720x1280 and scaled x1.5):
caption(): white bold sans, soft black outline, sentence case, 1-2 lines (no box).
hook_label(): 3 short red lines with a dark outline, small, top of frame (0-3 s only).
brand(): yellow name + price in brackets (competitor label). feature(): white on a navy outline (numbered feature)."""
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from text376 import wrap, tl, td
FD = "/home/user/claude_code_sam/ads/video/fonts/"
def F(s, w="Montserrat-800"): return ImageFont.truetype(FD + w + ".ttf", s)

def _lines(lines, f, tr, fill, stroke, sfill, lh=None, shadow=True, pad=24, shadow_a=170):
    ws = [tl(l, f, tr) for l in lines]; lh = lh or int(f.size * 1.16); W = int(max(ws)) + 2 * pad; H = lh * len(lines) + 2 * pad
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
        for i, (l, w) in enumerate(zip(lines, ws)): td(ds, (W - w) / 2 + 2, pad + i * lh + 4, l, f, (0, 0, 0, shadow_a), tr, stroke + 2, (0, 0, 0, shadow_a))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(5)))
    d = ImageDraw.Draw(im)
    for i, (l, w) in enumerate(zip(lines, ws)): td(d, (W - w) / 2, pad + i * lh, l, f, fill, tr, stroke, sfill)
    return np.asarray(im, np.float32)

@lru_cache(maxsize=2048)
def caption(text):
    size = 88; f = F(size); tr = -0.6; lines = wrap(text, f, tr, 900)
    while (max(tl(l, f, tr) for l in lines) > 0.86 * 1080 or len(lines) > 2) and size > 83:   # house floor 83 px (user 2026-12-15)
        size -= 1; f = F(size); lines = wrap(text, f, tr, 900)
    return _lines(tuple(lines), f, tr, (255, 255, 255), 5, (0, 0, 0))

@lru_cache(maxsize=16)
def hook_label(lines):
    """COM572: StefanBrain's lines kept as given (one per line), sized so the longest fits 960 px, never under the 78 px floor;
    a line that still does not fit at 78 px wraps on its own. Red with a dark outline, 30 % lighter shadow (COM483 v2 notes)."""
    size = 96
    while size > 78 and max(tl(l, F(size, "Montserrat-900"), -0.5) for l in lines) > 960: size -= 2
    f = F(size, "Montserrat-900"); ls = []
    for l in lines: ls += wrap(l, f, -0.5, 960) if tl(l, f, -0.5) > 960 else [l]
    return _lines(tuple(ls), f, -0.5, (236, 28, 36), 6, (40, 0, 0), lh=int(size * 1.12), shadow_a=119)

@lru_cache(maxsize=32)
def brand(lines):
    size = 72
    while size > 54 and max(tl(l, F(size, "Montserrat-900"), -0.5) for l in lines) > 960: size -= 2
    f = F(size, "Montserrat-900"); return _lines(tuple(lines), f, -0.5, (255, 214, 10), 6, (0, 0, 0), lh=int(size * 1.17))

@lru_cache(maxsize=32)
def feature(lines):
    f = F(72, "Montserrat-900"); return _lines(tuple(lines), f, -0.5, (255, 255, 255), 7, (16, 24, 110), lh=84)

def section(lines):
    lines = tuple(lines)
    return feature(lines) if lines[0][:2] in ("1.", "2.", "3.") else brand(lines)

CUT = {"On Clouds": "on", "Brooks": "brooks", "New Balance": "nb"}
@lru_cache(maxsize=8)
def shoe_cut(name, width=600):
    """background-free image of the named competitor shoe (gen/cut/<k>.png), with a soft drop shadow"""
    im = Image.open(FD + "../projects/com572/gen/cut/" + CUT[name] + ".png").convert("RGBA")
    im = im.resize((width, int(im.height * width / im.width)), Image.LANCZOS)
    c = Image.new("RGBA", (im.width + 60, im.height + 60), (0, 0, 0, 0)); sh = Image.new("RGBA", c.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 110), (30, 42), im.split()[3]); c = Image.alpha_composite(c, sh.filter(ImageFilter.GaussianBlur(10))); c.alpha_composite(im, (30, 30))
    return np.asarray(c, np.float32)
