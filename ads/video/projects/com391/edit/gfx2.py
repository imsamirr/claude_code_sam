"""v2 text replacement on ORIGINAL frames (spanish-ads step 6): nothing in the picture changes except the words.
Each function takes the original frame (numpy RGB uint8, 1080x1920) and returns it with that text element in Spanish, same place, same design.
    python edit/gfx2.py test <frame> [...]  -> build/look/t_<frame>.jpg (original | Spanish)"""
import json, os, sys, re
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__)); from rows import END_CARD, STICKER, LOWER_THIRD
W, H = 1080, 1920
_f = {}
def font(n, s):
    s = int(round(s))
    if (n, s) not in _f: _f[(n, s)] = ImageFont.truetype(f"edit/fonts/{n}.ttf" if os.path.exists(f"edit/fonts/{n}.ttf") else f"/usr/share/fonts/truetype/dejavu/{n}.ttf", s)
    return _f[(n, s)]
# ---------------- captions ----------------
CAP_FS, CAP_PAD, CAP_MAXW, CAP_R = 75, 23, 1068, 24      # measured on the original: Montserrat Bold 75 px, 23 px side padding, boxes up to ~1075 px wide, 120 px tall
def split2(text):
    ws = text.split(); f = font("Montserrat-Bold", CAP_FS)
    if len(ws) < 2: return [text]
    best = min(range(1, len(ws)), key=lambda i: abs(f.getlength(" ".join(ws[:i])) - f.getlength(" ".join(ws[i:]))))
    return [" ".join(ws[:best]), " ".join(ws[best:])]
def caption_layout(el, text):
    """-> [(line text, font size, box)], resized? ; one entry per ORIGINAL line box"""
    lines = el["lines"]; parts = [text] if len(lines) == 1 else split2(text)
    out = []; resized = False
    if len(parts) < len(lines):           # one word for a two-line label: one box over both original lines
        b = [min(l["box"][0] for l in lines), min(l["box"][1] for l in lines), max(l["box"][2] for l in lines), max(l["box"][3] for l in lines)]
        lines = [{"box": b}]
    for l, t in zip(lines, parts):
        fs = CAP_FS; x0, y0, x1, y1 = l["box"]; cx = (x0 + x1) / 2
        while font("Montserrat-Bold", fs).getlength(t) + 2 * CAP_PAD > CAP_MAXW and fs > 40: fs -= 1; resized = True
        tw = font("Montserrat-Bold", fs).getlength(t) + 2 * CAP_PAD
        if tw > x1 - x0: x0, x1 = cx - tw / 2, cx + tw / 2
        if x0 < 4: x1 += 4 - x0; x0 = 4
        if x1 > W - 4: x0 -= x1 - (W - 4); x1 = W - 4
        out.append((t, fs, [x0, y0, x1, y1]))
    return out, resized
def draw_caption(img, el, text):
    lay, _ = caption_layout(el, text); d = ImageDraw.Draw(img)
    for t, fs, b in lay: d.rounded_rectangle((b[0] - 1, b[1] - 1, b[2] + 1, b[3] + 1), CAP_R, fill=(255, 255, 255))
    for t, fs, b in lay:
        f = font("Montserrat-Bold", fs); bb = d.textbbox((0, 0), "Hxg", font=f); tw = f.getlength(t)
        d.text(((b[0] + b[2]) / 2 - tw / 2, (b[1] + b[3]) / 2 - (bb[1] + bb[3]) / 2 - 2), t, font=f, fill=(0, 0, 0))
# ---------------- lower third (16.2-19.2 s): only the blue bar's words change ----------------
LT_BAR = (28, 1144, 738, 1202); LT_TX = (50, 667)        # bar rect; x where the English line starts and its full width
def lower_third(a):
    """Subtracts the white English letters from the bar at whatever opacity the bar has in this frame, then types the Spanish in at the same progress."""
    x0, y0, x1, y1 = LT_BAR; reg = a[y0:y1, x0:x1].astype(np.float32); R = reg[..., 0]
    blue = (reg[..., 2] - reg[..., 0] > 40)
    if blue[2:6].mean() < 0.5: return False
    ex = R - cv2.morphologyEx(R, cv2.MORPH_OPEN, np.ones((17, 17), np.uint8)); ex[ex < 6] = 0     # the letters' white on top of the bar
    if ex.max() < 30: return True
    cols = np.where((ex > 0.5 * ex.max()).sum(0) >= 3)[0]
    if len(cols) == 0: return True
    al = float(min(1.0, np.percentile(ex[ex > 0], 97) / 250.0)); p = min(1.0, (cols.max() + x0 - LT_TX[0]) / LT_TX[1])
    out = reg - ex[..., None] * np.array([1.0, 152 / 255, 71 / 255], np.float32)
    mk = cv2.dilate((ex > 5).astype(np.uint8) * 255, np.ones((7, 7), np.uint8)); mk[:, :6] = 0; mk[:, -6:] = 0      # letter edges: rebuilt from the bar around them
    out = cv2.inpaint(np.clip(out, 0, 255).astype(np.uint8), mk, 4, cv2.INPAINT_TELEA).astype(np.float32)
    es = LOWER_THIRD[1]; n = len(es) if p > 0.96 else int(round(p * len(es)))
    f = font("DejaVuSans-Bold", 51); m = Image.new("L", (x1 - x0, y1 - y0), 0); ImageDraw.Draw(m).text((LT_TX[0] - x0, 5), es[:n], font=f, fill=255)
    cov = np.array(m, np.float32)[..., None] / 255.0 * al; out = out + cov * np.array([255.0, 152, 71], np.float32)
    a[y0:y1, x0:x1] = np.clip(out, 0, 255).astype(np.uint8); return True
# ---------------- offer sticker (211.87-213.97 s): "40%" stays, "OFF" and the ribbon words change ----------------
def sticker(a):
    g = a.astype(int); blk = ((g.max(2) < 60)).astype(np.uint8); blk[:560] = 0; blk[1250:] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(blk, 8)
    comps = sorted([st[i] for i in range(1, n) if st[i][3] > 250], key=lambda c: -c[4])[:2]
    if len(comps) == 2:
        z = max(comps, key=lambda c: c[0]); zx, zy, zw, zh = [float(v) for v in z[:4]]            # the "0": everything else sits at a fixed place relative to it
        four = min(comps, key=lambda c: c[0]); sc = zw / 278.0
        # the first digit: the original's "4" becomes the current offer's digit, same heavy black figure with the white outline
        num = STICKER.split("\n")[0]
        if num[0] != "4":
            fm = (lab == [i for i in range(1, n) if st[i][0] == four[0] and st[i][1] == four[1] and st[i][4] == four[4]][0]).astype(np.uint8) * 255
            ow = int(0.11 * zw) | 1; fm = cv2.dilate(fm, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * ow + 1, 2 * ow + 1)))
            zmask = (lab == [i for i in range(1, n) if st[i][0] == z[0] and st[i][1] == z[1] and st[i][4] == z[4]][0]).astype(np.uint8) * 255
            fm[cv2.dilate(zmask, np.ones((5, 5), np.uint8)) > 0] = 0                                # never touch the "0" itself
            small = cv2.resize(a, (W // 4, H // 4), interpolation=cv2.INTER_AREA); sm = cv2.resize(fm, (W // 4, H // 4), interpolation=cv2.INTER_NEAREST)
            fill = cv2.resize(cv2.GaussianBlur(cv2.inpaint(small, sm, 9, cv2.INPAINT_TELEA), (0, 0), 6), (W, H), interpolation=cv2.INTER_CUBIC)
            soft = cv2.GaussianBlur(fm, (0, 0), 3)[..., None] / 255.0; a[:] = (a * (1 - soft) + fill * soft).astype(np.uint8)
            img = Image.fromarray(a); d = ImageDraw.Draw(img); fx, fy, fw, fh = [float(v) for v in four[:4]]; s6 = 40
            while True:
                bb = d.textbbox((0, 0), num[0], font=font("Montserrat-Black", s6 + 2))
                if bb[3] - bb[1] >= zh: break
                s6 += 2
            f6 = font("Montserrat-Black", s6); bb = d.textbbox((0, 0), num[0], font=f6); x6 = zx - 0.035 * zw - (bb[2] - bb[0]); stw = int(0.062 * zw)
            d.text((x6 - bb[0], zy - bb[1]), num[0], font=f6, fill=(8, 8, 8), stroke_width=stw, stroke_fill=(255, 255, 255)); d.text((x6 - bb[0], zy - bb[1]), num[0], font=f6, fill=(8, 8, 8))
            if sc > 1.08:
                k = int(min(61, 8 * (sc - 1) * 10)) | 1; xa, ya, xb, yb = [int(min(max(0, v), 1900)) for v in (x6 - 2 * stw, zy - 2 * stw, zx, zy + zh + 2 * stw)]
                o6 = np.array(img); o6[ya:yb, xa:xb] = cv2.GaussianBlur(o6[ya:yb, xa:xb], (k, k), 0); img = Image.fromarray(o6)
            a[:] = np.array(img)
        x0, y0, x1, y1 = zx + 1.0755 * zw, zy + 0.793 * zh, zx + 1.9676 * zw, zy + 1.0 * zh; hh = y1 - y0
        img = Image.fromarray(a); d = ImageDraw.Draw(img); m = 0.30 * hh
        d.rounded_rectangle((x0 - m, y0 - 0.5 * m, x1 + m, y1 + 0.5 * m), 0.35 * hh, fill=(255, 255, 255))           # the sticker's own white, over "OFF"
        l2 = STICKER.split("\n")[1]; s = 10                                                                          # the small word under the percent sign
        while font("Montserrat-Black", s + 1).getlength(l2) < (x1 - x0) + 1.0 * m: s += 1
        f2 = font("Montserrat-Black", s); bb = d.textbbox((0, 0), l2, font=f2); d.text(((x0 + x1) / 2 - (bb[0] + bb[2]) / 2, (y0 + y1) / 2 - (bb[1] + bb[3]) / 2), l2, font=f2, fill=(8, 8, 8))
        o = np.array(img)
        if sc > 1.08:                                   # while the sticker zooms in it is motion-blurred: blur the new words the same way
            k = int(min(41, 6 * (sc - 1) * 10)) | 1; xa, ya, xb, yb = [int(max(0, v)) for v in (x0 - 2 * m, y0 - 2 * m, x1 + 2 * m, y1 + 2 * m)]
            o[ya:yb, xa:xb] = cv2.GaussianBlur(o[ya:yb, xa:xb], (k, k), 0)
        a[:] = o
    # ribbon
    g = a.astype(int); red = ((g[..., 0] > 150) & (g[..., 1] < 70) & (g[..., 2] < 80)).astype(np.uint8); red[:560] = 0; red[1250:] = 0
    if red.sum() > 14000:
        ys, xs = np.where(red > 0); hull = cv2.convexHull(np.stack([xs, ys], 1).astype(np.int32)); mk = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(mk, hull, 255)
        inner = (mk > 0) & (red == 0) & (g.min(2) > 110)                    # white letters on the ribbon
        if inner.sum() > 300:
            med = np.median(a[red > 0], 0); a[cv2.dilate(inner.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0] = med
            vx, vy, cx, cy = cv2.fitLine(np.stack([xs, ys], 1).astype(np.float32), cv2.DIST_L2, 0, 0.01, 0.01).ravel(); ang = float(np.degrees(np.arctan2(vy, vx)))
            if ang < -90 or ang > 90: ang += 180
            proj = (xs - cx) * vx + (ys - cy) * vy; L = proj.max() - proj.min(); T = red.sum() / max(1.0, L)
            t = END_CARD["badges"][1].replace("\n", " ") + "*"; s = 10
            while font("Montserrat-ExtraBold", s + 1).getlength(t) < 0.66 * L and s < T * 0.52: s += 1
            f3 = font("Montserrat-ExtraBold", s); tw = int(f3.getlength(t)) + 8; tile = Image.new("RGBA", (tw, int(s * 1.5)), (0, 0, 0, 0)); ImageDraw.Draw(tile).text((4, 0), t, font=f3, fill=(255, 255, 255, 255))
            tile = tile.rotate(-ang, expand=True, resample=Image.BICUBIC); mid = (proj.max() + proj.min()) / 2
            img = Image.fromarray(a); img.paste(tile, (int(cx + mid * vx - tile.width / 2), int(cy + mid * vy - tile.height / 2)), tile); a[:] = np.array(img)
# ---------------- end card (227.6 s to the end): every word replaced on the original animated card ----------------
NAVY = (22, 27, 105); _seal = None
def seal_img(size):
    global _seal
    if _seal is None:
        import math
        R = 300; im = Image.new("RGBA", (2 * R, 2 * R), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for i in range(R, 0, -1):
            t = i / R; k = abs(math.sin(t * 9)); d.ellipse((R - i, R - i, R + i, R + i), fill=(int(250 - 70 * k), int(200 - 62 * k), int(74 - 34 * k), 255) if t > 0.70 else (16, 16, 16, 255))
        d.ellipse((R * 0.30, R * 0.30, R * 1.70, R * 1.70), outline=(246, 200, 80, 255), width=6)
        y = R - 150
        for ln, sz, col in zip(END_CARD["badges"][0].split("\n"), (66, 58, 92), ((255, 255, 255), (255, 255, 255), (250, 205, 90))):
            f = font("Montserrat-ExtraBold", sz)
            while f.getlength(ln) > R * 1.28: sz -= 1; f = font("Montserrat-ExtraBold", sz)
            bb = d.textbbox((0, 0), ln, font=f); d.text((R - (bb[2] + bb[0]) / 2, y - bb[1]), ln, font=f, fill=col + (255,)); y += bb[3] - bb[1] + 26
        _seal = im
    return _seal.resize((size, size), Image.LANCZOS)
def _wipe(a, box, mask_fn, grow=9):
    x0, y0, x1, y1 = box; roi = a[y0:y1, x0:x1]; m = mask_fn(roi.astype(int)).astype(np.uint8) * 255; n = int((m > 0).sum())
    if n == 0: return 0
    m = cv2.dilate(m, np.ones((grow, grow), np.uint8)); out = cv2.inpaint(roi, m, 7, cv2.INPAINT_TELEA)
    bl = cv2.GaussianBlur(out, (0, 0), 5); mm = cv2.GaussianBlur(m, (0, 0), 4)[..., None] / 255.0
    a[y0:y1, x0:x1] = (out * (1 - mm) + bl * mm).astype(np.uint8); return n
def _ctext(img, txt, cx, cy, f, fill, alpha=1.0, stroke=0, sfill=None):
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov); bb = d.textbbox((0, 0), txt, font=f, stroke_width=stroke)
    d.text((cx - (bb[0] + bb[2]) / 2, cy - (bb[1] + bb[3]) / 2), txt, font=f, fill=fill + (int(255 * alpha),), stroke_width=stroke, stroke_fill=(sfill + (int(255 * alpha),)) if sfill else None)
    img.paste(ov, (0, 0), ov)
def end_card(a, f=99999):
    g = a.astype(int)
    dark = lambda r: (r.sum(2) < 400) & (r[..., 2] > r[..., 0] + 12)                 # navy ink
    # bar first (its navy would count as headline ink otherwise)
    br = g[596:732, 120:960]; nav = ((br.sum(2) < 330) & (br[..., 2] > br[..., 0] + 25)).astype(np.uint8)
    rows = np.where(nav.mean(1) > 0.35)[0]; bar = None
    if len(rows) > 30:
        cols = np.where(nav[rows.min():rows.max() + 1].mean(0) > 0.5)[0]
        if len(cols) > 200: bar = (int(cols.min()) + 120, int(rows.min()) + 596, int(cols.max()) + 121, int(rows.max()) + 597)
    if bar is None and nav.sum() > 150:               # the bar while it pops in (too small to redraw): soften it so its English is unreadable
        a[600:730, 150:930] = cv2.GaussianBlur(a[600:730, 150:930], (0, 0), 7)
    n_head = _wipe(a, (150, 370, 930, 600), dark)
    img = Image.fromarray(a); d = ImageDraw.Draw(img)
    if n_head > 400:
        al = min(1.0, n_head / 30000.0); hl = END_CARD["headline"].split(); l1, l2 = " ".join(hl[:-1]), hl[-1]
        s1 = 116
        while font("BebasNeue-Regular", s1).getlength(l1) > 700: s1 -= 2
        s2 = 132
        while font("BebasNeue-Regular", s2).getlength(l2) > 700: s2 -= 2
        _ctext(img, l1, 540, 438, font("BebasNeue-Regular", s1), NAVY, al); _ctext(img, l2, 540, 540, font("BebasNeue-Regular", s2), NAVY, al)
    if bar:
        x0, y0, x1, y1 = bar; d = ImageDraw.Draw(img); d.rounded_rectangle((x0 + 6, y0 + 6, x1 - 6, y1 - 6), 6, fill=tuple(int(v) for v in np.median(a[y0 + 3:y0 + 8, x0 + 40:x1 - 40].reshape(-1, 3), 0)))
        s = 64
        while font("Montserrat-ExtraBold", s).getlength(END_CARD["bar"]) > (x1 - x0) * 0.93: s -= 1
        _ctext(img, END_CARD["bar"], (x0 + x1) / 2, (y0 + y1) / 2 - 2, font("Montserrat-ExtraBold", s), (255, 255, 255))
    a[:] = np.array(img); g = a.astype(int)
    # guarantee seal
    sr = g[720:1090, 120:520]; gold = (sr[..., 0] > 170) & (sr[..., 1] > 120) & (sr[..., 2] < 120) & (sr[..., 0] - sr[..., 2] > 90)
    if f >= 6846 and gold.sum() > 2500:
        ys, xs = np.where(gold); cx, cy = (xs.min() + xs.max()) / 2 + 120, (ys.min() + ys.max()) / 2 + 720; D = int(max(xs.max() - xs.min(), ys.max() - ys.min()) * 1.10) + 8
        blk = g[int(cy - D / 2):int(cy + D / 2), max(0, int(cx - D / 2) - 40):int(cx + D / 2) + 40]; kk = np.where((blk.max(2) < 55).any(0))[0]     # the black "30 DAYS" band sticks out sideways
        if len(kk): D = max(D, int((kk.max() - kk.min()) * 1.04))
        sl = seal_img(D); img = Image.fromarray(a); img.paste(sl, (int(cx - D / 2), int(cy - D / 2)), sl); a[:] = np.array(img)
    # free shipping art
    blue = lambda r: ((r[..., 2] - r[..., 0] > 60) & (r[..., 2] > 110)) | ((r.sum(2) < 330) & (r[..., 2] > r[..., 0] + 12))
    n_fs = _wipe(a, (640, 705, 915, 935), blue, 13) if f >= 6845 else 0
    img = Image.fromarray(a)
    if n_fs > 1200:
        al = min(1.0, n_fs / 9000.0); l1, l2 = END_CARD["badges"][1].split("\n")
        _ctext(img, l1, 778, 790, font("BebasNeue-Regular", 86), (28, 104, 190), al, 5, (255, 255, 255)); _ctext(img, l2, 778, 872, font("BebasNeue-Regular", 94), (28, 104, 190), al, 5, (255, 255, 255))
    a[:] = np.array(img)
    n_dr = _wipe(a, (505, 1562, 935, 1636), lambda r: (r[..., 2] - r[..., 0] > 40) & (r.sum(2) < 520)) if f >= 6842 else 0
    if n_dr > 800:
        img = Image.fromarray(a); t = END_CARD["badges"][2].replace("\n", " "); s = 56
        while font("BebasNeue-Regular", s).getlength(t) > 392: s -= 1
        _ctext(img, t, 718, 1598, font("BebasNeue-Regular", s), (24, 78, 160), min(1.0, n_dr / 3500.0)); a[:] = np.array(img)
def test(frames):
    import subprocess
    E = json.load(open("build/elements.json"))
    for f in frames:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "reference/COM320_H1_EN.mp4", "-vf", f"select=eq(n\\,{f})", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        a = np.frombuffer(raw, np.uint8).reshape(H, W, 3).copy(); o = a.copy()
        if 480 <= f <= 580: lower_third(a)
        if 6356 <= f <= 6419: sticker(a)
        if f >= 6827: end_card(a, f)
        img = Image.fromarray(a)
        for e in E:
            if e["F0"] <= f < e["F1"]: draw_caption(img, e, "texto de prueba aquí" if len(e["lines"]) == 1 else "texto de prueba aquí en dos líneas")
        both = Image.new("RGB", (W * 2, H)); both.paste(Image.fromarray(o), (0, 0)); both.paste(img, (W, 0)); both.resize((W, H // 2)).save(f"build/look/t_{f}.jpg", quality=88)
if __name__ == "__main__" and sys.argv[1] == "test": test([int(x) for x in sys.argv[2:]])
