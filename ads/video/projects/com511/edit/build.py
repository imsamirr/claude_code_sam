"""COM511 (COM55 recut, expensive shoes first; script code COM511) compositor.
    python edit/build.py plan H1            # print the timeline
    python edit/build.py render H1 [--preview]   -> out/COM511_H1_raw.mp4 (+ .srt)
Frames are composited in numpy and piped to ffmpeg. Sources: reference/COM55.mp4 (the live ad), gen/lip/H*.mp4 (Kie Volcengine
lip-sync of her own take 0:39.4-0:43.45), vo/*_eq.wav (Kie Seed Audio 1.5 clone of her voice, words from the script page),
stock/lib (Drive library), stock/site (home page captured 2026-12-14), stock/cutouts (rival cut-outs lifted from COM55 frames)."""
import json, subprocess, sys, os
import numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path

P = Path(__file__).resolve().parent.parent; os.chdir(P)
W, H, FPS = 1080, 1920, 30
FONTS = P.parent.parent / "fonts"
CAPF = str(FONTS / "Montserrat-600.ttf"); HEAVY = str(FONTS / "Montserrat-800.ttf"); BLACK = str(FONTS / "Montserrat-900.ttf")
REF = "reference/COM55.mp4"; LIB = "stock/lib/"
VW = json.load(open("vo/words.json"))

HOOKS = {  # StefanBrain's in-scene headlines from the script page; no spoken hook (user, 2026-12-15: "the podiatrist does not need to read the hook, it should transition directly into rating shoes")
    "H1": "Doctor Rates 4 Most Expensive Senior Walking Shoes",
    "H2": "Are $160 Senior Walking Shoes Worth It?",
    "H3": "Doctor Rates 4 Senior Shoes (Before You Spend $160)",
}
HEAD_SECS = 3.0
# captions over COM55's own frames (source seconds), full brand names and digits (user, 2026-12-15)
ORIG_CAPS = [
    (7.93, "Hoka Bondi."), (8.75, "3 out of 10,"), (9.50, "the cushioning is so high,"), (10.55, "it shifts your balance"), (11.44, "and puts strain"), (12.20, "directly on your knees."),
    (18.87, "Brooks."), (19.58, "4 out of 10,"), (20.34, "the arch compresses"), (21.16, "under your weight."), (22.45, "Plantar fasciitis"), (23.20, "doesn't get better in these."),
    (24.43, "Vionic."), (25.05, "4 out of 10,"), (26.08, "toe box is too narrow."), (27.32, "If you have bunions"), (28.14, "or arthritis,"), (28.94, "these make it worse."),
    (29.93, "Orthofeet."), (31.10, "3 out of 10."), (32.14, "$200"), (32.58, "and the arch is still"), (34.42, "in the wrong position"), (35.14, "for most feet."),
    (36.23, "ComfortWear Ortho Stretch."), (38.08, "10 out of 10."), (39.30, "Why 10 out of 10?"), (40.20, "It gets everything right"), (41.44, "for feet that have"), (42.24, "changed with age."),
    (43.50, "Firm arch support,"), (44.86, "not foam,"), (45.54, "holds all day"), (46.44, "instead of collapsing"), (47.32, "by noon."),
    (57.37, "Slip resistant sole."),
]
# punch-ins between scores (source frame ranges, zoom)
ZOOM = [(328, 407, 1.12), (733, 898, 1.10), (1087, 1172, 1.12)]
# word-index caption chunks for the re-recorded body lines (display text = the script page's words)
CAPS = {
    "R1": [(0, 5, "Wide toe box so your toes"), (6, 8, "can spread naturally,"), (9, 11, "especially for anyone"), (12, 13, "dealing with"), (14, 16, "bunions or arthritis.")],
    "R2": [(0, 3, "Elastic no-tie laces"), (4, 8, "with a heel pull tab,"), (9, 12, "so there are no"), (13, 15, "laces to tie,"), (16, 19, "just pull the tab.")],
    "R3": [(0, 4, "And the stretch-knit upper"), (5, 8, "gives your feet room"), (9, 11, "as they swell"), (12, 14, "by the afternoon.")],
    "R4": [(0, 3, "Women across the country"), (4, 6, "have already switched.")],
}

def wt(k, i): return VW[k]["words"][i][1]

# ------------------------------------------------------------------ timeline
def timeline(hook):
    """list of segments: dict(kind, dur, video..., audio...)"""
    T = []
    T.append(dict(name="hook", kind="orig", f0=0, f1=77, head=True))               # COM55's own silent hook shot (0:00-0:02.567), our headline over theirs
    T.append(dict(name="hoka", kind="orig", f0=238, f1=407))                       # 0:07.933-0:13.567 Hoka Bondi 3/10
    T.append(dict(name="brooks_to_why10", kind="orig", f0=566, f1=1305))           # 0:18.867-0:43.500 Brooks, Vionic, Orthofeet, CW 10/10, why
    T.append(dict(name="firm_arch", kind="orig", f0=1305, f1=1441))                # 0:43.5-0:48.033 as recorded
    r = VW["R1"]["dur"] + 0.10; e = min(wt("R1", 9) - 0.05, 2.93)                           # toe shot keeps its burned captions (same words)
    T.append(dict(name="R1", kind="vo", vo="R1", dur=r, music=(48.03, 48.03 + r), shots=[
        dict(src=REF, ss=48.033, dur=e, orig=True),
        dict(src=LIB + "Plantar Fasciitis__Broll Angled  Bunion revise 2.mp4", ss=1.0, dur=r - e, wide=True)]))
    r = VW["R2"]["dur"] + 0.10; a = wt("R2", 9) - 0.05
    T.append(dict(name="R2", kind="vo", vo="R2", dur=r, music=(54.6, 54.6 + r), shots=[
        dict(src=LIB + "MISC B-ROLL__Nurses__Broll senior showing non-tie feature of the CW shoes and its inside sole.mov", ss=36.0, dur=a),
        dict(src=LIB + "MISC B-ROLL__Nurses__Broll senior putting on CW shoes.mov", ss=13.0, dur=r - a)]))
    T.append(dict(name="slip_resistant", kind="orig", f0=1721, f1=1756, audio_tail=0.10))   # 0:57.367-0:58.533 as recorded
    r = VW["R3"]["dur"] + 0.10; a = wt("R3", 9) - 0.05
    T.append(dict(name="R3", kind="vo", vo="R3", dur=r, music=(58.6, 58.6 + r), shots=[
        dict(src=LIB + "2026__Brenda Folder__Brenda COM 75__B-Roll__Body 2-stretching knit upper.mov", ss=3.0, dur=a),
        dict(src=LIB + "NEW CLIPS 02__OSCS_Senior_Happy wearing new shoes 01.mov", ss=16.0, dur=r - a)]))
    r = VW["R4"]["dur"] + 0.15
    T.append(dict(name="R4", kind="vo", vo="R4", dur=r, music=(62.8, 62.8 + r), shots=[
        dict(src=LIB + "5 star reviews.MOV", ss=3.0, dur=r, crop=(162, 330, 756, 1344))]))   # crop drops the old "Summer Sale up to 40%" bar
    r = VW["R5"]["dur"] + 0.15; a = wt("R5", 12) - 0.05
    T.append(dict(name="R5", kind="vo", vo="R5", dur=r, music=(65.4, 65.4 + r), shots=[
        dict(src="stock/site/home_top.png", still=True, crop=(0, 1270, 1075, 920), dur=a, sticker=True),
        dict(src=LIB + "MISC B-ROLL__Seniors__Broll showing sides and front view of the shoes while holding it.mov", ss=6.0, dur=r - a, badge=True)]))
    T.append(dict(name="end", kind="end", dur=5.3, audio=(71.62, 72.55), music=(72.55, 75.8)))
    t = 0
    for s in T:
        if s["kind"] == "orig": s["dur"] = (s["f1"] - s["f0"]) / FPS
        s["t0"] = t; t += s["dur"]
    return T, t

# ------------------------------------------------------------------ text layers
_D = ImageDraw.Draw(Image.new("RGB", (1, 1)))
_CAPC = {}
def caption_layer(text, size=72):
    """big boxed caption (user, 2026-12-15: "Text caption is too small"): black heavy sentence case on a white rounded box, centred at y 1381"""
    if text in _CAPC: return _CAPC[text]
    f = ImageFont.truetype(HEAVY, size)
    while _D.textlength(text, font=f) > 940: f = ImageFont.truetype(HEAVY, f.size - 2)
    w = int(_D.textlength(text, font=f)); a, d = f.getmetrics(); px, py = 30, 14; bw, bh = w + 2 * px, a + d + 2 * py
    im = Image.new("RGBA", (bw + 40, bh + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((20, 26, bw + 20, bh + 26), 24, fill=(0, 0, 0, 110)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(8)))
    dr = ImageDraw.Draw(im); dr.rounded_rectangle((20, 20, bw + 20, bh + 20), 24, fill=(255, 255, 255, 255)); dr.text((20 + px, 20 + py - 4), text, font=f, fill=(0, 0, 0))
    arr = np.asarray(im, np.float32); _CAPC[text] = (arr, (W - arr.shape[1]) // 2, 1381 - arr.shape[0] // 2); return _CAPC[text]

def hook_headline_layer(text):
    """hook card on COM55's opening shot: black heavy title case on a white box that fully covers COM55's own headline box (x 92-971, y 393-570)"""
    f = ImageFont.truetype(HEAVY, 66); lines, cur = [], []
    for w in text.split():
        if _D.textlength(" ".join(cur + [w]), font=f) > 860 and cur: lines.append(" ".join(cur)); cur = [w]
        else: cur.append(w)
    lines.append(" ".join(cur)); a, d = f.getmetrics(); lh = a + d + 4
    bw = max(int(max(_D.textlength(l, font=f) for l in lines)) + 70, 910); bh = max(lh * len(lines) + 40, 215)
    im = Image.new("RGBA", (bw + 40, bh + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((20, 26, bw + 20, bh + 26), 18, fill=(0, 0, 0, 90)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(8)))
    dr = ImageDraw.Draw(im); dr.rounded_rectangle((20, 20, bw + 20, bh + 20), 18, fill=(255, 255, 255, 255))
    y0 = 20 + (bh - lh * len(lines)) / 2
    for i, l in enumerate(lines): dr.text((20 + (bw - _D.textlength(l, font=f)) / 2, y0 + i * lh - 4), l, font=f, fill=(0, 0, 0))
    arr = np.asarray(im, np.float32); cy = 481
    return arr, 531 - arr.shape[1] // 2, max(285 - 20, cy - arr.shape[0] // 2)

def headline_layer(text):
    """COM55 hook look: black bold title case in one white box, top safe area"""
    f = ImageFont.truetype(HEAVY, 62); words = text.split(); lines, cur = [], []
    for w in words:
        if _D.textlength(" ".join(cur + [w]), font=f) > 820 and cur: lines.append(" ".join(cur)); cur = [w]
        else: cur.append(w)
    lines.append(" ".join(cur)); a, d = f.getmetrics(); lh = a + d + 4
    bw = int(max(_D.textlength(l, font=f) for l in lines)) + 64; bh = lh * len(lines) + 34
    im = Image.new("RGBA", (bw + 40, bh + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((20, 26, bw + 20, bh + 26), 18, fill=(0, 0, 0, 90)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(8)))
    dr = ImageDraw.Draw(im); dr.rounded_rectangle((20, 20, bw + 20, bh + 20), 18, fill=(255, 255, 255, 250))
    for i, l in enumerate(lines): dr.text((20 + (bw - _D.textlength(l, font=f)) / 2, 34 + i * lh), l, font=f, fill=(0, 0, 0))
    arr = np.asarray(im, np.float32); return arr, (W - arr.shape[1]) // 2, 1290

def sticker_layers():
    def box(t, size, fg, bg, padx, pady, rad, font=BLACK):
        f = ImageFont.truetype(font, size); w = _D.textlength(t, font=f); a, de = f.getmetrics()
        im = Image.new("RGBA", (int(w + 2 * padx) + 40, a + de + 2 * pady + 40), (0, 0, 0, 0))
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((20, 28, im.width - 20, im.height - 12), rad, fill=(0, 0, 0, 120))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(im)
        d.rounded_rectangle((20, 20, im.width - 20, im.height - 20), rad, fill=bg); d.text((20 + padx, 20 + pady - 6), t, font=f, fill=fg); return np.asarray(im, np.float32)
    return box("60% OFF", 170, (255, 255, 255), (214, 20, 34, 255), 50, 10, 48), box("+ FREE SHIPPING", 74, (255, 255, 255), (20, 40, 90, 255), 40, 18, 26)

def badge_layer(size=330):
    """gold 30-DAY MONEY-BACK GUARANTEE seal"""
    S = size * 2; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = S / 2
    pts = []
    for i in range(72):
        r = c * (0.98 if i % 2 == 0 else 0.90); a = i / 72 * 2 * np.pi; pts.append((c + r * np.cos(a), c + r * np.sin(a)))
    d.polygon(pts, fill=(176, 128, 26, 255))
    for r, col in [(0.86, (240, 198, 92, 255)), (0.80, (196, 146, 38, 255)), (0.76, (250, 214, 110, 255))]:
        d.ellipse((c - c * r, c - c * r, c + c * r, c + c * r), fill=col)
    g = np.asarray(im, np.float32).copy(); yy, xx = np.mgrid[0:S, 0:S]; shade = 1.08 - 0.22 * (yy / S)
    g[..., :3] = np.clip(g[..., :3] * shade[..., None], 0, 255); im = Image.fromarray(g.astype(np.uint8)); d = ImageDraw.Draw(im)
    def ct(t, y, size, font=BLACK, col=(70, 40, 0)):
        f = ImageFont.truetype(font, size)
        while _D.textlength(t, font=f) > S * 0.62: f = ImageFont.truetype(font, f.size - 2)
        d.text((c - _D.textlength(t, font=f) / 2, y), t, font=f, fill=col)
    ct("30-DAY", S * 0.25, 150); ct("MONEY-BACK", S * 0.50, 74); ct("GUARANTEE", S * 0.63, 74)
    im = im.resize((size, size), Image.LANCZOS); sh = Image.new("RGBA", (size + 40, size + 40), (0, 0, 0, 0))
    m = Image.new("L", (size + 40, size + 40), 0); ImageDraw.Draw(m).ellipse((24, 30, size + 16, size + 22), fill=110)
    sh.putalpha(m.filter(ImageFilter.GaussianBlur(9))); sh.paste(im, (20, 20), im); return np.asarray(sh, np.float32)

def end_layer():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def row(t, y, size, fg, bg, maxw=940, padx=34, pady=18, rad=26, font=BLACK):
        f = ImageFont.truetype(font, size)
        while _D.textlength(t, font=f) > maxw - 2 * padx: f = ImageFont.truetype(font, f.size - 2)
        w = _D.textlength(t, font=f); a, de = f.getmetrics(); h = a + de + 2 * pady; x0 = (W - w) / 2 - padx
        if bg: d.rounded_rectangle((x0, y, x0 + w + 2 * padx, y + h), rad, fill=bg)
        d.text(((W - w) / 2, y + pady - 4), t, font=f, fill=fg); return y + h
    y = row("HOLIDAY SALE", 330, 72, (255, 255, 255), (150, 14, 30, 255))
    y = row("60% OFF SITEWIDE", y + 16, 110, (150, 14, 30), (255, 255, 255, 255))
    y = row("+ FREE SHIPPING", y + 16, 64, (255, 255, 255), (20, 40, 90, 240), pady=14, rad=20)
    y = row("HSA/FSA ELIGIBLE", y + 16, 50, (0, 0, 0), (255, 255, 255, 240), pady=12, rad=18, font=HEAVY)
    row("SHOP NOW", 1440, 80, (255, 255, 255), (232, 24, 32, 255), maxw=640, padx=70, pady=22, rad=60)
    ar = Image.new("RGBA", (160, 170), (0, 0, 0, 0)); da = ImageDraw.Draw(ar)
    da.polygon([(55, 8), (105, 8), (105, 85), (148, 85), (80, 162), (12, 85), (55, 85)], fill=(232, 24, 32, 255), outline=(255, 255, 255, 255), width=6)
    return np.asarray(im, np.float32), np.asarray(ar, np.float32)

def blend(fr, layer, x, y, alpha=1.0):
    h, w = layer.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    l = layer[y0 - y:y1 - y, x0 - x:x1 - x]; a = l[..., 3:4] / 255.0 * alpha
    fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1].astype(np.float32) * (1 - a) + l[..., :3] * a).astype(np.uint8)

def scaled(layer, s):
    h, w = layer.shape[:2]; return cv2.resize(layer, (max(1, int(w * s)), max(1, int(h * s))), interpolation=cv2.INTER_LINEAR)

# ------------------------------------------------------------------ sources
def read_frames(src, ss, n, vf=None):
    vf = vf or f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ss:.3f}", "-i", src, "-frames:v", str(n), "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    if len(fr) < n: fr = np.concatenate([fr, np.repeat(fr[-1:], n - len(fr), 0)])
    return fr[:n].copy()

def orig_frames(f0, f1):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", REF, "-vf", f"select='between(n\\,{f0}\\,{f1 - 1})'", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).copy()

def shot_frames(sh, n):
    if sh.get("orig"): return read_frames(REF, sh["ss"], n, f"fps={FPS}")
    if sh.get("still"):
        im = Image.open(sh["src"]).convert("RGB"); x, y, w, h = sh["crop"]; im = im.crop((x, y, x + w, y + h))
        base = np.asarray(im.resize((W, int(h * W / w)), Image.LANCZOS))
        bg = cv2.GaussianBlur(cv2.resize(base, (W, H)), (0, 0), 30); out = []
        for i in range(n):                                    # slow push-in, photo centred over a blurred fill
            z = 1.0 + 0.10 * i / max(1, n - 1); b = cv2.resize(base, (int(W * z), int(base.shape[0] * z)))
            fr = bg.copy(); y0 = (H - b.shape[0]) // 2 + 230 - int((z - 1) * b.shape[0] / 2); x0 = (W - b.shape[1]) // 2
            ys, xs = max(0, -y0), max(0, -x0); fr[max(0, y0):max(0, y0) + b.shape[0] - ys, 0:W] = b[ys:ys + H - max(0, y0), xs:xs + W][:H - max(0, y0)]
            out.append(fr)
        return np.stack(out)
    if sh.get("wide"):                                        # 16:9 animation: full width over a blurred zoomed copy
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sh['ss']:.3f}", "-i", sh["src"], "-frames:v", str(n), "-filter_complex",
            f"[0:v]fps={FPS},split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},drawbox=0:0:iw:ih:0x13265e@1:t=fill[bg];[b]scale={W}:-2[fg];[bg][fg]overlay=0:(H-h)/2-140",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
        if len(fr) < n: fr = np.concatenate([fr, np.repeat(fr[-1:], n - len(fr), 0)])
        return fr[:n].copy()
    if sh.get("crop"):
        x, y, w, h = sh["crop"]; return read_frames(sh["src"], sh["ss"], n, f"fps={FPS},crop={w}:{h}:{x}:{y},scale={W}:{H}")
    return read_frames(sh["src"], sh["ss"], n)

def clean_caption_band(fr):
    """paint out COM55's burned caption (white text with a dark outline) before the new caption goes on"""
    band = fr[1315:1445, 60:1020]; white = band.min(2) > 205; dark = band.max(2) < 50
    text = white & (cv2.dilate(dark.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0)    # white strokes with the dark outline next to them
    ys, xs = np.where(text)
    if len(ys) < 40: return fr
    y0, y1, x0, x1 = max(0, ys.min() - 8), ys.max() + 9, max(0, xs.min() - 8), xs.max() + 9
    m = np.zeros(white.shape, np.uint8); m[y0:y1, x0:x1] = ((white | dark)[y0:y1, x0:x1]) * 255
    m = cv2.dilate(m, np.ones((7, 7), np.uint8)); out = fr.copy()
    out[1315:1445, 60:1020] = cv2.inpaint(np.ascontiguousarray(band), m, 5, cv2.INPAINT_TELEA); return out

def zoom(fr, z):
    big = cv2.resize(fr, (int(W * z), int(H * z))); y0 = int((big.shape[0] - H) * 0.35); x0 = (big.shape[1] - W) // 2
    return np.ascontiguousarray(big[y0:y0 + H, x0:x0 + W])

def orig_caption(ts, f0):
    cur = [c for s0, c in ORIG_CAPS if s0 <= ts + 0.001 and s0 >= f0 / FPS - 0.05]
    return cur[-1] if cur else None

def _fit(p, w):
    im = Image.open(p).convert("RGBA"); return np.asarray(im.resize((w, int(im.height * w / im.width)), Image.LANCZOS), np.float32)
# Only Skechers logos are blurred (user, 2026-12-14): Hoka and Brooks use clean cut-outs with readable logos (stock/clean, from projects/sciatica_v1/edit/gfx)
CUTS = [_fit("stock/clean/hoka.png", 700), _fit("stock/clean/brooks.png", 600)] + [np.asarray(Image.open(f"stock/cutouts/{n}.png").convert("RGBA"), np.float32) for n in ("vionic", "orthofeet")]

# COM55's own Hoka and Brooks cut-outs carry a logo blur: fill their area with her scrubs' navy and place the clean cut-out on top
def _old_mask(t):
    f = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", str(t), "-i", REF, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    im = np.frombuffer(f, np.uint8).reshape(H, W, 3)[840:1300, 40:1060].astype(np.int32); r, g, b = im[..., 0], im[..., 1], im[..., 2]
    m = (~((b > r + 35) & (b > g + 15) & (r < 90)) & ~((r > g + 25) & (r > b + 25))).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m); k = 1 + np.argmax(st[1:, 4]); m = ((lab == k) * 255).astype(np.uint8)
    ff = m.copy(); mm = np.zeros((m.shape[0] + 2, m.shape[1] + 2), np.uint8); cv2.floodFill(ff, mm, (0, 0), 255); m = m | cv2.bitwise_not(ff)
    full = np.zeros((H, W), np.uint8); full[840:1300, 40:1060] = cv2.dilate(m, np.ones((13, 13), np.uint8))
    return cv2.GaussianBlur(full, (9, 9), 0).astype(np.float32)[..., None] / 255.0
PATCH = [(238, 407, 10.5, "stock/clean/hoka.png", (190, 932, 860, 1240), 1.12), (566, 733, 21.5, "stock/clean/brooks.png", (185, 930, 880, 1240), 1.02)]
_PC = {}
def patch_orig(fr, n):
    for f0, f1, t, img, (x0, y0, x1, y1), sc in PATCH:
        if f0 <= n < f1:
            if img not in _PC:
                w = int((x1 - x0) * sc); c = _fit(img, w); cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 - 10
                cov = np.zeros((H, W), np.float32); px, py = cx - c.shape[1] // 2, cy - c.shape[0] // 2
                cov[py:py + c.shape[0], px:px + c.shape[1]] = c[..., 3] / 255.0
                old = cv2.dilate(((_old_mask(t)[..., 0] > 0.2) * 255).astype(np.uint8), np.ones((21, 21), np.uint8))
                hole = ((old > 0) & (cov < 0.6)).astype(np.float32)
                ring = (cv2.dilate((hole > 0).astype(np.uint8), np.ones((31, 31), np.uint8)) > 0) & (old == 0) & (cov < 0.05)
                ring[:, :int(px + 0.15 * c.shape[1])] = False; ring[:, int(px + 0.85 * c.shape[1]):] = False   # chest only, not arms
                _PC[img] = (cv2.GaussianBlur(hole, (0, 0), 6)[..., None], c, px, py, np.where(ring))
            hole, c, px, py, ring = _PC[img]
            navy = np.median(fr[ring], 0)                                      # her scrubs right around the old cut-out, this frame
            g = np.random.default_rng(n).normal(0, 2.5, (H, W, 1))            # keep the camera grain
            fr[:] = np.clip(fr * (1 - hole) + (navy + g) * hole, 0, 255).astype(np.uint8)
            blend(fr, c, px, py)
    return fr

# ------------------------------------------------------------------ render
def render(hook, preview=False):
    T, total = timeline(hook); N = int(round(total * FPS)); scale = 0.5 if preview else 1.0
    out = f"out/COM511_{hook}_{'preview' if preview else 'raw'}.mp4"; os.makedirs("out", exist_ok=True)
    audio = build_audio(hook, T, total)
    ow, oh = int(W * scale), int(H * scale)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", audio,
        "-vf", f"scale={ow}:{oh}", "-c:v", "libx264", "-crf", "23" if preview else "17", "-preset", "veryfast" if preview else "medium", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", out], stdin=subprocess.PIPE)
    st1, st2 = sticker_layers(); bdg = badge_layer(); endl, arrow = end_layer(); written = 0; srt = []
    for seg in T:
        n = int(round((seg["t0"] + seg["dur"]) * FPS)) - written
        if seg["kind"] == "orig":
            frs = orig_frames(seg["f0"], seg["f1"])
            if len(frs) < n: frs = np.concatenate([frs, np.repeat(frs[-1:], n - len(frs), 0)])
            hl = hook_headline_layer(HOOKS[hook]) if seg.get("head") else None
            for i in range(n):
                fn = seg["f0"] + min(i, seg["f1"] - seg["f0"] - 1); ts = fn / FPS
                fr = frs[i].copy() if hl is not None else clean_caption_band(patch_orig(frs[i], fn))
                for a0, a1, z in ZOOM:
                    if a0 <= fn < a1: fr = zoom(fr, z)
                t = seg["t0"] + i / FPS
                if hl is not None: blend(fr, *hl)
                else:
                    c = orig_caption(ts, seg["f0"])
                    if c: blend(fr, *caption_layer(c))
                enc.stdin.write(fr.tobytes())
            caps = [] if hl is not None else [(s0, c) for s0, c in ORIG_CAPS if seg["f0"] / FPS - 0.05 <= s0 < seg["f1"] / FPS]
            for j, (s0, c) in enumerate(caps):
                e0 = caps[j + 1][0] if j + 1 < len(caps) else seg["f1"] / FPS
                a = seg["t0"] + s0 - seg["f0"] / FPS; b = seg["t0"] + e0 - seg["f0"] / FPS
                if b > a: srt.append((a, b, c))
        elif seg["kind"] == "vo":
            k = seg["vo"]; caps = [(wt(k, a) - 0.05, c) for a, b, c in CAPS.get(k, [])]
            st = 0.0; done = 0
            for sh in seg["shots"]:
                m = int(round((st + sh["dur"]) * FPS)) - done if sh is not seg["shots"][-1] else n - done
                frs = shot_frames(sh, m)
                for i in range(m):
                    t = (done + i) / FPS; fr = clean_caption_band(frs[i]) if sh.get("orig") else frs[i]
                    if sh.get("sticker"):
                        u = t - st; s = max(1.0, 1.9 - u * 4.5); a1 = min(1.0, u * 6)
                        l1 = scaled(st1, s); blend(fr, l1, (W - l1.shape[1]) // 2, 470 - l1.shape[0] // 2, a1)
                        if u > 0.55: l2 = scaled(st2, min(1.0, 0.7 + (u - 0.55) * 3)); blend(fr, l2, (W - l2.shape[1]) // 2, 600, min(1.0, (u - 0.55) * 5))
                    elif sh.get("badge"):
                        u = t - st; s = max(1.0, 1.6 - u * 3.5) if u < 0.5 else 1.0 + 0.03 * np.sin((u - 0.5) * 6)
                        b2 = scaled(bdg, s * 0.85); blend(fr, b2, 175 - b2.shape[1] // 2, 450 - b2.shape[0] // 2, min(1.0, u * 6))
                    else:
                        cur = [c for s0, c in caps if s0 <= t]
                        if cur: blend(fr, *caption_layer(cur[-1]))
                    enc.stdin.write(fr.tobytes())
                done += m; st += sh["dur"]
            for j, (s0, c) in enumerate(caps):
                e0 = caps[j + 1][0] if j + 1 < len(caps) else seg["dur"]; srt.append((seg["t0"] + s0, seg["t0"] + e0, c))
        elif seg["kind"] == "end":
            frs = read_frames(LIB + "NEW CLIPS 02__OSCS_Senior_Happy with shoes 01.mov", 8.5, n)
            for i in range(n):
                t = i / FPS; fr = (frs[i].astype(np.float32) * 0.78).astype(np.uint8)
                blend(fr, endl, 0, 0, min(1.0, t * 5)); b2 = scaled(bdg, 0.82); blend(fr, b2, W - b2.shape[1] - 40, 1120 - b2.shape[0] // 2, min(1.0, max(0, t - 0.3) * 5))
                dy = int(14 * np.sin(t * 7)); blend(fr, arrow, (W - arrow.shape[1]) // 2, 1250 + dy, min(1.0, t * 5))
                enc.stdin.write(fr.tobytes())
        written += n
    enc.stdin.close(); enc.wait()
    write_srt(hook, T, srt); print("wrote", out, round(total, 2), "s", flush=True)

def write_srt(hook, T, srt):
    rows = list(srt)
    for seg in T:
        if seg["kind"] == "vo" and seg["vo"] == "R5":
            rows.append((seg["t0"], seg["t0"] + seg["dur"], "Right now you can get 60% off sitewide plus free shipping, backed by a 30-day money-back guarantee."))
        if seg["kind"] == "end": rows.append((seg["t0"], seg["t0"] + 1.2, "Link is below."))
    rows.sort(); ts = lambda t: f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(round(t % 1 * 1000)) % 1000:03d}"
    open(f"out/COM511_{hook}.srt", "w").write("".join(f"{i + 1}\n{ts(a)} --> {ts(b)}\n{c}\n\n" for i, (a, b, c) in enumerate(rows)))

# ------------------------------------------------------------------ audio
def build_audio(hook, T, total):
    SR = 48000
    def load(p):
        a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", p, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
        return a
    mix = load(REF); bed = load("build/sep/htdemucs/com55_audio/no_vocals.wav")
    out = np.zeros(int(total * SR) + SR)
    def put(x, t0, fade=0.012):
        x = x.copy(); f = int(fade * SR)
        if len(x) > 2 * f: x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
        i = int(round(t0 * SR)); out[i:i + len(x)] += x[:len(out) - i]
    cut = lambda a, s, e: a[int(s * SR):int(e * SR)]
    for seg in T:
        if seg["kind"] == "orig":
            e = seg["f1"] / FPS + seg.get("audio_tail", 0); put(cut(mix, seg["f0"] / FPS, e), seg["t0"])
        elif seg["kind"] in ("hook", "vo"):
            put(load(f"vo/{seg['vo']}_eq.wav"), seg["t0"] + (0.0 if seg["kind"] == "hook" else 0.03))
            s, e = seg["music"]; put(cut(bed, s, e), seg["t0"], 0.03)
        elif seg["kind"] == "end":
            s, e = seg["audio"]; put(cut(mix, s, e), seg["t0"] + 0.15)
            s, e = seg["music"]; m = cut(bed, s, e); m = np.concatenate([m, m[:int(SR * max(0, seg["dur"] - len(m) / SR))]])
            m[-int(SR * 0.6):] *= np.linspace(1, 0, int(SR * 0.6)); put(m, seg["t0"] + 0.15 + (e - s) * 0 + (seg["audio"][1] - seg["audio"][0]), 0.05)
    out = out[:int(total * SR)]; p = f"build/audio_{hook}.wav"; sf.write(p, np.clip(out, -1, 1), SR); return p

if __name__ == "__main__":
    mode, hook = sys.argv[1], sys.argv[2]
    if mode == "plan":
        T, total = timeline(hook)
        for s in T: print(f"{s['t0']:6.2f} {s['dur']:5.2f} {s['kind']:5s} {s['name']}" + ("".join(f"\n{'':20s}{x['src'].split('/')[-1][:60]} @{x.get('ss', 0)} {x['dur']:.2f}s" for x in s.get("shots", []))))
        print("total", round(total, 2))
    else: render(hook, preview="--preview" in sys.argv)
