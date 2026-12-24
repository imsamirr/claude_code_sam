"""COM562 (COM55 iteration, arthritis angle) compositor.
    python edit/build.py plan            # print the timeline + captions
    python edit/build.py render H1 [--preview] [--still T]   -> out/COM562_H1_raw.mp4 (+ .srt)
Sources: reference/COM55_notion.mp4 (the live COM55, from the brief page), build/demucs (its voice/music stems),
gen/lip/*.mp4 (Kie volcengine lip-sync of her own COM55 takes to the new lines), vo/*_eq.wav (Kie Seed Audio clone of her voice;
every word is StefanBrain's, edit/sb/COM562_claims_pass.md), gen/op (her opener frames + rembg masks), stock/clean (rival cut-outs
with real logos), stock/prod (live product photos), stock/lib (Drive library)."""
import json, subprocess, sys, os, re
import numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path

P = Path(__file__).resolve().parent.parent; os.chdir(P)
W, H, FPS = 1080, 1920, 30
FONTS = P.parent.parent / "fonts"
CAPF = str(FONTS / "Montserrat-800.ttf"); BLACK = str(FONTS / "Montserrat-900.ttf")
REF = "reference/COM55_notion.mp4"; LIB = "stock/lib/"
VOC = "build/demucs/htdemucs/com55/vocals.wav"; MUS = "build/demucs/htdemucs/com55/no_vocals.wav"

# ---------------------------------------------------------------- words (StefanBrain, edit/sb/COM562_claims_pass.md)
HOOKS = {  # silent opener super (StefanBrain replaced "Safest Shoes" with "Top Walking Shoes")
    "H1": ("Podiatrist Rates", "Top Walking Shoes", "For Arthritis", "stock/prod/25.jpg"),   # navy/blue pair, side
    "H2": ("Podiatrist Rates", "Top Walking Shoes", "For Neuropathy", "stock/prod/27.jpg"),  # burgundy, side
    "H3": ("Podiatrist Rates", "Top Walking Shoes", "For Flat Feet", "stock/prod/00.jpg"),   # black/purple, side (v2: Mica asked for a clearly recognisable ComfortWear shoe)
}
OPEN_N = 75                       # COM55 frames 0-74 (her pointing pose), 2.5 s
GAP = 0.05                        # pause after a cloned line (v4: 0.12 -> 0.05, Mica: "cut the pauses between lines")
SPEED = 1.1                       # v4 (Mica: "speed up the voiceover slightly (around 1.1x)"): voice and doctor footage; COM55 itself reads 206 wpm here

# segments: ("o", src_in, src_out, rival)  COM55 picture + her recorded voice;  ("v", key, rival) cloned line
SEGS = [
    ("o", 2.60, 5.66, "sk"), ("v", "S", "sk"),
    ("o", 7.93, 9.44, "hoka"), ("v", "H", "hoka"),
    ("o", 13.57, 16.45, "nb"), ("v", "N", "nb"),
    ("o", 18.80, 22.10, "brooks"), ("v", "B", "brooks"),
    ("o", 24.43, 25.90, "vionic"), ("v", "V", "vionic"),
    ("o", 29.93, 36.20, "ortho"),
    ("o", 36.23, 36.90, "cw"), ("o", 37.98, 40.18, "cw"),     # "Comfortwear" | ("Ortho Stretch" cut) | "10 out of 10. Why 10 out of 10?"
    ("v", "G", None), ("v", "A", None), ("v", "T", None),
    ("o", 54.15, 57.52, None), ("o", 57.52, 58.74, None),   # v4: the +0.85 s hold is gone (Mica: "Cut the pause at ~1:17")
      # +0.85 s so the tread and the wet floor both read     # "Lightweight ... short walk." "Slip resistant sole." as recorded
    ("v", "K", None), ("v", "P", None), ("v", "O", None), ("v", "R", None), ("v", "L", None),
]
SWITCH = {"sk": (2.80, 7.90), "hoka": (7.93, 13.54), "nb": (13.57, 18.84), "brooks": (18.87, 24.40),
          "vionic": (24.43, 29.90), "ortho": (29.93, 36.20), "cw": (36.23, 40.20)}   # COM55 cut-out windows (measured)
SCORE = {"sk": "2/10", "hoka": "3/10", "nb": "3/10", "brooks": "4/10", "vionic": "4/10", "ortho": "3/10", "cw": "10/10"}
# rival cut-outs: only Skechers keeps a blur (user, 2026-12-14); others real logos, sharp (stock/clean)
# v2: Hoka, NB, Brooks and ComfortWear re-cut as single complete shoes on green (Kie nano-banana-pro, gen/cut2) after Mica's notes
CLEAN = {"sk": ("stock/clean/sk2.png", 4.3, 1.0), "hoka": ("stock/clean/hoka2.png", 10.5, 1.08), "nb": ("stock/clean/nb2.png", 15.0, 1.06), "brooks": ("stock/clean/brooks2.png", 21.0, 1.06), "cw": ("stock/clean/cw2.png", 37.0, 1.02),
         "vionic": ("stock/clean/vionic.png", 26.0, 1.00), "ortho": ("stock/clean/orthofeet.png", 33.0, 1.00)}
SK_BADGE = (282, 1128, 374, 1164)   # Skechers "S SLIP-INS" heel badge (logo) on COM55's own Skechers cut-out

# display words: whisper tokens -> on-screen spelling (full names, digits; user on COM511, 2026-12-15)
FIX = [(r"\bSketchers,? go walk\b", "Skechers GoWalk"), (r"\bBionic\b", "Vionic"), (r"\bOrtho feet\b", "Orthofeet"),
       (r"\bNew balance\?", "New Balance."), (r"\bWhere's\b", "Wears"), (r"\bComfortwear\b", "Comfortwear."), (r"\bComfort wear\b", "Comfortwear"),
       (r"\b500 ?,000\b", "500,000"), (r"\bfive hundred thousand\b", "500,000"), (r"\bsixty percent\b", "60%"), (r"\bH S A and F S A\b", "HSA and FSA"), (r"\bthirty days\b", "30 days"), (r"\b60 %", "60%"), (r"\bToebox\b", "Toe box"), (r"\bdon't\b", "don't")]

# b-roll shots: (segment key, word index the shot starts on, source, src in, cap_y) ; cap_y 520 = caption up when the subject is low
# v4 (Mica on v3): ONE caption position for the whole b-roll (CAP_Y); the picture is reframed instead (z = zoom, ax/ay = anchor 0..1).
CAP_Y = 1385
def L1(part): return next(LIB + f for f in sorted(os.listdir(LIB)) if part in f)
BROLL = [
    ("G", 0, "Nurses__Broll senior putting on CW shoes", 2.0, {}),
    ("G", 7, "Susan Ceklosky__B-Rolls__Stepping into shoe for first time", 9.0, {"z": 1.25, "ay": 1.0}),
    ("A", 0, "Retail Workers__Broll close up of CW shoes insole", 0.2, {}),                # v4 "Firm arch support": fingers on the built-in insole inside the shoe
    ("A", 5, "Body 1- showing insole and heel", 1.0, {"z": 1.15, "ay": 1.0}),                                  # v4: thumb pressing the arch of the insole (replaces COM55's lace shot)
    ("A", 13, "Others__Broll stepping on step", 3.3, {"z": 1.12, "ay": 1.0}),              # v4: sharp low-angle foot stepping down (replaces the shaky top view)
    ("T", 0, "REF", 48.05, {"clone": True}),                                              # COM55 toe box + green arrows; v4: its old caption is cloned out sharp (no blurred patch)
    ("T", 9, "Others__Broll lifting feet showing off CW shoes", 3.3, {}),                  # v4 "stiff arthritic joints room to relax": feet relaxing in the shoes
    ("T", 16, "Morning Hobble__B-Roll Showing Shoes Stretching Fabric", 9.7, {}),          # v4: positive product shot (replaces the black-and-white pain clip)
    ("o54", 0, "gen/v4/v_light_30.mp4", 0.3, {"z": 1.1, "ay": 1.0}),                                          # v4 "Lightweight": the shoe lifted with two fingers (Kie, from a real product frame)
    ("o57", 0, "NEW CLIPS 01__Nurse_Stepping on wet ground", 2.2, {"z": 1.3, "ay": 1.0}),                     # stepping on a wet floor
    ("K", 0, "952__BROLL (BLUE) 2__ADAPTIVE STRETCH FABRIC_3", 2.9, {"z": 1.5, "ay": 1.0}),                   # v4 "stretch knit": hands stretching the knit upper
    ("K", 9, "REF", 60.15, {}),                                                            # COM55: woman outdoors in the afternoon
    ("P", 0, "Seniors__Broll senior walking at the park towards camera", 0.0, {}),             # v4: from the start of the take, where she is in the upper half; the badge sits below her, above the caption
    ("O", 0, "Nurses__Broll senior putting on CW shoes", 17.0, {}),
    ("O", 10, "952__BROLL (BLUE) 2__CUSHION AND ARCH SUPPORT_3", 0.2, {}),                 # v4: no face under the HSA/FSA badge
    ("R", 0, "Susan Ceklosky__B-Rolls__Stepping into shoe for first time", 3.0, {}),
    ("R", 8, "Susan Ceklosky__B-Rolls__Stepping into shoe for first time", 14.2, {}),
    ("R", 16, "Seniors__Broll showing shoe arch while holding it", 0.3, {}),
    ("L", 0, "ENDCARD", 0, {}),
]
BROLL = [(k, wi, (src if src in ("REF", "ENDCARD") or src.startswith("gen/") else L1(src)), ss, o) for k, wi, src, ss, o in BROLL]
BROLL = [(k, wi, (REF if src == "REF" else src), ss, o) for k, wi, src, ss, o in BROLL]
# badge / sticker / seal positions (v4, Mica: "Badges covering faces"): chosen clear of every head, checked by edit/face_check.py
BADGE_Y = {"b5": 1022, "sticker": (300, 505), "hsa": 330}
SEAL_XY = (W - 50 - 270, 300)
END_HOLD = 1.5                    # v4 (Mica): the end card stays 1-2 s after the VO ends


# ---------------------------------------------------------------- helpers
def font(p, s): return ImageFont.truetype(p, s)
def blend(fr, layer, x, y, alpha=1.0):
    h, w = layer.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    l = layer[y0 - y:y1 - y, x0 - x:x1 - x]; a = l[..., 3:4].astype(np.float32) / 255.0 * alpha
    fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1].astype(np.float32) * (1 - a) + l[..., :3] * a).astype(np.uint8)

def text_layer(lines, size, fill=(255, 255, 255), stroke=6, shadow=True, fnt=CAPF, spacing=10, maxw=980):
    f = font(fnt, size)
    while max(f.getbbox(l, stroke_width=stroke)[2] for l in lines) > maxw and size > 60: size -= 2; f = font(fnt, size)
    lh = size + spacing; w = max(f.getbbox(l, stroke_width=stroke)[2] for l in lines) + 40; h = lh * len(lines) + 40
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    if shadow:
        sh = Image.new("RGBA", (w, h)); ds = ImageDraw.Draw(sh)
        for i, l in enumerate(lines):
            lw = f.getbbox(l, stroke_width=stroke)[2]; ds.text(((w - lw) // 2 + 3, 20 + i * lh + 5), l, font=f, fill=(0, 0, 0, 150), stroke_width=stroke, stroke_fill=(0, 0, 0, 150))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        lw = f.getbbox(l, stroke_width=stroke)[2]; d.text(((w - lw) // 2, 20 + i * lh), l, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))
    return np.asarray(im)

def caption_layer(text):
    words = text.split(); lines = [text]; f = font(CAPF, 86)
    wd = lambda t: f.getbbox(t, stroke_width=6)[2]
    if wd(text) > 900 and len(words) > 1:                             # two lines, split where the longer line is shortest
        k = min(range(1, len(words)), key=lambda i: max(wd(" ".join(words[:i])), wd(" ".join(words[i:]))))
        lines = [" ".join(words[:k]), " ".join(words[k:])]
    return text_layer(lines, 86)

def box_layer(lines, size, fg=(0, 0, 0), bg=(255, 255, 255), padx=34, pady=22, rad=26, fnt=BLACK, maxw=940, spacing=12):
    f = font(fnt, size)
    while max(f.getbbox(l)[2] - f.getbbox(l)[0] for l in lines) > maxw - 2 * padx: size -= 2; f = font(fnt, size)
    asc, desc = f.getmetrics(); lh = asc + desc + spacing
    tw = max(f.getbbox(l)[2] - f.getbbox(l)[0] for l in lines); w = tw + 2 * padx; h = lh * len(lines) - spacing + 2 * pady
    im = Image.new("RGBA", (w + 16, h + 16)); d = ImageDraw.Draw(im)
    sh = Image.new("RGBA", im.size); ImageDraw.Draw(sh).rounded_rectangle((8, 12, w + 8, h + 12), rad, fill=(0, 0, 0, 90))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(im)
    d.rounded_rectangle((8, 8, w + 8, h + 8), rad, fill=bg)
    for i, l in enumerate(lines):
        bb = f.getbbox(l); d.text((8 + (w - (bb[2] - bb[0])) // 2 - bb[0], 8 + pady + i * lh), l, font=f, fill=fg)
    return np.asarray(im)

def scaled(layer, s):
    h, w = layer.shape[:2]; return cv2.resize(layer, (max(1, int(w * s)), max(1, int(h * s))), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)

def read_frames(src, ss, n, vf=None):
    vf = vf or f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, ss):.3f}", "-i", src, "-frames:v", str(n), "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    if len(fr) == 0: raise RuntimeError(f"no frames {src} {ss}")
    if len(fr) < n: fr = np.concatenate([fr, np.repeat(fr[-1:], n - len(fr), 0)])
    return fr[:n].copy()

class _Ref:
    """COM55 frames on demand, decoded in 2 s blocks (the whole ad would not fit in memory)"""
    B = 60
    def __init__(self, src=None, n=2274): self.c = {}; self.n = n; self.src = src or REF
    def __len__(self): return self.n
    def __getitem__(self, k):
        k = max(0, min(self.n - 1, int(k))); b = k // self.B
        if b not in self.c:
            if len(self.c) > 3: self.c.pop(next(iter(self.c)))
            raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{b * self.B / FPS:.4f}", "-i", self.src, "-frames:v", str(self.B), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
            self.c[b] = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
        blk = self.c[b]; return blk[min(len(blk) - 1, k - b * self.B)]
_REF = _Ref()
# v3 (user: "the quality gets shaky"): COM55's avatar is 24 fps with every 5th frame repeated; reference/COM55_smooth.mp4 drops the
# repeats and motion-interpolates back to 30 fps (ffmpeg decimate=cycle=5 + minterpolate mci, 0-41 s, timing within 1 frame)
_SMOOTH = _Ref("reference/COM55_smooth110.mp4", 1144)   # v4: 1.1x, one interpolation pass from the true 24 fps frames (edit/smooth110.sh)
def smooth_idx(st):
    """source time (s) in COM55 -> frame of COM55_smooth110.mp4 (4 chunks of 10.5 s source = 286 frames each)"""
    i = min(3, int(st // 10.5)); return min(286 * (i + 1) - 1, 286 * i + int(round((st - 10.5 * i) / SPEED * FPS)))
def ref_frames(): return _REF

def caption_mask(fr, y0=1322, y1=1470):
    band = fr[y0:y1, 40:1040]; white = band.min(2) > 200; dark = band.max(2) < 60
    text = white & (cv2.dilate(dark.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0)
    ys, xs = np.where(text)
    m = np.zeros(white.shape, np.uint8)
    if len(ys) < 40: return m
    a, b, c, d = max(0, ys.min() - 8), ys.max() + 9, max(0, xs.min() - 8), xs.max() + 9
    m[a:b, c:d] = (white[a:b, c:d] | (dark[a:b, c:d] & (cv2.dilate(white.astype(np.uint8), np.ones((9, 9), np.uint8))[a:b, c:d] > 0))) * 255
    return m

def clean_caption_smooth(fr, k, y0=1322, y1=1470):
    """v3: the smoothed COM55 blends two burned captions at a caption change (grey ghost text); take the text mask from the
    original frames around this one and from the frame itself, then inpaint"""
    m = caption_mask(fr) | caption_mask(_REF[k - 2]) | caption_mask(_REF[k - 1]) | caption_mask(_REF[k]) | caption_mask(_REF[k + 1]) | caption_mask(_REF[k + 2])
    if not m.any(): return fr
    m = cv2.dilate(m, np.ones((13, 13), np.uint8)); out = fr.copy(); band = fr[y0:y1, 40:1040]
    out[y0:y1, 40:1040] = cv2.inpaint(np.ascontiguousarray(band), m, 5, cv2.INPAINT_TELEA); return out

def clean_caption_band(fr, y0=1300, y1=1470):
    """paint out COM55's burned caption (white text with a dark edge) before the new caption goes on"""
    band = fr[y0:y1, 40:1040]; white = band.min(2) > 200; dark = band.max(2) < 60
    text = white & (cv2.dilate(dark.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0)
    ys, xs = np.where(text)
    if len(ys) < 40: return fr
    a, b, c, d = max(0, ys.min() - 8), ys.max() + 9, max(0, xs.min() - 8), xs.max() + 9
    m = np.zeros(white.shape, np.uint8); m[a:b, c:d] = (white[a:b, c:d] | (dark[a:b, c:d] & (cv2.dilate(white.astype(np.uint8), np.ones((9, 9), np.uint8))[a:b, c:d] > 0))) * 255
    m = cv2.dilate(m, np.ones((7, 7), np.uint8)); out = fr.copy()
    out[y0:y1, 40:1040] = cv2.inpaint(np.ascontiguousarray(band), m, 5, cv2.INPAINT_TELEA); return out

def clean_caption_soft(fr, y0=1290, y1=1490):
    """v4 (Mica: leftover "Toe box ... narrow" behind the 4/10): the lip-sync model returns COM55's burned caption softened to
    grey, so the white>200 test above missed it. Here: every greyish-bright pixel in the band that is not skin and not her
    scrubs, on a navy neighbourhood, is text; inpaint it."""
    band = fr[y0:y1, 40:1040].astype(np.int32); mx, mn = band.max(2), band.min(2)
    r, g, b = band[..., 0], band[..., 1], band[..., 2]
    skin = (r > g + 18) & (r > b + 18)
    grey = (mn > 95) & (mx - mn < 70) & ~skin
    navy = ((b > r + 25) & (r < 100)).astype(np.uint8)
    near = cv2.blur(navy.astype(np.float32), (61, 61)) > 0.35           # text sits on her scrubs, not on the chair or her hands
    m = (grey & near).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    if int((m > 0).sum()) < 60: return fr
    m = cv2.dilate(m, np.ones((11, 11), np.uint8)); out = fr.copy()
    out[y0:y1, 40:1040] = cv2.inpaint(np.ascontiguousarray(fr[y0:y1, 40:1040]), m, 6, cv2.INPAINT_TELEA); return out

def clean_caption_clone(fr, y0=1300, y1=1470, dy=175):
    """v4 (Mica on v3: "Blurred patch at 1:05-1:07 (toe box shot, bottom left)"): painting COM55's burned caption out with an
    inpaint left a soft smear on the patterned rug. Here the caption strokes are replaced by the same picture 175 px higher
    (the same rug and the same trouser cloth), feathered, so the texture stays sharp."""
    if not caption_mask(fr, y0, y1).any(): return fr
    bb = fr[y0:y1, 40:1040]; white = (bb.min(2) > 232).astype(np.uint8)          # the strokes only: the pale rug (200-230) is not text
    white = cv2.morphologyEx(white, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    dark = ((bb.max(2) < 75) & (cv2.dilate(white, np.ones((11, 11), np.uint8)) > 0)).astype(np.uint8)
    m = cv2.GaussianBlur(cv2.dilate((white | dark) * 255, np.ones((7, 7), np.uint8)), (0, 0), 1.5).astype(np.float32)[..., None] / 255.0
    out = fr.copy(); band = fr[y0:y1, 40:1040]; src = fr[y0 - dy:y1 - dy, 40:1040].astype(np.float32)
    # smooth cloth (her blue trousers) takes an inpaint instead: a clone there shows a shading seam, an inpaint does not
    b = band.astype(np.int32); cloth = cv2.dilate(((b[..., 2] > b[..., 0] + 40) & (b[..., 2] > b[..., 1] + 20)).astype(np.uint8), np.ones((15, 15), np.uint8))
    cloth = cv2.GaussianBlur(cloth.astype(np.float32), (0, 0), 4)[..., None]
    inp = cv2.inpaint(np.ascontiguousarray(band), (m[..., 0] > 0.02).astype(np.uint8) * 255, 5, cv2.INPAINT_TELEA).astype(np.float32)
    lo = lambda x: cv2.GaussianBlur(x, (0, 0), 25)
    src = src + (lo(inp) - lo(src))                                    # the clone takes the local brightness of where it lands
    fill = src * (1 - cloth) + inp * cloth
    out[y0:y1, 40:1040] = (band * (1 - m) + fill * m).astype(np.uint8); return out

def zoom_at(fr, z, ax=0.5, ay=0.5):
    """zoom about an anchor (0..1 of the frame): ay=1 keeps the bottom edge and lifts a low subject above the caption band"""
    if z == 1.0: return fr
    big = cv2.resize(fr, (int(round(W * z)), int(round(H * z))), interpolation=cv2.INTER_LANCZOS4)
    x0 = int((big.shape[1] - W) * ax); y0 = int((big.shape[0] - H) * ay)
    out = np.ascontiguousarray(big[y0:y0 + H, x0:x0 + W]); return cv2.addWeighted(out, 1.25, cv2.GaussianBlur(out, (0, 0), 1.2), -0.25, 0)

def zoom(fr, z, fy=0.35):
    if z == 1.0: return fr
    big = cv2.resize(fr, (int(W * z), int(H * z))); y0 = int((big.shape[0] - H) * fy); x0 = (big.shape[1] - W) // 2
    return np.ascontiguousarray(big[y0:y0 + H, x0:x0 + W])

# ---------------------------------------------------------------- rival cut-outs
def _old_mask(t):
    im = ref_frames()[int(round(t * FPS))][700:1320, 40:1060].astype(np.int32); r, g, b = im[..., 0], im[..., 1], im[..., 2]
    m = (~((b > r + 35) & (b > g + 15) & (r < 90)) & ~((r > g + 25) & (r > b + 25))).astype(np.uint8) * 255
    m[598:] = 0                                                       # stop above the caption band / lap
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m); k = 1 + np.argmax(st[1:, 4]); m = ((lab == k) * 255).astype(np.uint8)
    ff = m.copy(); mm = np.zeros((m.shape[0] + 2, m.shape[1] + 2), np.uint8); cv2.floodFill(ff, mm, (0, 0), 255); m = m | cv2.bitwise_not(ff)
    full = np.zeros((H, W), np.uint8); full[700:1320, 40:1060] = m; return full

_PC = {}
def patch_prep(rival):
    if rival in _PC: return _PC[rival]
    img, t, sc = CLEAN[rival]; old = _old_mask(t)
    # v3: add every pixel that differs from her clean scrubs (catches blue/teal parts of the old cut-out the colour rule skips)
    fr_t = ref_frames()[int(round(t * FPS))]; oy, ox = np.where(old > 0); bx0, bx1, by0, by1 = ox.min() - 12, ox.max() + 12, oy.min() - 12, oy.max() + 6
    _PLATE["p"] = np.median(np.stack([ref_frames()[k] for k in range(1209, 1300, 6)]), 0).astype(np.float32)
    dx, dy = _align(fr_t, oy.min()); pl = cv2.warpAffine(plate(), np.float32([[1, 0, dx], [0, 1, dy]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    ft = fr_t.astype(np.int32); skin = (ft[..., 0] > ft[..., 1] + 25) & (ft[..., 0] > ft[..., 2] + 25)       # never her arms or hands
    d = ((np.abs(fr_t.astype(np.float32) - pl).max(2) > 45) & ~skin).astype(np.uint8) * 255
    keep = np.zeros_like(d); keep[max(0, by0):by1, max(0, bx0):bx1] = 1; keep[1300:] = 0
    d = cv2.morphologyEx(d * keep, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n_, lab, st, _ = cv2.connectedComponentsWithStats(d)
    for k in range(1, n_):
        if st[k, 4] > 15 and ((lab == k) & (cv2.dilate(old, np.ones((15, 15), np.uint8)) > 0)).any(): old = old | ((lab == k) * 255).astype(np.uint8)
    ys, xs = np.where(old > 0)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    if img is None:   # v3: COM55's own cut-out (Skechers), lifted once from a sharp frame, so the lip-sync cannot bend it
        fr0 = ref_frames()[int(round(t * FPS))].copy(); bx0, by0, bx1, by1 = SK_BADGE
        fr0[by0:by1, bx0:bx1] = cv2.GaussianBlur(fr0[by0:by1, bx0:bx1], (0, 0), 7)   # its logo stays blurred
        a = cv2.GaussianBlur(cv2.erode(old, np.ones((3, 3), np.uint8)), (3, 3), 0)
        c = np.dstack([fr0, a])[y0:y1 + 1, x0:x1 + 1].copy(); px, py = x0, y0
    else:
        w = int(min(760, max(700, (x1 - x0) * sc)))                   # 65-70 % of the frame width (presenter_swap quality bar)
        im = Image.open(img).convert("RGBA"); c = np.asarray(im.resize((w, int(im.height * w / im.width)), Image.LANCZOS))
        cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
        px, py = cx - c.shape[1] // 2, cy - c.shape[0] // 2 + 10
    cov = np.zeros((H, W), np.float32); yy0, xx0 = max(py, 0), max(px, 0)
    cov[yy0:py + c.shape[0], xx0:px + c.shape[1]] = c[yy0 - py:, xx0 - px:, 3] / 255.0
    oldd = cv2.dilate(old, np.ones((25, 25), np.uint8))
    hole = ((oldd > 0) & (cv2.erode((cov > 0.5).astype(np.uint8), np.ones((7, 7), np.uint8)) == 0)).astype(np.float32)   # v3: only the edge the new cut-out leaves
    ring = (cv2.dilate((oldd > 0).astype(np.uint8), np.ones((41, 41), np.uint8)) > 0) & (oldd == 0)
    ring[:, :x0 + 60] = False; ring[:, x1 - 60:] = False   # her scrubs around the old cut-out
    _PC[rival] = (cv2.GaussianBlur(hole, (0, 0), 3.5)[..., None], c, px, py, np.where(ring), (x0, y0, x1, y1))
    return _PC[rival]

_PLATE = {}
def plate():
    """her scrubs with no cut-out: median of COM55 40.3-43.3 s, where she sits alone (v2: Mica, "her outfit changes while the cutout is on screen")"""
    if "p" not in _PLATE:
        _PLATE["p"] = np.median(np.stack([ref_frames()[k] for k in range(1209, 1300, 6)]), 0).astype(np.float32)
    return _PLATE["p"]

_PS = {}
def plate_for(fr, y0, key):
    """v3 (user: "blurred footage on the doctor's body", "shaky"): the sharpest-matching single frame of her alone, aligned and
    grade-matched ONCE per source clip, so the patch neither softens her scrubs nor jitters"""
    if key in _PS: return _PS[key]
    best = None
    for k in range(1209, 1300, 3):
        cand = ref_frames()[k].astype(np.float32); _PLATE["p"] = cand; dx, dy = _align(fr, y0)
        sh = cv2.warpAffine(cand, np.float32([[1, 0, dx], [0, 1, dy]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
        err = np.abs(sh[max(0, y0 - 260):y0 - 20, 140:940] - fr[max(0, y0 - 260):y0 - 20, 140:940]).mean()
        if best is None or err < best[0]: best = (err, sh)
    _PS[key] = best[1]; return best[1]

def _align(fr, y0):
    """shift of the plate onto this frame, from the band above the cut-out (neck, collar, shoulders)"""
    a = cv2.cvtColor(plate().astype(np.uint8), cv2.COLOR_RGB2GRAY)[max(0, y0 - 260):y0 - 20, 140:940].astype(np.float32)
    b = cv2.cvtColor(fr, cv2.COLOR_RGB2GRAY)[max(0, y0 - 260):y0 - 20, 140:940].astype(np.float32)
    (dx, dy), resp = cv2.phaseCorrelate(a, b)
    return (dx, dy) if resp > 0.05 and abs(dx) < 40 and abs(dy) < 40 else (0.0, 0.0)

_TR = {}
def _local_shift(pl_gray, fr, box, rng=22):
    """where the plate's V-neck window sits in this frame (template match, +-rng px), with the match score"""
    xa, ya, xb, yb = box
    tpl = pl_gray[ya + rng:yb - rng, xa + rng:xb - rng]; win = cv2.cvtColor(fr[ya:yb, xa:xb], cv2.COLOR_RGB2GRAY)
    r = cv2.matchTemplate(win, tpl, cv2.TM_CCOEFF_NORMED); _, mx, _, loc = cv2.minMaxLoc(r)
    x, y = loc; dx, dy = float(x - rng), float(y - rng)
    if 0 < x < r.shape[1] - 1:                                         # sub-pixel peak, so the smoothed track does not step
        l, c, rr = r[y, x - 1], r[y, x], r[y, x + 1]; den = l - 2 * c + rr; dx += 0.5 * (l - rr) / den if abs(den) > 1e-6 else 0
    if 0 < y < r.shape[0] - 1:
        u, c, dn = r[y - 1, x], r[y, x], r[y + 1, x]; den = u - 2 * c + dn; dy += 0.5 * (u - dn) / den if abs(den) > 1e-6 else 0
    return dx, dy, mx

def patch_rival(fr, rival, n, key=None):
    """v4 (Mica on v3: "a jagged notch on the left side of her V-neck ... in every doctor shot"): v3 aligned the scrub plate once
    per clip from the shoulder band, so as she moved the patch edge stepped across the neckline. Now the plate (one sharp frame of
    her alone, chosen once per clip) FOLLOWS the V-neck window just above the cut-out on every frame (template match, sub-pixel,
    smoothed over time so it cannot jitter), and the patch edge is feathered wider."""
    if rival not in CLEAN: return fr, None
    hole, c, px, py, ring, (x0, y0, x1, y1) = patch_prep(rival)
    if hole.max() > 0:
        cx = (x0 + x1) // 2; filled = np.zeros((H, W, 3), np.float32)
        ramp = np.clip((np.arange(W, dtype=np.float32) - (cx - 50)) / 100.0, 0, 1)[None, :, None]     # left plate -> right plate across the V
        for side, box in (("L", (max(0, cx - 270), max(0, y0 - 150), cx + 10, y0 - 6)), ("R", (cx - 10, max(0, y0 - 150), min(W, cx + 270), y0 - 6))):
            k2 = (rival, key, side)                                    # each side of the V-neck is tracked on its own (she turns, the two edges move differently)
            if k2 not in _TR:
                best = None
                for k in range(1209, 1300, 3):                         # the frame of her alone whose neckline matches this clip best
                    cand = ref_frames()[k]; g = cv2.cvtColor(cand, cv2.COLOR_RGB2GRAY)
                    dx, dy, sc = _local_shift(g, fr, box)
                    if best is None or sc > best[0]: best = (sc, cand.astype(np.float32), g, dx, dy)
                _TR[k2] = dict(pl=best[1], g=best[2], dx=best[3], dy=best[4], n=n, off=None)
            st = _TR[k2]; dx, dy, sc = _local_shift(st["g"], fr, box)
            if sc > 0.5 and abs(dx - st["dx"]) < 12 and abs(dy - st["dy"]) < 12:
                a = 0.35 if n - st["n"] <= 2 else 1.0                  # smooth while the clip runs; snap after a jump in time
                st["dx"] += a * (dx - st["dx"]); st["dy"] += a * (dy - st["dy"])
            st["n"] = n
            pl = cv2.warpAffine(st["pl"], np.float32([[1, 0, st["dx"]], [0, 1, st["dy"]]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            if st["off"] is None: st["off"] = fr[ring].astype(np.float32).mean(0) - pl[ring].mean(0)   # grade match, once per clip
            filled += (pl + st["off"]) * ((1 - ramp) if side == "L" else ramp)
        fr = np.clip(fr * (1 - hole) + filled * hole, 0, 255).astype(np.uint8)
    blend(fr, c, px, py)                                              # drawn before the punch-in, so it scales with the frame
    return fr, (c, px, py)

def score_pos(rival):
    if rival in CLEAN:
        _, c, px, py, _, _ = patch_prep(rival); return py + c.shape[0] + 6
    return 1262

# ---------------------------------------------------------------- timeline
VW = {}
def vo_words(k):
    if k not in VW:
        f = f"vo/{k}_words.json"
        if not os.path.exists(f):
            from faster_whisper import WhisperModel
            m = WhisperModel("small.en", device="cpu", compute_type="int8")
            a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"vo/{k}_eq.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
            segs, _ = m.transcribe(a, word_timestamps=True)
            json.dump([[w.word.strip(), round(w.start, 3), round(w.end, 3)] for s in segs for w in s.words], open(f, "w"))
        VW[k] = json.load(open(f))
    return VW[k]

ORIGW = None
def orig_words(a, b):
    global ORIGW
    if ORIGW is None:
        ORIGW = [w for s in json.load(open("reference/COM55_words.json")) for w in s["w"]]
        ORIGW = sorted(ORIGW + [["Brooks.", 18.90, 19.33]], key=lambda w: w[1])   # v4: whisper missed the male "Brooks", so v1-v3 had no caption for it
    return [[w[0], w[1] - a, w[2] - a] for w in ORIGW if w[1] >= a - 0.05 and w[1] < b - 0.05]

def wav_dur(p): return sf.info(p).duration

def timeline():
    T = []; t = OPEN_N / FPS
    for s in SEGS:
        if s[0] == "o":
            a, b, rv = s[1:4]; d = (b - a) / SPEED + (s[4] if len(s) > 4 else 0)
            T.append(dict(kind="o", a=a, b=b, rival=rv, t0=t, dur=d, words=[[w, x / SPEED, y / SPEED] for w, x, y in orig_words(a, b)], key=f"o{int(a)}"))
        else:
            _, k, rv = s; d = wav_dur(f"vo/{k}_eq.wav") / SPEED; g = GAP
            T.append(dict(kind="v", key=k, rival=rv, t0=t, dur=d + g, words=[[w, x / SPEED, y / SPEED] for w, x, y in vo_words(k)], lip=rv is not None))
        t += T[-1]["dur"]
    return T, t + END_HOLD

def fix_text(s):
    for a, b in FIX: s = re.sub(a, b, s)
    return s

# token-level display fixes: (spoken tokens, lowercase, no punctuation) -> on-screen tokens
TOKFIX = [(["sketchers", "go", "walk"], ["Skechers", "GoWalk."]), (["h", "s", "a", "and", "f", "s", "a"], ["HSA and FSA"]), (["slip", "resistant"], ["Slip-resistant"]),
          (["five", "hundred", "thousand"], ["500,000"]), (["sixty", "percent"], ["60%"]), (["thirty", "days"], ["30", "days"]),
          (["orthostretch"], []), (["comfortwear"], ["Comfortwear."]), (["bionic"], ["Vionic."]), (["ortho", "feet"], ["Orthofeet."]),
          (["new", "balance"], ["New Balance."]), (["where's"], ["Wears"]), (["toebox"], ["Toe", "box"]), (["keeping"], ["keeping"])]
def _norm(w): return re.sub(r"[^a-z0-9'%$,]", "", w.lower()).strip(",")
def fix_tokens(ws):
    out = []; i = 0
    while i < len(ws):
        for src, dst in TOKFIX:
            if [_norm(x[0]) for x in ws[i:i + len(src)]] == src:
                last = ws[i + len(src) - 1][0]; p = last[-1] if last[-1] in ",.?!" else ""
                for j, d in enumerate(dst):
                    d2 = d if (j < len(dst) - 1 or d[-1] in ",.?!") else d + p
                    out.append([d2, ws[i][1] if j == 0 else ws[i + min(j, len(src) - 1)][1], ws[i + len(src) - 1][2] if j == len(dst) - 1 else ws[i + min(j, len(src) - 1)][2]])
                i += len(src); break
        else:
            out.append(list(ws[i])); i += 1
    if out and out[0][0][:1].islower() is False and out[0][0] == "Keep": pass
    return out

def captions(T):
    """phrases split on punctuation; a phrase of <= 5 words is one caption, longer ones split into balanced 3-4 word chunks"""
    caps = []
    for sg in T:
        ws = fix_tokens(sg["words"]); phrase = []
        phrases = []
        for i, w in enumerate(ws):
            phrase.append(w)
            if w[0][-1:] in ",.?!" or i == len(ws) - 1: phrases.append(phrase); phrase = []
        for ph in phrases:
            n = len(ph); k = 1 if n <= 5 else int(np.ceil(n / 5))
            sizes = [n // k + (1 if j < n % k else 0) for j in range(k)]; a = 0
            for sz in sizes:
                ch = ph[a:a + sz]; a += sz
                txt = " ".join(x[0] for x in ch); txt = txt[0].upper() + txt[1:] if ch is ph[:sz] and caps and caps[-1][2][-1:] in ".?!" else txt
                caps.append([sg["t0"] + ch[0][1], sg["t0"] + ch[-1][2], txt, sg])
    for i in range(len(caps) - 1):                                   # hold each caption until the next one when the gap is short
        caps[i][1] = caps[i + 1][0] if caps[i + 1][0] - caps[i][1] < 0.6 else caps[i][1] + 0.25
    return caps

def broll_plan(T):
    seg = {}
    for sg in T:
        if sg["kind"] == "v": seg[sg["key"]] = sg
        elif sg["a"] == 54.15: seg["o54"] = sg
        elif sg["a"] == 57.52: seg["o57"] = sg
    shots = []
    for k, wi, src, ss, o in BROLL:
        sg = seg[k]; t0 = sg["t0"] + (wi[1] if isinstance(wi, tuple) else (sg["words"][wi][1] - 0.06 if wi else 0))
        shots.append(dict(t0=max(sg["t0"], t0), src=src, ss=ss, cap_y=CAP_Y, key=k, wi=wi, **{"z": 1.0, "ax": 0.5, "ay": 0.5, **o}))
    for i, s in enumerate(shots): s["t1"] = shots[i + 1]["t0"] if i + 1 < len(shots) else None
    first = seg["G"]["t0"]
    return first, shots

# ---------------------------------------------------------------- overlays
def endcard_frame(i, n):
    """v4 (Mica on v3): the red arrow sits BELOW the SHOP NOW button (it overlapped it), "The link is below" is captioned under
    it, and every row stays inside the 4:5 safe area (y 285-1635)"""
    bg = np.full((H, W, 3), 0, np.uint8); g = np.linspace(0, 1, H)[:, None, None]
    bg[:] = ((1 - g) * np.array([242, 246, 252]) + g * np.array([214, 226, 243])).astype(np.uint8)
    fr = bg.copy()
    off = box_layer(["60% OFF"], 160, fg=(255, 255, 255), bg=(214, 32, 39), padx=50, pady=16, rad=34); blend(fr, off, *_ctr(off, 296))
    for txt, y in (("+ FREE SHIPPING", 538), ("HSA/FSA ELIGIBLE", 642)):
        l = box_layer([txt], 64, fg=(14, 32, 76), bg=(255, 255, 255), padx=36, pady=13, rad=24); blend(fr, l, *_ctr(l, y))
    shoe = _shoe(); blend(fr, shoe, (W - shoe.shape[1]) // 2 + 40, 762)
    seal = _seal(250); blend(fr, seal, 44, 930)
    btn = box_layer(["SHOP NOW"], 72, fg=(255, 255, 255), bg=(20, 120, 60), padx=60, pady=18, rad=40); blend(fr, btn, *_ctr(btn, 1212))
    ar = _arrow(); dy = int(8 * np.sin(i / FPS * 2 * np.pi * 1.4)); blend(fr, ar, (W - ar.shape[1]) // 2, 1380 + dy)
    return fr

def endcard_caption(fr, layers):
    l = layers.setdefault("link", caption_layer("The link is below."))      # Mica's verbatim caption; the VO's own closing words
    blend(fr, l, (W - l.shape[1]) // 2, 1558 - l.shape[0] // 2); return fr

def _ctr(l, y): return (W - l.shape[1]) // 2, y

_SH = {}
def _shoe():
    if "s" not in _SH:   # v4: the keyed navy ComfortWear cut-out (stock/clean/cw2.png), the same shoe the doctor rates 10/10
        im = Image.open("stock/clean/cw2.png").convert("RGBA"); w = 760
        _SH["s"] = np.asarray(im.resize((w, int(im.height * w / im.width)), Image.LANCZOS))
    return _SH["s"]

def _seal(size=330):
    im = Image.new("RGBA", (size, size)); d = ImageDraw.Draw(im); c = size // 2
    d.ellipse((4, 4, size - 4, size - 4), fill=(196, 150, 40)); d.ellipse((18, 18, size - 18, size - 18), fill=(232, 190, 70), outline=(150, 105, 20), width=5)
    for t, y, s in (("30-DAY", 0.30, 0.17), ("MONEY-BACK", 0.53, 0.105), ("GUARANTEE", 0.68, 0.105)):
        f = font(BLACK, int(size * s)); bb = f.getbbox(t); d.text((c - (bb[2] - bb[0]) // 2 - bb[0], int(size * y) - bb[1]), t, font=f, fill=(70, 40, 0))
    return np.asarray(im)

def _arrow():
    im = Image.new("RGBA", (176, 112)); d = ImageDraw.Draw(im)
    d.polygon([(88, 110), (6, 40), (56, 40), (56, 0), (120, 0), (120, 40), (170, 40)], fill=(226, 30, 36))
    return np.asarray(im)

def badge_500k():
    return box_layer(["500,000+", "Women Switched"], 84, fg=(255, 255, 255), bg=(18, 92, 196), padx=40, pady=20, rad=30)

def sticker(i):
    """60% OFF + FREE SHIPPING, scaled in from oversize over ~8 frames (house_style Offer)"""
    s1 = box_layer(["60% OFF"], 150, fg=(255, 255, 255), bg=(214, 32, 39), padx=46, pady=14, rad=30)
    s2 = box_layer(["+ FREE SHIPPING"], 70, fg=(14, 32, 76), bg=(255, 255, 255), padx=32, pady=12, rad=22)
    k = min(1.0, i / 8); sc = 1.6 - 0.6 * k
    y1, y2 = BADGE_Y["sticker"]
    return [(scaled(s1, sc), y1 - int((sc - 1) * 60)), (s2, y2)] if i >= 6 else [(scaled(s1, sc), y1 - int((sc - 1) * 60))]

# ---------------------------------------------------------------- render
def opener_frames(hook):
    """v4: the hooks are approved (Mica on v3), so the 2.5 s opener is taken frame for frame from the v3 master"""
    return list(read_frames(f"out/v3/COM562_{hook}_v3_final.mp4", 0, OPEN_N, "null"))

def render(hook, preview=False, still=None, part=None):
    """part: None = whole ad; "open" = the hook's 75 opener frames only; "body" = everything after it (the same for H1-H3, so it is
    rendered once and joined to each opener without re-encoding: edit/join_v4.sh)"""
    T, total = timeline(); caps = captions(T); bfirst, shots = broll_plan(T)
    N = int(round(total * FPS)); os.makedirs("out", exist_ok=True)
    base = (f"out/COM562_{hook}_raw" if part != "body" else "out/COM562_body_raw") + ("_prev" if preview else "") + ("_open" if part == "open" else "")
    sc = f"scale={W // 2}:{H // 2}" if preview else f"scale={W}:{H}"
    enc = None
    if still is None:
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                                "-vf", sc, "-c:v", "libx264", "-crf", "24" if preview else "16", "-preset", "veryfast" if preview else "slow", "-pix_fmt", "yuv420p", "-x264-params", "open-gop=0", "-video_track_timescale", "15360", base + "_v.mp4"], stdin=subprocess.PIPE)
    ref = ref_frames(); cache = {}
    def lip(k, n):
        if k not in cache: cache.clear(); cache[k] = read_frames(f"gen/lip/{k}_110.mp4", 0, n + 2, "null")
        return cache[k]
    def broll(sh, n):
        key = (sh["src"], sh["ss"])
        if key not in cache:
            if sh["src"] == REF: cache[key] = None
            else:
                z = sh["z"]; zw, zh = int(round(W * z / 2) * 2), int(round(H * z / 2) * 2)
                vf = f"fps={FPS},scale={zw}:{zh}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}:(iw-{W})*{sh['ax']}:(ih-{H})*{sh['ay']},unsharp=5:5:0.4"
                cache.clear(); cache[key] = read_frames(sh["src"], sh["ss"], n + 2, vf)
        return cache[key]
    seal_end = next(x["t0"] for x in shots if x["key"] == "R" and x["wi"] == 16)
    op = opener_frames(hook) if ((still is None and part != "body") or (still is not None and still < OPEN_N / FPS)) else None
    capl = {}; layers = {}
    rng = (range(OPEN_N) if part == "open" else range(OPEN_N, N) if part == "body" else range(N)) if still is None else [int(round(still * FPS))]
    for n in rng:
        t = n / FPS
        if n < OPEN_N:
            fr = op[n].copy()
        else:
            sg = next((s for s in T if s["t0"] <= t < s["t0"] + s["dur"]), T[-1]); lt = t - sg["t0"]; ov = None
            if t >= bfirst:                                           # b-roll section
                sh = [s for s in shots if s["t0"] <= t][-1]
                if sh["src"] == "ENDCARD":
                    fr = endcard_frame(n - int(sh["t0"] * FPS), 0); fr = endcard_caption(fr, layers)
                elif sh["src"] == REF:
                    k = min(len(ref) - 1, int(round((sh["ss"] + t - sh["t0"]) * FPS))); fr = zoom_at((clean_caption_clone if sh.get("clone") else clean_caption_band)(ref[k].copy()), sh["z"], sh["ax"], sh["ay"])
                else:
                    n_need = int(((sh["t1"] or total) - sh["t0"]) * FPS) + 2
                    fr = broll(sh, n_need)[min(n_need, int(round((t - sh["t0"]) * FPS)))].copy()
                capy = sh["cap_y"]; z = 1.0
            else:
                rv = sg["rival"]
                if sg["kind"] == "o":
                    w0, w1 = SWITCH[rv]; st = min(max(sg["a"] + lt * SPEED, w0 + 0.1), w1 - 0.1)   # keep clear of the interpolated cut-out swaps
                    ks = int(round(st * FPS)); fr = clean_caption_smooth(_SMOOTH[smooth_idx(st)].copy(), ks)
                else:
                    fr = lip(sg["key"], int(sg["dur"] * FPS))[min(int(lt * FPS), int((sg["dur"] - GAP) * FPS))].copy()
                fr = clean_caption_soft(clean_caption_band(fr))
                src_t = st if sg["kind"] == "o" else 99
                fr, ov = patch_rival(fr, rv, n, sg.get("key") if sg["kind"] == "v" else f"o{sg['a']}") if not (rv == "cw" and src_t >= 39.07) else (fr, None)
                # v3: the punch-in sits on COM55's own (sharp) takes, never on the softer lip-sync spans; the scale change still hides each take change
                z = 1.08 if (sg["kind"] == "o" and sg["a"] != 36.23) else 1.0
                fr = zoom(fr, z, 0.30)
                if ov is not None:
                    c, px, py = ov
                    if rv == "ortho" and src_t >= 32.10:              # v2 (script part 3): "$200" on screen with the Orthofeet
                        tag = layers.setdefault("p200", box_layer(["$200"], 96, fg=(255, 255, 255), bg=(214, 32, 39), padx=30, pady=10, rad=24))
                        blend(fr, tag, min(W - tag.shape[1] - 30, px + c.shape[1] - tag.shape[1] + 40), max(300, py - tag.shape[0] + 30))
                # score label once the score is spoken, until the rival changes
                sw = [w for w in sg["words"] if re.match(r"^(Two|Three|Four|10)$", w[0])]
                spoken = any(s2["rival"] == rv and (s2["t0"] < sg["t0"] or (s2 is sg and lt >= (sw[0][1] if sw else 99))) and
                             any(re.match(r"^(Two|Three|Four|10)$", w[0]) for w in s2["words"]) for s2 in T)
                if spoken and rv and not (rv == "cw" and sg["a"] == 37.98 and sg["a"] + lt >= 39.07):
                    if rv not in layers: layers[rv] = text_layer([SCORE[rv]], 120, fnt=BLACK, stroke=7)
                    lab = layers[rv]; sy = int(score_pos(rv) * z - (H * z - H) * 0.30); blend(fr, lab, (W - lab.shape[1]) // 2, min(1250, sy - 22))
                capy = 1528
                if rv == "cw" and sg["a"] == 36.23 and lt < 8 / FPS:  # warm flash into the reveal (one accent)
                    a = 1 - lt / (8 / FPS); fr = np.clip(fr.astype(np.float32) + a * 120 * np.array([1, 0.92, 0.75]), 0, 255).astype(np.uint8)
            # overlays in the b-roll / offer section
            if t >= bfirst:
                for s2 in T:
                    if s2["kind"] == "v" and s2["key"] == "P" and s2["t0"] <= t < s2["t0"] + s2["dur"]:
                        b = layers.setdefault("b5", badge_500k()); blend(fr, b, (W - b.shape[1]) // 2, BADGE_Y["b5"])
                    if s2["kind"] == "v" and s2["key"] == "O" and s2["t0"] <= t < s2["t0"] + s2["dur"]:
                        hs = s2["t0"] + s2["words"][10][1] - 0.06
                        if t < hs:
                            for l, y in sticker(n - int(s2["t0"] * FPS)): blend(fr, l, (W - l.shape[1]) // 2, y)   # no caption needed here: the sticker repeats the offer
                        else:
                            l = layers.setdefault("hsa", box_layer(["HSA/FSA", "ELIGIBLE"], 110, fg=(255, 255, 255), bg=(18, 92, 196), padx=46, pady=18, rad=30)); blend(fr, l, (W - l.shape[1]) // 2, BADGE_Y["hsa"])
                    if s2["kind"] == "v" and s2["key"] == "R" and s2["t0"] <= t < min(s2["t0"] + s2["dur"], seal_end):   # v4: the seal leaves before the close-up of her face
                        l = layers.setdefault("seal", _seal(270)); k = min(1.0, (t - s2["t0"]) / 0.27); l2 = scaled(l, 1.5 - 0.5 * k)
                        blend(fr, l2, SEAL_XY[0], SEAL_XY[1])
            # caption
            cur = [c for c in caps if c[0] <= t < c[1]]
            on_end = any(s["src"] == "ENDCARD" and s["t0"] <= t for s in shots)
            if cur and not on_end:                                    # v4: capy is CAP_Y for every b-roll shot (one position)
                txt = cur[-1][2]
                if txt not in capl: capl[txt] = caption_layer(txt)
                l = capl[txt]; y = capy - l.shape[0] // 2
                blend(fr, l, (W - l.shape[1]) // 2, y)
        if still is not None:
            Image.fromarray(fr).save(f"build/still_{hook}_{still:.2f}.jpg", quality=92); return
        enc.stdin.write(fr.tobytes())
    enc.stdin.close(); enc.wait()
    if part == "open": print("wrote", base + "_v.mp4"); return
    build_audio(hook, T, total, base + "_a.wav")
    if part == "body": write_srt(caps, "out/COM562_v4.srt"); print("wrote", base + "_v.mp4", round(total, 2), "s"); return
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base + "_v.mp4", "-i", base + "_a.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", base + ".mp4"], check=True)
    write_srt(caps, base + ".srt"); print("wrote", base + ".mp4", round(total, 2), "s")

def build_audio(hook, T, total, out):
    sr = 48000
    def load(p, a=0, b=None, tempo=1):   # -ss/-t BEFORE -i: as output options, -t counts sped-up seconds and lets 10 % of the next (old) COM55 sentence through
        y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-ss", str(a)] + (["-t", str(b - a)] if b else []) + ["-i", p] + (["-af", f"atempo={tempo}"] if tempo != 1 else []) + ["-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
        return y.copy()
    v = np.zeros(int(total * sr) + sr, np.float32)
    def put(x, t0, fade=0.012):
        f = int(fade * sr); x = x.copy()
        if len(x) > 2 * f: x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
        i = int(t0 * sr); v[i:i + len(x)] += x[:len(v) - i]
    for sg in T:
        if sg["kind"] == "o": put(load(VOC, sg["a"], sg["b"], SPEED), sg["t0"])
        else: put(load(f"vo/{sg['key']}_eq.wav", tempo=SPEED), sg["t0"])
    m = load(MUS); seg1 = m[:int(72.5 * sr)]; seg2 = m[int(2.6 * sr):int(72.5 * sr)]; xf = sr
    music = np.concatenate([seg1[:-xf], seg1[-xf:] * np.linspace(1, 0, xf) + seg2[:xf] * np.linspace(0, 1, xf), seg2[xf:]])
    music = music[:len(v)]; music = np.pad(music, (0, len(v) - len(music)))
    # v4: COM55 has no real music bed (its "music" stem is -55 to -65 dB under the voice: faint residue of COM55's OLD words,
    # which a transcriber still hears: "plantar fasciitis doesn't get better", "ortho stretch", "40% off"). Only the opener's
    # ambience (0-2.5 s, before anyone speaks) is kept; under our voice the stem is silent, so no old word can leak.
    k0 = int(2.45 * sr); kf = int(0.12 * sr); music[k0:k0 + kf] *= np.linspace(1, 0, kf); music[k0 + kf:] = 0
    fo = int(1.2 * sr); n_end = int(total * sr); music[n_end - fo:n_end] *= np.linspace(1, 0.0, fo)   # v4: fades out with the end card
    mix = v + music; mix = mix[:int(total * sr)]
    sf.write(out, np.clip(mix, -0.99, 0.99), sr)

def write_srt(caps, path):
    def ts(x): h, r = divmod(x, 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")
    with open(path, "w") as f:
        for i, c in enumerate(caps, 1): f.write(f"{i}\n{ts(c[0])} --> {ts(c[1])}\n{c[2]}\n\n")

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "plan":
        T, total = timeline(); bf, shots = broll_plan(T)
        for s in T: print(f"{s['t0']:6.2f} {s['dur']:5.2f} {s['kind']} {s.get('key')} {s.get('rival')}")
        print("b-roll from", round(bf, 2))
        for s in shots: print(f"  {s['t0']:6.2f} {s['src'].split('/')[-1][:50]} @{s['ss']}")
        for c in captions(T): print(f"  cap {c[0]:6.2f}-{c[1]:6.2f} {c[2]}")
        print("total", round(total, 2))
    elif cmd == "render":
        hook = sys.argv[2]; st = float(sys.argv[sys.argv.index("--still") + 1]) if "--still" in sys.argv else None
        render(hook, "--preview" in sys.argv, st, part=sys.argv[sys.argv.index("--part") + 1] if "--part" in sys.argv else None)
