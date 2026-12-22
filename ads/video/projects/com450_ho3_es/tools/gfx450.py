"""COM450 Spanish graphics (spanish-ads step 6): the original's end card, offer sticker and ribbon rebuilt in Spanish in the same design.
Words: StefanBrain run 1 (G2, G3). Everything is drawn into the ORIGINAL frames (1080x1920) before captions:
  EndCard  (frames 6170-6469): text elements (headline, ticket, seal, stamp) are static on the card: each is removed from a settled
           reference frame (inpaint in its own colour), the Spanish drawn in the same style, and the difference applied to every frame
           with the element's opacity measured per frame (the card fades in); the scrolling "SALE" ribbon is redrawn per frame along the
           ribbon line, words following the English words' own scroll, drawn only where the red ribbon is (so shoes still pass over it).
  Sticker  (frames 5650-5730): "OFF" -> "DTO." on the white sticker body; the ribbon "FREE SHIPPING*" -> "ENVÍO GRATIS*"; both tracked
           (ECC) through the zoom-in / slide-in.
    python gfx450.py test  -> qa/gfx_test_*.jpg"""
import json, os, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
FD = "build/fonts"; RF = "../../fonts"
def font(name, size):
    p = {"chewy": f"{FD}/Chewy-Regular.ttf", "black": f"{FD}/ArchivoBlack-Regular.ttf", "m900": f"{RF}/Montserrat-900.ttf", "m600": f"{RF}/Montserrat-600.ttf",
         "anton": f"{RF}/Anton-400.ttf"}[name]
    return ImageFont.truetype(p, int(size))
def tw(f, s): b = f.getbbox(s); return b[2] - b[0]
def fit(name, text, width, height=None, lo=8, hi=400):
    s = hi
    while s > lo:
        f = font(name, s); b = f.getbbox(text)
        if b[2] - b[0] <= width and (height is None or b[3] - b[1] <= height): return f
        s -= 1
    return font(name, lo)
def text_layer(W, H, parts, center, angle=0.0, fill_default=(255, 255, 255)):
    """parts: list of (text, font, colour); drawn on one baseline, centred on `center`, rotated by `angle` degrees (counter-clockwise
    positive as in PIL; our angles are measured like the OCR boxes, so pass -ocr_angle)"""
    tot = sum(tw(f, t) for t, f, _ in parts); asc = max(f.getbbox("H")[1] for _, f, _ in parts); hh = max(f.getbbox("Hg")[3] for _, f, _ in parts)
    pad = 40; im = Image.new("RGBA", (int(tot) + 2 * pad, int(hh) + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = pad
    capc = [(f.getbbox("H")[1] + f.getbbox("H")[3]) / 2 for _, f, _ in parts]; cap_mid = max(capc)
    for (t, f, c), cm in zip(parts, capc):
        d.text((x - f.getbbox(t)[0], pad + (cap_mid - cm)), t, font=f, fill=c or fill_default); x += tw(f, t)
    im = im.rotate(angle, resample=Image.BICUBIC, expand=True)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # centre of the cap-height band, not of the box
    L.alpha_composite(im, (int(center[0] - im.width / 2), int(center[1] - im.height / 2)))
    return np.asarray(L).astype(np.float32)
def over(img, L):
    a = L[..., 3:4] / 255.0; return (img * (1 - a) + L[..., :3][..., ::-1] * a)   # L is RGBA, img BGR float
def inpaint(img, mask, r=6):
    return cv2.inpaint(np.clip(img, 0, 255).astype(np.uint8), mask.astype(np.uint8), r, cv2.INPAINT_TELEA).astype(np.float32)
def box_mask(shape, x0, y0, x1, y1):
    m = np.zeros(shape[:2], np.uint8); m[y0:y1, x0:x1] = 1; return m
def arc_text(W, H, text, f, center, radius, mid_angle_deg, colour, top=True):
    """letters along a circle (top: reading clockwise over the top; bottom: reading left to right under the centre)"""
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    widths = [tw(f, ch) for ch in text]; total = sum(widths); ang_total = total / radius   # radians
    a = np.radians(mid_angle_deg) - (ang_total / 2 if top else -ang_total / 2)
    for ch, w in zip(text, widths):
        step = w / radius; mid = a + (step / 2 if top else -step / 2)
        x = center[0] + radius * np.cos(mid); y = center[1] + radius * np.sin(mid)
        g = Image.new("RGBA", (int(w) + 30, int(f.size * 1.6)), (0, 0, 0, 0)); ImageDraw.Draw(g).text((15, 5), ch, font=f, fill=colour)
        rot = -(np.degrees(mid) + 90) if top else -(np.degrees(mid) - 90)
        g = g.rotate(rot, resample=Image.BICUBIC, expand=True); L.alpha_composite(g, (int(x - g.width / 2), int(y - g.height / 2)))
        a = a + step if top else a - step
    return np.asarray(L).astype(np.float32)

def ecc(ref_small, cur_small, init, mask):
    try:
        _, Wm = cv2.findTransformECC(ref_small, cur_small, init.copy(), cv2.MOTION_AFFINE, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-5), mask, 5)
        return Wm, True
    except cv2.error: return init.copy(), False
def small(img, q=4): return cv2.resize(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), (img.shape[1] // q, img.shape[0] // q), interpolation=cv2.INTER_AREA).astype(np.float32)
def up(Wm, q=4): W2 = Wm.copy(); W2[:, 2] *= q; return W2

class EndCard:
    F0, F1, REF = 6170, 6469, 6330
    def __init__(self, ref_bgr):
        F = ref_bgr.astype(np.float32); H, W = F.shape[:2]; C = F.copy(); S_layers = []; self.regions = []
        f8 = ref_bgr.astype(np.int16)
        # 1. headline script "CHRISTMAS" -> "OFERTA DE" (the original's tree glyph kept as the A)
        x0, y0, x1, y1 = 215, 298, 885, 458
        dark = (f8.max(2) < 115) & box_mask(F.shape, x0, y0, x1, y1).astype(bool)
        tree = ref_bgr[324:436, 728:804].copy(); tree_m = (tree.max(2) < 115)
        m1 = cv2.dilate(dark.astype(np.uint8), np.ones((7, 7), np.uint8)); C = inpaint(C, m1, 9)
        fc = fit("chewy", "OFERTA DE", 650, 150)
        Lh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(Lh)
        wa, wb = tw(fc, "OFERT"), tw(fc, " DE"); cap = fc.getbbox("H"); capH = cap[3] - cap[1]
        tsc = capH * 1.08 / tree.shape[0]; tw_ = int(tree.shape[1] * tsc); tot = wa + tw_ + wb; x = 550 - tot / 2; ytop = 378 - capH / 2 - cap[1]
        d.text((x - fc.getbbox("OFERT")[0], ytop), "OFERT", font=fc, fill=(17, 17, 17))
        tr = cv2.resize(tree, (tw_, int(tree.shape[0] * tsc))); trm = cv2.resize(tree_m.astype(np.uint8) * 255, (tw_, tr.shape[0]))
        ti = Image.fromarray(np.dstack([cv2.cvtColor(tr, cv2.COLOR_BGR2RGB), trm]).astype(np.uint8), "RGBA")
        Lh.alpha_composite(ti, (int(x + wa), int(378 - tr.shape[0] / 2 + capH * 0.04)))
        d.text((x + wa + tw_ - fc.getbbox(" DE")[0], ytop), " DE", font=fc, fill=(17, 17, 17))
        S_layers.append(np.asarray(Lh).astype(np.float32)); self.regions.append(("headline", m1))
        # 2. "SALE" (red) -> "FIESTAS"
        x0, y0, x1, y1 = 110, 440, 965, 705
        red = (f8[..., 2] > 140) & (f8[..., 1] < 95) & (f8[..., 0] < 95) & box_mask(F.shape, x0, y0, x1, y1).astype(bool)
        rc = tuple(int(v) for v in np.median(ref_bgr[red], 0)[::-1])
        m2 = cv2.dilate(red.astype(np.uint8), np.ones((9, 9), np.uint8)); C = inpaint(C, m2, 9)
        ys, xs = np.nonzero(red); fs = fit("black", "FIESTAS", xs.max() - xs.min(), ys.max() - ys.min())
        S_layers.append(text_layer(W, H, [("FIESTAS", fs, rc)], ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2)))
        self.regions.append(("sale", m2))
        # 3. ticket: white text on the red ticket (the check icon stays)
        x0, y0, x1, y1 = 245, 770, 850, 1045
        wht = (f8.min(2) > 185) & box_mask(F.shape, x0, y0, x1, y1).astype(bool)
        wht[930:1045, 285:385] = False                                  # check icon
        m3 = cv2.dilate(wht.astype(np.uint8), np.ones((7, 7), np.uint8)); C = inpaint(C, m3, 7)
        f1 = fit("m900", "60% DTO.", 520, 130); f2a = fit("m900", "HSA/FSA", 260, 58); f2b = font("m600", f2a.size)
        S_layers.append(text_layer(W, H, [("60% DTO.", f1, (255, 255, 255))], (528, 868), 6.6))
        S_layers.append(text_layer(W, H, [("Acepta ", f2b, (255, 255, 255)), ("HSA/FSA", f2a, (255, 255, 255))], (615, 966), 7.2))
        self.regions.append(("ticket", m3))
        # 4. seal: white centre text on green, green ring text on gold
        cx, cy = 187, 1753; yy, xx = np.mgrid[:H, :W]; rr = np.hypot(xx - cx, yy - cy); ang = np.degrees(np.arctan2(yy - cy, xx - cx))
        inner = (rr < 70) & (f8.min(2) > 170)
        greenish = (f8[..., 1] > f8[..., 2] + 10) & (f8.max(2) < 150)
        ring = (rr > 88) & (rr < 118) & greenish & ((ang < -35) & (ang > -145) | (ang > 35) & (ang < 145))
        m4 = cv2.dilate((inner | ring).astype(np.uint8), np.ones((5, 5), np.uint8)); C = inpaint(C, m4, 5)
        gc = tuple(int(v) for v in np.median(ref_bgr[(rr < 75) & greenish & ~inner], 0)[::-1]) if ((rr < 75) & greenish & ~inner).any() else (20, 90, 40)
        S_layers.append(text_layer(W, H, [("30 DÍAS", fit("anton", "30 DÍAS", 132, 52), (255, 255, 255))], (cx, cy - 14)))
        S_layers.append(text_layer(W, H, [("REEMBOLSO", fit("anton", "REEMBOLSO", 120, 26), (255, 255, 255))], (cx, cy + 24)))
        fr_ = font("anton", 30)
        S_layers.append(arc_text(W, H, "REEMBOLSO", fr_, (cx, cy), 100, -90, gc, top=True))
        S_layers.append(arc_text(W, H, "GARANTÍA", fr_, (cx, cy), 98, 90, gc, top=False))
        self.regions.append(("seal", m4))
        # 5. stamp: white words on black blocks
        x0, y0, x1, y1 = 755, 1660, 1078, 1898
        # each English word's own box (OCR at 1080, slightly enlarged) is refilled with the block's black; it stays inside the
        # original blocks, so their shapes, the truck icon, pin and dashed line are untouched; the Spanish word sits in the same box
        boxes5 = {"ENVÍO": ([[799, 1703], [948, 1680], [958, 1743], [809, 1766]], 9), "GRATIS": ([[779, 1785], [1042, 1745], [1051, 1802], [788, 1843]], 9),
                  "EN TODO PEDIDO": ([[832, 1852], [1038, 1819], [1043, 1848], [837, 1881]], 5)}
        m5 = np.zeros(F.shape[:2], np.uint8)
        for word, (pts, mg) in boxes5.items():
            P = np.array(pts, np.float32); c0 = P.mean(0); P = c0 + (P - c0) * (1 + mg / np.linalg.norm(P[1] - P[0]) * 2)
            P[[0, 1], 1] -= mg * 0.6; P[[2, 3], 1] += mg * 0.6
            cv2.fillConvexPoly(m5, P.astype(np.int32), 1)
        blackv = np.median(ref_bgr[box_mask(F.shape, x0, y0, x1, y1).astype(bool) & (ref_bgr.max(2) < 60)], 0)
        # whole black bars that carry a word (closed so the white letters inside them go too); the truck, pin and dashes stay
        blk = ((f8.max(2) < 90) & box_mask(F.shape, x0, y0, x1, y1).astype(bool)).astype(np.uint8)
        blk = cv2.morphologyEx(blk, cv2.MORPH_CLOSE, np.ones((23, 23), np.uint8))
        n_, lab_, st_, _ = cv2.connectedComponentsWithStats(blk)
        near = cv2.dilate(m5, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17)))
        m5 = ((blk > 0) & (near > 0)).astype(np.uint8) | m5           # the bar around each word only (truck, pin, dashes stay)
        m5 = cv2.dilate(m5, np.ones((3, 3), np.uint8))
        C[m5 > 0] = blackv
        for word, (pts, mg) in boxes5.items():
            P = np.array(pts, np.float32); wbox = np.linalg.norm(P[1] - P[0]); hbox = np.linalg.norm(P[3] - P[0]); ang = -np.degrees(np.arctan2(P[1][1] - P[0][1], P[1][0] - P[0][0]))
            S_layers.append(text_layer(W, H, [(word, fit("anton", word, wbox, hbox * 1.05), (255, 255, 255))], tuple(P.mean(0)), ang))
        self.regions.append(("stamp", m5))
        S = C.copy()
        for L in S_layers: S = over(S, L)
        self.C, self.S, self.Fref = C, S, F
        self.mask = np.zeros((H, W), np.uint8)
        for _, m in self.regions: self.mask |= m
        for L in S_layers: self.mask |= (L[..., 3] > 0).astype(np.uint8)
        self.mask = cv2.dilate(self.mask, np.ones((5, 5), np.uint8))
        self.delta = (S - F) * self.mask[..., None]
        self.boxes = [("headline", (190, 285, 900, 470)), ("sale", (100, 430, 980, 715)), ("ticket", (230, 760, 870, 1060)),
                      ("seal", (40, 1610, 340, 1900)), ("stamp", (745, 1640, 1079, 1905))]
        self.ref_gray = cv2.cvtColor(ref_bgr, cv2.COLOR_BGR2GRAY).astype(np.float32)
        self.ref_small = small(ref_bgr); self.ecc_mask = np.zeros_like(self.ref_small, np.uint8); self.ecc_mask[70:265, 25:240] = 1
        self.rm_all = np.zeros((H, W), np.uint8)
        for _, m in self.regions: self.rm_all |= m
        self.layers_by_box = []; self.contrast = {}
        for name, box in self.boxes:
            x0, y0, x1, y1 = box; L = np.zeros((H, W, 4), np.float32)
            for Ls in S_layers:
                A = Ls.copy(); A[:y0] = 0; A[y1:] = 0; A[:, :x0] = 0; A[:, x1:] = 0
                if A[..., 3].any(): L = np.maximum(L, A) if not L[..., 3].any() else (L * (1 - A[..., 3:4] / 255) + A * (A[..., 3:4] / 255))
            rmask = np.zeros((H, W), np.float32)
            for nm, m in self.regions:
                if nm == name: rmask = m.astype(np.float32)
            tm = rmask > 0; ring = (cv2.dilate(tm.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0) & ~tm
            self.contrast[name] = float(np.abs(F[tm].mean(0) - F[ring].mean(0)).sum()) if tm.any() else 1.0
            self.layers_by_box.append((name, box, L, rmask))
        yy, xx = np.mgrid[:H, :W]; disc = (np.hypot(xx - 187, yy - 1753) < 146).astype(np.float32)
        st_m = np.zeros((H, W), np.float32)
        for nm, m in self.regions:
            if nm == "stamp": st_m = cv2.dilate(m, np.ones((5, 5), np.uint8)).astype(np.float32)
        self.elem_mask = {"seal": cv2.GaussianBlur(disc, (0, 0), 1.5), "stamp": cv2.GaussianBlur(st_m, (0, 0), 1.0)}
        self.ribbon_init(ref_bgr)
    def match(self, g_now, name, box):
        x0, y0, x1, y1 = box; H, W = g_now.shape
        tpl = self.ref_gray[y0:y1, x0:x1][::2, ::2]; sy0, sy1 = max(0, y0 - 140), min(H, y1 + 140)
        strip = g_now[sy0:sy1, :][::2, ::2]; mv, sc_, ml = -1, 1.0, (0, 0)
        for sc in np.arange(0.8, 1.32, 0.02):
            t2 = cv2.resize(tpl, None, fx=sc, fy=sc)
            if t2.shape[0] >= strip.shape[0] or t2.shape[1] >= strip.shape[1]: continue
            r_ = cv2.matchTemplate(strip, t2, cv2.TM_CCOEFF_NORMED); _, v_, _, l_ = cv2.minMaxLoc(r_)
            if v_ > mv: mv, sc_, ml = v_, sc, l_
        return mv, sc_, ml[0] * 2, ml[1] * 2 + sy0
    def extend_back(self):
        """the first frames of the slide-in have too few features: carry each track back 1 frame at its first velocity"""
        for name, T in self.intro.items():
            ks = sorted(T)
            if len(ks) < 2: continue
            a, b = np.float32(T[ks[0]]), np.float32(T[ks[1]])
            for n in range(1, 2): T[ks[0] - n] = (a + (a - b) * n).tolist()
    def track_intro(self, cap):
        """the seal and the stamp slide in sideways (6176-6195) while the card fades in from white: per frame, SIFT features of the
        settled element matched in the frame (RANSAC, similarity) give the shift; kept when >= 40 inliers"""
        cp = "ho3/build/endcard_intro.json"
        if os.path.exists(cp): self.intro = {k: {int(f): v for f, v in d.items()} for k, d in json.load(open(cp)).items()}; self.extend_back(); return
        sift = cv2.SIFT_create(); bf = cv2.BFMatcher(); ref = self.ref_gray.astype(np.uint8); self.intro = {"seal": {}, "stamp": {}}
        K = {}
        for name, (x0, y0, x1, y1) in self.boxes:
            if name in self.intro:
                m = np.zeros_like(ref); m[y0:y1, x0:x1] = 255; K[name] = sift.detectAndCompute(ref, m)
        cap.set(cv2.CAP_PROP_POS_FRAMES, 6170)
        for i in range(6170, 6470):
            g = cv2.cvtColor(cap.read()[1], cv2.COLOR_BGR2GRAY); mm = np.zeros_like(g); mm[1250:] = 255; kf, df = sift.detectAndCompute(g, mm)
            for name, (kr, dr) in K.items():
                if df is None or len(kf) < 8: continue
                ms = [a_ for a_, b_ in bf.knnMatch(dr, df, k=2) if a_.distance < 0.75 * b_.distance]
                if len(ms) < 10: continue
                A, inl = cv2.estimateAffinePartial2D(np.float32([kr[q.queryIdx].pt for q in ms]), np.float32([kf[q.trainIdx].pt for q in ms]), method=cv2.RANSAC, ransacReprojThreshold=4)
                if A is not None and int(inl.sum()) >= 40: self.intro[name][i] = A.tolist()
        json.dump(self.intro, open(cp, "w")); self.extend_back()
    # ---- ribbon ----
    def ribbon_mask(self, f8):
        red = (f8[..., 2] > 150) & (f8[..., 1] < 80) & (f8[..., 0] < 80)
        band = np.zeros(red.shape, bool); band[1380:1720] = True
        red &= band
        return cv2.morphologyEx(red.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)).astype(bool)
    def ribbon_init(self, ref):
        f8 = ref.astype(np.int16); rb = self.ribbon_mask(f8)
        xs = np.arange(0, ref.shape[1]); ys = []
        for x in xs:
            c = np.flatnonzero(rb[:, x]); ys.append(np.median(c) if len(c) > 20 else np.nan)
        ys = np.array(ys); ok = ~np.isnan(ys); self.line = np.polyfit(xs[ok], ys[ok], 1)
        self.ang = np.degrees(np.arctan(self.line[0])); wl = (f8.min(2) > 200) & cv2.dilate(rb.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
        self.ref_profile = self.profile(wl); self.ribbon_h = np.median([np.count_nonzero(rb[:, x]) for x in xs[ok]])
        self.word_font = fit("anton", "OFERTA", 1000, self.ribbon_h * 0.62)
    def profile(self, white):
        ys, xs = np.nonzero(white); p = np.zeros(1400)
        s = (xs + (ys - np.polyval(self.line, xs)) * self.line[0]).astype(int) + 200     # position along the line
        s = s[(s >= 0) & (s < 1400)]; np.add.at(p, s, 1); return p
    def ribbon(self, frame, i):
        f8 = frame.astype(np.int16); rb = self.ribbon_mask(f8)
        if rb.sum() < 2000: return frame
        xs = np.arange(0, frame.shape[1], 8); yy = []
        for x in xs:
            c = np.flatnonzero(rb[:, x]); yy.append(np.median(c) if len(c) > 20 else np.nan)
        yy = np.array(yy); okk = ~np.isnan(yy)
        if okk.sum() > 6: self.line = np.polyfit(xs[okk], yy[okk], 1); self.ang = np.degrees(np.arctan(self.line[0]))
        white = (f8.min(2) > 185) & cv2.dilate(rb.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
        # scroll offset of the English words against the reference frame (1-D correlation along the ribbon)
        p = self.profile(white); r = self.ref_profile
        cc = np.correlate(p - p.mean(), r - r.mean(), "full"); off = int(np.argmax(cc)) - (len(r) - 1)
        # the English letters' white fill AND their dark drop shadow: every non-red pixel inside the ribbon (eroded, so its edges stay)
        f8r = frame.astype(np.int16); redpix = (f8r[..., 2] > 120) & (f8r[..., 2] - f8r[..., 1] > 60)
        inner = cv2.erode(rb.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
        lm = (white | (inner & ~redpix)).astype(np.uint8)
        out = inpaint(frame.astype(np.float32), cv2.dilate(lm, np.ones((5, 5), np.uint8)), 4)
        # Spanish words along the line, same spacing rhythm, phase follows the English words
        W, H = frame.shape[1], frame.shape[0]; fw = self.word_font; word = "OFERTA"; gap = tw(fw, "  ")
        per = tw(fw, word) + gap; L = Image.new("RGBA", (W + 800, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        start = (off % per) - per
        x = start
        while x < W + 400:
            d.text((x + 400 - fw.getbbox(word)[0], 130 - (fw.getbbox("H")[1] + fw.getbbox("H")[3]) / 2), word, font=fw, fill=(255, 255, 255)); x += per
        L = L.rotate(-self.ang, resample=Image.BICUBIC, center=(400 + 540, 130))
        canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0)); yc = np.polyval(self.line, 540)
        canvas.alpha_composite(L, (-400, int(yc - 130)))
        A = np.asarray(canvas).astype(np.float32); A[..., 3] *= cv2.erode(rb.astype(np.uint8), np.ones((5, 5), np.uint8))
        return over(out, A)
    def apply(self, frame, i):
        if not (self.F0 <= i <= self.F1): return frame
        F = frame.astype(np.float32); H, W = F.shape[:2]
        init = self.prev_w if (getattr(self, "prev_i", -9) == i - 1) else np.eye(2, 3, dtype=np.float32)
        Wm, ok = ecc(self.ref_small, small(frame), init, self.ecc_mask)
        if not ok or np.abs(Wm - np.eye(2, 3, dtype=np.float32))[:, :2].max() > 0.08: Wm = np.eye(2, 3, dtype=np.float32)
        self.prev_w, self.prev_i = Wm, i; Wf = up(Wm)
        wp = lambda a: cv2.warpAffine(a, Wf, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        if i >= 6251:
            out = F + wp(self.delta)
            for name in ("seal", "stamp"):                       # these two are swapped whole on their tracked place, as in the intro
                A = getattr(self, "intro", {}).get(name, {}).get(i)
                if A is None: continue
                Mb = np.float32(A); mk = cv2.warpAffine(self.elem_mask[name], Mb, (W, H), flags=cv2.INTER_LINEAR)[..., None]
                Sw = cv2.warpAffine(self.S, Mb, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
                out = out * (1 - mk) + Sw * mk
        else:
            # fade-in: each element is aligned on its own (the seal and the stamp pop in at their own scale), its English removed in
            # THIS frame with a wider mask (the text is blurred while it animates), and the Spanish laid over at the element's opacity
            out = F.copy(); g_now = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY).astype(np.float32)
            for name, (x0, y0, x1, y1), layer, tmask in self.layers_by_box:
                if not tmask.any(): continue
                if name in ("seal", "stamp"):
                    A = getattr(self, "intro", {}).get(name, {}).get(i)
                    if A is None: continue                                            # not on screen yet
                    Mb = np.float32(A)
                    mk = cv2.warpAffine(self.elem_mask[name], Mb, (W, H), flags=cv2.INTER_LINEAR)[..., None]
                    Sw = cv2.warpAffine(self.S, Mb, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
                    Rw = cv2.warpAffine(self.Fref, Mb, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
                    dark = (mk[..., 0] > 0.9) & (Rw.max(2) < 110)
                    fade = float(np.clip((255 - np.median(F[dark])) / max(1.0, 255 - np.median(Rw[dark])), 0, 1)) if dark.any() else 1.0
                    Sw = Sw * fade + 255.0 * (1 - fade)                               # the card fades in from white
                    out = out * (1 - mk) + Sw * mk
                    continue
                else:
                    # the headline, SALE and ticket fade in with a slight zoom: affine ECC on the element's box, sanity-checked
                    X0, Y0, X1, Y1 = max(0, x0 - 40), max(0, y0 - 40), min(W, x1 + 40), min(H, y1 + 40)
                    rref = self.ref_gray[Y0:Y1, X0:X1][::2, ::2].copy(); rnow = g_now[Y0:Y1, X0:X1][::2, ::2].copy()
                    Wb, okb = ecc(rref, rnow, np.eye(2, 3, dtype=np.float32), None)
                    if not okb or np.abs(Wb[:, :2] - np.eye(2)).max() > 0.15 or np.abs(Wb[:, 2]).max() > 40:
                        # fallback: scale + translation by multi-scale template matching of the settled element
                        tpl = self.ref_gray[y0:y1, x0:x1][::2, ::2]; best = (-1, 1.0, 0, 0)
                        for sc in np.arange(0.85, 1.45, 0.03):
                            t2 = cv2.resize(tpl, None, fx=sc, fy=sc)
                            if t2.shape[0] >= rnow.shape[0] + 40 or t2.shape[1] >= W // 2: continue
                            big = g_now[max(0, y0 - 120):min(H, y1 + 120), :][::2, ::2]
                            if t2.shape[0] > big.shape[0] or t2.shape[1] > big.shape[1]: continue
                            r_ = cv2.matchTemplate(big, t2, cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(r_)
                            if mv > best[0]: best = (mv, sc, ml[0] * 2, ml[1] * 2 + max(0, y0 - 120))
                        mv, sc, px, py = best
                        Wb = np.float32([[sc, 0, 0], [0, sc, 0]]) if mv > 0.3 else np.eye(2, 3, dtype=np.float32)
                        # map ref box origin (x0, y0) to the found top-left (px, py)
                        Mb = np.float32([[sc, 0, px - sc * x0], [0, sc, py - sc * y0]]) if mv > 0.3 else np.float32([[1, 0, 0], [0, 1, 0]])
                        Wb = None
                    if Wb is not None:
                        Wb = Wb.copy(); Wb[:, 2] *= 2
                    if Wb is not None:
                        T = np.vstack([np.float32([[1, 0, X0], [0, 1, Y0]]), [0, 0, 1]]); Ti = np.vstack([np.float32([[1, 0, -X0], [0, 1, -Y0]]), [0, 0, 1]])
                        Mb = (T @ np.vstack([Wb, [0, 0, 1]]) @ Ti)[:2].astype(np.float32)
                wpb = lambda a: cv2.warpAffine(a, Mb, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
                tm = wpb(tmask) > 0.5
                if not tm.any(): continue
                ring = (cv2.dilate(tm.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0) & ~tm
                c_now = np.abs(F[tm].mean(0) - F[ring].mean(0)).sum(); a = float(np.clip(c_now / (self.contrast[name] + 1e-6), 0, 1))
                out = inpaint(out, cv2.dilate(tm.astype(np.uint8), np.ones((25, 25), np.uint8)), 7)
                L = wpb(layer); L[..., 3] *= a; out = over(out, L)
        out = self.ribbon(out, i)
        return np.clip(out, 0, 255).astype(np.uint8)

class Sticker:
    """'OFF' -> 'DTO.' on the sticker (shot 1 zooms in: affine chained backwards from a settled frame); ribbon 'FREE SHIPPING*' ->
    'ENVÍO GRATIS*' (shot 2: the ribbon slides in; per frame the white letters inside the red ribbon are filled red and the Spanish is
    drawn shifted with the ribbon, only where the ribbon is)"""
    F0, F1, REF = 5650, 5730, 5690
    def __init__(self, cap):
        def fr(i): cap.set(cv2.CAP_PROP_POS_FRAMES, i); return cap.read()[1]
        ref = fr(self.REF); F = ref.astype(np.float32); f8 = ref.astype(np.int16); H, W = F.shape[:2]
        # the reference frame is motion-blurred: every non-white pixel of 'OFF' (cores and grey halo) is set to the sticker's white
        x0, y0, x1, y1 = 705, 1015, 985, 1100
        neutral = (f8.max(2) - f8.min(2)) < 28                          # letters + grey halo are neutral; the brown wall is not
        blk = (f8.min(2) < 225) & neutral & box_mask(F.shape, x0, y0, x1, y1).astype(bool)
        m = cv2.dilate(blk.astype(np.uint8), np.ones((3, 3), np.uint8)) & box_mask(F.shape, x0, y0, x1, y1).astype(np.uint8)
        wht = np.median(F[y0:y1, x0:x1][f8[y0:y1, x0:x1].min(2) >= 235], 0); C = F.copy(); C[m > 0] = wht
        L = text_layer(W, H, [("DTO.", fit("black", "DTO.", 225, 95), (17, 17, 17))], (832, 1066))
        L = L.astype(np.float32); L[..., 3] = cv2.GaussianBlur(L[..., 3], (0, 0), 1.3)   # the reference frame is soft
        S = over(C, L); mask = (m | (L[..., 3] > 0)).astype(np.float32)
        self.S, self.mask = S, cv2.dilate(mask, np.ones((3, 3), np.uint8))
        # warps for the zoom-in, chained backwards from the reference frame
        rs = small(ref); em = np.zeros_like(rs, np.uint8); em[110:340, 0:270] = 1
        self.warps = {}; Wm = np.eye(2, 3, dtype=np.float32)
        for i in range(self.REF, self.F0 - 1, -1):
            Wm, _ = ecc(rs, small(fr(i)), Wm, em); self.warps[i] = up(Wm)
        Wm = np.eye(2, 3, dtype=np.float32)
        for i in range(self.REF + 1, self.F1 + 1):
            Wm, _ = ecc(rs, small(fr(i)), Wm, em); self.warps[i] = up(Wm)
        # ribbon reference (frame 5718, settled)
        r2 = fr(5718).astype(np.int16); red = (r2[..., 2] > 150) & (r2[..., 1] < 70); red[:600] = False; red[:, :600] = False
        ys, xs = np.nonzero(red); self.rb_c = np.array([xs.mean(), ys.mean()])
        self.rb_layer = text_layer(W, H, [("ENVÍO GRATIS*", fit("m900", "ENVÍO GRATIS*", 330, 32), (255, 255, 255))], (824, 870), -45.0)
    def apply(self, frame, i):
        if not (self.F0 <= i <= self.F1): return frame
        H, W = frame.shape[:2]; Wf = self.warps.get(i, np.eye(2, 3, dtype=np.float32))
        S = cv2.warpAffine(self.S, Wf, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        M = cv2.warpAffine(self.mask, Wf, (W, H), flags=cv2.INTER_LINEAR)[..., None]
        f8 = frame.astype(np.int16); red = (f8[..., 2] > 140) & (f8[..., 1] < 80); red[:600] = False; red[:, :550] = False
        rb = cv2.morphologyEx(red.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)).astype(bool)
        if rb.sum() > 1500: M[rb] = 0          # the ribbon stays over the sticker
        out = frame.astype(np.float32) * (1 - M) + S * M
        if rb.sum() > 1500:
            wt = (f8.min(2) > 170) & cv2.dilate(rb.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
            out = inpaint(out, cv2.dilate(wt.astype(np.uint8), np.ones((5, 5), np.uint8)), 4)
            ys, xs = np.nonzero(rb); d = np.array([xs.mean(), ys.mean()]) - self.rb_c
            A = cv2.warpAffine(self.rb_layer, np.float32([[1, 0, d[0]], [0, 1, d[1]]]), (W, H))
            A[..., 3] *= cv2.erode(rb.astype(np.uint8), np.ones((3, 3), np.uint8))
            out = over(out, A)
        return np.clip(out, 0, 255).astype(np.uint8)

class LowerThird:
    """'Dr. Adams, DPM' / blue bar 'PODIATRIST PHYSICIAN' (frames 588-700) -> 'Dra. Adams, DPM' / 'DOCTORA EN PODOLOGÍA' (StefanBrain G1).
    The original types each line letter by letter with a cursor (bar fades in 593-597), holds, and fades out 671-678. Per frame the
    English typed length and the bar's opacity are read off the ORIGINAL frame and the Spanish follows them; the English letters are
    filled from frame 685 (same locked-off shot, name tag gone) where the surroundings agree, else inpainted.
    Face: Arial Bold (Liberation Sans Bold), measured: heading cap height 73 px (x 28-837), bar 28-737 x 1436-1519 rgb(0,103,184),
    bar text cap 39 px from x 50, drop shadow black offset (7,7)."""
    F0, F1, PLATE = 588, 700, 685
    EN1, EN2 = "Dr. Adams, DPM", "PODIATRIST PHYSICIAN"
    SP1, SP2 = "Dra. Adams, DPM", "DOCTORA EN PODOLOGÍA"
    LIB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
    # typed letters per line in the original (read frame by frame off the original, 2026-12-21); cursor shown through 603
    TYPED = {593: (3, 5), 594: (3, 7), 595: (4, 7), 596: (6, 9), 597: (7, 12), 598: (7, 15), 599: (7, 17), 600: (9, 17),
             601: (11, 18), 602: (14, 20), 603: (14, 20)}
    def __init__(self, cap):
        # plate: later frames of the same locked-off shot; each has an English caption somewhere in this area, so per pixel only
        # the frames whose caption letters (white fill / black outline inside that caption's box) miss the pixel are averaged
        ev = json.load(open("ho3/build/capevents.json")); acc = np.zeros((1920, 1080, 3), np.float64); wsum = np.zeros((1920, 1080), np.float64)
        for j in range(684, 988, 6):
            cap.set(cv2.CAP_PROP_POS_FRAMES, j); fj = cap.read()[1]; m = np.zeros((1920, 1080), np.uint8)
            for e in ev:
                if e["f0"] - 3 <= j <= e["f1"] + 3:
                    x0, y0, x1, y1 = e["box"]; m[max(0, y0 - 20):y1 + 20, max(0, x0 - 20):x1 + 20] = 1
            m = cv2.dilate(m, np.ones((9, 9), np.uint8)); w = (1 - m).astype(np.float64)
            acc += fj * w[..., None]; wsum += w
        self.plate = (acc / np.maximum(wsum, 1e-6)[..., None]).astype(np.float32); self.plate_cov = wsum
        cap.set(cv2.CAP_PROP_POS_FRAMES, 630); o = cap.read()[1].astype(np.float32)
        self.f1 = ImageFont.truetype(self.LIB, 106); self.f2 = ImageFont.truetype(self.LIB, 55); self.track2 = 1.2
        self.x1, self.base1 = 28, 1418; self.x2, self.base2 = 50, 1492; self.bar = (28, 1436, 737, 1519)
        d = np.abs(o - self.plate).max(2); ext = (o.min(2) > 200) | (o.max(2) < 100)
        m = np.zeros(d.shape, np.uint8); m[1326:1440, 0:1010] = ((d > 25) & ext)[1326:1440, 0:1010]
        self.mlet = cv2.dilate(m, np.ones((7, 7), np.uint8)) > 0                       # heading letters + shadow + cursor room
        x0, y0, x1, y1 = self.bar; mb = np.zeros(d.shape, np.uint8); mb[y0:y1 + 1, x0:x1 + 1] = (o.min(2) > 170)[y0:y1 + 1, x0:x1 + 1]
        self.mbar = cv2.dilate(mb, np.ones((5, 5), np.uint8)) > 0
    def w2(self, s): return sum(self.f2.getlength(ch) + self.track2 for ch in s) - (self.track2 if s else 0)
    def alpha(self, o):
        x0, y0, x1, y1 = self.bar
        return float(np.clip((o[y0 + 4:y1 - 4, 30:44, 0].astype(int) - o[y0 + 4:y1 - 4, 30:44, 2]).mean() / 184.0, 0, 1))
    def apply(self, frame, i, orig):
        if not (593 <= i <= 682): return frame
        al = self.alpha(orig) if i >= 640 else 1.0
        n1, n2 = self.TYPED.get(i, (len(self.EN1), len(self.EN2))); cursor = i in self.TYPED
        k1 = n1 if n1 <= 3 else (len(self.SP1) if n1 == len(self.EN1) else int(round(n1 * len(self.SP1) / len(self.EN1))))
        k2 = len(self.SP2) if n2 == len(self.EN2) else int(round(n2 * len(self.SP2) / len(self.EN2)))
        if i < 598: bal = self.alpha(orig)
        else: bal = al
        out = frame.astype(np.float32); o = orig.astype(np.float32)
        # 1) English heading out: the plate (same locked-off shot), lighting matched to this frame around the letters
        d = np.abs(o - self.plate).max(2); m = self.mlet & (d > 10); valid = self.plate_cov >= 2
        m[:, int(self.x1 + self.f1.getlength(self.EN1[:n1]) + 26):] = False          # only what the original has typed so far
        if m.any():
            ring = cv2.dilate(self.mlet.astype(np.uint8), np.ones((21, 21), np.uint8)).astype(bool) & ~self.mlet & (d < 30) & valid
            num = cv2.GaussianBlur(np.where(ring[..., None], out - self.plate, 0).astype(np.float32), (0, 0), 11)
            den = cv2.GaussianBlur(ring.astype(np.float32), (0, 0), 11)[..., None]
            fill = np.clip(self.plate + num / np.maximum(den, 1e-3), 0, 255); mv = m & valid; out[mv] = fill[mv]
            mi = (m & ~valid).astype(np.uint8)
            if mi.any(): out = cv2.inpaint(np.clip(out, 0, 255).astype(np.uint8), cv2.dilate(mi, np.ones((3, 3), np.uint8)), 5, cv2.INPAINT_TELEA).astype(np.float32)
        # 2) English bar letters out: the bar is flat, so its own colour around the letters fills them (Telea inside the bar)
        x0, y0, x1, y1 = self.bar
        if n2 > 0:
            R = o[..., 2]; med = np.median(R[y0 + 4:y1 - 4, x0 + 2:x1 - 2])
            mb = (self.mbar & (R > med + 50 * max(bal, .3))); mb[:, int(self.x2 + self.w2(self.EN2[:n2]) + 18):] = False; mb = mb.astype(np.uint8)
            if mb.any():
                sub = np.clip(out[y0 - 6:y1 + 7, x0 - 6:x1 + 7], 0, 255).astype(np.uint8)
                sm = cv2.dilate(mb[y0 - 6:y1 + 7, x0 - 6:x1 + 7], np.ones((5, 5), np.uint8))
                out[y0 - 6:y1 + 7, x0 - 6:x1 + 7] = cv2.inpaint(sub, sm, 4, cv2.INPAINT_TELEA).astype(np.float32)
        # 3) Spanish, same face, place, shadow, typing and fade
        L = Image.new("RGBA", OWH, (0, 0, 0, 0)); dr = ImageDraw.Draw(L); A = int(255 * al)
        x0, y0, x1, y1 = self.bar
        wfull = self.x2 + self.w2(self.SP2) + 20
        if wfull > x1: dr.rectangle([x1 + 1, y0, int(wfull), y1], fill=(0, 103, 184, int(255 * bal)))
        if k1:
            t = self.SP1[:k1]; top = self.f1.getbbox("D")[1]; y = self.base1 - self.f1.getbbox("D")[3]
            dr.text((self.x1 + 7, y + 7), t, font=self.f1, fill=(0, 0, 0, A)); dr.text((self.x1, y), t, font=self.f1, fill=(255, 255, 255, A))
            if cursor: cx = self.x1 + self.f1.getlength(t) + 6; dr.rectangle([cx, y + top - 6, cx + 4, self.base1 + 8], fill=(255, 255, 255, A))
        if k2:
            y = self.base2 - self.f2.getbbox("D")[3]; x = self.x2
            for ch in self.SP2[:k2]: dr.text((x, y), ch, font=self.f2, fill=(255, 255, 255, A)); x += self.f2.getlength(ch) + self.track2
            if cursor: dr.rectangle([x + 3, y + self.f2.getbbox("D")[1] - 4, x + 6, self.base2 + 5], fill=(255, 255, 255, A))
        return np.clip(over(out, np.array(L).astype(np.float32)), 0, 255).astype(np.uint8)
class FootLabels:
    """Callout labels inside the 3D foot animation (shot 3153-3245): 'Plantar Fascia' -> 'Fascia Plantar' (StefanBrain G4) and
    'Arch Support' -> 'Soporte de Arco' (G5). They ride the camera move, so each frame the label box is found by multi-scale
    template matching against a settled frame; the English letters (brighter than the box) are inpainted from the box and the
    Spanish is drawn in the same light sans at the matched scale, revealed as far as the English is (typing / decode effect)."""
    SPEC = [dict(f0=3150, f1=3220, ref=3180, box=(586, 766, 914, 854), sp="Fascia Plantar", typed=3171, start="hold"),
            dict(f0=3206, f1=3246, ref=3222, box=(56, 886, 368, 990), sp="Soporte de Arco", area=(0, 650, 720, 1350), typed=3224, start="extrapolate", show=(3209, 3222))]
    FONT = "../../fonts/Inter-600.ttf"
    def __init__(self, cap):
        self.L = []
        for sp in self.SPEC:
            cap.set(cv2.CAP_PROP_POS_FRAMES, sp["ref"]); fr = cap.read()[1]
            box = sp["box"] or self.find_box(fr)
            x0, y0, x1, y1 = box; T = cv2.cvtColor(fr[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY)
            g = T.astype(int); inner = g[8:-8, 8:-8]; med = np.median(inner); tm = inner > med + 45
            ys, xs = np.nonzero(tm); tb = (xs.min() + 8, ys.min() + 8, xs.max() + 8, ys.max() + 8)
            col = fr[y0:y1, x0:x1][8:-8, 8:-8][tm].reshape(-1, 3).mean(0)
            tmk = np.zeros(T.shape, np.uint8); tmk[8:-8, 8:-8] = tm; T0 = cv2.inpaint(T, cv2.dilate(tmk, np.ones((5, 5), np.uint8)), 3, cv2.INPAINT_TELEA)
            self.L.append(dict(sp, box=box, T=T, T0=T0, tb=tb, col=col, prev=None, vel=(0, 0)))
        self.track(cap)
    def track(self, cap):
        """positions for every frame: confident matches of the text template (>= 0.6); before the first one the box is held
        (the camera is still while the label types in), after the last one it carries on at its last velocity (blurred exit)"""
        cp = "ho3/build/footlabels.json"
        if os.path.exists(cp): P = json.load(open(cp))
        else:
            P = []
            for L in self.L:
                cap.set(cv2.CAP_PROP_POS_FRAMES, L["f0"]); good = {}; L["prev"] = None
                for i in range(L["f0"], L["f1"] + 1):
                    g = cv2.cvtColor(cap.read()[1], cv2.COLOR_BGR2GRAY); v, pos = self.locate1(L, g, "T")
                    if pos is not None and v >= 0.6: good[i] = pos; L["prev"] = pos
                ks = sorted(good); pos = {}; print(L["sp"], "confident frames", ks)
                for i in range(L["f0"], L["f1"] + 1):
                    if i in good: pos[i] = good[i]
                    elif i < ks[0]:
                        if L["start"] == "hold": pos[i] = good[ks[0]]
                        else:
                            a, b = good[ks[1]], good[ks[0]]; n = ks[0] - i; d = ks[1] - ks[0]
                            pos[i] = (b[0] + (b[0] - a[0]) * n / d, b[1] + (b[1] - a[1]) * n / d, b[2])
                    elif i > ks[-1]:
                        a, b = good[ks[-2]], good[ks[-1]]; n = i - ks[-1]; d = ks[-1] - ks[-2]
                        if n <= 10: pos[i] = (b[0] + (b[0] - a[0]) * n / d, b[1] + (b[1] - a[1]) * n / d, b[2])
                    else:
                        j0 = max(k for k in ks if k < i); j1 = min(k for k in ks if k > i); t = (i - j0) / (j1 - j0)
                        pos[i] = tuple(good[j0][q] * (1 - t) + good[j1][q] * t for q in range(3))
                P.append({str(k): [float(x) for x in v] for k, v in pos.items()})
            json.dump(P, open(cp, "w"))
        for L, p in zip(self.L, P): L["pos"] = {int(k): v for k, v in p.items()}   # template without its text: matches while typing / blurred
    def find_box(self, fr):
        """the label box in the reference frame: the largest dark-teal rectangle with bright text, in the left half"""
        g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY); b = (g > 170).astype(np.uint8)
        b[:500] = 0; b[1250:] = 0; b[:, 600:] = 0
        n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(b, np.ones((9, 25), np.uint8)))
        k = max(range(1, n), key=lambda q: st[q, 4] if st[q, 2] < 500 and st[q, 3] < 120 else 0)
        x, y, w, h, _ = st[k]; return (int(x - 20), int(y - 22), int(x + w + 20), int(y + h + 22))
    def locate(self, L, g):
        v, p = self.locate1(L, g, "T")
        if v >= 0.5: return v, p
        v0, p0 = self.locate1(L, g, "T0")       # while typing / scrambled / blurred: the box without its text
        return (v0, p0) if v0 > v else (v, p)
    def locate1(self, L, g, key):
        best = (0, None)
        for sc in np.arange(0.7, 1.5, 0.04):
            T = cv2.resize(L[key], None, fx=sc, fy=sc)
            if L["prev"] is not None:
                px, py, _ = L["prev"]; xa, ya = max(0, int(px - 160)), max(0, int(py - 160)); xb, yb = min(1080, int(px + T.shape[1] + 160)), min(1920, int(py + T.shape[0] + 160))
            else: xa, ya, xb, yb = L.get("area", (0, 300, 1080, 1400))
            R = g[ya:yb, xa:xb]
            if R.shape[0] <= T.shape[0] or R.shape[1] <= T.shape[1]: continue
            r = cv2.matchTemplate(R, T, cv2.TM_CCOEFF_NORMED); _, v, _, loc = cv2.minMaxLoc(r)
            if v > best[0]: best = (v, (loc[0] + xa, loc[1] + ya, sc))
        return best
    def apply(self, frame, i):
        out = frame
        for L in self.L:
            if not (L["f0"] <= i <= L["f1"]): continue
            pos = L["pos"].get(i)
            if pos is None: continue
            x, y, sc = int(round(pos[0])), int(round(pos[1])), pos[2]
            if x < 0 or y < 0: continue
            h, w = (np.array(L["T"].shape) * sc).astype(int); h, w = (np.array(L["T"].shape) * sc).astype(int)
            sub = out[y:y + h, x:x + w].copy(); gi = cv2.cvtColor(sub, cv2.COLOR_BGR2GRAY).astype(int)
            e = max(3, int(8 * sc)); inner = np.zeros_like(gi, bool); inner[e:-e, e:-e] = True
            med = np.median(gi[inner]); m = (inner & (gi > med + 35)).astype(np.uint8)
            if m.sum() < 5 or ("show" in L and i < L["show"][0]): continue
            cols = np.flatnonzero(m.sum(0) > 0); tx0, ty0, tx1, ty1 = [v_ * sc for v_ in L["tb"]]
            frac = np.clip((cols.max() - tx0) / max(tx1 - tx0, 1), 0, 1)
            sub = cv2.inpaint(sub, cv2.dilate(m, np.ones((5, 5), np.uint8)), 3, cv2.INPAINT_TELEA)
            # Spanish: cap height of the English, narrowed if needed to the English text width + 6 %
            size = 60; f = ImageFont.truetype(self.FONT, size); maxw = (tx1 - tx0) * 1.0
            while tw(f, L["sp"]) > maxw and size > 6: size -= 1; f = ImageFont.truetype(self.FONT, size)
            k = len(L["sp"]) if (frac > 0.92 or i >= L["typed"]) else int(round(frac * len(L["sp"])))
            if "show" in L:      # Arch Support: empty box until 3209, then the text decodes in by 3222 (read off the original)
                a_, b_ = L["show"]; k = 0 if i < a_ else min(len(L["sp"]), int(round(len(L["sp"]) * (i - a_ + 1) / (b_ - a_))))
            t = L["sp"][:k]
            if t:
                im = Image.fromarray(cv2.cvtColor(sub, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(im)
                cx = (tx0 + tx1) / 2; x_ = cx - tw(f, L["sp"]) / 2 - f.getbbox(L["sp"])[0]
                bb = f.getbbox("Sop"); top = bb[1] - (h / 2 - (bb[3] - bb[1]) / 2 - ty0)   # cap block centred in the box, as the English sits
                c = tuple(int(q) for q in L["col"][::-1])
                d.text((x_, ty0 - top), t, font=f, fill=c); sub = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
            out = out.copy(); out[y:y + h, x:x + w] = sub
        return out

OWH = (1080, 1920)

def load(src="ho3/reference/ORIGINAL_EN.mp4"):
    c = cv2.VideoCapture(src)
    def fr(i): c.set(cv2.CAP_PROP_POS_FRAMES, i); return c.read()[1]
    ec = EndCard(fr(EndCard.REF)); ec.track_intro(c)
    return ec, Sticker(c), LowerThird(c), FootLabels(c)

if __name__ == "__main__" and sys.argv[1:] == ["test"]:
    ec, st, lt, fl = load(); c = cv2.VideoCapture("ho3/reference/ORIGINAL_EN.mp4"); rows = []
    if os.environ.get("FL"):
      rows = []; c.set(cv2.CAP_PROP_POS_FRAMES, 3150)
      for i in range(3150, 3247):
          f = c.read()[1]; g = fl.apply(f, i)
          if i in (3156, 3160, 3166, 3180, 3200, 3208, 3212, 3216, 3222, 3230, 3238, 3244): rows.append(np.hstack([cv2.resize(f, (360, 640)), cv2.resize(g, (360, 640))]))
      cv2.imwrite("qa/gfx_fl.jpg", np.vstack([np.hstack(rows[k:k + 3]) for k in range(0, 12, 3)])); sys.exit()
    if os.environ.get("LT"):
      for i in (593, 596, 598, 601, 603, 630, 670, 674, 678):
        c.set(cv2.CAP_PROP_POS_FRAMES, i); f = c.read()[1]; g = lt.apply(f.copy(), i, f)
        rows.append(np.hstack([f[1300:1560], g[1300:1560]]))
      cv2.imwrite("qa/gfx_lt.jpg", np.vstack(rows)); sys.exit()
    for i in (6176, 6186, 6200, 6400, 5651, 5655, 5690, 5704, 5718):
        c.set(cv2.CAP_PROP_POS_FRAMES, i); f = c.read()[1]
        g = ec.apply(f, i) if i >= 6170 else st.apply(f, i)
        rows.append(np.hstack([cv2.resize(f, (360, 640)), cv2.resize(g, (360, 640))]))
    for k in range(0, len(rows), 3): cv2.imwrite(f"qa/gfx_test_{k // 3}.jpg", np.vstack(rows[k:k + 3]) if len(rows[k:k + 3]) == 3 else np.vstack(rows[k:]))
    cv2.imwrite("qa/gfx_endcard_S.png", np.clip(ec.S, 0, 255).astype(np.uint8))
    print("ok")
