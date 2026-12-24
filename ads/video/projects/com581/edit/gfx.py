"""Text and graphics, drawn with COM494's own renderer settings (../com494/edit/build.py: Montserrat Bold 76 px, white rounded box
hugging each line, 24/12 px padding, radius 20) so the Spanish sits in the original's look. Spanish captions are 1.2x (user on COM578,
2026-12-22: "Can you make the text captions bit bigger"): 90 px. Supers, lower third, sticker and end card keep the original size."""
import os, re
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1920; FS0 = 76; FS = 90
D = os.path.dirname(os.path.abspath(__file__)); _font = {}
def font(n, s):
    if (n, s) not in _font: _font[(n, s)] = ImageFont.truetype(f"{D}/fonts/{n}.ttf", s)
    return _font[(n, s)]
_md = ImageDraw.Draw(Image.new("RGB", (8, 8)))
def tl(t, f): return _md.textlength(t, font=f)
def wrap(text, f, maxw=930):
    if tl(text, f) <= maxw or " " not in text: return [text]
    ws = text.split(); best = None
    for i in range(1, len(ws)):
        a, b = " ".join(ws[:i]), " ".join(ws[i:]); sc = abs(tl(a, f) - tl(b, f))
        if best is None or sc < best[0]: best = (sc, [a, b])
    return best[1]
def en_label(text, cy=1400, cx=540):
    """the rectangle COM494 drew for an English caption without a cover box (union of its line boxes)"""
    f = font("Montserrat-Bold", FS0); lines = wrap(text, f); lh = int(FS0 * 1.22); y0 = cy - lh * len(lines) / 2; tw = max(tl(l, f) for l in lines)
    return [int(cx - tw / 2 - 24), int(y0 - 12), int(cx + tw / 2 + 24) + 1, int(y0 + lh * len(lines) + 12) + 1]
def cap_lines(text, fs=FS, maxw=960, force2=False):
    f = font("Montserrat-Bold", fs); lines = wrap(text, f, 900 if not force2 else 0)
    return lines, f
def fits(text, fs=FS, maxw=960):
    lines, f = cap_lines(text, fs); return max(tl(l, f) for l in lines) <= maxw
def draw_label(img, lines, cx, cy, fs=FS, cover=None, pad=(24, 12), rad=20):
    """white rounded box hugging each line + black text; `cover` = rectangles of the English label underneath, filled white first"""
    f = font("Montserrat-Bold", fs); lh = int(fs * 1.22); d = ImageDraw.Draw(img); n = len(lines); y0 = cy - lh * n / 2
    for c in cover or []: d.rounded_rectangle((max(0, c[0]), c[1], min(W, c[2]), c[3]), 18, fill=(255, 255, 255))
    for i, l in enumerate(lines):
        tw = tl(l, f); y = y0 + i * lh; d.rounded_rectangle((cx - tw / 2 - pad[0], y - pad[1], cx + tw / 2 + pad[0], y + lh + pad[1]), rad, fill=(255, 255, 255))
    for i, l in enumerate(lines):
        y = y0 + i * lh; b = d.textbbox((0, 0), l, font=f); d.text((cx - (b[2] + b[0]) / 2, y + (lh - fs) / 2 - 2), l, font=f, fill=(0, 0, 0))
LOWER_THIRD = ("Dr. Brown, DPM", "DOCTOR EN PODOLOGÍA"); LOWER_THIRD_EN = "PODIATRIST PHYSICIAN"
def lower_third_bar(img):
    """the name line is the original's own pixels; only the blue bar is redrawn (same place, colour, face and size), at least as wide as the English bar"""
    d = ImageDraw.Draw(img); f2 = font("Montserrat-ExtraBold", 50)
    w_en = tl(LOWER_THIRD_EN, f2) + 40; w_es = tl(LOWER_THIRD[1], f2) + 40; wbar = max(w_en, w_es)
    d.rectangle((26, 1158, 28 + wbar + 2, 1236), fill=(22, 105, 185)); d.text((48, 1168), LOWER_THIRD[1], font=f2, fill=(255, 255, 255))
STICKER = ("HASTA", "40% OFF"); RIBBON = "ENVÍO GRATIS"
def sticker(img, ribbon=True):
    ov = Image.new("RGBA", (W, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); f1 = font("Montserrat-Black", 110); f2 = font("Montserrat-Black", 186)
    for txt, f, y in ((STICKER[0], f1, 60), (STICKER[1], f2, 210)):
        b = d.textbbox((0, 0), txt, font=f, stroke_width=14); d.text((W / 2 - (b[2] + b[0]) / 2, y - b[1] + 14), txt, font=f, fill=(0, 0, 0, 255), stroke_width=14, stroke_fill=(255, 255, 255, 255))
    if ribbon:
        rb = Image.new("RGBA", (520, 84), (214, 24, 32, 255)); rd = ImageDraw.Draw(rb); f3 = font("Montserrat-ExtraBold", 50)
        b = rd.textbbox((0, 0), RIBBON, font=f3); rd.text((260 - (b[2] + b[0]) / 2, 42 - (b[3] + b[1]) / 2), RIBBON, font=f3, fill="white"); rb = rb.rotate(-38, expand=True, resample=Image.BICUBIC)
        ov.paste(rb, (W - rb.width + 60, -40), rb)
    img.paste(ov, (0, 520), ov)
def clean(t): return re.sub(r"[.,;:]+$", "", t)
if __name__ == "__main__":
    f2 = font("Montserrat-ExtraBold", 50); print("bar en", tl(LOWER_THIRD_EN, f2), "es", tl(LOWER_THIRD[1], f2)); print(en_label("for a jog"), en_label("We tested the most popular"))
