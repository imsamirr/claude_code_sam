"""COM578 = COM55 in Spanish (spanish-ads skill). Same shots, same order, COM55's own picture; Spanish voice, Spanish text, the doctor
re-mouthed to the Spanish (Kie volcengine on her own takes, edit/mk_lip.py). Only Skechers keeps a logo blur (user, 2026-12-14).
    python edit/build.py plan
    python edit/build.py body [--preview]          -> build/body_v.mp4  (shared by every opener)
    python edit/build.py opener A|B|C [--preview]  -> build/op_<X>_v.mp4
    python edit/build.py still body|A|B|C T        -> build/still_<X>_<T>.jpg
    python edit/build.py mux A|B|C                 -> out/COM578-ES-<X>.mp4 + .srt
Words: the brief's Spanish (StefanBrain) word for word (edit/lines.py); end-card labels from StefanBrain (stefanbrain/endcard_labels.md)."""
import json, subprocess, sys, os, re
import numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path

P = Path(__file__).resolve().parent.parent; os.chdir(P); sys.path.insert(0, str(P / "edit"))
from lines import DOC, MALE
W, H, FPS = 1080, 1920, 30
FONTS = P.parent.parent / "fonts"
CAPF = str(FONTS / "TikTokSans-600.ttf")            # COM55's caption face (measured: "Under $60" 264 px wide = 52 px)
CAPSZ = 64   # v1.3: a bit bigger than COM55's 52 px (user, 2026-12-22: "Can you make the text captions bit bigger")
BOXF = str(FONTS / "Inter-800.ttf"); BLACK = str(FONTS / "Montserrat-900.ttf"); COND = str(FONTS / "Anton-400.ttf")
REF = "reference/COM55_notion.mp4"
MUS = "build/demucs/htdemucs/com55/no_vocals.wav"
SP = json.load(open("edit/spans.json")); WD = json.load(open("vo/words.json"))
SRATE = 48000

# ---------------------------------------------------------------- words on screen
HOOK = {"A": (("Podóloga Califica Tenis", "Más Seguros Para +60"), None),        # v1.2: StefanBrain's 2-line fit of the brief's supers
        "B": (("Podóloga: Peores Tenis", "Para Mujeres De +60"), "HB"),         # (COM55's box holds 2 lines of ~23 characters)
        "C": (("Tenis Que Empeoran", "Tu Fascitis Plantar"), "HC")}
CENSOR = {"mS": "Skech*rs GoWalk", "mH": "H0ka Bondi", "mN": "New Bal*nce", "mB": "Bro0ks", "mV": "Vion1c", "mO": "Orth0feet"}  # COM55's own spellings (user, 2026-12-21: "Copy the original"; brief rule 8)
SCORE = {"Dos de diez.": "2/10", "Tres de diez.": "3/10", "Cuatro de diez.": "4/10", "Diez de diez.": "10/10"}
RIVALS = ["S", "H", "N", "B", "V", "O"]
CUT = {"S": "sk", "H": "hoka", "N": "nb", "B": "brooks", "V": "vionic", "O": "ortho"}
GAP = 0.15                                          # between off-camera lines
OPEN_N = 84                                         # COM55 frames 0-83: pointing take + the whip into the first rival
WHIP0 = 75                                          # the whip starts at frame 75 (title gone)

# b-roll: COM55 source cut -> Spanish anchor (line, word index). Each shot is stretched to its Spanish span (never sped up).
BROLL = [(43.50, ("P7b", 0)), (44.80, ("P7b", 4)), (45.73, ("P7b", 7)), (48.03, ("P7c", 0)), (52.17, ("P7c", 15)),
         (54.60, ("P7d", 0)), (57.37, ("P7e", 0)), (57.67, None), (58.53, None), (59.87, ("P7f", 4)),
         (62.77, ("P8a", 0)), (65.40, ("P8b", 3)), (66.63, ("P8b", 6)), (68.00, ("P8b", 9)), (69.47, ("P8c", 0)), (72.63, "END")]
END_LEN = 75.80 - 72.63
OFF = ["P7b", "P7c", "P7d", "P7e", "P7f", "P8a", "P8b", "P8c", "P8d"]

def dur(k): return sf.info(f"vo/{k}.wav").duration

# ---------------------------------------------------------------- timeline (body, t = 0 at the first rival)
def timeline():
    T = []; t = 0.0
    for r in RIVALS:
        s = SP[r]; T.append(dict(kind="lip", key=r, t0=t, dur=s["L"], src=s["src"], cut=CUT[r])); t += s["L"]
    s = SP["CW"]; T.append(dict(kind="lip", key="CW", t0=t, dur=s["L"], src=s["src"], cut="cw")); t += s["L"]
    lines = {}
    for k in OFF:
        lines[k] = t; t += dur(k) + GAP
    end0 = lines["P8d"] + dur("P8d") + 0.35
    # voice events (key, start)
    V = []
    for sg in T:
        if sg["key"] == "CW": V += [("C1", sg["t0"]), ("P7a", sg["t0"] + SP["CW"]["p7a_at"])]
        else: V += [("m" + sg["key"], sg["t0"]), (sg["key"], sg["t0"] + SP[sg["key"]]["doc_at"])]
    V += [(k, lines[k]) for k in OFF]
    # b-roll shots
    shots = []; anchors = []
    for c, an in BROLL:
        if an == "END": anchors.append((c, end0))
        elif an is None: anchors.append((c, None))
        else: anchors.append((c, lines[an[0]] + WD[an[0]][an[1]][1] - (0.05 if an[1] else 0)))
    for i, (c, ta) in enumerate(anchors):                                # internal cuts without an anchor keep their share of the block
        if ta is None:
            j0 = max(j for j in range(i) if anchors[j][1] is not None); j1 = min(j for j in range(i + 1, len(anchors)) if anchors[j][1] is not None)
            c0, t0_ = anchors[j0]; c1, t1_ = anchors[j1]; anchors[i] = (c, t0_ + (c - c0) / (c1 - c0) * (t1_ - t0_))
    anchors[0] = (anchors[0][0], lines["P7b"])
    for i in range(len(anchors) - 1):
        (c0, t0_), (c1, t1_) = anchors[i], anchors[i + 1]
        shots.append(dict(src0=c0, src1=c1, t0=t0_, t1=t1_, factor=max(1.0, (t1_ - t0_) / (c1 - c0))))
    shots.append(dict(src0=72.63, src1=75.80, t0=end0, t1=end0 + END_LEN, factor=1.0, end=True))
    return T, V, shots, end0 + END_LEN, lines

def caption_list(V):
    """the brief's words, cut like COM55: one phrase per caption, 3-5 words, the score as "2/10", rival names as COM55 spelled them"""
    caps = []
    for k, t0 in V:
        if k.startswith("m"):
            w = WD[k]; caps.append([t0 + w[0][1], t0 + w[-1][2], CENSOR[k]]); continue
        ws = WD[k]; phrases, cur = [], []
        for w in ws:
            cur.append(w)
            if w[0][-1] in ".,?:!": phrases.append(cur); cur = []
        if cur: phrases.append(cur)
        for ph in phrases:
            txt = " ".join(x[0] for x in ph)
            if txt in SCORE: caps.append([t0 + ph[0][1], t0 + ph[-1][2], SCORE[txt]]); continue
            n = len(ph); k2 = 1 if n <= 5 else int(np.ceil(n / 4.5))
            f52 = font(CAPF, CAPSZ); wd = lambda ws: f52.getbbox(" ".join(x[0] for x in ws).rstrip(",:"))[2]
            while True:                                               # 3-5 words, and every chunk fits COM55's caption slot on one line
                sizes = [n // k2 + (1 if j < n % k2 else 0) for j in range(k2)]; chunks = []; a = 0
                for sz in sizes: chunks.append(ph[a:a + sz]); a += sz
                if all(wd(c) <= SLOT for c in chunks) or k2 >= n: break
                k2 += 1
            for ch in chunks:
                caps.append([t0 + ch[0][1], t0 + ch[-1][2], " ".join(x[0] for x in ch).rstrip(",:")])
    caps.sort(key=lambda c: c[0])
    for i in range(len(caps) - 1):
        caps[i][1] = caps[i + 1][0] if caps[i + 1][0] - caps[i][1] < 0.6 else caps[i][1] + 0.25
    return caps

# ---------------------------------------------------------------- drawing helpers
def font(p, s): return ImageFont.truetype(p, s)
def blend(fr, layer, x, y, alpha=1.0):
    h, w = layer.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    l = layer[y0 - y:y1 - y, x0 - x:x1 - x]; a = l[..., 3:4].astype(np.float32) / 255.0 * alpha
    fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1].astype(np.float32) * (1 - a) + l[..., :3] * a).astype(np.uint8)

def caption_layer(text, size=CAPSZ, maxw=99999):   # v1.2: COM55's own size and look (spanish-ads, user on DECWK2-ES 2026-12-21); one line, chunks fit SLOT
    """COM55's caption: white, no box, soft dark shadow, centred, wraps to two lines when long"""
    f = font(CAPF, size); words = text.split(); lines = [text]
    wd = lambda s: f.getbbox(s)[2] - f.getbbox(s)[0]
    if wd(text) > maxw and len(words) > 1:
        k = min(range(1, len(words)), key=lambda i: max(wd(" ".join(words[:i])), wd(" ".join(words[i:]))))
        lines = [" ".join(words[:k]), " ".join(words[k:])]
    lh = int(size * 1.12); w = max(wd(l) for l in lines) + 60; h = lh * len(lines) + 50
    sh = Image.new("RGBA", (w, h)); ds = ImageDraw.Draw(sh); im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        x = (w - wd(l)) // 2 - f.getbbox(l)[0]; y = 25 + i * lh
        ds.text((x + 1, y + 3), l, font=f, fill=(0, 0, 0, 200), stroke_width=2, stroke_fill=(0, 0, 0, 200))
        d.text((x, y), l, font=f, fill=(255, 255, 255, 255), stroke_width=2, stroke_fill=(25, 25, 25, 235))   # COM55's thin dark edge
    out = Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)), im)
    return np.asarray(out)

def box_layer(lines, size, fg=(0, 0, 0), bg=(255, 255, 255), padx=34, pady=22, rad=26, fnt=BLACK, maxw=940, spacing=12, minw=0, minh=0, shadow=True):
    f = font(fnt, size)
    while max(f.getbbox(l)[2] - f.getbbox(l)[0] for l in lines) > maxw - 2 * padx: size -= 2; f = font(fnt, size)
    asc, desc = f.getmetrics(); lh = asc + desc + spacing
    tw = max(f.getbbox(l)[2] - f.getbbox(l)[0] for l in lines); w = max(minw, tw + 2 * padx); h = max(minh, lh * len(lines) - spacing + 2 * pady)
    im = Image.new("RGBA", (w + 16, h + 16))
    if shadow:
        sh = Image.new("RGBA", im.size); ImageDraw.Draw(sh).rounded_rectangle((8, 12, w + 8, h + 12), rad, fill=(0, 0, 0, 70))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((8, 8, w + 8, h + 8), rad, fill=bg)
    ty = 8 + (h - (lh * len(lines) - spacing)) // 2
    for i, l in enumerate(lines):
        bb = f.getbbox(l); d.text((8 + (w - (bb[2] - bb[0])) // 2 - bb[0], ty + i * lh - (asc - (bb[3] - bb[1])) // 2 - bb[1] + (asc - (bb[3] - bb[1])) // 2), l, font=f, fill=fg)
    return np.asarray(im)

def wrap(text, f, maxw):
    words = text.split(); lines = [words[0]]
    for w in words[1:]:
        if f.getbbox(lines[-1] + " " + w)[2] <= maxw: lines[-1] += " " + w
        else: lines.append(w)
    return lines

def scaled(layer, s):
    h, w = layer.shape[:2]; return cv2.resize(layer, (max(1, int(w * s)), max(1, int(h * s))), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)

def seal(r, lines=("GARANTÍA DE", "REEMBOLSO", "DE 30 DÍAS")):
    """gold serrated seal in COM55's design (black ring, gold centre band), StefanBrain's wording"""
    S = 2 * r + 20; im = Image.new("RGBA", (S, S)); d = ImageDraw.Draw(im); c = S / 2
    pts = []
    for i in range(96):
        a = i / 96 * 2 * np.pi; rr = r if i % 2 == 0 else r * 0.93; pts.append((c + rr * np.cos(a), c + rr * np.sin(a)))
    d.polygon(pts, fill=(214, 164, 46)); d.ellipse((c - r * 0.88, c - r * 0.88, c + r * 0.88, c + r * 0.88), fill=(246, 206, 92))
    d.ellipse((c - r * 0.80, c - r * 0.80, c + r * 0.80, c + r * 0.80), fill=(22, 22, 22))
    d.rounded_rectangle((c - r * 0.86, c - r * 0.20, c + r * 0.86, c + r * 0.20), 10, fill=(240, 196, 76))
    sizes = (0.17, 0.205, 0.17); ys = (-0.45, 0.0, 0.45); cols = ((246, 206, 92), (30, 20, 0), (246, 206, 92))
    for l, s, y, col in zip(lines, sizes, ys, cols):
        f = font(BLACK, int(r * s))
        while f.getbbox(l)[2] - f.getbbox(l)[0] > r * (1.55 if y == 0 else 1.25): f = font(BLACK, f.size - 2)
        bb = f.getbbox(l); d.text((c - (bb[2] - bb[0]) / 2 - bb[0], c + y * r - (bb[3] + bb[1]) / 2), l, font=f, fill=col)
    im = im.filter(ImageFilter.SMOOTH); return np.asarray(im)

def ship_badge(r):
    S = 2 * r + 16; im = Image.new("RGBA", (S, S)); d = ImageDraw.Draw(im); c = S / 2
    d.ellipse((c - r, c - r, c + r, c + r), fill=(255, 255, 255)); d.ellipse((c - r + 10, c - r + 10, c + r - 10, c + r - 10), fill=(28, 79, 160))
    for l, y in (("ENVÍO", -0.22), ("GRATIS", 0.25)):
        f = font(COND, int(r * 0.42)); bb = f.getbbox(l); d.text((c - (bb[2] - bb[0]) / 2 - bb[0], c + y * r - (bb[3] + bb[1]) / 2), l, font=f, fill=(255, 255, 255))
    return np.asarray(im)

def arrow():
    im = Image.new("RGBA", (150, 110)); d = ImageDraw.Draw(im)
    d.polygon([(75, 106), (6, 34), (48, 34), (48, 0), (102, 0), (102, 34), (144, 34)], fill=(226, 30, 36)); return np.asarray(im)

# ---------------------------------------------------------------- COM55 frames
class _Ref:
    B = 60
    def __init__(self): self.c = {}; self.n = 2274
    def __getitem__(self, k):
        k = max(0, min(self.n - 1, int(k))); b = k // self.B
        if b not in self.c:
            if len(self.c) > 3: self.c.pop(next(iter(self.c)))
            raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{b * self.B / FPS:.4f}", "-i", REF, "-frames:v", str(self.B), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
            self.c[b] = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
        blk = self.c[b]; return blk[min(len(blk) - 1, k - b * self.B)]
REFF = _Ref()

def read_all(src, vf=None, n=None):
    args = ["ffmpeg", "-v", "error", "-i", src] + (["-vf", vf] if vf else []) + (["-frames:v", str(n)] if n else []) + ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(args, capture_output=True).stdout; return np.frombuffer(raw, np.uint8).reshape(-1, H if not vf or "scale=1200" not in vf else 1200, W if not vf or "scale=1200" not in vf else 1200, 3)

def clean_caption_band(fr, y0=1290, y1=1490, white_bg=False):
    """paint out COM55's burned caption (white text with a soft dark shadow)"""
    band = fr[y0:y1, 40:1040]; lum = band.mean(2); sat = band.max(2).astype(int) - band.min(2)
    if white_bg:                                                      # reviews screen: the caption is white on white, only its grey shadow shows
        m = ((lum < 246) & (sat < 30)).astype(np.uint8) * 255
        m = cv2.dilate(m, np.ones((9, 9), np.uint8)); out = fr.copy(); b = out[y0:y1, 40:1040]; b[m > 0] = 255; return out
    white = band.min(2) > 200; dark = band.max(2) < 70
    text = white & (cv2.dilate(dark.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0)
    ys, xs = np.where(text)
    if len(ys) < 40: return fr
    a, b, c, d = max(0, ys.min() - 10), ys.max() + 11, max(0, xs.min() - 10), xs.max() + 11
    m = np.zeros(white.shape, np.uint8); m[a:b, c:d] = (white[a:b, c:d] | (dark[a:b, c:d] & (cv2.dilate(white.astype(np.uint8), np.ones((9, 9), np.uint8))[a:b, c:d] > 0))) * 255
    m = cv2.dilate(m, np.ones((7, 7), np.uint8)); out = fr.copy()
    out[y0:y1, 40:1040] = cv2.inpaint(np.ascontiguousarray(band), m, 5, cv2.INPAINT_TELEA); return out

_CB = {}
def clean_band(fr, fi):
    """b-roll / offer shots: COM55's caption band from the clean plate (edit/capfill.py + edit/revfill.py: real picture, no blur)"""
    if "c" not in _CB: _CB["m"] = json.load(open("build/cb/meta.json")); _CB["c"] = np.load("build/cb/clean.npy", mmap_mode="r")
    m = _CB["m"]; i = fi - m["F0"]
    if not 0 <= i < m["N"]: return clean_caption_band(fr)
    c = _CB["c"][i]; fr[m["Y0"]:m["Y0"] + c.shape[0], m["X0"]:m["X0"] + c.shape[1]] = c; return fr

# ---------------------------------------------------------------- rival cut-outs (COM562 v2 method: clean plate of her scrubs + sharp cut-out)
CLEAN = {"sk": (None, 4.3, 1.0), "hoka": ("stock/clean/hoka2.png", 10.5, 1.08), "nb": ("stock/clean/nb32.png", 15.0, 1.06), "brooks": ("stock/clean/brooks2.png", 21.0, 1.06),
         "cw": ("stock/clean/cw2.png", 37.0, 1.02), "vionic": ("stock/clean/vionic2.png", 26.0, 1.00), "ortho": ("stock/clean/orthofeet2.png", 33.0, 1.00)}
SK_BADGE = (282, 1128, 374, 1164)

def _old_mask(t):
    im = REFF[int(round(t * FPS))][700:1320, 40:1060].astype(np.int32); r, g, b = im[..., 0], im[..., 1], im[..., 2]
    m = (~((b > r + 35) & (b > g + 15) & (r < 90)) & ~((r > g + 25) & (r > b + 25))).astype(np.uint8) * 255
    m[598:] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m); k = 1 + np.argmax(st[1:, 4]); m = ((lab == k) * 255).astype(np.uint8)
    ff = m.copy(); mm = np.zeros((m.shape[0] + 2, m.shape[1] + 2), np.uint8); cv2.floodFill(ff, mm, (0, 0), 255); m = m | cv2.bitwise_not(ff)
    full = np.zeros((H, W), np.uint8); full[700:1320, 40:1060] = m; return full

# Revision 2 (Mica, 2026-12-22: "podiatrist looks glitchy at the chest zone ... fix when this happens at any time of the ad"): COM562 v3's
# patch. v1-v1.3 filled a 35 px-grown hole with a soft 16-frame median plate re-aligned on EVERY frame (soft and jittery on her chest).
# Now: one sharp frame of her alone, aligned and grade-matched ONCE per clip, used only on the thin edge the new cut-out leaves; the
# cut-out (Skechers included: a static lift of COM55's own, logo blurred) is a static layer on top, so the lip-sync cannot bend it.
_PC = {}; _PLATE = {}; _PS = {}
def _median_plate(): return np.median(np.stack([REFF[k] for k in range(1209, 1300, 6)]), 0).astype(np.float32)
def plate(): 
    if "p" not in _PLATE: _PLATE["p"] = _median_plate()
    return _PLATE["p"]

def _align(fr, y0):
    a = cv2.cvtColor(plate().astype(np.uint8), cv2.COLOR_RGB2GRAY)[max(0, y0 - 260):y0 - 20, 140:940].astype(np.float32)
    b = cv2.cvtColor(fr, cv2.COLOR_RGB2GRAY)[max(0, y0 - 260):y0 - 20, 140:940].astype(np.float32)
    (dx, dy), resp = cv2.phaseCorrelate(a, b)
    return (dx, dy) if resp > 0.05 and abs(dx) < 40 and abs(dy) < 40 else (0.0, 0.0)

def patch_prep(rv):
    if rv in _PC: return _PC[rv]
    img, t, sc = CLEAN[rv]; old = _old_mask(t)
    fr_t = REFF[int(round(t * FPS))]; oy, ox = np.where(old > 0); bx0, bx1, by0, by1 = ox.min() - 12, ox.max() + 12, oy.min() - 12, oy.max() + 6
    _PLATE["p"] = _median_plate()                                     # the mask also takes every pixel that differs from her clean scrubs (not skin)
    dx, dy = _align(fr_t, oy.min()); pl = cv2.warpAffine(plate(), np.float32([[1, 0, dx], [0, 1, dy]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    ft = fr_t.astype(np.int32); skin = (ft[..., 0] > ft[..., 1] + 25) & (ft[..., 0] > ft[..., 2] + 25)
    d = ((np.abs(fr_t.astype(np.float32) - pl).max(2) > 45) & ~skin).astype(np.uint8) * 255
    keep = np.zeros_like(d); keep[max(0, by0):by1, max(0, bx0):bx1] = 1; keep[1300:] = 0
    d = cv2.morphologyEx(d * keep, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n_, lab, st, _ = cv2.connectedComponentsWithStats(d)
    for k in range(1, n_):
        if img is not None and st[k, 4] > 15 and ((lab == k) & (cv2.dilate(old, np.ones((15, 15), np.uint8)) > 0)).any(): old = old | ((lab == k) * 255).astype(np.uint8)   # not for the Skechers lift: it pulled a strip of her collar into the cut-out
    ys, xs = np.where(old > 0); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    if img is None:                                                   # Skechers: COM55's own cut-out lifted once from a sharp frame, its logo blurred
        fr0 = fr_t.copy(); bx0, by0, bx1, by1 = SK_BADGE
        fr0[by0:by1, bx0:bx1] = cv2.GaussianBlur(fr0[by0:by1, bx0:bx1], (0, 0), 7)
        a = cv2.GaussianBlur(cv2.erode(old, np.ones((3, 3), np.uint8)), (3, 3), 0)
        c = np.dstack([fr0, a])[y0:y1 + 1, x0:x1 + 1].copy(); px, py = x0, y0
    else:
        w = int(min(760, max(700, (x1 - x0) * sc)))
        im = Image.open(img).convert("RGBA"); c = np.asarray(im.resize((w, int(im.height * w / im.width)), Image.LANCZOS))
        cx, cy = (x0 + x1) // 2, (y0 + y1) // 2; px, py = cx - c.shape[1] // 2, cy - c.shape[0] // 2 + 10
    cov = np.zeros((H, W), np.float32); yy0, xx0 = max(py, 0), max(px, 0)
    cov[yy0:py + c.shape[0], xx0:px + c.shape[1]] = c[yy0 - py:, xx0 - px:, 3] / 255.0
    oldd = cv2.dilate(old, np.ones((25, 25), np.uint8))
    hole = ((oldd > 0) & (cv2.erode((cov > 0.5).astype(np.uint8), np.ones((7, 7), np.uint8)) == 0)).astype(np.float32)   # only the edge the new cut-out leaves
    ring = (cv2.dilate((oldd > 0).astype(np.uint8), np.ones((41, 41), np.uint8)) > 0) & (oldd == 0); ring[:, :x0 + 60] = False; ring[:, x1 - 60:] = False
    _PC[rv] = (cv2.GaussianBlur(hole, (0, 0), 2.5)[..., None], c, px, py, np.where(ring), (x0, y0, x1, y1)); return _PC[rv]

def plate_for(fr, y0, key):
    """the sharpest-matching single frame of her alone, aligned once per clip"""
    if key in _PS: return _PS[key]
    best = None
    for k in range(1209, 1300, 3):
        cand = REFF[k].astype(np.float32); _PLATE["p"] = cand; dx, dy = _align(fr, y0)
        sh = cv2.warpAffine(cand, np.float32([[1, 0, dx], [0, 1, dy]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
        err = np.abs(sh[max(0, y0 - 260):y0 - 20, 140:940] - fr[max(0, y0 - 260):y0 - 20, 140:940]).mean()
        if best is None or err < best[0]: best = (err, sh)
    _PS[key] = best[1]; return best[1]

def patch_rival(fr, rv, key=None):
    hole, c, px, py, ring, (x0, y0, x1, y1) = patch_prep(rv)
    if hole.max() > 0:
        k2 = (rv, key)
        if k2 not in _PS:
            pl = plate_for(fr, y0, (rv, key, "p")).copy(); _PS[k2] = pl + (fr[ring].astype(np.float32).mean(0) - pl[ring].mean(0))
        fr = np.clip(fr * (1 - hole) + _PS[k2] * hole, 0, 255).astype(np.uint8)
    blend(fr, c, px, py); return fr, (c, px, py)

# ---------------------------------------------------------------- end card (COM55's card, English painted out, Spanish on top)
END_BG = None
HEADSZ = 120
def endcard(fr, lt):
    """lt = seconds since the card started. COM55's pieces pop in at +0.57 (headline), +0.77 (banner, seal), +0.97 (doctor line), +1.07 (shipping)"""
    fr = fr.copy()
    def flat(x0, y0, x1, y1, feather=0):
        """inpaint only the old letters (navy/blue strokes) on COM55's soft card ground, so no block shows"""
        reg = np.ascontiguousarray(fr[y0:y1, x0:x1]); a = reg.astype(int)
        m = ((a[..., 2] > a[..., 0] + (18 if lt >= 0.66 else 11)) & (a.mean(2) < (215 if lt >= 0.66 else 230))).astype(np.uint8) * 255   # looser while the headline fades in
        m = cv2.dilate(m, np.ones((17, 17), np.uint8))
        sm = cv2.resize(reg, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA); mm = cv2.resize(m, (sm.shape[1], sm.shape[0]), interpolation=cv2.INTER_NEAREST)
        ip = cv2.resize(cv2.inpaint(sm, mm, 9, cv2.INPAINT_TELEA), (reg.shape[1], reg.shape[0]), interpolation=cv2.INTER_CUBIC)
        k = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 3)[..., None]
        fr[y0:y1, x0:x1] = (reg * (1 - k) + ip * k).astype(np.uint8)
    if lt >= 0.50:
        flat(20, 228, 1060, 529)
        for i, l in enumerate(("APROVECHA", "LOS DESCUENTOS")):      # COM55's headline: condensed navy caps, cap height ~100 px, lines at 270 and 400
            ff = font(COND, HEADSZ)
            while ff.getbbox(l)[2] - ff.getbbox(l)[0] > 860: ff = font(COND, ff.size - 4)
            bb = ff.getbbox(l); lay = Image.new("RGBA", (bb[2] - bb[0] + 20, bb[3] - bb[1] + 20)); ImageDraw.Draw(lay).text((10 - bb[0], 10 - bb[1]), l, font=ff, fill=(16, 28, 92))
            blend(fr, np.asarray(lay), (W - lay.width) // 2, 262 + i * 128)
    if lt >= 0.50:                                                    # COM55's banner zooms in from small (~0.55-0.77 s): ours follows the same curve
        b = layers("ban", lambda: box_layer(["60% DE DESCUENTO"], 96, fg=(255, 255, 255), bg=(14, 26, 94), padx=40, pady=10, rad=22, fnt=BLACK, maxw=954, minw=954, minh=130, shadow=False))
        k = min(1.0, max(0.2, 0.2 + 0.8 * (lt - 0.55) / 0.22))
        if k >= 1.0: blend(fr, b, 68 - 8, 535 - 8)
        else: bs = scaled(b, k); blend(fr, bs, 545 - bs.shape[1] // 2, 600 - bs.shape[0] // 2)
    if lt >= 0.70:
        s = layers("sealE", lambda: seal(178)); blend(fr, s, 245 - s.shape[1] // 2, 915 - s.shape[0] // 2)
    if lt >= 0.92:
        flat(505, 1745, 1040, 1850)
        f = font(COND, 66); l = "RECOMENDADO POR MÉDICOS"
        while f.getbbox(l)[2] - f.getbbox(l)[0] > 520: f = font(COND, f.size - 2)
        bb = f.getbbox(l); lay = Image.new("RGBA", (bb[2] + 20, bb[3] + 24)); ImageDraw.Draw(lay).text((10 - bb[0], 10), l, font=f, fill=(28, 79, 160))
        blend(fr, np.asarray(lay), 767 - lay.width // 2, 1760)
    if lt >= 1.02:
        s = layers("ship", lambda: ship_badge(150)); blend(fr, s, 838 - s.shape[1] // 2, 830 - s.shape[0] // 2)
    if lt >= 1.2:
        a = layers("arrow", arrow); dy = int(14 * np.sin((lt - 1.2) * 2 * np.pi * 1.4)); blend(fr, a, 120, 1720 + dy)
    return fr

_L = {}
def layers(k, fn):
    if k not in _L: _L[k] = fn()
    return _L[k]

# ---------------------------------------------------------------- body render
CAPINK = {}
MAXSLOW = 1.4
# caption height per b-roll shot (COM55 source in-point): the subject fills the caption band on these four, so the caption moves off it
CAPY = {}   # v1.2: every caption at COM55's y 1385 (v1.1 moved four off the subject)
SLOT = 890   # one line at 64 px; was 720 at 52 (COM55's widest English caption) # widest English caption in COM55 at 52 px ("and the only shoe on this list")
def src_time(sh, lt):
    """a shot slower than 1.4x would read as slow motion: it plays at 1/1.25 speed and bounces (ping-pong) inside its own frames"""
    if sh["factor"] <= MAXSLOW: return sh["src0"] + lt / sh["factor"]
    D = sh["src1"] - sh["src0"] - 1 / FPS; p = (lt / 1.25) % (2 * D); return sh["src0"] + (p if p <= D else 2 * D - p)

def body_frame(n, T, shots, caps, V, lines, cache):
    t = n / FPS; fr = None
    sh = next((s for s in shots if s["t0"] <= t < s["t1"]), None)
    if sh is None:
        sg = next((s for s in T if s["t0"] <= t < s["t0"] + s["dur"]), T[-1]); i = int((t - sg["t0"]) * FPS)
        if cache.get("k") != sg["key"]: cache.clear(); cache["k"] = sg["key"]; cache["f"] = read_all(f"gen/lip/{sg['key']}_30.mp4")   # revision 2: motion-interpolated to 30 fps (edit/smooth.py), captions already painted out
        fr = cache["f"][min(i, len(cache["f"]) - 1)].copy()
        src_t = sg["src"][0] + i / FPS / (SP[sg["key"]].get("factor") or 1.0)
        if sg["key"] != "CW" or src_t < 39.07:
            fr, ov = patch_rival(fr, sg["cut"], sg["key"])
            # v1.3: no "$200" tag (user, 2026-12-22: "why is $200 appearing on a red tag?"; COM55 has none)
    elif sh.get("end"):
        fr = endcard(REFF[int(round((72.63 + t - sh["t0"]) * FPS))], t - sh["t0"])
    else:
        st = src_time(sh, t - sh["t0"]); fr = REFF[int(round(st * FPS))].copy()
        fr = clean_band(fr, int(round(st * FPS)))
        if 69.47 <= sh["src0"] < 72.63:                                # the 45-day seal -> StefanBrain's 30-day seal, same place, same scale-in
            k = min(1.0, (st - 69.47) / 0.25); s = scaled(layers("sealC", lambda: seal(172)), 1.4 - 0.4 * k); blend(fr, s, 208 - s.shape[1] // 2, 258 - s.shape[0] // 2)
        # (v1 had the brief's 60% / ENVÍO GRATIS / HSA badges here; removed 2026-12-21: COM55 has no offer badges, house_style precedence 3 > brief)
    if not (sh and sh.get("end")):
        cur = [c for c in caps if c[0] <= t < c[1]]
        if cur:
            cy = CAPY.get(sh["src0"], 1385) if sh else 1385
            l = layers("cap:" + cur[-1][2], lambda: caption_layer(cur[-1][2]))
            ink = CAPINK.setdefault(cur[-1][2], np.where(l[..., 3] > 128)[0])            # rows that carry the white letters
            cy = min(cy, 1632 - (ink.max() - l.shape[0] // 2))                            # letters stay inside the 4:5 area (y 285-1635)
            blend(fr, l, (W - l.shape[1]) // 2, cy - l.shape[0] // 2)
    return fr

def encoder(path, preview):
    sc = f"scale={W // 2}:{H // 2}" if preview else f"scale={W}:{H}"
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", sc,
                             "-c:v", "libx264", "-crf", "24" if preview else "16", "-preset", "veryfast" if preview else "slow", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)

def render_body(preview=False, still=None):
    T, V, shots, total, lines = timeline(); caps = caption_list(V); cache = {}
    if still is not None:
        Image.fromarray(body_frame(int(round(still * FPS)), T, shots, caps, V, lines, cache)).save(f"build/still_body_{still:.2f}.jpg", quality=90); return
    enc = encoder("build/body_v" + ("_prev" if preview else "") + ".mp4", preview)
    for n in range(int(round(total * FPS))): enc.stdin.write(body_frame(n, T, shots, caps, V, lines, cache).tobytes())
    enc.stdin.close(); enc.wait(); print("body", round(total, 2))

# ---------------------------------------------------------------- openers
SUPF = str(FONTS / "TikTokSans-700.ttf")
def super_layer(lines):
    """COM55's title box, measured: white, x 112-971, y 393-570, radius ~16, black bold ~72 px, 2 lines centred, ink tops at 411 and 495"""
    im = Image.new("RGBA", (860, 178)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, 859, 177), 16, fill=(255, 255, 255))
    size = 72
    while max(font(SUPF, size).getbbox(l)[2] - font(SUPF, size).getbbox(l)[0] for l in lines) > 821: size -= 1
    f = font(SUPF, size); capt = f.getbbox("H")[1]
    for l, top in zip(lines, (411 - 393, 495 - 393)):
        bb = f.getbbox(l); d.text(((860 - (bb[2] - bb[0])) // 2 - bb[0], top - capt), l, font=f, fill=(0, 0, 0))
    return np.asarray(im)

def opener_len(h): return OPEN_N / FPS if HOOK[h][1] is None else SP[HOOK[h][1]]["L"] + (OPEN_N - WHIP0) / FPS

def opener_frame(h, n, cache):
    """revision 2: every opener frame comes from the de-juddered COM55 (build/open_30.mp4); hooks B/C from build/hook_<K>_30.mp4
    (the lip-synced face pasted on its own background at 25 fps 1:1, then motion-interpolated; edit/smooth.py)"""
    sup = layers("sup" + h, lambda: super_layer(HOOK[h][0])); key = HOOK[h][1]
    if "o" not in cache: cache["o"] = read_all("build/open_30.mp4")
    SW = 73   # from here the whip: COM55's own frames (interpolating the whip smeared the English title past the Spanish box)
    def of(i): return (cache["o"][i] if i < SW else REFF[i]).copy()
    if key is None: idx = n; fr = of(idx)
    else:
        nl = int(round(SP[key]["L"] * FPS))
        if n < nl:
            if cache.get("k") != key: cache["k"] = key; cache["f"] = read_all(f"build/hook_{key}_30.mp4")
            fr = cache["f"][min(n, len(cache["f"]) - 1)].copy(); idx = 0
        else:
            idx = WHIP0 + (n - nl); fr = of(idx)
    if idx < 77: blend(fr, sup, 112, 393)   # COM55 frames 0-76 carry the English title (75-76 inside the whip)
    return fr

def render_opener(h, preview=False, still=None):
    N = int(round(opener_len(h) * FPS)); cache = {}
    if still is not None:
        Image.fromarray(opener_frame(h, int(round(still * FPS)), cache)).save(f"build/still_{h}_{still:.2f}.jpg", quality=90); return
    enc = encoder(f"build/op_{h}_v" + ("_prev" if preview else "") + ".mp4", preview)
    for n in range(N): enc.stdin.write(opener_frame(h, n, cache).tobytes())
    enc.stdin.close(); enc.wait(); print("opener", h, round(N / FPS, 2))

# ---------------------------------------------------------------- audio + mux
def load(p, a=0, b=None):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", p, "-ss", str(a)] + (["-t", str(b - a)] if b else []) + ["-ac", "1", "-ar", str(SRATE), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).copy()

def music_bed(n_card, n_total):
    """COM55's music stem lengthened by repeating a middle stretch (crossfade 1.5 s), never slowed; its last 3.2 s land on the end card"""
    m = load(MUS); sr = SRATE; xf = int(1.5 * sr); head = m[:int(72.63 * sr)]; tail = m[int(72.63 * sr):]
    loop = m[int(12 * sr):int(60 * sr)]
    out = head
    while len(out) < n_card:
        need = n_card - len(out); seg = loop[:need + xf] if need + xf < len(loop) else loop
        fade = np.linspace(0, 1, xf); out = np.concatenate([out[:-xf], out[-xf:] * (1 - fade) + seg[:xf] * fade, seg[xf:]])
    out = out[:n_card]; fade = np.linspace(0, 1, xf)
    out = np.concatenate([out[:-xf], out[-xf:] * (1 - fade) + tail[:xf] * fade, tail[xf:]])
    return np.pad(out, (0, max(0, n_total - len(out))))[:n_total]

def mux(h):
    T, V, shots, btot, lines = timeline(); caps = caption_list(V); ol = opener_len(h); total = ol + btot; sr = SRATE
    v = np.zeros(int(total * sr) + sr, np.float32)
    def put(x, t0):
        f = int(0.01 * sr)
        if len(x) > 2 * f: x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
        i = int(t0 * sr); v[i:i + len(x)] += x[:len(v) - i]
    if HOOK[h][1]: put(load(f"vo/{HOOK[h][1]}.wav"), 0.0)
    for k, t0 in V: put(load(f"vo/{k}.wav"), ol + t0)
    card = ol + shots[-1]["t0"]
    # the opener music: COM55 starts its bed under the silent title; for the spoken hooks the bed starts at 0 the same way
    mus = music_bed(int(card * sr), len(v)); mix = (v + mus)[:int(total * sr)]
    os.makedirs("out", exist_ok=True); sf.write(f"build/a_{h}.wav", np.clip(mix, -0.99, 0.99), sr)
    open(f"build/cat_{h}.txt", "w").write(f"file 'op_{h}_v.mp4'\nfile 'body_v.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"build/cat_{h}.txt", "-c", "copy", f"build/v_{h}.mp4"], check=True)
    out = f"out/COM578-ES-{h}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"build/v_{h}.mp4", "-i", f"build/a_{h}.wav", "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11",
                    "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-shortest", "-movflags", "+faststart", out], check=True)
    allc = [] + [[c[0] + ol, c[1] + ol, c[2]] for c in caps]
    if HOOK[h][1]:
        hw = WD[HOOK[h][1]]; allc = [[hw[0][1], ol - 0.3, DOC[HOOK[h][1]]]] + allc
    def ts(x): hh, r = divmod(x, 3600); mm, s = divmod(r, 60); return f"{int(hh):02d}:{int(mm):02d}:{s:06.3f}".replace(".", ",")
    with open(f"out/COM578-ES-{h}.srt", "w") as f:
        for i, c in enumerate(allc, 1): f.write(f"{i}\n{ts(c[0])} --> {ts(c[1])}\n{c[2]}\n\n")
    print("wrote", out, round(total, 2))

if __name__ == "__main__":
    cmd = sys.argv[1]; prev = "--preview" in sys.argv
    if cmd == "plan":
        T, V, shots, total, lines = timeline()
        for s in T: print(f"{s['t0']:6.2f} {s['dur']:5.2f} lip {s['key']}")
        for s in shots: print(f"{s['t0']:6.2f}-{s['t1']:6.2f} src {s['src0']:.2f}-{s['src1']:.2f} x{s['factor']:.2f}")
        for c in caption_list(V): print(f"  {c[0]:6.2f}-{c[1]:6.2f} {c[2]}")
        print("body", round(total, 2), {h: round(opener_len(h) + total, 2) for h in HOOK})
    elif cmd == "body": render_body(prev)
    elif cmd == "opener": render_opener(sys.argv[2], prev)
    elif cmd == "still":
        if sys.argv[2] == "body": render_body(still=float(sys.argv[3]))
        else: render_opener(sys.argv[2], still=float(sys.argv[3]))
    elif cmd == "mux": mux(sys.argv[2])
