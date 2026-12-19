"""Draws the arrow infographics (labels by StefanBrain, copy/05-stefanbrain-cooling-results-faq.md, section E).

usage: python3 infographics.py BASEDIR FONTDIR OUTDIR
BASEDIR holds the Kie base photos (incl-solid.png, incl-stripes.png, features-bed.png, 2048 px, no text).
FONTDIR holds Fraunces.ttf and Outfit.ttf (the theme's fonts, Google Fonts). Coordinates below are on an 800 px grid. The top ~13% stays free of text: the theme's badge pills sit there.
"""
import math, os, sys
from PIL import Image, ImageDraw, ImageFont

BASE, FONTS, OUT = sys.argv[1:4]
S = 2048 / 800
INK = (34, 52, 44)


def font(name, size, wght):
    f = ImageFont.truetype(os.path.join(FONTS, name), int(size * S))
    try:
        f.set_variation_by_axes([wght] if name == 'Outfit.ttf' else [72, wght, 0, 0])
    except Exception:
        pass
    return f


def bez(p0, p1, p2, n=60):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in (i / n for i in range(n + 1))]


def arrow(d, start, ctrl, end, color, w=2.6):
    pts = [(x * S, y * S) for x, y in bez(start, ctrl, end)]
    d.line(pts, fill=color, width=int(w * S), joint='curve')
    (x1, y1), (x2, y2) = pts[-4], pts[-1]
    a = math.atan2(y2 - y1, x2 - x1)
    for da in (2.6, -2.6):
        d.line([(x2, y2), (x2 + 16 * S * math.cos(a + da), y2 + 16 * S * math.sin(a + da))], fill=color, width=int(w * S))
    for p in (pts[0], pts[-1]):
        r = w * S / 2
        d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=color)


def text(d, xy, s, f, color, anchor='la', pill=None):
    x, y = xy[0] * S, xy[1] * S
    if pill:
        l, t, r, b = d.textbbox((x, y), s, font=f, anchor=anchor)
        px, py = 14 * S, 9 * S
        d.rounded_rectangle([l - px, t - py, r + px, b + py], radius=(b - t + 2 * py) / 2, fill=pill)
    d.text((x, y), s, font=f, fill=color, anchor=anchor)


def included(src, dst, spots):
    im = Image.open(os.path.join(BASE, src)).convert('RGB')
    d = ImageDraw.Draw(im)
    text(d, (400, 150), "What's Included?", font('Fraunces.ttf', 54, 400), INK, 'mm')
    lab = font('Outfit.ttf', 27, 500)
    for s, xy, anc, a in spots:
        text(d, xy, s, lab, INK, anc)
        arrow(d, *a, color=INK)
    text(d, (400, 752), "*1 pillowcase on Twin/Twin XL", font('Outfit.ttf', 22, 400), INK, 'mm')
    im.convert('RGB').save(os.path.join(OUT, dst), quality=88)


os.makedirs(OUT, exist_ok=True)
# Solid: pillowcases 205-390, flat sheet 310-500, fitted sheet 445-625 (x 80-720).
included('incl-solid.png', 'bamboo-info-included-solid.jpg', [
    ("2x Pillowcases*", (760, 215), 'rm', ((665, 237), (690, 255), (600, 268))),
    ("1x Flat Sheet", (40, 255), 'lm', ((95, 278), (60, 330), (110, 380))),
    ("1x Fitted Sheet", (40, 690), 'lm', ((120, 665), (110, 600), (170, 560))),
])
# Stripes: pillowcases 210-430 (x 130-665), flat sheet 340-520, fitted sheet 430-625.
included('incl-stripes.png', 'bamboo-info-included-stripes.jpg', [
    ("2x Pillowcases*", (760, 215), 'rm', ((665, 237), (705, 260), (640, 280))),
    ("1x Flat Sheet", (40, 255), 'lm', ((90, 278), (50, 330), (100, 390))),
    ("1x Fitted Sheet", (40, 690), 'lm', ((120, 665), (110, 600), (150, 560))),
])

# Features: bed photo. White pills, ink arrows.
im = Image.open(os.path.join(BASE, 'features-bed.png')).convert('RGB')
d = ImageDraw.Draw(im)
text(d, (40, 190), "Anatomy of a", font('Fraunces.ttf', 46, 400), INK, 'ls')
text(d, (40, 242), "Cooler Bed", font('Fraunces.ttf', 46, 400), INK, 'ls')
lab = font('Outfit.ttf', 24, 500)
W = (255, 255, 255)
for s, xy, anc, a in [
    ("Cool-Touch Pillowcases", (560, 150), 'mm', ((600, 172), (640, 200), (615, 238))),
    ("Silky 400TC Bamboo Sateen", (195, 305), 'mm', ((175, 328), (140, 370), (190, 435))),
    ("Light, Breathable Drape", (585, 660), 'mm', ((660, 638), (720, 590), (700, 510))),
    ("17.7\" Deep Pocket Walls", (190, 735), 'mm', ((300, 712), (360, 690), (388, 630))),
]:
    text(d, xy, s, lab, INK, anc, pill=W)
    arrow(d, *a, color=INK)
im.save(os.path.join(OUT, 'bamboo-info-features.jpg'), quality=88)
print('done')
