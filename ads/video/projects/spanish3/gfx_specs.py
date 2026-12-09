"""Graphic specs per ad (measured on the originals; positions in 720x1280 pixels, frames at 30 fps). Words: stefanbrain/gfx_words.json.
Three kinds of patch:
  Patch      static graphic: clean plate made once, English removed with the plate, Spanish sprite on top (gfx.py); fade-ins handled.
  DynPatch   graphic that types on, slides or zooms: the English text mask is found on each frame inside a rect; the Spanish sprite
             follows the mask (offset = mask box vs reference box; scale = mask width vs reference width) and, for a type-on, is
             revealed only as far as the English has been.
  Ribbon     the scrolling 'SALE' bands of the end cards: the letters inside the band are filled with the band colour on each
             frame and the Spanish word is laid along the band, clipped to the band (so shoes in front stay in front)."""
import json, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import gfx
from gfx import W, H, font, frame_at, text_mask, Patch
WORDS = json.load(open("stefanbrain/gfx_words.json"))
LIB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
def fit(txt, fn, s, maxw):
    while font(fn, s).getlength(txt) > maxw and s > 6: s -= 1
    return s
def rot_text(img, txt, fn, s, fill, center, angle, stroke=0, stroke_fill=None, anchor="mm"):
    """draw text rotated by angle (degrees, counter-clockwise positive like PIL) centred at center onto RGBA img"""
    f = font(fn, s); w = int(f.getlength(txt)) + 4 * stroke + 20; h = int(s * 1.6) + 4 * stroke + 20
    t = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(t).text((w / 2, h / 2), txt, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=stroke_fill)
    t = t.rotate(angle, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(t, (int(center[0] - t.width / 2), int(center[1] - t.height / 2)))
def arc_text(img, txt, fn, s, fill, c, r, a_mid, top=True):
    """characters along a circle (top arc reads left-to-right clockwise, bottom arc left-to-right counter-clockwise)"""
    f = font(fn, s); ws = [f.getlength(ch) for ch in txt]; tot = sum(ws) * 1.08
    ang = tot / r  # radians spanned
    a = math.radians(a_mid) - (ang / 2 if top else -ang / 2)
    for ch, w in zip(txt, ws):
        step = w * 1.08 / r; am = a + (step / 2 if top else -step / 2)
        x = c[0] + r * math.cos(am); y = c[1] + r * math.sin(am)
        rot = -math.degrees(am) - 90 if top else -math.degrees(am) + 90
        rot_text(img, ch, fn, s, fill, (x, y), rot)
        a += step if top else -step
class DynPatch:
    def __init__(self, k, name, f0, f1, fref, rect, rule, draw, erase="inpaint", reveal=False, track=False, dil=2, before=False):
        self.name, self.f0, self.f1, self.rect, self.rule, self.erase, self.reveal, self.track, self.dil, self.before = name, f0, f1, rect, rule, erase, reveal, track, dil, before
        ref = frame_at(k, fref); m = text_mask(ref, rect, rule, 0); ys, xs = np.where(m > 0)
        self.rb = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
        spr = Image.new("RGBA", (W, H), (0, 0, 0, 0)); draw(ImageDraw.Draw(spr), spr); self.spr = np.array(spr).astype(np.float32)
        import os; os.makedirs(f"{k}/build/gfx", exist_ok=True)
        Image.fromarray(self.apply(ref.copy(), fref)).save(f"{k}/build/gfx/{name}.png")
    def apply(self, img, f):
        m0 = text_mask(img, self.rect, self.rule, 0)
        if m0.sum() < 15: return img
        ys, xs = np.where(m0 > 0); bb = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
        m = cv2.dilate(m0, np.ones((3, 3), np.uint8), iterations=self.dil) if self.dil else m0
        rx0, ry0, rx1, ry1 = self.rect; keep = np.zeros_like(m); keep[max(0, ry0 - 4):ry1 + 4, max(0, rx0 - 4):rx1 + 4] = 1; m = m & keep   # never outside the graphic
        if self.erase == "inpaint":
            x0, y0, x1, y1 = self.rect; x0 = max(0, x0 - 8); y0 = max(0, y0 - 8); x1 = min(W, x1 + 8); y1 = min(H, y1 + 8)
            img[y0:y1, x0:x1] = cv2.inpaint(np.ascontiguousarray(img[y0:y1, x0:x1]), np.ascontiguousarray(m[y0:y1, x0:x1]), 3, cv2.INPAINT_TELEA)
        else:
            img[m > 0] = self.erase
        spr = self.spr
        if self.track:
            sc = (bb[2] - bb[0]) / max(1, self.rb[2] - self.rb[0])
            clipped = bb[0] <= self.rect[0] + 2 or bb[2] >= self.rect[2] - 2
            if clipped:   # sliding in from an edge: follow the edge that is not cut off
                M = np.float32([[1, 0, (bb[2] - self.rb[2]) if bb[0] <= self.rect[0] + 2 else (bb[0] - self.rb[0])], [0, 1, bb[1] - self.rb[1]]])
            elif abs(sc - 1) > 0.02 and (bb[2] - bb[0]) < (self.rb[2] - self.rb[0]) * 1.5:
                cx0, cy0 = (self.rb[0] + self.rb[2]) / 2, (self.rb[1] + self.rb[3]) / 2
                M = np.float32([[sc, 0, (bb[0] + bb[2]) / 2 - sc * cx0], [0, sc, (bb[1] + bb[3]) / 2 - sc * cy0]])
            else:
                M = np.float32([[1, 0, bb[0] - self.rb[0] if bb[0] > 0 else bb[2] - self.rb[2]], [0, 1, bb[1] - self.rb[1]]])
            spr = cv2.warpAffine(spr, M, (W, H))
        if self.reveal:
            spr = spr.copy(); spr[:, bb[2] + 3:] = 0
        al = spr[..., 3:4] / 255.0
        ys, xs = np.where(al[..., 0] > 0)
        if len(ys):
            y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
            r = img[y0:y1, x0:x1].astype(np.float32); a = al[y0:y1, x0:x1]
            img[y0:y1, x0:x1] = (r * (1 - a) + spr[y0:y1, x0:x1, :3] * a).astype(np.uint8)
        return img
class Ribbon:
    """band: polygon-free description: rect to search, band colour rule, letter rule, angle (deg, PIL ccw), word, font, size, fill,
    phase anchor (x, y) of a word centre at frame fref and velocity (px/frame) along x,y; spacing between word centres"""
    def __init__(self, name, f0, f1, rect, band_rule, letter_rule, band_fill, angle, word, fn, s, fill, anchor, vel, spacing, fref):
        self.name, self.f0, self.f1, self.before = name, f0, f1, False
        self.rect, self.band_rule, self.letter_rule, self.band_fill = rect, band_rule, letter_rule, band_fill
        self.angle, self.word, self.fn, self.s, self.fill, self.anchor, self.vel, self.spacing, self.fref = angle, word, fn, s, fill, anchor, vel, spacing, fref
    def apply(self, img, f):
        band = text_mask(img, self.rect, self.band_rule, 0)
        if band.sum() < 200: return img
        band = cv2.morphologyEx(band, cv2.MORPH_CLOSE, np.ones((35, 35), np.uint8))
        let = text_mask(img, self.rect, self.letter_rule, 0) & band
        let = cv2.dilate(let, np.ones((3, 3), np.uint8), iterations=2) & band
        img[let > 0] = self.band_fill
        spr = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ax = self.anchor[0] + self.vel[0] * (f - self.fref); ay = self.anchor[1] + self.vel[1] * (f - self.fref)
        th = math.radians(-self.angle)
        # follow the band where it is on this frame (it slides in during the intro): centre line fitted through the band pixels
        ys, xs = np.where(band > 0)
        if len(xs) > 500 and xs.max() - xs.min() > 150:
            b_, a_ = np.polyfit(xs, ys, 1); th = math.atan(b_); ay = a_ + b_ * ax
        ang = -math.degrees(th); dx, dy = math.cos(th) * self.spacing, math.sin(th) * self.spacing
        for i in range(-12, 13):
            cx, cy = ax + i * dx, ay + i * dy
            if -100 < cx < W + 100 and self.rect[1] - 80 < cy < self.rect[3] + 80:
                rot_text(spr, self.word, self.fn, self.s, self.fill, (cx, cy), ang)
        a = np.array(spr).astype(np.float32); al = a[..., 3:4] / 255.0 * (band[..., None] > 0)
        x0, y0, x1, y1 = self.rect
        r = img[y0:y1, x0:x1].astype(np.float32)
        img[y0:y1, x0:x1] = (r * (1 - al[y0:y1, x0:x1]) + a[y0:y1, x0:x1, :3] * al[y0:y1, x0:x1]).astype(np.uint8)
        return img
def smooth_plate(ref, m, sigma=14):
    """background under big letters on a soft textured card: normalised blur of the non-text pixels"""
    keep = (m == 0).astype(np.float32)
    num = cv2.GaussianBlur(ref.astype(np.float32) * keep[..., None], (0, 0), sigma); den = cv2.GaussianBlur(keep, (0, 0), sigma)[..., None]
    pl = num / np.maximum(den, 1e-3)
    return np.where(m[..., None] > 0, pl, ref).astype(np.uint8)
class PlatePatch(Patch):
    """Patch with a chosen plate builder: 'smooth' | 'inpaint' | rgb fill; masks may be ('bright_in', rect, colour, tol, thr)"""
    def __init__(self, k, name, f0, f1, fref, masks, draw, plate="inpaint", fade=None, before=False):
        self.before = before
        ref = frame_at(k, fref)
        fill = plate if isinstance(plate, tuple) else None
        self._plate_kind = plate
        super().__init__(k, name, f0, f1, fref, masks, draw, fill=fill, fade=None)
        if plate == "smooth":
            self.plate = smooth_plate(ref, self.mask)
            y0, y1, x0, x1 = self.bb
            self.full_contrast = np.abs(ref[y0:y1, x0:x1].astype(float) - self.plate[y0:y1, x0:x1])[self.m[..., 0]].mean() if self.m.any() else 1
            Image.fromarray(self.apply(ref.copy(), fref)).save(f"{k}/build/gfx/{name}.png")
def seal_ship(k, f0, f1, fref, c, dx, dy):
    P = []
    def R(x0, y0, x1, y1): return (x0 + dx, y0 + dy, x1 + dx, y1 + dy)
    # seal and free-shipping badge: redrawn whole (their letters sit on gradients that cannot be cleaned), same shape and colours
    def d_seal(dr, im):
        pts = []
        for i in range(72):
            a = 2 * math.pi * i / 72; r = 89 if i % 2 == 0 else 84
            pts.append((c[0] + r * math.cos(a), c[1] + r * math.sin(a)))
        dr.polygon(pts, fill=(196, 150, 48, 255))
        for r, col in ((80, (232, 196, 92, 255)), (74, (247, 226, 128, 255)), (60, (120, 90, 20, 255)), (57, (13, 89, 28, 255))):
            dr.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=col)
        for a in (180, 0):
            x = c[0] + 67 * math.cos(math.radians(a)); y = c[1] + 67 * math.sin(math.radians(a))
            dr.text((x, y), "★", font=font("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 12), fill=(13, 89, 28, 255), anchor="mm")
        for a in (-30, -150): 
            x = c[0] + 40 * math.cos(math.radians(a)); y = c[1] + 40 * math.sin(math.radians(a))
            dr.text((x, y), "★", font=font("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 9), fill=(247, 226, 128, 255), anchor="mm")
        dr.text((c[0], c[1] - 4), WORDS["seal_center"], font=font("Anton-400", fit(WORDS["seal_center"], "Anton-400", 30, 96)), fill=(255, 255, 255, 255), anchor="mm")
        dr.text((c[0], c[1] + 20), WORDS["seal_sub"], font=font("Montserrat-800", 10), fill=(255, 255, 255, 255), anchor="mm")
        ring = WORDS["seal_ring"].split(" DE ")
        arc_text(im, ring[0], "Montserrat-800", 13, (60, 40, 5, 255), c, 67, -90, top=True)
        arc_text(im, "DE " + ring[1], "Montserrat-800", 11, (60, 40, 5, 255), c, 67, 90, top=False)
    P.append(PlatePatch(k, "end_seal", f0, f1, fref, [((c[0] - 89, c[1] - 89, c[0] + 90, c[1] + 90), ("circle", c[0], c[1], 90), 0)], d_seal, plate="smooth"))
    sb = WORDS["shipping_badge"]
    def d_ship(dr, im):
        lab = Image.new("RGBA", (150, 64), (255, 255, 255, 255)); ImageDraw.Draw(lab).text((75, 33), sb[0], font=font("Anton-400", 50), fill=(10, 10, 10, 255), anchor="mm")
        lab = lab.rotate(8, resample=Image.BICUBIC, expand=True); im.alpha_composite(lab, (int(590 + dx - lab.width / 2), int(1137 + dy - lab.height / 2)))
        slab = Image.new("RGBA", (196, 74), (14, 14, 14, 255)); ds = ImageDraw.Draw(slab)
        ds.text((98, 29), sb[1], font=font("Anton-400", fit(sb[1], "Anton-400", 48, 180)), fill=(255, 255, 255, 255), anchor="mm")
        ds.text((98, 63), WORDS["shipping_badge_tiny"], font=font("Montserrat-800", fit(WORDS["shipping_badge_tiny"], "Montserrat-800", 13, 170)), fill=(255, 255, 255, 255), anchor="mm")
        slab = slab.rotate(8, resample=Image.BICUBIC, expand=True); im.alpha_composite(slab, (int(608 + dx - slab.width / 2), int(1203 + dy - slab.height / 2)))
    P.append(PlatePatch(k, "end_ship", f0, f1, fref, [(R(528, 1100, 652, 1172), ("dark", 90), 1), (R(512, 1160, 706, 1242), ("bright", 170), 1)], d_ship, plate="smooth"))
    return P
def christmas_endcard(k, f0, f1, fref, fade, dy=0, dx=0):
    """the shared 'CHRISTMAS SALE / 60% OFF / seal / free shipping' end card (COM454, Seniors); dx, dy = its offset in this ad"""
    P = []
    def R(x0, y0, x1, y1): return (x0 + dx, y0 + dy, x1 + dx, y1 + dy)
    hl = WORDS["endcard_headline_christmas"]
    def d_head1(dr, im):
        s1 = fit(hl[0], "Montserrat-900", 96, 440); dr.text((360 + dx, 250 + dy), hl[0], font=font("Montserrat-900", s1), fill=(12, 12, 12, 255), anchor="mm")
    def d_head2(dr, im):
        s2 = fit(hl[1], "Montserrat-900", 170, 540); dr.text((360 + dx, 380 + dy), hl[1], font=font("Montserrat-900", s2), fill=(222, 24, 32, 255), anchor="mm")
    P.append(PlatePatch(k, "end_head1", f0, f1, fref, [(R(135, 190, 605, 305), ("dark", 95), 2)], d_head1, plate="smooth", fade=None))
    P.append(PlatePatch(k, "end_head2", f0, f1, fref, [(R(95, 290, 640, 470), ("color", (225, 30, 35), 80), 2)], d_head2, plate="smooth", fade=None))
    def d_badge(dr, im):
        rot_text(im, WORDS["endcard_badge"], "Montserrat-800", fit(WORDS["endcard_badge"], "Montserrat-800", 66, 330), (255, 255, 255, 255), (358 + dx, 578 + dy), 6.1)
        rot_text(im, WORDS["endcard_badge_sub"], "Montserrat-800", fit(WORDS["endcard_badge_sub"], "Montserrat-800", 30, 262), (255, 255, 255, 255), (398 + dx, 633 + dy), 6.1)
    red_ticket = (208, 26, 24)
    P.append(PlatePatch(k, "end_badge", f0, f1, fref, [(R(185, 525, 525, 615), ("bright", 170), 2), (R(250, 600, 545, 670), ("bright", 170), 2)], d_badge, plate=red_ticket, fade=None))
    P += seal_ship(k, f0, f1, fref, (125 + dx, 1170 + dy), dx, dy)
    return P
class CardIntro:
    """the end card's intro (each piece fades and zooms in on its own): every card piece is found on each intro frame by template
    matching its English look (position and scale), its English pixels are inpainted, and its Spanish sprite is laid on with the
    same scale and the opacity the English has reached (contrast vs the inpainted frame)."""
    def __init__(self, k, f0, f1, fref, patches):
        self.f0, self.f1, self.before = f0, f1, False
        self.ref = frame_at(k, fref); self.P = [p for p in patches if hasattr(p, "spr") and hasattr(p, "bb") and hasattr(p, "m")]
        self.g = cv2.cvtColor(self.ref, cv2.COLOR_RGB2GRAY).astype(np.float32); self.log = {}
    def apply(self, img, f):
        G = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY).astype(np.float32); out = img.copy(); lg = []
        for p in self.P:
            y0, y1, x0, x1 = p.bb; T = self.g[y0:y1, x0:x1]; best = (-1, None); PAD = 220
            Gp = cv2.copyMakeBorder(G, PAD, PAD, PAD, PAD, cv2.BORDER_CONSTANT, value=float(np.median(G)))
            angles = (-40, -30, -20, -10, 0, 10, 20, 30, 40) if p.name in ("end_ship", "end_tag") else tuple(range(-180, 180, 12)) if p.name == "end_seal" else (0,)
            scales = (1.0,) if p.name in ("end_seal", "end_ship") else np.linspace(0.6, 1.6, 21)   # badges slide and turn in, they do not zoom
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            for ang in angles:
                for sc in scales:
                    t = cv2.resize(T, None, fx=sc, fy=sc)
                    if ang: t = cv2.warpAffine(t, cv2.getRotationMatrix2D((t.shape[1] / 2, t.shape[0] / 2), ang, 1.0), (t.shape[1], t.shape[0]), borderMode=cv2.BORDER_REPLICATE)
                    sw, sh = t.shape[1], t.shape[0]
                    X0 = int(cx - sw / 2 - 200 + PAD); Y0 = int(cy - sh / 2 - 140 + PAD); X1 = int(cx + sw / 2 + 200 + PAD); Y1 = int(cy + sh / 2 + 140 + PAD)
                    X0, Y0 = max(0, X0), max(0, Y0); A = Gp[Y0:Y1, X0:X1]
                    if A.shape[0] < sh or A.shape[1] < sw: continue
                    r = cv2.matchTemplate(A, t, cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(r)
                    if mv > best[0]: best = (mv, (sc, ang, X0 + ml[0] - PAD + sw / 2, Y0 + ml[1] - PAD + sh / 2))
            if best[0] < 0.3: lg.append((p.name, round(best[0], 2))); continue
            sc, ang, ncx, ncy = best[1]
            M = cv2.getRotationMatrix2D((cx, cy), ang, sc).astype(np.float32); M[0, 2] += ncx - cx; M[1, 2] += ncy - cy
            m = np.zeros((H, W), np.uint8); m[y0:y1, x0:x1] = p.m[..., 0].astype(np.uint8)
            mw = cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_NEAREST)
            spr = np.zeros((H, W, 4), np.float32); spr[y0:y1, x0:x1] = p.spr; sw_ = cv2.warpAffine(spr, M, (W, H))
            ys, xs = np.where(mw > 0)
            if not len(ys): continue
            bx0, by0, bx1, by1 = max(0, xs.min() - 10), max(0, ys.min() - 10), min(W, xs.max() + 11), min(H, ys.max() + 11)
            roi = np.ascontiguousarray(out[by0:by1, bx0:bx1]); inp = cv2.inpaint(roi, np.ascontiguousarray(mw[by0:by1, bx0:bx1]), 3, cv2.INPAINT_TELEA)
            mm = mw[by0:by1, bx0:bx1] > 0
            r0 = np.ascontiguousarray(img[by0:by1, bx0:bx1])      # opacity is measured on the untouched frame
            i0 = cv2.inpaint(r0, np.ascontiguousarray(mw[by0:by1, bx0:bx1]), 3, cv2.INPAINT_TELEA)
            c = np.abs(r0.astype(float) - i0)[mm].mean() if mm.any() else 0
            a = float(np.clip(c / max(p.full_contrast, 1e-3), 0, 1))
            out[by0:by1, bx0:bx1] = inp
            al = sw_[..., 3:4] / 255.0 * a; ys, xs = np.where(al[..., 0] > 0)
            if len(ys):
                Y0, Y1, X0, X1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
                out[Y0:Y1, X0:X1] = (out[Y0:Y1, X0:X1] * (1 - al[Y0:Y1, X0:X1]) + sw_[Y0:Y1, X0:X1, :3] * al[Y0:Y1, X0:X1]).astype(np.uint8)
            lg.append((p.name, round(best[0], 2), round(float(sc), 2), round(a, 2)))
        self.log[f] = lg
        return out
INTER_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; INTER_SB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
def wrap(txt, fn, s, maxw):
    lines, cur = [], ""
    for w in txt.split():
        t = (cur + " " + w).strip()
        if font(fn, s).getlength(t) <= maxw: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]
def gold_seal(c, r, banner):
    """the round gold 'money-back' seal with a black banner across (Seniors sticker), Spanish words"""
    def d(dr, im):
        dr.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], fill=(176, 128, 30, 255))
        dr.ellipse([c[0] - r + 6, c[1] - r + 6, c[0] + r - 6, c[1] + r - 6], fill=(240, 196, 70, 255))
        dr.ellipse([c[0] - r + 26, c[1] - r + 26, c[0] + r - 26, c[1] + r - 26], fill=(250, 214, 96, 255), outline=(150, 105, 20, 255), width=2)
        ring = WORDS["seal_ring"].split(" DE ")
        arc_text(im, ring[0], "Montserrat-900", 17, (60, 35, 5, 255), c, r - 16, -90, top=True)
        arc_text(im, "DE " + ring[1], "Montserrat-900", 15, (60, 35, 5, 255), c, r - 16, 90, top=False)
        for dy_ in (-36, 36): dr.text((c[0], c[1] + dy_), "★★★", font=font("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14), fill=(60, 35, 5, 255), anchor="mm")
        bx0, by0, bx1, by1 = banner
        dr.polygon([(bx0, by0), (bx1, by0), (bx1 - 8, (by0 + by1) / 2), (bx1, by1), (bx0, by1), (bx0 + 8, (by0 + by1) / 2)], fill=(22, 22, 22, 255))
        dr.rectangle([bx0 + 14, by0 + 3, bx1 - 14, by1 - 3], outline=(240, 196, 70, 255), width=2)
        t = WORDS["seal_center"]; dr.text(((bx0 + bx1) / 2, (by0 + by1) / 2), t, font=font("Montserrat-900", fit(t, "Montserrat-900", 34, bx1 - bx0 - 40)), fill=(255, 255, 255, 255), anchor="mm")
    return d
def build(k):
    P = []
    if k == "com454_ho3":
        # website announcement bar (hook, frames 0-490): white bold caps on black
        def d_bar(dr, im):
            t = WORDS["website_bar"]; s = fit(t, "Montserrat-800", 23, 690); dr.text((360, 29), t, font=font("Montserrat-800", s), fill=(255, 255, 255, 255), anchor="mm")
        P.append(PlatePatch(k, "web_bar", 0, 491, 60, [((0, 8, 720, 50), ("bright", 120), 2)], d_bar, plate=(0, 0, 0)))
        # title box (frames 0-490): white heavy caps in a black box 21..698 x 473..633
        def d_title(dr, im):
            L = WORDS["title_com454"]; s = min(fit(L[0], "Montserrat-900", 52, 640), fit(L[1], "Montserrat-900", 52, 640))
            for i, t in enumerate(L): dr.text((360, 520 + i * 61), t, font=font("Montserrat-900", s), fill=(255, 255, 255, 255), anchor="mm")
        P.append(PlatePatch(k, "title", 0, 491, 60, [((30, 480, 690, 625), ("bright", 120), 2)], d_title, plate=(0, 0, 0)))
        # lower third (types on 494-506, title line until ~580): name white on video, title white on blue box (0,102,184)
        def d_name(dr, im): dr.text((14, 730), WORDS["lower_third_name"], font=font(LIB, 62), fill=(255, 255, 255, 255), anchor="lm")
        P.append(DynPatch(k, "lt_name", 494, 590, 540, (5, 690, 600, 768), ("bright", 200), d_name, erase="inpaint", reveal=True))
        def d_lt(dr, im): dr.text((34, 789), WORDS["lower_third_title"], font=font(LIB, 36), fill=(255, 255, 255, 255), anchor="lm")
        P.append(DynPatch(k, "lt_title", 494, 590, 540, (28, 768, 492, 810), ("bright", 185), d_lt, erase="inpaint", reveal=True, dil=3))
        # '60% OFF' sticker (zooms in 1772-1780, holds to 1807): only the word OFF changes
        def d_off(dr, im):
            t = WORDS["sticker_word"]; s = fit(t, "Montserrat-900", 60, 205)
            dr.text((563, 711), t, font=font("Montserrat-900", s), fill=(10, 10, 10, 255), anchor="mm", stroke_width=5, stroke_fill=(255, 255, 255, 255))
        P.append(DynPatch(k, "sticker_off", 1770, 1810, 1795, (455, 668, 680, 755), ("dark", 80), d_off, erase="inpaint", track=True, dil=8))
        # FREE SHIPPING sticker (slides in 1882-1888, holds to 1907): white on red burst
        def d_fs(dr, im):
            L = WORDS["free_shipping_sticker"]
            dr.text((203, 207), L[0], font=font(LIB, fit(L[0], LIB, 92, 215)), fill=(255, 255, 255, 255), anchor="mm")
            dr.text((203, 268), L[1], font=font(LIB, fit(L[1], LIB, 50, 215)), fill=(255, 255, 255, 255), anchor="mm")
        P.append(DynPatch(k, "sticker_fs", 1880, 1910, 1895, (0, 160, 330, 295), ("bright", 200), d_fs, erase=(224, 26, 26), track=True))
        E = christmas_endcard(k, 2350, 2700, 2450, fade=None)
        E.append(Ribbon("ribbon", 2310, 2700, (0, 860, 720, 1120), ("redband",), ("notcolor", (215, 25, 30), 90), (215, 25, 30), 12.5,
                        WORDS["ribbon_word"], "Montserrat-900", 30, (10, 10, 10, 255), (180, 1029), (0.14, -0.03), 150, 2400))
        E.append(Ribbon("ribbon_r", 2310, 2700, (560, 850, 720, 990), ("color", (215, 25, 30), 70), ("bright", 200), (215, 25, 30), 18,
                        WORDS["ribbon_word"], "Montserrat-900", 28, (255, 255, 255, 255), (690, 912), (0.14, -0.04), 150, 2400))
        for e in E:
            if not isinstance(e, Ribbon): e.f0 = 2350
        P += E + [CardIntro(k, 2312, 2350, 2450, E)]
    if k == "seniors":
        # TikTok comment-reply bubble (frames 0-~190): grey label + black comment on a white card
        def d_bub(dr, im):
            lab = wrap(WORDS["comment_reply_label"], INTER_SB, 22, 390)
            for i, t in enumerate(lab): dr.text((124, 834 + i * 29), t, font=font(INTER_SB, 22), fill=(128, 128, 128, 255), anchor="lm")
            y0 = 834 + len(lab) * 29 + 6
            sz = 31
            while True:
                L = wrap(WORDS["comment_text"], INTER_B, sz, 392)
                if y0 + len(L) * sz * 1.21 <= 1118 or sz < 20: break
                sz -= 1
            for i, t in enumerate(L): dr.text((124, y0 + i * sz * 1.21), t, font=font(INTER_B, sz), fill=(0, 0, 0, 255), anchor="lt")
        P.append(PlatePatch(k, "bubble", 0, 189, 100, [((118, 812, 525, 1118), ("dark", 175), 1)], d_bub, plate=(255, 255, 255)))
        # top banner (frames ~440-830): red heavy caps line + white caps line, both with a dark outline, over the video
        def glow(im, xy, t, fn_, col, stroke):
            g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text(xy, t, font=fn_, fill=(15, 8, 8, 255), anchor="mm", stroke_width=7, stroke_fill=(15, 8, 8, 255))
            a = np.array(g); a[..., 3] = (cv2.GaussianBlur(a[..., 3], (0, 0), 5).astype(np.float32) * 0.8).astype(np.uint8); im.alpha_composite(Image.fromarray(a))
            ImageDraw.Draw(im).text(xy, t, font=fn_, fill=col, anchor="mm", stroke_width=2, stroke_fill=stroke)
        def d_b1(dr, im):
            t = WORDS["banner_line1"]; glow(im, (360, 197), t, font("Montserrat-900", fit(t, "Montserrat-900", 34, 676)), (235, 30, 35, 255), (40, 10, 10, 255))
        def d_b2(dr, im):
            t = WORDS["banner_line2"]; glow(im, (360, 248), t, font("Montserrat-800", fit(t, "Montserrat-800", 30, 640)), (255, 255, 255, 255), (30, 30, 30, 255))
        P.append(DynPatch(k, "banner1", 441, 833, 600, (14, 172, 706, 222), ("color", (230, 35, 35), 90), d_b1, erase="inpaint", dil=6))
        P.append(DynPatch(k, "banner2", 441, 833, 600, (40, 226, 680, 270), ("bright", 200), d_b2, erase="inpaint", dil=6))
        # '60% OFF' sticker (zooms in ~3822-3830, holds to ~3874): only OFF changes
        def d_off(dr, im):
            t = WORDS["sticker_word"]; s_ = fit(t, "Montserrat-900", 30, 150)
            dr.text((618, 912), t, font=font("Montserrat-900", s_), fill=(10, 10, 10, 255), anchor="mm", stroke_width=4, stroke_fill=(255, 255, 255, 255))
        def d_off2(dr, im):
            t = WORDS["sticker_word"]; s_ = fit(t, "Montserrat-900", 50, 205)
            dr.text((552, 710), t, font=font("Montserrat-900", s_), fill=(10, 10, 10, 255), anchor="mm", stroke_width=5, stroke_fill=(255, 255, 255, 255))
        P.append(DynPatch(k, "sticker_off2", 1598, 1638, 1620, (440, 668, 668, 752), ("dark", 80), d_off2, erase="inpaint", track=True, dil=8))
        P.append(DynPatch(k, "sticker_off", 3820, 3878, 3850, (570, 888, 672, 934), ("dark", 80), d_off, erase="inpaint", track=True, dil=8))
        # gold money-back seal (pops in ~3894, holds to ~3956): redrawn whole, tracked frame by frame
        seal = PlatePatch(k, "seal", 3890, 3960, 3920, [((470, 805, 698, 1003), ("circle", 583, 905, 99), 1), ((470, 880, 698, 932), ("all",), 0)], gold_seal((583, 905), 98, (470, 881, 697, 930)), plate="smooth")
        P.append(CardIntro(k, 3890, 3960, 3920, [seal]))
        E = christmas_endcard(k, 4210, 4500, 4300, fade=None)
        E.append(Ribbon("ribbon", 4168, 4500, (0, 860, 720, 1120), ("redband",), ("notcolor", (215, 25, 30), 90), (215, 25, 30), 12.5,
                        WORDS["ribbon_word"], "Montserrat-900", 30, (10, 10, 10, 255), (180, 1029), (0.14, -0.03), 150, 2400))
        E.append(Ribbon("ribbon_r", 4168, 4500, (560, 850, 720, 990), ("color", (215, 25, 30), 70), ("bright", 200), (215, 25, 30), 18,
                        WORDS["ribbon_word"], "Montserrat-900", 28, (255, 255, 255, 255), (690, 912), (0.14, -0.04), 150, 2400))
        P += E + [CardIntro(k, 4168, 4210, 4300, E)]
    if k == "traveling":
        # '60% OFF' sticker (4520-4596): only OFF changes; the corner ribbon 'FREE SHIPPING*' slides on at ~4570
        def d_off(dr, im):
            t = WORDS["sticker_word"]; s_ = fit(t, "Montserrat-900", 50, 200)
            dr.text((565, 712), t, font=font("Montserrat-900", s_), fill=(10, 10, 10, 255), anchor="mm", stroke_width=5, stroke_fill=(255, 255, 255, 255))
        P.append(DynPatch(k, "sticker_off", 4520, 4597, 4550, (462, 672, 668, 752), ("dark", 80), d_off, erase="inpaint", track=True, dil=8, before=True))
        def d_cr(dr, im): rot_text(im, WORDS["corner_ribbon"], "Montserrat-800", 30, (255, 255, 255, 255), (550, 585), -42.7)
        P.append(DynPatch(k, "corner_ribbon", 4566, 4597, 4585, (420, 455, 690, 780), ("bright_in", 200, (215, 30, 35), 80, 25), d_cr, erase=(205, 28, 32), track=True, dil=2))
        # end card (intro 4886-4930, holds to the end): BLACK FRIDAY -> the current Holiday sale (StefanBrain's words), 45 -> 30 days
        f0, f1, fref = 4930, 5200, 5060; E = []
        hl = WORDS["endcard_headline_traveling"]
        def d_head(dr, im):
            for i, (t, y) in enumerate(zip(hl, (250, 362))):
                s_ = fit(t, "Montserrat-900", 128, 530)
                lay = Image.new("RGBA", (W, 200), (0, 0, 0, 0)); ImageDraw.Draw(lay).text((360, 100), t, font=font("Montserrat-900", s_), fill=(255, 255, 255, 255), anchor="mm")
                a = np.array(lay); grad = np.linspace(255, 196, 200)[:, None]   # silver: white at top, light grey at the bottom of the letters
                a[..., 0] = np.clip(grad, 0, 255); a[..., 1] = np.clip(grad, 0, 255); a[..., 2] = np.clip(grad + 4, 0, 255)
                im.alpha_composite(Image.fromarray(a), (0, y - 100))
        E.append(PlatePatch(k, "end_head", f0, f1, fref, [((85, 175, 630, 445), ("bright", 140), 2)], d_head, plate="smooth"))
        def d_tag(dr, im):
            tag = Image.new("RGBA", (284, 54), (237, 30, 36, 255)); ImageDraw.Draw(tag).text((142, 27), WORDS["endcard_tag_traveling"], font=font("Montserrat-800", 32), fill=(255, 255, 255, 255), anchor="mm")
            tag = tag.rotate(2.9, resample=Image.BICUBIC, expand=True); im.alpha_composite(tag, (int(350 - tag.width / 2), int(304 - tag.height / 2)))
        E.append(PlatePatch(k, "end_tag", f0, f1, fref, [((205, 270, 495, 340), ("bright_in", 200, (240, 50, 50), 70, 15), 1)], d_tag, plate=(237, 30, 36)))
        def d_tk(dr, im):
            t = WORDS["endcard_badge"]; rot_text(im, t, "Montserrat-800", fit(t, "Montserrat-800", 84, 360), (255, 255, 255, 255), (352, 552), 6.5)
        E.append(PlatePatch(k, "end_ticket", f0, f1, fref, [((150, 450, 555, 668), ("bright_in", 120, (209, 26, 27), 70, 25), 3)], d_tk, plate=(209, 26, 27)))
        E += seal_ship(k, f0, f1, fref, (110, 1172), -5, -13)
        E.append(Ribbon("ribbon_top", 4886, 5200, (0, 10, 720, 165), ("color", (225, 25, 30), 70), ("notcolor", (225, 25, 30), 90), (225, 25, 30), -6.5,
                        WORDS["ribbon_word"], "Montserrat-900", 27, (10, 10, 10, 255), (70, 52), (5.1, 0.58), 150, 4886))
        E.append(Ribbon("ribbon_bot", 4886, 5200, (0, 860, 720, 1090), ("redband",), ("notcolor", (220, 25, 30), 90), (220, 25, 30), 13.4,
                        WORDS["ribbon_word"], "Montserrat-900", 30, (10, 10, 10, 255), (240, 965), (0.45, -0.11), 140, 4886))
        P += E + [CardIntro(k, 4886, 4930, fref, E)]
    return P
