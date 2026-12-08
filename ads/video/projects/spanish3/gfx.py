"""Graphics with text (titles, lower third, banners, comment bubble, stickers, end cards): the English is removed and the Spanish
(StefanBrain's words, stefanbrain/gfx_words.json) drawn in the same place, colour and type, on the original frames.
Method for a static graphic: a clean plate of its text area is made once (the text pixels inpainted on a reference frame); on every
frame of its window the text pixels (mask from the reference frame) take the clean plate, then the Spanish sprite is laid on top.
During a fade-in the English is removed in proportion to how far it has faded in, and the Spanish fades in by the same amount.
Specs per ad live in gfx_specs.py (measured from the originals)."""
import json, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 720, 1280, 30
FONTS = "/home/user/claude_code_sam/ads/video/fonts"
_f = {}
def font(n, s):
    if (n, s) not in _f: _f[(n, s)] = ImageFont.truetype(f"{FONTS}/{n}.ttf" if not n.startswith("/") else n, s)
    return _f[(n, s)]
def frame_at(k, f):
    import subprocess
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{f / FPS:.4f}", "-i", f"{k}/reference/ORIGINAL_EN.mp4", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(b[:W * H * 3], np.uint8).reshape(H, W, 3).copy()
def text_mask(img, rect, rule, dil=2):
    """mask of the text pixels inside rect (full-frame mask). rule: ('bright', thr) | ('dark', thr) | ('color', (r,g,b), tol) | ('notcolor', (r,g,b), tol)"""
    x0, y0, x1, y1 = rect; roi = img[y0:y1, x0:x1].astype(int); m = np.zeros((H, W), np.uint8)
    if rule[0] == "bright": r = roi.min(2) > rule[1]
    elif rule[0] == "dark": r = roi.max(2) < rule[1]
    elif rule[0] == "color": r = np.abs(roi - np.array(rule[1])).max(2) < rule[2]
    elif rule[0] == "notcolor": r = np.abs(roi - np.array(rule[1])).max(2) > rule[2]
    elif rule[0] == "all": r = np.ones(roi.shape[:2], bool)
    elif rule[0] == "bright_in":   # bright pixels lying inside a coloured shape (text on a band/ticket)
        col = (np.abs(roi - np.array(rule[2])).max(2) < rule[3]).astype(np.uint8)
        col = cv2.morphologyEx(col, cv2.MORPH_CLOSE, np.ones((rule[4], rule[4]), np.uint8))
        r = (roi.min(2) > rule[1]) & (col > 0)
    elif rule[0] == "redband":     # the bright red of the SALE bands, not the burgundy shoe (r < 185)
        r = (roi[..., 0] > 185) & (roi[..., 0] - roi[..., 1] > 90) & (roi[..., 0] - roi[..., 2] > 90)
    elif rule[0] == "circle":
        yy, xx = np.mgrid[y0:y1, x0:x1]; r = (xx - rule[1]) ** 2 + (yy - rule[2]) ** 2 <= rule[3] ** 2
    m[y0:y1, x0:x1] = r.astype(np.uint8)
    if dil: m = cv2.dilate(m, np.ones((3, 3), np.uint8), iterations=dil)
    return m
class Patch:
    """one graphic: window [f0, f1), text mask + clean plate from reference frame fref, a Spanish RGBA sprite, optional fade-in frames"""
    def __init__(self, k, name, f0, f1, fref, masks, draw, fill=None, fade=None, radius=5):
        self.name, self.f0, self.f1, self.fade = name, f0, f1, fade
        ref = frame_at(k, fref); m = np.zeros((H, W), np.uint8)
        for rect, rule, dil in masks: m |= text_mask(ref, rect, rule, dil)
        self.mask = m
        if fill is not None:
            self.plate = ref.copy(); self.plate[m > 0] = fill
        else:
            self.plate = cv2.inpaint(ref, m, radius, cv2.INPAINT_TELEA)
        self.ref = ref
        spr = Image.new("RGBA", (W, H), (0, 0, 0, 0)); draw(ImageDraw.Draw(spr), spr)
        a = np.array(spr).astype(np.float32); ys, xs = np.where((a[..., 3] > 0) | (m > 0))
        self.bb = (ys.min(), ys.max() + 1, xs.min(), xs.max() + 1) if len(ys) else (0, 1, 0, 1)
        y0, y1, x0, x1 = self.bb
        self.spr = a[y0:y1, x0:x1]; self.m = (m[y0:y1, x0:x1] > 0)[..., None]
        self.full_contrast = np.abs(ref[y0:y1, x0:x1].astype(float) - self.plate[y0:y1, x0:x1])[self.m[..., 0]].mean() if self.m.any() else 1
        os.makedirs(f"{k}/build/gfx", exist_ok=True)
        Image.fromarray(self.apply(ref.copy(), fref)).save(f"{k}/build/gfx/{name}.png")
    def alpha(self, img):
        if not self.fade: return 1.0
        y0, y1, x0, x1 = self.bb
        c = np.abs(img[y0:y1, x0:x1].astype(float) - self.plate[y0:y1, x0:x1])[self.m[..., 0]].mean() if self.m.any() else 1
        return float(np.clip(c / max(self.full_contrast, 1e-3), 0, 1))
    def apply(self, img, f):
        y0, y1, x0, x1 = self.bb; roi = img[y0:y1, x0:x1].astype(np.float32); pl = self.plate[y0:y1, x0:x1].astype(np.float32)
        a = self.alpha(img) if self.fade and self.fade[0] <= f < self.fade[1] else 1.0
        if a >= 0.999: roi = np.where(self.m, pl, roi)
        else:
            # remove the faded-in share of the English: frame = bg + a*(text - plate) -> bg ~ frame - a*(ref - plate)
            rf = self.ref[y0:y1, x0:x1].astype(np.float32)
            roi = np.where(self.m, np.clip(roi - a * (rf - pl), 0, 255), roi)
        al = self.spr[..., 3:4] / 255.0 * a
        roi = roi * (1 - al) + self.spr[..., :3] * al
        img[y0:y1, x0:x1] = np.clip(roi, 0, 255).astype(np.uint8)
        return img
def load(k):
    import gfx_specs
    return gfx_specs.build(k)
def apply(G, img, f, before_captions):
    for p in G:
        if p.f0 <= f < p.f1 and getattr(p, "before", False) == before_captions: img = p.apply(img, f)
    return img
def darkbox(k, e):
    return None
def darkbox_draw(img, e):
    return img
