"""COM581 end card: COM494's card (../com494/edit/endcard.py: same layout, faces, sizes, product photo, three round badges) with the
evergreen offer in Spanish. Words: StefanBrain run 1 (stefanbrain/run1_review_and_graphics.md) from Mica's list ("HASTA 40% OFF, MENOS DE
$60, ENVÍO GRATIS, GARANTÍA DE 30 DÍAS"). The brief: "Remove any on-screen text or graphic that says Christmas or holidays", so the snow
dots are gone and the green of the Christmas pairing is the card's own navy. -> build/endcard.png"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920; D = os.path.dirname(os.path.abspath(__file__)); F = lambda n, s: ImageFont.truetype(f"{D}/fonts/{n}.ttf", s)
END_CARD = {"headline": ["HASTA 40% OFF", "DISPONIBLE HOY"], "bar": "MENOS DE $60 EL PAR", "badges": ["GARANTÍA\nDE 30 DÍAS", "ENVÍO\nGRATIS", "HSA / FSA\nELEGIBLE"]}
RED, NAVY, GOLD = (196, 22, 34), (22, 27, 80), (214, 166, 60)
im = Image.new("RGB", (W, H), (250, 248, 244)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, W, 26), fill=RED); d.rectangle((0, 26, W, 40), fill=NAVY); d.rectangle((0, H - 40, W, H - 26), fill=NAVY); d.rectangle((0, H - 26, W, H), fill=RED)
def center(txt, y, font, fill, cx=W / 2):
    b = d.textbbox((0, 0), txt, font=font); d.text((cx - (b[2] + b[0]) / 2, y - b[1]), txt, font=font, fill=fill); return b[3] - b[1]
center("Comfortwear", 150, F("Montserrat-SemiBold", 54), NAVY)
y = 270; y += center(END_CARD["headline"][0], y, F("BebasNeue-Regular", 190), RED) + 26
y += center(END_CARD["headline"][1], y, F("BebasNeue-Regular", 104), NAVY) + 44
fb = F("Montserrat-ExtraBold", 58)
while d.textlength(END_CARD["bar"], font=fb) > 860: fb = F("Montserrat-ExtraBold", fb.size - 1)
d.rounded_rectangle((70, y, W - 70, y + 124), 22, fill=RED); b = d.textbbox((0, 0), END_CARD["bar"], font=fb); d.text((W / 2 - (b[2] + b[0]) / 2, y + 62 - (b[3] + b[1]) / 2), END_CARD["bar"], font=fb, fill="white"); y += 124
shoe = Image.open(f"{D}/../../../../brands/comfortwear/reference/shoe_black_purple.png").convert("RGB")
a = np.asarray(shoe).astype(int); bg = a[4, 4]; dist = np.abs(a - bg).sum(2); ys, xs = np.where(dist > 40); shoe = shoe.crop((xs.min() - 10, ys.min() - 10, xs.max() + 10, ys.max() + 10))
m = Image.fromarray((np.clip((np.abs(np.asarray(shoe).astype(int) - bg).sum(2) - 14) * 8, 0, 255)).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))
sw = 800; sh = int(shoe.height * sw / shoe.width); shoe = shoe.resize((sw, sh), Image.LANCZOS); m = m.resize((sw, sh), Image.LANCZOS)
sy = y + 70; shd = Image.new("L", (W, H), 0); ImageDraw.Draw(shd).ellipse((190, sy + sh - 60, 890, sy + sh + 30), fill=110); im.paste((120, 120, 130), (0, 0), shd.filter(ImageFilter.GaussianBlur(26)))
im.paste(shoe, ((W - sw) // 2, sy), m); d = ImageDraw.Draw(im)
by = max(sy + sh + 90, 1430); cxs = [200, 540, 880]; R = 150
for cx, txt, col in zip(cxs, END_CARD["badges"], (GOLD, RED, NAVY)):
    cy = by + R; d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=col); d.ellipse((cx - R + 12, cy - R + 12, cx + R - 12, cy + R - 12), outline="white", width=4)
    lines = txt.split("\n"); f = F("Montserrat-ExtraBold", 40)
    while max(d.textlength(l, font=f) for l in lines) > 2 * R - 56: f = F("Montserrat-ExtraBold", f.size - 1)
    lh = f.size + 10; yy = cy - lh * len(lines) / 2
    for l in lines:
        bb = d.textbbox((0, 0), l, font=f); d.text((cx - (bb[2] + bb[0]) / 2, yy + (lh - f.size) / 2 - 2), l, font=f, fill="white" if col != GOLD else NAVY); yy += lh
im.save("build/endcard.png")
