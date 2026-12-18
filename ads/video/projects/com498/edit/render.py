"""COM498 render (spanish-ads steps 5-6): warped original picture, doctor lip-sync clips, Hook 2 AI clips (H2), every English text element
covered by its Spanish counterpart in the original's style, upscaled 1.5x to 1080x1920 with text drawn at output resolution.
python edit/render.py H1|H2 [t0 t1]   -> build/<H>/picture.mp4 (or build/<H>/preview_<t0>.mp4 for a range)"""
import json, sys, os, subprocess, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, "edit"); sys.path.insert(0, "gen"); import warp
H = sys.argv[1]; tl = warp.load(H); FPS = 30; K = 1.5; W, HH = 1080, 1920
RANGE = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else None
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
F = lambda s: ImageFont.truetype(BOLD, int(s))
RED, BLUE, BLACK, WHITE, NAVY = (161, 5, 11), (30, 58, 138), (0, 0, 0), (255, 255, 255), (28, 44, 96)

# ---------- sources ----------
fm = warp.frame_map(tl); N = len(fm)
caps = json.load(open(f"build/{H}/captions.json"))
boxes = {int(k): v for k, v in json.load(open("build/capboxes.json")).items()}
def eng_boxes(k):
    """English white caption labels on source frame k; a frame where detection missed borrows the nearest detected frame within 0.5 s."""
    for d in [0, -1, 1, -2, 2, -3, 3, -5, 5, -8, 8, -12, 12, -15, 15]:
        b = [x for x in boxes.get(k + d, []) if x[4] == "w"]
        if b: return b
    return []
NAVYBOX = next(x for x in boxes[10] if x[4] == "n")
SPANS = {"D1": (16.433, 22.967, "full"), "S1": (22.967, 24.70, "crop"), "S2": (27.40, 36.067, "crop"), "D2": (65.00, 71.40, "full"), "D3": (113.20, 115.967, "full"), "D4": (120.30, 127.333, "full")}
lips = []
for k, (a, b, kind) in SPANS.items():
    clip = f"gen/lip/{k}_{H}.mp4" if k == "D1" else f"gen/lip/{k}.mp4"
    lips.append({"T0": warp.out_t(tl, a), "T1": warp.out_t(tl, b), "kind": kind, "clip": clip})
class Clip:
    def __init__(s, p): s.c = cv2.VideoCapture(p); s.fps = s.c.get(cv2.CAP_PROP_FPS); s.i = -1; s.f = None; s.n = int(s.c.get(cv2.CAP_PROP_FRAME_COUNT))
    def at(s, t):
        k = min(max(int(t * s.fps), 0), s.n - 1)
        if k < s.i: s.c.set(cv2.CAP_PROP_POS_FRAMES, k); s.i = k - 1
        while s.i < k:
            ok, f = s.c.read()
            if not ok: break
            s.f = f; s.i += 1
        return s.f
lipclips = {l["clip"]: Clip(l["clip"]) for l in lips}
H2CLIPS = [("gen/h2/v1.mp4", 0.4), ("gen/h2/v2.mp4", 0.3), ("gen/h2/v3.mp4", 0.3)]
h2c = {p: Clip(p) for p, _ in H2CLIPS} if H == "H2" else {}
hook_end = next((s["T1"] for s in tl["segments"] if s["kind"] == "h2hook"), 0.0)

# ---------- text drawing ----------
def text_w(fnt, s): b = fnt.getbbox(s); return b[2] - b[0]
def rrect(d, r, rad, fill): d.rounded_rectangle([int(r[0]), int(r[1]), int(r[2]), int(r[3])], radius=rad, fill=fill)
CF = F(36 * K); LH = 42 * K; PADV = 10 * K; PADH = 23 * K
def caption_size(c):
    w = max(text_w(CF, l) for l in c["lines"]); return w + 2 * PADH, len(c["lines"]) * LH + 2 * PADV
def draw_caption(d, c, rect):
    rrect(d, rect, int(12 * K), WHITE)
    cx = (rect[0] + rect[2]) / 2; ty = (rect[1] + rect[3]) / 2 - len(c["lines"]) * LH / 2
    wi = 0
    for li, l in enumerate(c["lines"]):
        ws = l.split(" "); x = cx - text_w(CF, l) / 2; y = ty + li * LH + (LH - 36 * K) / 2 - 4
        for w in ws:
            col = {"r": RED, "b": BLUE, "k": BLACK}[c["col"][wi]]; d.text((x, y), w, font=CF, fill=col)
            x += text_w(CF, w + " ") ; wi += 1
def navy_label(d, rect, lines, maxsize=46 * K):
    rrect(d, rect, int(8 * K), NAVY)
    s = maxsize
    while max(text_w(F(s), l) for l in lines) > (rect[2] - rect[0]) - 30 * K: s -= 1
    f = F(s); lh = s * 1.12; ty = (rect[1] + rect[3]) / 2 - len(lines) * lh / 2
    for i, l in enumerate(lines): d.text(((rect[0] + rect[2]) / 2 - text_w(f, l) / 2, ty + i * lh + 2), l, font=f, fill=WHITE)
HEAD = {"H1": ["DOLOR DE PIES", "EN TU VIAJE A DISNEY"], "H2": ["LO PEOR DE DISNEY", "PARA UNA MUJER GORDA"]}

# ---------- per-caption label rects (cover the union of the English labels the caption sits over) ----------
def cap_at(T):
    for c in caps:
        if c["t0"] <= T < c["t1"]: return c
ENDCARD_T = next(v["t"] for v in tl["voice"] if v["id"] == "p7d")
runs = {}   # (caption index, cluster y) -> union rect (720 space)
frame_cluster = {}
last_cy = {}
for n in range(N):
    T = (n + 0.5) / FPS
    if T >= ENDCARD_T: break
    c = cap_at(T)
    if c is None: continue
    ci = caps.index(c); k = fm[n]
    eb = eng_boxes(k) if k is not None else []
    if eb:
        b = max(eb, key=lambda x: (x[2] - x[0]) * (x[3] - x[1])); cy = (b[1] + b[3]) / 2
        key = next((kk for kk in runs if kk[0] == ci and abs(kk[1] - cy) < 70), (ci, cy))
        u = runs.get(key, [9999, 9999, -1, -1]); runs[key] = [min(u[0], b[0]), min(u[1], b[1]), max(u[2], b[2]), max(u[3], b[3])]
        frame_cluster[n] = key; last_cy["v"] = cy
    else:
        cy = last_cy.get("v", 1035 if T < hook_end else 1035)
        key = next((kk for kk in runs if kk[0] == ci and abs(kk[1] - cy) < 70), (ci, cy))
        runs.setdefault(key, [9999, 9999, -1, -1]); frame_cluster[n] = key
def label_rect(key):
    c = caps[key[0]]; u = runs[key]; w, h = caption_size(c)
    if u[2] < 0: cx, cy = 360 * K, key[1] * K; return [cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2]
    r = [u[0] * K - 3, u[1] * K - 3, u[2] * K + 3, u[3] * K + 3]
    cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
    return [min(r[0], cx - w / 2), min(r[1], cy - h / 2), max(r[2], cx + w / 2), max(r[3], cy + h / 2)]

# ---------- graphics ----------
LT0 = warp.out_t(tl, 16.433) + 0.25; LT1 = LT0 + 3.2          # lower third over the doctor's first shot
def lower_third(d):
    x0, y0 = 34 * K, 742 * K; f1, f2 = F(30 * K), F(21 * K)
    w = max(text_w(f1, "Dra. Evans, DPM"), text_w(f2, "PODÓLOGA")) + 40 * K
    rrect(d, [x0, y0, x0 + w, y0 + 86 * K], int(8 * K), NAVY)
    d.text((x0 + 20 * K, y0 + 12 * K), "Dra. Evans, DPM", font=f1, fill=WHITE)
    d.text((x0 + 20 * K, y0 + 52 * K), "PODÓLOGA", font=f2, fill=(255, 214, 64))
def pill_present(src):
    r = src[866:937, 182:538]; return ((r[..., 2] > 140) & (r[..., 1] < 70)).mean() > 0.35
def sticker(d):
    cx = 360 * K; f1, f2 = F(50 * K), F(25 * K)
    rrect(d, [cx - 150 * K, 836 * K, cx + 150 * K, 906 * K], int(35 * K), RED)
    d.text((cx - text_w(f1, "60% OFF") / 2, 846 * K), "60% OFF", font=f1, fill=WHITE)
    s = "ENVÍO GRATIS + ELEGIBLE HSA/FSA"; w = text_w(f2, s) + 36 * K
    rrect(d, [cx - w / 2, 912 * K, cx + w / 2, 958 * K], int(10 * K), NAVY)
    d.text((cx - text_w(f2, s) / 2, 921 * K), s, font=f2, fill=WHITE)
def anim_label(src, t):
    b = src[175:255, 60:]; r = (b[..., 2] > 150) & (b[..., 1] < 90) & (b[..., 0] < 90)
    ys, xs = np.where(r)
    if len(xs) < 200 or ys.min() + 175 > 230: return None
    return (xs.min() + 60, ys.min() + 175, xs.max() + 60, ys.max() + 175, "LA ESPUMA SE APLASTA" if t < 80.0 else "TU ARCO CAE")
def endcard(d, a):
    """End card over the closing fireworks (card text: COM498 brief)."""
    cx = 540
    def lbl(y, lines, fill, tc, size, pad=26):
        f = F(size); lh = size * 1.15; w = max(text_w(f, l) for l in lines) + 2 * pad; h = len(lines) * lh + 2 * pad * 0.7
        rrect(d, [cx - w / 2, y, cx + w / 2, y + h], 18, fill)
        for i, l in enumerate(lines): d.text((cx - text_w(f, l) / 2, y + pad * 0.7 + i * lh), l, font=f, fill=tc)
        return y + h
    y = lbl(430, ["PIDE TU TALLA HOY"], WHITE, BLACK, 58)
    y = lbl(y + 26, ["SIGUE CAMINANDO", "HASTA LOS FUEGOS", "ARTIFICIALES"], NAVY, WHITE, 72)
    y = lbl(y + 26, ["60% OFF + ENVÍO GRATIS"], RED, WHITE, 62)
    for b in ["Garantía de 30 días", "Elegible HSA / FSA", "Recomendado por podólogos"]:
        y = lbl(y + 18, ["✓ " + b] if False else [b], WHITE, NAVY, 46, 22)
    y = lbl(y + 34, ["TOCA ABAJO ↓"], (255, 214, 64), BLACK, 56)

# ---------- render ----------
cap = cv2.VideoCapture("reference/SOURCE.mp4"); cur = -1; src = None
out = f"build/{H}/picture.mp4" if not RANGE else f"build/{H}/preview_{RANGE[0]:g}.mp4"
n0, n1 = (0, N) if not RANGE else (int(RANGE[0] * FPS), min(N, int(RANGE[1] * FPS)))
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{HH}", "-r", "30", "-i", "-",
                      "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
for n in range(n0, n1):
    T = (n + 0.5) / FPS; k = fm[n]
    if k is not None:
        if k < cur: cap.set(cv2.CAP_PROP_POS_FRAMES, k); cur = k - 1
        while cur < k:
            ok, f = cap.read()
            if not ok: break
            src = f; cur += 1
        fr = src.copy()
    else:   # H2 opener: three AI shots in order
        seg = hook_end / 3; i = min(int(T // seg), 2); pth, off = H2CLIPS[i]
        fr = cv2.resize(h2c[pth].at(off + T - i * seg), (720, 1280), interpolation=cv2.INTER_AREA)
    for l in lips:
        if l["T0"] <= T < l["T1"]:
            g = lipclips[l["clip"]].at(T - l["T0"])
            if g is None: break
            if l["kind"] == "full": fr = cv2.resize(g, (720, 1280))
            else: fr[800:1280, 0:300] = cv2.resize(g, (300, 480), interpolation=cv2.INTER_AREA)
    al = anim_label(src, k / FPS) if k is not None and 78.9 < k / FPS < 81.2 else None
    if al:   # remove only the English letters (red on the cream ground), leaving the drawn leg untouched
        band = fr[al[1] - 6:al[3] + 6, al[0] - 6:al[2] + 6]
        m = ((band[..., 2] > 120) & (band[..., 1] < 140) & (band[..., 0] < 140)).astype(np.uint8)
        m = cv2.dilate(m, np.ones((5, 5), np.uint8)) * 255
        fr[al[1] - 6:al[3] + 6, al[0] - 6:al[2] + 6] = cv2.inpaint(band, m, 5, cv2.INPAINT_TELEA)
    pill = k is not None and 115.9 < k / FPS < 120.4 and pill_present(src)
    if pill: cv2.rectangle(fr, (176, 860), (544, 943), (230, 230, 230), -1)
    if T >= ENDCARD_T and k is not None:   # under the end card the English captions are painted out in the night picture around them
        m = np.zeros(fr.shape[:2], np.uint8)
        near = [b for kk in range(k - 45, k + 46) for b in boxes.get(kk, []) if b[4] == "w"]   # labels the detector misses on bright fireworks frames
        if near:
            bb = [min(b[0] for b in near), min(b[1] for b in near), max(b[2] for b in near), max(b[3] for b in near)]
            m[max(bb[1] - 6, 0):bb[3] + 6, max(bb[0] - 6, 0):bb[2] + 6] = 255
        if m.any(): fr = cv2.inpaint(fr, m, 9, cv2.INPAINT_TELEA)
        fr = (fr.astype(np.float32) * (1 - 0.35 * min(1.0, (T - ENDCARD_T) / 0.2))).astype(np.uint8)   # light scrim under the card
    big = cv2.resize(fr, (W, HH), interpolation=cv2.INTER_LANCZOS4)
    im = Image.fromarray(cv2.cvtColor(big, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(im)
    # hook headline
    navy_here = k is not None and k / FPS < 8.5 and any(x[4] == "n" for x in boxes.get(k, []))
    if navy_here or (H == "H2" and T < 8.0):
        r = NAVYBOX; navy_label(d, [r[0] * K - 3, r[1] * K - 3, r[2] * K + 3, r[3] * K + 3], HEAD[H])
    if al:
        s = al[4]; sz = 46 * K
        while al[0] * K + text_w(F(sz), s) > W - 36: sz -= 1          # shrink only as far as needed to stay in frame
        f = F(sz); d.text((al[0] * K, al[1] * K - 4 + (46 * K - sz) * 0.7), s, font=f, fill=RED)
    if pill: sticker(d)
    if LT0 <= T < LT1: lower_third(d)
    if T >= ENDCARD_T:
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov); endcard(od, 1)
        a = min(1.0, (T - ENDCARD_T) / 0.2); ov.putalpha(ov.getchannel("A").point(lambda v: int(v * a)))
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB"); d = ImageDraw.Draw(im)
    elif n in frame_cluster:
        key = frame_cluster[n]; draw_caption(d, caps[key[0]], label_rect(key))
    p.stdin.write(np.asarray(im).tobytes())
p.stdin.close(); p.wait(); print("wrote", out, n1 - n0, "frames")
