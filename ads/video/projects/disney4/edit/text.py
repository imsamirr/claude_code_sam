"""DISNEY4 on-screen text, house style (COM451 study): white lowercase outlined captions, the presenter-hook headline box, lower third, offer sticker + ribbon, end card.
All text sits inside the 4:5 safe area (y 285-1635 at 1080x1920).  python edit/text.py -> build/sheets/text_test.jpg"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920; SAFE = (285, 1635)
FD = "/home/user/claude_code_sam/ads/video/fonts/"
def F(s, w="Montserrat-800"): return ImageFont.truetype(FD + w + ".ttf", s)
def DJ(s): return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", s)
RED, BLUE, NAVY = (226, 22, 34), (64, 150, 255), (22, 36, 92)
_cache = {}
def caption(lines, cy, colors=None, size=74):
    """lines: list of strings (max 2); colors: {word_lower: rgb}. Returns (rgba np.float32, x0, y0)."""
    key = (tuple(lines), cy, size, tuple(sorted((colors or {}).items())))
    if key in _cache: return _cache[key]
    f = DJ(size)
    while max(ImageDraw.Draw(Image.new("L", (1, 1))).textlength(l, font=f) for l in lines) > W * 0.80: f = DJ(f.size - 2)
    lh = int(f.size * 1.18); hh = lh * len(lines) + 40; im = Image.new("RGBA", (W, hh), (0, 0, 0, 0)); sh = Image.new("RGBA", (W, hh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); ds = ImageDraw.Draw(sh); y = 20
    for l in lines:
        tw = d.textlength(l, font=f); x = (W - tw) / 2
        ds.text((x + 3, y + 5), l, font=f, fill=(0, 0, 0, 150), stroke_width=7, stroke_fill=(0, 0, 0, 150))
        for wd in l.split(" "):
            col = (colors or {}).get(wd.lower().strip(".,?!"), (255, 255, 255))
            d.text((x, y), wd, font=f, fill=col + (255,), stroke_width=6, stroke_fill=(0, 0, 0, 255)); x += d.textlength(wd + " ", font=f)
        y += lh
    im = Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)), im)
    y0 = int(cy - hh / 2); y0 = max(SAFE[0] - 14, min(SAFE[1] + 14 - hh, y0))
    _cache[key] = (np.asarray(im, np.float32), 0, y0); return _cache[key]
def headline(lines, red, top=250, bottom=522, width=900):
    """white rounded box, black caps, `red` = index of the red line. The box also covers the source's old top label (y 255-480)."""
    im = Image.new("RGBA", (W, bottom - top + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = F(70, "Montserrat-900")
    while max(d.textlength(l, font=f) for l in lines) > width - 70: f = F(f.size - 2, "Montserrat-900")
    x0 = (W - width) // 2; sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x0 + 2, 6, x0 + width + 2, bottom - top + 6), 30, fill=(0, 0, 0, 70))
    im = Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), im); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, 0, x0 + width, bottom - top), 30, fill=(255, 255, 255, 255))
    lh = int(f.size * 1.12); ty = SAFE[0] - top + ((bottom - SAFE[0]) - lh * len(lines)) / 2 - 4      # text block centred in the part of the box inside the safe area
    for i, l in enumerate(lines):
        b = d.textbbox((0, 0), l, font=f); d.text(((W - (b[2] + b[0])) / 2, ty + i * lh), l, font=f, fill=RED + (255,) if i == red else (12, 12, 12, 255))
    return np.asarray(im, np.float32), 0, top
def lower_third(name, cred, x=40, y=1500, prog=1.0):
    """name on white, credential on a blue bar; `prog` 0..1 types the letters on."""
    f1, f2 = F(46, "Montserrat-800"), F(30, "Montserrat-800")
    n = max(1, int(round(len(name) * min(1, prog * 2)))); c = max(0, int(round(len(cred) * max(0, min(1, prog * 2 - 0.6)))))
    d0 = ImageDraw.Draw(Image.new("L", (1, 1))); w1 = int(d0.textlength(name, font=f1)) + 48; w2 = int(d0.textlength(cred, font=f2)) + 48
    im = Image.new("RGBA", (max(w1, w2) + 10, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w1, 68), 10, fill=(255, 255, 255, 250)); d.text((24, 8), name[:n], font=f1, fill=(12, 12, 12, 255))
    d.rounded_rectangle((0, 72, w2, 122), 10, fill=NAVY + (250,)); d.text((24, 80), cred[:c], font=f2, fill=(255, 255, 255, 255))
    return np.asarray(im, np.float32), x, y
def sticker(l1, l2):
    S = 640; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    import math
    pts = []
    for i in range(48):
        r = S / 2 - 6 if i % 2 == 0 else S / 2 - 34; a = math.pi * 2 * i / 48; pts.append((S / 2 + r * math.cos(a), S / 2 + r * math.sin(a)))
    d.polygon(pts, fill=RED + (255,)); d.ellipse((52, 52, S - 52, S - 52), outline=(255, 255, 255, 255), width=6)
    f1 = F(60, "Montserrat-900"); f2 = F(150, "BebasNeue-400")
    parts = l2.split(" "); big = " ".join(parts[-2:]); small = " ".join(parts[:-2])
    def c(t, y, f, fill=(255, 255, 255, 255)):
        b = d.textbbox((0, 0), t, font=f); d.text(((S - (b[2] + b[0])) / 2, y - b[1]), t, font=f, fill=fill); return b[3] - b[1]
    while d.textlength(l1, font=f1) > S - 190: f1 = F(f1.size - 2, "Montserrat-900")
    y = 150; y += c(l1, y, f1) + 26
    if small: y += c(small, y, F(54, "Montserrat-900")) + 12
    c(big, y, f2)
    return np.asarray(im, np.float32)
def ribbon(t):
    f = F(44, "Montserrat-900"); d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    while d0.textlength(t, font=f) > 880: f = F(f.size - 2, "Montserrat-900")
    w = int(d0.textlength(t, font=f)) + 90; im = Image.new("RGBA", (w, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(0, 0), (w, 0), (w - 26, 48), (w, 96), (0, 96), (26, 48)], fill=(255, 205, 40, 255)); b = d.textbbox((0, 0), t, font=f)
    d.text(((w - (b[2] + b[0])) / 2, 48 - (b[3] + b[1]) / 2), t, font=f, fill=(12, 12, 12, 255)); return np.asarray(im, np.float32)
def endcard(head, bar, badges):
    """offer card for the last scenes: headline, offer bar, three badges; transparent so the b-roll stays visible above and below. Returns rgba, x0, y0."""
    top, bot = 330, 1300; im = Image.new("RGBA", (W, bot - top), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def c(t, y, f, fill, stroke=0):
        b = d.textbbox((0, 0), t, font=f, stroke_width=stroke); d.text(((W - (b[2] + b[0])) / 2, y - b[1]), t, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0, 255)); return b[3] - b[1]
    y = 0
    for l in head:
        f = F(118, "BebasNeue-400")
        while d.textlength(l, font=f) > 960: f = F(f.size - 2, "BebasNeue-400")
        y += c(l, y, f, (255, 255, 255, 255), 5) + 22
    y += 30; fb = F(50, "Montserrat-900")
    while d.textlength(bar, font=fb) > 900: fb = F(fb.size - 1, "Montserrat-900")
    d.rounded_rectangle((50, y, W - 50, y + 124), 24, fill=RED + (255,)); b = d.textbbox((0, 0), bar, font=fb); d.text(((W - (b[2] + b[0])) / 2, y + 62 - (b[3] + b[1]) / 2), bar, font=fb, fill=(255, 255, 255, 255)); y += 124 + 50
    R = 150
    for cx, txt in zip((200, 540, 880), badges):
        cy = y + R; d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(255, 255, 255, 250)); d.ellipse((cx - R + 12, cy - R + 12, cx + R - 12, cy + R - 12), outline=NAVY + (255,), width=5)
        ls = txt.split("\n"); f = F(38, "Montserrat-900")
        while max(d.textlength(l, font=f) for l in ls) > 2 * R - 54: f = F(f.size - 1, "Montserrat-900")
        lh = f.size + 8; yy = cy - lh * len(ls) / 2
        for l in ls:
            bb = d.textbbox((0, 0), l, font=f); d.text((cx - (bb[2] + bb[0]) / 2, yy), l, font=f, fill=NAVY + (255,)); yy += lh
    return np.asarray(im, np.float32), 0, top
def arrow_down(size=1.0):
    im = Image.new("RGBA", (220, 260), (0, 0, 0, 0)); pts = [(80, 10), (140, 10), (140, 130), (200, 130), (110, 245), (20, 130), (80, 130)]
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).polygon([(x + 4, y + 6) for x, y in pts], fill=(0, 0, 0, 140))
    im = Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)), im); ImageDraw.Draw(im).polygon(pts, fill=RED + (255,), outline=(255, 255, 255, 255), width=6)
    if size != 1.0: im = im.resize((int(220 * size), int(260 * size)), Image.LANCZOS)
    return np.asarray(im, np.float32)
def xmark(s=360):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for a, b in (((30, 30), (s - 30, s - 30)), ((s - 30, 30), (30, s - 30))): d.line([a, b], fill=(255, 255, 255, 255), width=64)
    for a, b in (((30, 30), (s - 30, s - 30)), ((s - 30, 30), (30, s - 30))): d.line([a, b], fill=RED + (255,), width=44)
    return np.asarray(im, np.float32)
def tick(s=300):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); pts = [(30, s * .55), (s * .40, s - 40), (s - 30, 40)]
    d.line(pts, fill=(255, 255, 255, 255), width=64, joint="curve"); d.line(pts, fill=(30, 170, 70, 255), width=44, joint="curve"); return np.asarray(im, np.float32)
def blit(fr, ov, x, y, alpha=1.0):
    h, w = ov.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    o = ov[y0 - y:y1 - y, x0 - x:x1 - x]; a = o[..., 3:4] / 255.0 * alpha
    fr[y0:y1, x0:x1] = (o[..., :3] * a + fr[y0:y1, x0:x1] * (1 - a)).astype(np.uint8)
if __name__ == "__main__":
    fr = np.full((H, W, 3), 90, np.uint8); fr[960:] = 60
    blit(fr, *headline(["FOOT PAIN", "THROUGH YOUR", "DISNEY TRIP"], 0)); blit(fr, *lower_third("Dr. Evans, DPM", "PODIATRIST PHYSICIAN"))
    blit(fr, *caption(["stop taking shoe advice", "from people"], 1385)); blit(fr, *caption(["from comfortwear"], 900, {"comfortwear": BLUE}))
    fr2 = np.full((H, W, 3), 30, np.uint8); blit(fr2, *endcard(["STILL WALKING STRONG", "AT THE FIREWORKS"], "HOLIDAY SALE: UP TO 60% OFF + FREE SHIPPING", ["30-DAY\nMONEY-BACK\nGUARANTEE", "HSA / FSA\nELIGIBLE", "PODIATRIST-\nRECOMMENDED"]))
    blit(fr2, arrow_down(), 430, 1340)
    fr3 = np.full((H, W, 3), 200, np.uint8); s = sticker("HOLIDAY SALE", "UP TO 60% OFF"); blit(fr3, s, 220, 420); r = ribbon("FREE SHIPPING + HSA/FSA ELIGIBLE"); blit(fr3, r, (W - r.shape[1]) // 2, 1120)
    Image.fromarray(np.hstack([fr, fr2, fr3])).resize((1215, 720)).save("build/sheets/text_test.jpg", quality=88)
