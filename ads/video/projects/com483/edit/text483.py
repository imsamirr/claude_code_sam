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

def _lines(lines, f, tr, fill, stroke, sfill, lh=None, shadow=True, pad=24):
    ws = [tl(l, f, tr) for l in lines]; lh = lh or int(f.size * 1.16); W = int(max(ws)) + 2 * pad; H = lh * len(lines) + 2 * pad
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
        for i, (l, w) in enumerate(zip(lines, ws)): td(ds, (W - w) / 2 + 2, pad + i * lh + 4, l, f, (0, 0, 0, 170), tr, stroke + 2, (0, 0, 0, 170))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(5)))
    d = ImageDraw.Draw(im)
    for i, (l, w) in enumerate(zip(lines, ws)): td(d, (W - w) / 2, pad + i * lh, l, f, fill, tr, stroke, sfill)
    return np.asarray(im, np.float32)

@lru_cache(maxsize=2048)
def caption(text):
    size = 62; f = F(size); tr = -0.6; lines = wrap(text, f, tr, 800)
    while (max(tl(l, f, tr) for l in lines) > 0.78 * 1080 or len(lines) > 2) and size > 44:
        size -= 3; f = F(size); lines = wrap(text, f, tr, 800)
    return _lines(tuple(lines), f, tr, (255, 255, 255), 5, (0, 0, 0))

@lru_cache(maxsize=16)
def hook_label(lines):
    f = F(50, "Montserrat-900"); return _lines(tuple(lines), f, -0.5, (236, 28, 36), 4, (40, 0, 0), lh=58)

@lru_cache(maxsize=32)
def brand(lines):
    f = F(60, "Montserrat-900"); return _lines(tuple(lines), f, -0.5, (255, 214, 10), 5, (0, 0, 0), lh=70)

@lru_cache(maxsize=32)
def feature(lines):
    f = F(60, "Montserrat-900"); return _lines(tuple(lines), f, -0.5, (255, 255, 255), 6, (16, 24, 110), lh=70)

def section(lines):
    lines = tuple(lines)
    return feature(lines) if lines[0][:2] in ("1.", "2.", "3.") else brand(lines)
