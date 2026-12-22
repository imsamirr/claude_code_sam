"""DECWK2 doctor-avatar render: the original ad frame for frame (same shots, same words), with a green-screen AI doctor keyed in
a bottom corner for the whole ad (VID1 right: Sarah's still runs off its right edge, so that edge sits off-screen; VID2 left), larger or full frame at the turns (plan.py), lip-synced to the voice (lip.py).
Layers, bottom to top: original picture with its burned-in captions cleaned out (cleanband.py) and enlarged to 1080x1920
(Lanczos + light unsharp, dr-video-editing step 8) -> doctor (corner/big: keyed cut-out; full: keyed over the clinic plate) ->
hook banner, scorecard pills, offer sticker and captions redrawn at 1080 in the original's design (so text is never under the
doctor and nothing is copied from the 720p source).
    python render.py <k> [t0 t1]      -> <k>/out/DECWK2-<VIDn>-DOC_1080.mp4  (t0 t1: preview of that span)
    STILLS=12.3,40 python render.py <k> [t0 t1]   -> stills only, <k>/build/still_<t>.jpg"""
import json, os, re, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
k = sys.argv[1]; PREV = len(sys.argv) > 3; T0, T1 = (float(sys.argv[2]), float(sys.argv[3])) if PREV else (0, 1e9)
W, H, OW, OH, FPS = 720, 1280, 1080, 1920, 30
LF = "vid1/fonts"; FD = "../../fonts"
P = {"vid1": dict(code="DECWK2-VID1-DOC", cap="karaoke", cap_y=1480, cap_size=58, band=(880, 1090),
                  still="gen/stills/S2_green_1080.jpg", plate="gen/stills/S_plate.png", head=372, chin=1056, fcx=564,
                  geo={"corner": (0.40, 905, 1650), "big": (0.56, 880, 1560), "full": (1.0, None, 140)}),
     "vid2": dict(code="DECWK2-VID2-DOC", cap="title", cap_y=1508, cap_size=60, band=(865, 1125),
                  still="gen/stills/M3_green_1080.jpg", plate="gen/stills/M_plate3.png", head=456, chin=948, fcx=528,
                  geo={"corner": (0.50, 200, 1418), "big": (0.64, 255, 1418), "full": (1.0, None, 60)})}[k]
RED, BLACK, YEL = (226, 0, 26), (17, 17, 17), (255, 229, 0)
def cond(size, w=750):
    f = ImageFont.truetype(f"{LF}/InterTight.ttf", size)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
F_KAR = ImageFont.truetype(f"{LF}/Poppins-BoldItalic.ttf", P["cap_size"])
F_TIT = ImageFont.truetype(f"{FD}/Montserrat-600.ttf", P["cap_size"])
def textw(font, s): return font.getbbox(s)[2] - font.getbbox(s)[0]
# ---------- captions (caps.py: the original's caption events, words spelled right, word times from the voice) ----------
CH = json.load(open(f"{k}/build/caps.json"))
def shadowed(layer, blur=6, off=(0, 4), alpha=150):
    a = layer.split()[3]; sh = Image.new("RGBA", layer.size, (0, 0, 0, 0)); sh.putalpha(a.point(lambda v: min(alpha, v)))
    sh = sh.filter(ImageFilter.GaussianBlur(blur)); out = Image.new("RGBA", layer.size, (0, 0, 0, 0)); out.alpha_composite(sh, off); out.alpha_composite(layer); return out
def wrap2(ws, maxw=900):
    if textw(F_TIT, " ".join(ws)) <= maxw: return [" ".join(ws)]
    best = None
    for i in range(len(ws) - 1, 0, -1):
        a, b = " ".join(ws[:i]), " ".join(ws[i:])
        if textw(F_TIT, a) <= maxw and textw(F_TIT, b) <= maxw and textw(F_TIT, a) >= textw(F_TIT, b): return [a, b]
        if textw(F_TIT, a) <= maxw and textw(F_TIT, b) <= maxw and best is None: best = [a, b]
    return best or [" ".join(ws)]
CACHE = {}
def cap_layer(ci, act):
    key = (ci, act)
    if key in CACHE: return CACHE[key]
    c = CH[ci]; L = Image.new("RGBA", (OW, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    toks = [w["w"] for w in c["words"]]
    if P["cap"] == "karaoke":
        sp = textw(F_KAR, " "); tw = sum(textw(F_KAR, t) for t in toks) + sp * (len(toks) - 1); x = (OW - tw) / 2; y = 160 - P["cap_size"] * 0.62
        for j, t in enumerate(toks):
            d.text((x, y), t, font=F_KAR, fill=YEL if j == act else (255, 255, 255), stroke_width=3, stroke_fill=BLACK); x += textw(F_KAR, t) + sp
    else:
        lines = c.get("lines") or wrap2(toks)
        if any(textw(F_TIT, ln) > 960 for ln in lines): lines = wrap2(toks)
        lh = int(P["cap_size"] * 1.0); y = 160 - lh * len(lines) / 2
        for ln in lines:
            d.text(((OW - textw(F_TIT, ln)) / 2, y), ln, font=F_TIT, fill=(255, 255, 255), stroke_width=3, stroke_fill=BLACK); y += lh
    L = shadowed(L); CACHE[key] = (np.asarray(L, np.float32), P["cap_y"] - 160); return CACHE[key]
# ---------- hook banner, pills, sticker: the original's design, its English words, at 1080 ----------
def parts(s, red):
    out, i = [], 0
    for r in red:
        j = s.find(r, i)
        if j < 0: continue
        if j > i: out.append((s[i:j], BLACK))
        out.append((r, RED)); i = j + len(r)
    if i < len(s): out.append((s[i:], BLACK))
    return out
GB = json.load(open(f"{k}/build/gfx_boxes.json")); S = 1.5
def like_orig(eng, sp, fit_text, fit_ink_w, padx=20, radius=12, font_w=750):
    """the DECWK2-ES v2 drawing (matched letter by letter to the original): size fitted to the original's ink width, one white box per
    line at the original line's height and place, never narrower than the box under it"""
    TRK = -0.035
    tw_ = lambda f_, t: sum(f_.getlength(ch) + (0 if ch == " " else TRK * f_.size) for ch in t) - TRK * f_.size
    size = next(z for z in range(20, 200) if tw_(cond(z, font_w), fit_text) >= fit_ink_w * S)
    f = cond(size, font_w); cap = f.getbbox("H"); ch = cap[3] - cap[1]
    top = int(min(e[1] for e in eng) * S); bot = int(max(e[3] for e in eng) * S)
    L = Image.new("RGBA", (OW, bot - top + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for e, parts_ in zip(eng, sp):
        x0e, y0e, x1e, y1e = [v * S for v in e]
        tw = tw_(f, "".join(t for t, _ in parts_)); bw = max(tw + 2 * padx, x1e - x0e); cx = (x0e + x1e) / 2
        bx0 = min(cx - bw / 2, x0e) if bw <= x1e - x0e else cx - bw / 2; bx1 = max(bx0 + bw, x1e)
        d.rounded_rectangle([bx0, y0e - top, bx1, y1e - top], radius=radius, fill=(255, 255, 255, 255))
        x = (bx0 + bx1 - tw) / 2; ty = (y0e + y1e) / 2 - top - ch / 2 - cap[1]
        for t, col in parts_:
            for ch_ in t: d.text((x, ty), ch_, font=f, fill=col); x += f.getlength(ch_) + (0 if ch_ == " " else TRK * f.size)
    return np.asarray(L, np.float32), top
GFX = []
if k == "vid1":
    hb = GB["hook"][0]
    GFX.append((hb["f0"], hb["f1"], *like_orig([[43, 204, 677, 261], [134, 261, 589, 318]],
        [parts("STANDING ALL DAY IN A BIGGER", ["BIGGER"]), parts("BODY, ACHING BY 5PM", ["BODY,"])], "STANDING ALL DAY IN A BIGGER", 597)))
    st = GB["sticker"][0]
    GFX.append((st["f0"], st["f1"], *like_orig([[48, 184, 672, 249], [221, 249, 492, 300]],
        [parts("60% OFF · 30-DAY MONEY-BACK", ["60% OFF"]), parts("GUARANTEE", [])], "60% OFF · 30-DAY MONEY-BACK", 586)))
    PILLS = [("#5 · ", "New Balance · ", "3.8/10"), ("#4 · ", "Brooks Ghost · ", "4.6/10"), ("#3 · ", "On Cloud · ", "5.9/10"),
             ("#2 · ", "Hoka Bondi · ", "6.7/10"), ("#1 · ", "ComfortWear · ", "9.1/10")]
    pills = [p for p in GB["pill"] if p["mid_boxes"][0][0] > 50]
    for p, (a, b, c) in zip(pills, PILLS):
        mbs = p["mid_boxes"]; mb = [min(x[0] for x in mbs), min(x[1] for x in mbs), max(x[2] for x in mbs), max(x[3] for x in mbs)]
        GFX.append((p["f0"], p["f1"], *like_orig([[mb[0] - 2, mb[1] - 2, mb[2] + 2, mb[3] + 3]], [[(a, RED), (b, BLACK), (c, RED)]], "#5 · N*w B*lance · 3.8/10", 482, radius=14)))
else:
    hb = GB["hook"][0]
    GFX.append((hb["f0"], hb["f1"], *like_orig([[90, 195, 665, 241], [84, 241, 665, 288], [103, 288, 637, 334]],
        [parts("A HEAVIER WOMAN ON HER", ["HEAVIER WOMAN ON HER"]), parts("FEET ALL DAY, IN SNEAKERS", ["FEET ALL DAY,"]), parts("MADE FOR SOMEONE ELSE", [])],
        "FEET ALL DAY, IN SNEAKERS", 559)))
    for st in GB["sticker"]:
        GFX.append((st["f0"], st["f1"], *like_orig([[39, 198, 674, 259], [234, 259, 486, 298]],
            [parts("60% OFF · 30-DAY MONEY-BACK", ["30-DAY MONEY-BACK"]), parts("GUARANTEE", [])], "60% OFF · 30-DAY MONEY-BACK", 586)))
def comp(img, a, y):
    h = a.shape[0]; y0, y1 = max(0, y), min(OH, y + h); a = a[y0 - y:y1 - y]
    al = a[..., 3:4] / 255.0; img[y0:y1] = (img[y0:y1] * (1 - al) + a[..., :3] * al).astype(np.uint8)
# ---------- doctor ----------
PL = json.load(open(f"{k}/build/plan.json")); STATES, SEGS = PL["states"], PL["segs"]
plate = cv2.cvtColor(cv2.imread(P["plate"]), cv2.COLOR_BGR2RGB)
ph, pw = plate.shape[:2]; sc = max(OW / pw, OH / ph); plate = cv2.resize(plate, (int(pw * sc + 0.5), int(ph * sc + 0.5)), interpolation=cv2.INTER_AREA)
plate = np.ascontiguousarray(plate[(plate.shape[0] - OH) // 2:(plate.shape[0] - OH) // 2 + OH, (plate.shape[1] - OW) // 2:(plate.shape[1] - OW) // 2 + OW])
def key(fr):
    """chroma key on the generated green; returns (rgb despilled float32, alpha float32 HxWx1)"""
    f = fr.astype(np.float32); r, g, b = f[..., 0], f[..., 1], f[..., 2]; mx = np.maximum(r, b)
    spill = g - mx
    a = 1.0 - np.clip((spill - 22.0) / 48.0, 0, 1)
    a = cv2.erode(a, np.ones((3, 3), np.uint8)); a = cv2.GaussianBlur(a, (3, 3), 0)
    f[..., 1] = np.minimum(g, mx + 6.0)
    return f, a[..., None]
class Clip:
    def __init__(s, path): s.cap = cv2.VideoCapture(path); s.fps = s.cap.get(cv2.CAP_PROP_FPS) or 30; s.n = -1; s.fr = None
    def at(s, tau):
        want = int(round(tau * s.fps))
        while s.n < want:
            ok, fr = s.cap.read()
            if not ok: break
            s.n += 1; s.fr = fr
        return cv2.cvtColor(s.fr, cv2.COLOR_BGR2RGB) if s.fr is not None else None
CLIPS = {}
def doc_frame(t):
    for i, sg in enumerate(SEGS):
        if sg["s"] - 1e-6 <= t < sg["e"] or (i == len(SEGS) - 1 and t >= sg["s"]):
            p = f"{k}/build/lip/{sg['id']}.mp4"
            if not os.path.exists(p): return None, i
            if sg["id"] not in CLIPS:
                for o in list(CLIPS): CLIPS[o].cap.release(); del CLIPS[o]
                CLIPS[sg["id"]] = Clip(p)
            fr = CLIPS[sg["id"]].at(t - sg["s"])
            if fr is not None and fr.shape[:2] != (OH, OW): fr = cv2.resize(fr, (OW, OH), interpolation=cv2.INTER_LANCZOS4)
            return fr, i
    return None, -1
def state(t):
    for a, b, s in STATES:
        if a - 1e-6 <= t < b: return s
    return STATES[-1][2]
def place(img, fr, st):
    f_, cx, cy = P["geo"][st]
    if st == "full":
        rgb, a = key(fr); img[:] = plate
        dy = cy; src = slice(0, OH - dy); img[dy:] = (img[dy:] * (1 - a[src]) + rgb[src] * a[src]).astype(np.uint8); return
    f_ = max(f_, (OH - cy) / (OH - P["chin"]))                       # the cut-out's bottom edge always below the frame
    sm = cv2.resize(fr, (int(OW * f_), int(OH * f_)), interpolation=cv2.INTER_AREA); rgb, a = key(sm)
    x0 = int(cx - P["fcx"] * f_); y0 = int(cy - P["chin"] * f_)
    h, w = sm.shape[:2]; X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(OW, x0 + w), min(OH, y0 + h)
    a = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; rgb = rgb[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
    img[Y0:Y1, X0:X1] = (img[Y0:Y1, X0:X1] * (1 - a) + rgb * a).astype(np.uint8)
# ---------- picture ----------
Y0b, Y1b = P["band"]
STILLS = [float(x) for x in os.environ.get("STILLS", "").split(",") if x]
O = np.load(f"{k}/build/clean_band.npy", mmap_mode="r") if os.path.exists(f"{k}/build/clean_band.npy") else None
M = np.load(f"{k}/build/clean_mask.npy", mmap_mode="r") if os.path.exists(f"{k}/build/clean_mask.npy") else None
if O is None: print("WARNING: no clean plate yet (original captions left under the redrawn ones)")
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{k}/reference/ORIGINAL_EN.mp4"], capture_output=True, text=True).stdout)
NF = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", f"{k}/reference/ORIGINAL_EN.mp4"], capture_output=True, text=True).stdout)
f0 = int(T0 * FPS); f1 = min(int(min(T1, dur) * FPS), NF)
if STILLS: f0, f1 = int(min(STILLS) * FPS), min(NF, int(max(STILLS) * FPS) + 1)
os.makedirs(f"{k}/out", exist_ok=True)
out = f"{k}/out/{P['code']}_1080.mp4" if not PREV else f"{k}/build/prev_{T0:g}_{T1:g}.mp4"
src = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"{k}/reference/ORIGINAL_EN.mp4", "-vf", f"select='between(n\\,{f0}\\,{f1 - 1})'", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = None
if not STILLS:
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                            "-ss", f"{f0 / FPS:.4f}", "-t", f"{(f1 - f0) / FPS:.4f}", "-i", f"{k}/build/mix.wav", "-map", "0:v", "-map", "1:a",
                            "-c:v", "libx264", "-preset", "slow" if not PREV else "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-profile:v", "high",
                            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
ci = 0; last_raw = None; hold = None; prev_seg = None; xfade = 0; missing = 0
for i in range(f0, f1):
    b = src.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    t = i / FPS
    if STILLS and not any(abs(t - x) < 0.5 / FPS for x in STILLS): continue
    fr = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
    if M is not None and i < M.shape[0]:
        m = M[i] > 0
        if m.any():
            band = fr[Y0b:Y1b]; band[m] = O[i][m]
            # the DECWK2-ES pass: thin contour left just outside the letters, or borrowed letters still standing out -> small Telea fill
            mu = m.astype(np.uint8); ring = (cv2.dilate(mu, np.ones((9, 9), np.uint8)) > 0) & ~m
            res = np.abs(band.astype(np.int16) - cv2.medianBlur(np.ascontiguousarray(band), 7).astype(np.int16)).max(2) > 16
            res2 = np.abs(band.astype(np.int16) - cv2.medianBlur(np.ascontiguousarray(band), 21).astype(np.int16)).max(2) > 26
            fix = ((ring & res) | (m & res2)).astype(np.uint8)
            near = (cv2.dilate(mu, np.ones((31, 31), np.uint8)) > 0) & ~(cv2.dilate(mu, np.ones((7, 7), np.uint8)) > 0)
            g = cv2.cvtColor(np.ascontiguousarray(band), cv2.COLOR_RGB2GRAY).astype(np.float32)
            hp = np.abs(g - cv2.GaussianBlur(g, (0, 0), 3))
            if near.any() and float(np.median(hp[near])) < 1.6: fix = cv2.dilate(mu, np.ones((5, 5), np.uint8))
            if fix.any(): band[:] = cv2.inpaint(np.ascontiguousarray(band), cv2.dilate(fix, np.ones((3, 3), np.uint8)), 3, cv2.INPAINT_TELEA)
    big = cv2.resize(fr, (OW, OH), interpolation=cv2.INTER_LANCZOS4)
    bl = cv2.GaussianBlur(big, (0, 0), 1.0); big = cv2.addWeighted(big, 1.5, bl, -0.5, 0)
    st = state(t); d, si = doc_frame(t)
    if d is None: missing += 1
    else:
        raw = d
        # a new lip-sync segment inside the same state: 4-frame dissolve from the last frame of the one before (the pose resets)
        if prev_seg is not None and si != prev_seg and state(t - 1 / FPS) == st and last_raw is not None: hold, xfade = last_raw, 4
        if xfade:
            w_ = xfade / 5.0; d = (raw.astype(np.float32) * (1 - w_) + hold.astype(np.float32) * w_).astype(np.uint8); xfade -= 1
        last_raw = raw; prev_seg = si
        place(big, d, st)
    for g0, g1, L, y in GFX:
        if g0 <= i <= g1: comp(big, L, y)
    while ci < len(CH) - 1 and i >= CH[ci + 1]["f0"]: ci += 1
    c = CH[ci]
    if c["f0"] <= i <= c["f1"]:
        act = max([j for j, w in enumerate(c["words"]) if w["s"] - 0.03 <= t] or [0])
        L, y = cap_layer(ci, act if P["cap"] == "karaoke" else -1); comp(big, L, y)
    if STILLS:
        if any(abs(t - x) < 0.5 / FPS for x in STILLS): cv2.imwrite(f"{k}/build/still_{t:.2f}.jpg", cv2.cvtColor(big, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 90])
        continue
    enc.stdin.write(big.tobytes())
if enc: enc.stdin.close(); enc.wait()
print(k, "->", out if not STILLS else "stills", f"frames {f1 - f0}, frames without doctor clip {missing}, captions {len(CH)}")
