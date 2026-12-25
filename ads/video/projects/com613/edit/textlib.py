"""Text drawn in the parent ad's own styles (measured from 807 HOOK03 at 1080x1920)."""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = "/home/user/claude_code_sam/ads/video/fonts/"
def font(w, size): return ImageFont.truetype(f"{F}Montserrat-{w}.ttf", size)
def width(text, f, tracking=0):
    return ImageDraw.Draw(Image.new("L", (1, 1))).textlength(text, font=f) + tracking * (len(text) - 1)
def fit(text, weight, target_w, tracking=0):
    s = 20
    while width(text, font(weight, s + 1), tracking) <= target_w: s += 1
    return s
CAP_W, CAP_SIZE, CAP_BASE = 600, 62, 1265          # caption: Montserrat 600, baseline y (set by measure())
def draw_caption(frame, text, cx=540, base=None, size=None):
    """White caption with the parent's hard black drop shadow + thin outline. frame = BGR uint8, edited in place."""
    size = size or CAP_SIZE; base = base or CAP_BASE; f = font(CAP_W, size)
    im = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(im)
    x = cx - width(text, f) / 2
    for dx, dy in ((5, 5), (4, 4), (3, 3)): d.text((x + dx, base + dy), text, font=f, fill=(0, 0, 0), anchor="ls", stroke_width=3, stroke_fill=(0, 0, 0))
    d.text((x, base), text, font=f, fill=(255, 255, 255), anchor="ls", stroke_width=2, stroke_fill=(0, 0, 0))
    d.text((x, base), text, font=f, fill=(255, 255, 255), anchor="ls")
    frame[:] = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
def erase_caption(frame, y0=1185, y1=1310):
    """Remove the burned white caption (glyphs + shadow) in the band by inpainting its strokes only."""
    band = frame[y0:y1]; white = (band.min(2) > 215).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(white, 8)
    keep = np.zeros_like(white)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_HEIGHT] <= 80 and st[i, cv2.CC_STAT_WIDTH] <= 120: keep[lab == i] = 1   # glyph-sized blobs only
    m = cv2.dilate(keep, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    sh = cv2.dilate(keep, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
    for k in (4, 8, 12): m = np.maximum(m, np.roll(np.roll(sh, k, 0), k, 1))                          # the drop shadow runs down-right
    frame[y0:y1] = cv2.inpaint(band, m * 255, 7, cv2.INPAINT_TELEA)
def box_text(frame, lines, size, weight=700, top=180, cx=540, pad=(18, 10), gap=8, radius=10, emoji=None):
    """Black bold text on white rounded boxes, one box per line (the parent's opening-super style). Returns the box list."""
    f = font(weight, size); im = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(im)
    asc, desc = f.getmetrics(); lh = int(size * 1.02); y = top; boxes = []
    for ln in lines:
        w = width(ln, f); x0 = cx - w / 2 - pad[0]; b = (x0, y, x0 + w + 2 * pad[0], y + lh + 2 * pad[1])
        d.rounded_rectangle(b, radius, fill=(255, 255, 255)); boxes.append(tuple(int(v) for v in b))
        d.text((cx - w / 2, y + pad[1] + lh / 2), ln, font=f, fill=(0, 0, 0), anchor="lm")
        y += lh + 2 * pad[1] + gap - 2 * pad[1] + pad[1]
    frame[:] = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR); return boxes
