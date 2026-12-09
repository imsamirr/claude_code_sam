"""Steps 5-6 (spanish-ads): the Spanish picture = the original frames, with each English caption replaced by its Spanish words in the
same place and style, and the graphics patched by gfx.py. Picture timing is the original's (no frame added or dropped).
    python render.py <k> [--preview t0 t1]  -> <k>/out/<NAME>_ES_final.mp4 (+ .srt), <k>/build/es_elements.json
Spanish words go to the English caption that was on screen at the same relative point of the sentence (Spanish word time inside its
sentence's voice, mapped onto the English sentence span). Each Spanish caption keeps the English one's line count, centre, font, colour
and box; it grows sideways when longer and the font shrinks only if it would not fit the frame (listed in es_elements.json)."""
import json, sys, os, re, subprocess, bisect
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
k = sys.argv[1]; W, H, FPS = 720, 1280, 30
FONTS = "/home/user/claude_code_sam/ads/video/fonts"
NAME = {"com454_ho3": "COM454_HO3", "seniors": "Seniors", "traveling": "Traveling"}[k]
STY = {  # font, fill, stroke colour, stroke width, box colour
    "whitebox": dict(font="Montserrat-800", fill=(0, 0, 0), stroke=None, sw=0),
    "darkbox": dict(font="Montserrat-600", fill=(255, 255, 255), stroke=None, sw=0),
    "outline": dict(font="TikTokSans-700", fill=(255, 255, 255), stroke=(20, 20, 20), sw=3),
}
def style_of(e):
    if k == "traveling": return "outline"
    if k == "com454_ho3" and e["f1"] <= 16.3 * FPS: return "darkbox"
    return e.get("style_det", "whitebox")
_f = {}
def font(n, s):
    if (n, s) not in _f: _f[(n, s)] = ImageFont.truetype(f"{FONTS}/{n}.ttf", s)
    return _f[(n, s)]
def tw(txt, n, s): return font(n, s).getlength(txt)
els = json.load(open(f"{k}/build/elements.json")); sents = {s["id"]: s for s in json.load(open(f"{k}/build/sentences.json"))}
vo = json.load(open(f"{k}/build/vo/vo.json")); es = json.load(open(f"{k}/build/es.json"))
# ---- font size per style: the size at which the English caption text renders as wide as it is in the original
size = {}
for st in STY:
    r = [(l["tb"][2] - l["tb"][0]) / tw(l["text"], STY[st]["font"], 40) * 40 for e in els if style_of(e) == st for l in e["lines"] if len(l["text"]) >= 8]
    if r: size[st] = int(round(float(np.median(r))))
# ---- deal the Spanish words onto the English caption elements
by_sent = {}
for e in els: by_sent.setdefault(e["sent"], []).append(e)
for sid, E in by_sent.items():
    E.sort(key=lambda e: e["f0"]); s = sents[sid]; V = vo[sid]; d = V["dur"]
    for e in E: e["es_words"] = []
    for w in V["words"]:
        r = ((w["s"] + w["e"]) / 2) / d                        # relative point of the Spanish sentence
        t = (s["s"] + r * (s["e"] - s["s"])) * FPS            # same relative point of the English sentence, in frames
        e = min(E, key=lambda e: 0 if e["f0"] <= t < e["f1"] else min(abs(t - e["f0"]), abs(t - e["f1"])))
        e["es_words"].append(w["w"])
    # a caption that got no word keeps the previous one's words on screen (nothing blank where English had text)
    prev = None
    for e in E:
        if not e["es_words"] and prev: e["es_words"] = list(prev["es_words"]); e["repeat"] = True
        prev = e
    for e in E:
        if not e["es_words"]:
            nx = next((x for x in E if x["es_words"]), None); e["es_words"] = list(nx["es_words"]) if nx else []
missing = [e["id"] for e in els if "es_words" not in e]
for e in els:
    if "es_words" not in e: e["es_words"] = []
def breaklines(words, n, fn, s):
    if n <= 1 or len(words) < 2: return [" ".join(words)]
    best = None
    for i in range(1, len(words)):
        L = [" ".join(words[:i]), " ".join(words[i:])]
        m = max(tw(x, fn, s) for x in L)
        if best is None or m < best[0]: best = (m, L)
    return best[1]
resized = []
for e in els:
    st = style_of(e); S = STY[st]; s0 = size[st]; n = len(e["lines"])
    cx = (e["tbox"][0] + e["tbox"][2]) / 2
    maxw = 2 * min(cx, W - cx) - 24 if st != "darkbox" else W - 24
    s = s0
    while True:
        L = breaklines(e["es_words"], n, S["font"], s)
        if max(tw(x, S["font"], s) for x in L) <= maxw - 2 * (16 if st == "whitebox" else 4) or s < 0.6 * s0: break
        s -= 1
    if st == "outline" and e["es_words"]:
        # outline captions have no label to hide what was under the English: the Spanish takes the English caption's width
        # (size within 0.85-1.3x), so it sits over the same picture area
        tgt = max(l["tb"][2] - l["tb"][0] for l in e["lines"]); cur_w = max(tw(x, S["font"], s) for x in L)
        s2 = int(min(max(s * tgt / max(cur_w, 1), 0.85 * s0), 1.3 * s0))
        while s2 > 10 and max(tw(x, S["font"], s2) for x in breaklines(e["es_words"], n, S["font"], s2)) > maxw - 8: s2 -= 1
        s = s2; L = breaklines(e["es_words"], n, S["font"], s)
    if s < 0.85 * s0: resized.append((e["id"], s0, s))
    e["es_lines"] = L; e["es_size"] = s; e["style"] = st; e["es_text"] = " ".join(e["es_words"])
json.dump(els, open(f"{k}/build/es_elements.json", "w"), ensure_ascii=False, indent=0)
# ---- sprites
def sprite(e):
    st = e["style"]; S = STY[st]; fn = font(S["font"], e["es_size"])
    x0, y0, x1, y1 = e["tbox"]; n = len(e["lines"])
    centres = [((l["tb"][1] + l["tb"][3]) / 2) for l in e["lines"]]
    if len(e["es_lines"]) < n: centres = [sum(centres) / n]
    cx = (x0 + x1) / 2
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(img)
    widths = [fn.getlength(x) for x in e["es_lines"]]
    if st == "darkbox":      # a label never leaves the frame: slide it in from the edge it would cross
        half = max(widths) / 2 + 12 * (W / 720)
        cx = min(max(cx, half + 6), W - half - 6)
    if st == "whitebox":
        bx0, by0, bx1, by1 = e["box"]; padx = max(10, e["tbox"][0] - bx0 + 4)
        need = max(widths) + 2 * padx; ow = bx1 - bx0
        nw = max(ow, need); nx0 = max(2, cx - nw / 2); nx1 = min(W - 2, nx0 + nw)
        dr.rounded_rectangle([nx0, by0, nx1, by1], radius=max(4, int((by1 - by0) / n * 0.18)), fill=(255, 255, 255, 255))
        # also cover the old box exactly (it may be offset from the text centre)
        dr.rounded_rectangle([bx0, by0, bx1, by1], radius=max(4, int((by1 - by0) / n * 0.18)), fill=(255, 255, 255, 255))
    if st == "darkbox":
        # each line sits in its own translucent dark label; where the Spanish line is wider, the label is extended (only the
        # added part is drawn, so the original label is not darkened twice)
        ext = Image.new("L", (W, H), 0); de = ImageDraw.Draw(ext); old = Image.new("L", (W, H), 0); do = ImageDraw.Draw(old)
        for l, line, w_ in zip(e["lines"], e["es_lines"], widths):
            lx0, ly0, lx1, ly1 = l["tb"]; do.rounded_rectangle([lx0 - 8, ly0 - 5, lx1 + 8, ly1 + 5], radius=8, fill=255)
            de.rounded_rectangle([cx - w_ / 2 - 8, ly0 - 5, cx + w_ / 2 + 8, ly1 + 5], radius=8, fill=255)
        a_ext = (np.array(ext) > 0) & ~(np.array(old) > 0)
        arr = np.array(img); arr[a_ext] = (20, 20, 20, 175); img = Image.fromarray(arr); dr = ImageDraw.Draw(img)
    if st == "outline":
        # the original's captions sit on a soft dark shadow: same here (it also keeps the text readable on any footage)
        g = Image.new("L", img.size, 0); dg = ImageDraw.Draw(g); u = W / 720
        for c, line, w_ in zip(centres, e["es_lines"], widths):
            dg.text((cx - w_ / 2 + 2 * u, c + 3 * u), line, font=fn, fill=255, anchor="lm", stroke_width=int(round(5 * u)), stroke_fill=255)
        ga = cv2.GaussianBlur(np.array(g), (0, 0), 5 * u).astype(np.float32) * 0.75
        arr = np.zeros((img.size[1], img.size[0], 4), np.uint8); arr[..., :3] = 12; arr[..., 3] = np.clip(ga, 0, 255).astype(np.uint8)
        img = Image.fromarray(arr); dr = ImageDraw.Draw(img)
    for c, line, w_ in zip(centres, e["es_lines"], widths):
        dr.text((cx - w_ / 2, c), line, font=fn, fill=S["fill"] + (255,), anchor="lm",
                stroke_width=S["sw"], stroke_fill=(S["stroke"] + (255,)) if S["stroke"] else None)
    a = np.array(img); ys, xs = np.where(a[..., 3] > 0)
    if len(ys) == 0: return None
    y0_, y1_, x0_, x1_ = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    return (x0_, y0_, a[y0_:y1_, x0_:x1_].astype(np.float32))
def erase(img, e):
    """remove the English text pixels that a Spanish sprite might not cover"""
    st = e["style"]
    if st == "whitebox": return img
    x0, y0, x1, y1 = e["tbox"]; x0 = max(0, x0 - 6); y0 = max(0, y0 - 6); x1 = min(W, x1 + 6); y1 = min(H, y1 + 6)
    if k == "traveling":
        # captions there reveal word by word and always sit in one band: clear the whole band (letter pixels only), so the next
        # word or line that appears a frame early never shows
        x0, y0, x1, y1 = 8, min(y0, 895), 712, max(y1, 1075)
    roi = img[y0:y1, x0:x1]
    m = (roi.min(2) > 175).astype(np.uint8)                 # the white letters
    if st == "outline":
        # only white pixels next to the letters' dark outline: a white coat or sky in the same box is left alone
        dark = (roi.max(2) < 90).astype(np.uint8)
        m = m & cv2.dilate(dark, np.ones((9, 9), np.uint8))
        m = m | (cv2.dilate(m, np.ones((5, 5), np.uint8)) & dark)
    m = cv2.dilate(m, np.ones((5, 5), np.uint8), iterations=1 if st == "darkbox" else 2)
    if st == "darkbox":
        for l in e["lines"]:
            lx0, ly0, lx1, ly1 = [int(v) for v in l["tb"]]; lx0 = max(0, lx0 - 6); ly0 = max(0, ly0 - 4); lx1 = min(W, lx1 + 6); ly1 = min(H, ly1 + 4)
            r = np.ascontiguousarray(img[ly0:ly1, lx0:lx1]); mm_ = (r.min(2) > 95).astype(np.uint8)
            mm_ = cv2.dilate(mm_, np.ones((3, 3), np.uint8), iterations=2)
            img[ly0:ly1, lx0:lx1] = cv2.inpaint(r, mm_, 3, cv2.INPAINT_TELEA)
    else:
        img[y0:y1, x0:x1] = cv2.inpaint(np.ascontiguousarray(roi), m, 4, cv2.INPAINT_TELEA)
    return img
def comp(img, sp):
    x, y, a = sp; h, w = a.shape[:2]; al = a[..., 3:4] / 255.0
    img[y:y + h, x:x + w] = (img[y:y + h, x:x + w] * (1 - al) + a[..., :3] * al).astype(np.uint8)
import gfx
G = gfx.load(k)
# UPSCALE (env, e.g. 1.5 -> 1080x1920): the finished 720 frame is enlarged (Lanczos + light unsharp) and the Spanish captions are
# drawn at the output resolution on top, so the caption type is truly sharp; footage and graphics are enlarged, not re-created.
UP = float(os.environ.get("UPSCALE", "1"))
def sprite_hi(e):
    global W, H
    import copy
    e2 = copy.deepcopy(e); sc = lambda v: [x * UP for x in v]
    e2["tbox"] = sc(e["tbox"]); e2["es_size"] = int(round(e["es_size"] * UP))
    if e.get("box"): e2["box"] = sc(e["box"])
    for l in e2["lines"]: l["tb"] = sc(l["tb"])
    sw0 = {st: STY[st]["sw"] for st in STY}
    for st in STY: STY[st]["sw"] = int(round(STY[st]["sw"] * UP))
    W0, H0 = W, H; W, H = int(W * UP), int(H * UP)
    try: return sprite(e2)
    finally:
        W, H = W0, H0
        for st in STY: STY[st]["sw"] = sw0[st]
SP = {e["id"]: sprite(e) for e in els}
SPH = {e["id"]: sprite_hi(e) for e in els} if UP != 1 else None
CB = None
if os.path.exists(f"{k}/build/clean_band.npy"):
    CB = np.load(f"{k}/build/clean_band.npy", mmap_mode="r"); CBJ = json.load(open(f"{k}/build/clean_band.json"))
OW, OH = int(W * UP), int(H * UP)
def enlarge(img):
    big = cv2.resize(img, (OW, OH), interpolation=cv2.INTER_LANCZOS4)
    blur = cv2.GaussianBlur(big, (0, 0), 1.2)
    return cv2.addWeighted(big, 1.45, blur, -0.45, 0)
starts = sorted((e["f0"], i) for i, e in enumerate(els))
pv = "--preview" in sys.argv
t0, t1 = (float(sys.argv[sys.argv.index("--preview") + 1]), float(sys.argv[sys.argv.index("--preview") + 2])) if pv else (0, 1e9)
os.makedirs(f"{k}/out", exist_ok=True)
outp = f"{k}/build/preview_{int(t0)}_{int(t1)}.mp4" if pv else f"{k}/build/picture.mp4"
outp2 = f"{k}/build/preview1080_{int(t0)}_{int(t1)}.mp4" if pv else f"{k}/build/picture_1080.mp4"
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(t0), "-i", f"{k}/reference/ORIGINAL_EN.mp4"] + (["-t", str(t1 - t0)] if pv else []) +
                       ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
def encoder(w, h, path):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-",
                             "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
enc = encoder(W, H, outp)
if UP != 1: enc2 = encoder(OW, OH, outp2)
f = int(round(t0 * FPS))
while True:
    b = dec.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    img = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
    act = [e for e in els if e["f0"] <= f < e["f1"]]
    if CB is not None and CBJ["f0"] <= f < CBJ["f1"] and any(e["style"] == "outline" for e in act):
        img[CBJ["y0"]:CBJ["y1"]] = CB[f - CBJ["f0"]]            # outline captions: real picture from other frames (cleanband.py)
        for e in act:
            if e["style"] != "outline": img = erase(img, e)
    else:
        for e in act: img = erase(img, e)
    img = gfx.apply(G, img, f, before_captions=True)
    img = gfx.apply(G, img, f, before_captions=False) if UP != 1 else img
    if UP != 1:
        big = enlarge(img)
        for e in act:
            if SPH[e["id"]] is not None: comp(big, SPH[e["id"]])
        enc2.stdin.write(big.tobytes())
    for e in act:
        if SP[e["id"]] is not None: comp(img, SP[e["id"]])
    if UP == 1: img = gfx.apply(G, img, f, before_captions=False)
    enc.stdin.write(img.tobytes()); f += 1
enc.stdin.close(); enc.wait()
if UP != 1: enc2.stdin.close(); enc2.wait()
json.dump({p.name if hasattr(p, "name") else type(p).__name__: {str(a): b for a, b in p.log.items()} for p in G if hasattr(p, "log")}, open(f"{k}/build/gfx_log.json", "w"))
print(k, "frames", f, "resized", resized, "missing", missing)
