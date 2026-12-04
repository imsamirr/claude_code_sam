"""Spanish end card: the original card's last frame with the English text painted out and StefanBrain's Spanish drawn in the same places.
    python edit/endcard.py -> build/endcard_es.png"""
import os, sys, math
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__)); from rows import END_CARD
F = lambda n, s: ImageFont.truetype(f"edit/fonts/{n}.ttf", s)
im = cv2.imread("build/look/endcard_src.png")
def wipe(x0, y0, x1, y1, mask_fn, grow=9):
    roi = im[y0:y1, x0:x1]; m = mask_fn(roi).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((grow, grow), np.uint8)); im[y0:y1, x0:x1] = cv2.inpaint(roi, m, 7, cv2.INPAINT_TELEA)
    blur = cv2.GaussianBlur(im[y0:y1, x0:x1], (0, 0), 6); mm = cv2.GaussianBlur(m, (0, 0), 5)[..., None] / 255.0
    im[y0:y1, x0:x1] = (im[y0:y1, x0:x1] * (1 - mm) + blur * mm).astype(np.uint8)
dark = lambda r: (r.astype(int).sum(2) < 430)                                   # navy text
blue = lambda r: (r[..., 0].astype(int) - r[..., 2] > 45) | (r.astype(int).sum(2) < 380)   # BGR: blue ink or dark
wipe(190, 380, 890, 603, dark)                    # headline
wipe(650, 720, 900, 925, blue, 11)                # FREE SHIPPING art
wipe(510, 1560, 930, 1635, blue)                  # DOCTOR-RECOMMENDED
pil = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(pil)
NAVY = (22, 27, 105)
def center(txt, cx, y, font, fill, stroke=0, sfill=None):
    b = d.textbbox((0, 0), txt, font=font, stroke_width=stroke); d.text((cx - (b[2] + b[0]) / 2, y - b[1]), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=sfill); return b[3] - b[1]
# headline, two lines like the original
hl = END_CARD["headline"].split(); l1, l2 = " ".join(hl[:-1]), hl[-1]
f1 = F("BebasNeue-Regular", 118); 
while d.textlength(l1, font=f1) > 640: f1 = F("BebasNeue-Regular", f1.size - 2)
center(l1, 540, 392, f1, NAVY); center(l2, 540, 392 + f1.size * 0.80 + 8, F("BebasNeue-Regular", 132), NAVY)
# bar
d.rounded_rectangle((168, 608, 920, 720), 12, fill=NAVY)
fb = F("Montserrat-ExtraBold", 60)
while d.textlength(END_CARD["bar"], font=fb) > 710: fb = F("Montserrat-ExtraBold", fb.size - 1)
b = d.textbbox((0, 0), END_CARD["bar"], font=fb); d.text((544 - (b[2] + b[0]) / 2, 664 - (b[3] + b[1]) / 2), END_CARD["bar"], font=fb, fill="white")
# guarantee seal (covers the English one)
cx, cy, R = 312, 900, 156
seal = Image.new("RGBA", (2 * R + 8, 2 * R + 8), (0, 0, 0, 0)); sd = ImageDraw.Draw(seal); c = R + 4
for i in range(R, 0, -1):
    t = i / R; g = (int(246 - 70 * abs(math.sin(t * 5))), int(196 - 60 * abs(math.sin(t * 5))), int(70 - 30 * abs(math.sin(t * 5))))
    sd.ellipse((c - i, c - i, c + i, c + i), fill=g if t > 0.74 else (18, 18, 18))
sd.ellipse((c - R * 0.74, c - R * 0.74, c + R * 0.74, c + R * 0.74), outline=(246, 200, 80), width=4)
lines = END_CARD["badges"][0].split("\n"); sizes = [34, 30, 46]; y = c - 78
for ln, s in zip(lines, sizes):
    f = F("Montserrat-ExtraBold", s)
    while sd.textlength(ln, font=f) > R * 1.34: f = F("Montserrat-ExtraBold", f.size - 1)
    bb = sd.textbbox((0, 0), ln, font=f); sd.text((c - (bb[2] + bb[0]) / 2, y - bb[1]), ln, font=f, fill=(255, 255, 255) if s < 46 else (250, 205, 90)); y += bb[3] - bb[1] + 14
pil.paste(seal, (cx - c, cy - c), seal)
# free shipping
BLUE = (28, 104, 190)
y = 752
for ln, s in zip(END_CARD["badges"][1].split("\n"), (84, 92)):
    y += center(ln, 776, y, F("BebasNeue-Regular", s), BLUE, 5, "white") + 2
# doctor-recommended
lines = END_CARD["badges"][2].split("\n"); y = 1566
for ln in lines: y += center(ln, 718, y, F("BebasNeue-Regular", 50), (24, 78, 160)) + 8
pil.save("build/endcard_es.png"); pil.resize((540, 960)).save("build/look/endcard_es.jpg", quality=90)
