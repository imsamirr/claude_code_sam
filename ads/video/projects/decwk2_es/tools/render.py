"""DECWK2 Spanish render (spanish-ads steps 5-6, 8): original picture frame for frame, English captions replaced by a clean plate
(cleanband.py), the podiatrist's shots replaced by their Spanish lip-sync (VID1), enlarged to 1080x1920 (Lanczos + light unsharp,
dr-video-editing step 8), Spanish captions / pills / hook / sticker drawn at 1080, mixed audio from mix.py.
    python render.py <k> [t0 t1]   -> <k>/out/DECWK2-<VIDn>-ES_1080.mp4 (+ .srt)   (t0 t1: a preview of that span)
Floors (house_style Precedence 2): captions 86 px (>= 83), hook text 80 px (>= 78), digits, correct brand names."""
import json, os, re, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
k = sys.argv[1]; PREV = len(sys.argv) > 3; T0, T1 = (float(sys.argv[2]), float(sys.argv[3])) if PREV else (0, 1e9)
W, H, OW, OH, FPS = 720, 1280, 1080, 1920, 30
FD = "../../fonts"; LF = "build/fonts"
P = {"vid1": dict(code="DECWK2-VID1-ES", cap="karaoke", cap_y=1480, cap_size=58, band=(880, 1090)),
     "vid2": dict(code="DECWK2-VID2-ES", cap="title", cap_y=1508, cap_size=60, band=(865, 1125))}[k]
RED, BLACK, YEL = (226, 0, 26), (17, 17, 17), (255, 229, 0)
def cond(size, w=750):
    """the original's banner/pill face: Inter Tight Bold (matched letter by letter against the hook, 2026-12-21)"""
    f = ImageFont.truetype(f"{LF}/InterTight.ttf", size)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
F_KAR = ImageFont.truetype(f"{LF}/Poppins-BoldItalic.ttf", P["cap_size"])
F_TIT = ImageFont.truetype(f"{FD}/Montserrat-600.ttf", P["cap_size"])
# ---------- words on the Spanish timeline ----------
es = json.load(open(f"{k}/build/es.json"))["lines"]; vo = json.load(open(f"{k}/build/vo/vo.json")); TL = json.load(open(f"{k}/build/timeline.json"))
words = []
for r in TL:
    for w in vo[r["id"]]["words"]:
        words.append({"w": w["w"], "s": r["start"] + w["s"] / r["tempo"], "e": r["start"] + w["e"] / r["tempo"], "sid": r["id"], "end": False})
    words[-1]["end"] = True
# captions copy the original's brand spellings (user 2026-12-21 "Copy the original"): H0ka(s), Br00ks Gh0st, N*w B*lance, H0ka B0ndi,
# 0nCl0ud (one word, as the original writes it)
SPELL = {"hoka": "H0ka", "hokas": "H0kas", "brooks": "Br00ks", "ghost": "Gh0st", "new": None, "balance": "B*lance", "bondi": "B0ndi"}
def respell(ws):
    out = []
    for i, w in enumerate(ws):
        core = re.sub(r"^[¿¡\"“(]+|[.,:;!?\"”)…]+$", "", w["w"]); pre, post = w["w"].split(core)[0] if core else "", w["w"][len(w["w"].split(core)[0]) + len(core):] if core else ""
        lo = core.lower()
        if lo == "cloud" and out and re.sub(r"[^a-z]", "", out[-1]["w"].lower()) == "on":
            out[-1] = dict(out[-1], w=out[-1]["w"][:len(out[-1]["w"]) - 2] + "0nCl0ud" + post, e=w["e"], end=w["end"]); continue
        if lo == "new" and i + 1 < len(ws) and ws[i + 1]["w"].lower().startswith("balance"): out.append(dict(w, w=pre + "N*w" + post)); continue
        if lo in SPELL and SPELL[lo]: out.append(dict(w, w=pre + SPELL[lo] + post)); continue
        out.append(w)
    return out
words = respell(words)
def respell_text(t):
    for a, b in ((r"\bOn Cloud\b", "0nCl0ud"), (r"\bNew Balance\b", "N*w B*lance"), (r"\bHokas\b", "H0kas"), (r"\bHoka\b", "H0ka"),
                 (r"\bBrooks\b", "Br00ks"), (r"\bGhost\b", "Gh0st"), (r"\bBondi\b", "B0ndi")): t = re.sub(a, b, t)
    return t
STRIP = lambda t: re.sub(r"^[¿¡\"“(]+|[.,:;!?\"”)…]+$", "", t)
def title(t):
    if re.match(r"[0-9]", t): return t            # 0nCl0ud stays as the original writes it
    return re.sub(r"[A-Za-zÁÉÍÓÚÑáéíóúñü]", lambda m: m.group(0).upper(), t, count=1)
def fits_title(ws):
    lines = wrap2([title(STRIP(x["w"])) for x in ws])
    return lines is not None
def textw(font, s): return font.getbbox(s)[2] - font.getbbox(s)[0]
def wrap2(ws, maxw=860):
    """two lines max, first line the longer one where possible (the original's look)"""
    if textw(F_TIT, " ".join(ws)) <= maxw: return [" ".join(ws)]
    for i in range(len(ws) - 1, 0, -1):
        a, b = " ".join(ws[:i]), " ".join(ws[i:])
        if textw(F_TIT, a) <= maxw and textw(F_TIT, b) <= maxw: return [a, b]
    return None
chunks = []
if P["cap"] == "karaoke":
    cur = []
    for w in words:
        cur.append(w)
        ch = " ".join(STRIP(x["w"]) for x in cur)
        if w["end"] or len(cur) == 2 or (len(cur) == 1 and len(STRIP(w["w"])) > 9) or re.search(r"[,:;.?!]$", w["w"]):
            if len(cur) == 2 and textw(F_KAR, ch) > 860: chunks.append(cur[:1]); cur = cur[1:]; continue
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
else:
    cur = []
    for i, w in enumerate(words):
        if cur and (not fits_title(cur + [w]) or len(cur) >= 7 or w["s"] - cur[-1]["e"] > 0.45): chunks.append(cur); cur = []
        cur.append(w)
        if w["end"] or re.search(r"[.?!]$", w["w"]) or re.search(r"[,:;]$", w["w"]) and len(cur) >= 3: chunks.append(cur); cur = []
    if cur: chunks.append(cur)
CH = []
for i, c in enumerate(chunks):
    t0 = c[0]["s"] - 0.03; nxt = chunks[i + 1][0]["s"] - 0.03 if i + 1 < len(chunks) else 1e9
    t1 = nxt if nxt - c[-1]["e"] < 0.6 else c[-1]["e"] + 0.3
    CH.append({"t0": t0, "t1": t1, "words": c})
# ---------- SRT ----------
def ts(t): h, r = divmod(t, 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)):03d}"[:12]
os.makedirs(f"{k}/out", exist_ok=True)
with open(f"{k}/out/{P['code']}.srt", "w") as f:
    for i, r in enumerate(TL):
        nxt = TL[i + 1]["start"] if i + 1 < len(TL) else r["start"] + r["dur"] + 0.5
        f.write(f"{i + 1}\n{ts(r['start'])} --> {ts(min(nxt, r['start'] + r['dur'] + 0.4))}\n{respell_text(es[r['id']])}\n\n")
# ---------- overlay drawing ----------
def shadowed(layer, blur=6, off=(0, 4), alpha=150):
    a = layer.split()[3]; sh = Image.new("RGBA", layer.size, (0, 0, 0, 0)); sh.putalpha(a.point(lambda v: min(alpha, v)))
    sh = sh.filter(ImageFilter.GaussianBlur(blur)); out = Image.new("RGBA", layer.size, (0, 0, 0, 0)); out.alpha_composite(sh, off); out.alpha_composite(layer); return out
CACHE = {}
def cap_layer(ci, act):
    key = ("c", ci, act)
    if key in CACHE: return CACHE[key]
    c = CH[ci]; L = Image.new("RGBA", (OW, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    if P["cap"] == "karaoke":
        toks = [STRIP(x["w"]) for x in c["words"]]; sp = textw(F_KAR, " ")
        tw = sum(textw(F_KAR, t) for t in toks) + sp * (len(toks) - 1); x = (OW - tw) / 2; y = 160 - P["cap_size"] * 0.62
        for j, t in enumerate(toks):
            d.text((x, y), t, font=F_KAR, fill=YEL if j == act else (255, 255, 255), stroke_width=3, stroke_fill=BLACK); x += textw(F_KAR, t) + sp
    else:
        lines = wrap2([title(STRIP(x["w"])) for x in c["words"]]) or [" ".join(title(STRIP(x["w"])) for x in c["words"])]
        lh = int(P["cap_size"] * 1.0); y = 160 - lh * len(lines) / 2
        for ln in lines:
            d.text(((OW - textw(F_TIT, ln)) / 2, y), ln, font=F_TIT, fill=(255, 255, 255), stroke_width=3, stroke_fill=BLACK); y += lh
    L = shadowed(L); CACHE[key] = (L, P["cap_y"] - 160); return CACHE[key]
def box_stack(lines, size, top, cover=None, minw=0, pad=(22, 10), radius=10, font_w=760):
    """stepped white boxes, one per line; each run of [text, colour] parts; boxes widened/padded to cover the English graphic
    (cover = x0,y0,x1,y1 at 1080) so no English shows around the Spanish"""
    f = cond(size, font_w); asc = f.getbbox("ÁHgy")[1]; lh = f.getbbox("ÁHgy")[3] - asc
    rows = []
    for parts in lines:
        tw = sum(textw(f, t) for t, _ in parts); rows.append(tw)
    bh = int(lh + 2 * pad[1]); tot = bh * len(lines)
    if cover and tot < cover[3] - cover[1]: bh = int((cover[3] - cover[1] + len(lines) - 1) // len(lines)); tot = bh * len(lines)
    L = Image.new("RGBA", (OW, tot + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for i, (parts, tw) in enumerate(zip(lines, rows)):
        bw = max(tw + 2 * pad[0], minw); x0 = (OW - bw) / 2; y0 = i * bh
        if cover and (top + y0 < cover[3] and top + y0 + bh > cover[1]):
            x0 = min(x0, cover[0] - 6); bw = max(x0 + bw, cover[2] + 6) - x0
        d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=radius, fill=(255, 255, 255, 255))
        x = (OW - tw) / 2; ty = y0 + (bh - lh) / 2 - asc
        for t, col in parts: d.text((x, ty), t, font=f, fill=col); x += textw(f, t)
    return L
def parts(s, red):
    """split s into [(text, colour)] with the substrings in red coloured red"""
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
    """Spanish lines drawn exactly like the original's (user 2026-12-21: "EXACTLY the same"): the font size is the original's, found by
    fitting its widest English line to that line's measured ink width; each Spanish line sits in its own white box with the English
    line's height and vertical place, hugging the text with the original's side padding; a box is never narrower than the English
    box under it (so no English shows). eng: English line boxes at 720 px; sp: per line [(text, colour)]."""
    TRK = -0.035                     # the original's tight letter spacing, as a share of the size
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
    return L, top, size
GFX = []   # (f0, f1, layer, y)
SIZES = {}
if k == "vid1":
    hb = GB["hook"][0]
    L, top, SIZES["hook"] = like_orig([[43, 204, 677, 261], [134, 261, 589, 318]],
        [parts("DE PIE TODO EL DÍA EN CUERPO", ["CUERPO"]), parts("GRANDE, DOLOR A LAS 5", ["GRANDE,"])], "STANDING ALL DAY IN A BIGGER", 597)
    GFX.append((hb["f0"], hb["f1"], L, top))
    st = GB["sticker"][0]
    L, top, SIZES["sticker"] = like_orig([[48, 184, 672, 249], [221, 249, 492, 300]],
        [parts("60% MENOS · REEMBOLSO 30 DÍAS", ["60% MENOS"]), parts("GARANTIZADO", [])], "60% OFF · 30-DAY MONEY-BACK", 586)
    GFX.append((st["f0"], st["f1"], L, top))
    # the original's own look-alike spellings (user 2026-12-21 "Copy the original"; read off the original's pills at full size)
    PILLS = [("#5 · ", "N*w B*lance · ", "3.8/10"), ("#4 · ", "Br00ks Gh0st · ", "4.6/10"), ("#3 · ", "0nCl0ud · ", "5.9/10"),
             ("#2 · ", "H0ka B0ndi · ", "6.7/10"), ("#1 · ", "ComfortWear · ", "9.1/10")]
    pills = [p for p in GB["pill"] if p["mid_boxes"][0][0] > 50]
    for p, (a, b, c) in zip(pills, PILLS):
        mbs = p["mid_boxes"]; mb = [min(x[0] for x in mbs), min(x[1] for x in mbs), max(x[2] for x in mbs), max(x[3] for x in mbs)]
        L, top, SIZES["pill"] = like_orig([[mb[0] - 2, mb[1] - 2, mb[2] + 2, mb[3] + 3]], [[(a, RED), (b, BLACK), (c, RED)]], "#5 · N*w B*lance · 3.8/10", 482, radius=14)
        GFX.append((p["f0"], p["f1"], L, top))
else:
    hb = GB["hook"][0]
    L, top, SIZES["hook"] = like_orig([[90, 195, 665, 241], [84, 241, 665, 288], [103, 288, 637, 334]],
        [parts("MUJER DE MAYOR PESO", ["MUJER DE MAYOR PESO"]), parts("DE PIE TODO EL DÍA,", ["DE PIE TODO EL DÍA,"]), parts("CON TENIS PARA ALGUIEN MÁS", [])], "FEET ALL DAY, IN SNEAKERS", 559)
    GFX.append((hb["f0"], hb["f1"], L, top))
    for st in GB["sticker"]:
        L, top, SIZES["sticker"] = like_orig([[39, 198, 674, 259], [234, 259, 486, 298]],
            [parts("60% MENOS · REEMBOLSO 30 DÍAS", ["REEMBOLSO 30 DÍAS"]), parts("GARANTIZADO", [])], "60% OFF · 30-DAY MONEY-BACK", 586)
        GFX.append((st["f0"], st["f1"], L, top))
print("graphic text sizes (px at 1080):", SIZES)
def comp(img, L, y):
    a = np.asarray(L, np.float32); h = a.shape[0]; y0, y1 = max(0, y), min(OH, y + h); a = a[y0 - y:y1 - y]
    al = a[..., 3:4] / 255.0; img[y0:y1] = (img[y0:y1] * (1 - al) + a[..., :3] * al).astype(np.uint8)
# ---------- picture sources ----------
Y0, Y1 = P["band"]
STILLS = [float(x) for x in os.environ.get("STILLS", "").split(",") if x]
if os.path.exists(f"{k}/build/clean_band.npy"): O = np.load(f"{k}/build/clean_band.npy", mmap_mode="r"); M = np.load(f"{k}/build/clean_mask.npy", mmap_mode="r")
else: O = None; M = None; print("WARNING: no clean plate yet (English captions left under the Spanish)")
LIP = {}
if k == "vid1":
    for a, b in json.load(open("vid1/build/doc_shots.json")):
        fp = f"vid1/build/lip/D{a:05d}_lip30.mp4"
        if os.path.exists(fp): LIP[(a, b)] = fp
        else: print("WARNING no lip-sync for shot", a, b, "(English mouth kept)")
lipcap = None; lipkey = None
def lip_frame(i):
    global lipcap, lipkey
    for (a, b), fp in LIP.items():
        if a <= i <= b:
            if lipkey != (a, b): lipcap = cv2.VideoCapture(fp); lipkey = (a, b); lipcap.set(cv2.CAP_PROP_POS_FRAMES, i - a)
            ok, fr = lipcap.read()
            if not ok: return None
            fr = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)
            if fr.shape[:2] != (H, W): fr = cv2.resize(fr, (W, H), interpolation=cv2.INTER_AREA)
            return fr
    return None
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{k}/reference/ORIGINAL_EN.mp4"], capture_output=True, text=True).stdout)
f0 = int(T0 * FPS); f1 = min(int(min(T1, dur) * FPS), O.shape[0] if O is not None else 10 ** 9)
out = f"{k}/out/{P['code']}_1080.mp4" if not PREV else f"{k}/build/prev_{T0:g}_{T1:g}.mp4"
src = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"{k}/reference/ORIGINAL_EN.mp4", "-vf", f"select='between(n\\,{f0}\\,{f1 - 1})'", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                        "-ss", f"{f0 / FPS:.4f}", "-t", f"{(f1 - f0) / FPS:.4f}", "-i", f"{k}/build/mix.wav", "-map", "0:v", "-map", "1:a",
                        "-c:v", "libx264", "-preset", "slow" if not PREV else "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-profile:v", "high",
                        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
ci = 0; used_lip = 0
for i in range(f0, f1):
    b = src.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    fr = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
    lf = lip_frame(i) if LIP else None
    if lf is not None: fr = lf.copy(); used_lip += 1
    if M is not None:
        m = M[i] > 0
        if m.any():
            band = fr[Y0:Y1]; band[m] = O[i][m]
            # ring just outside the letter mask: thin pale/dark contour left of the English outline -> small Telea fill
            mu = m.astype(np.uint8); ring = (cv2.dilate(mu, np.ones((9, 9), np.uint8)) > 0) & ~m
            res = np.abs(band.astype(np.int16) - cv2.medianBlur(np.ascontiguousarray(band), 7).astype(np.int16)).max(2) > 16
            # inside the mask: anything still standing out from its neighbourhood (letters borrowed from another frame)
            res2 = np.abs(band.astype(np.int16) - cv2.medianBlur(np.ascontiguousarray(band), 21).astype(np.int16)).max(2) > 26
            fix = ((ring & res) | (m & res2)).astype(np.uint8)
            # smooth ground (skin, walls, sky): a plain Telea fill of the whole mask cannot show, a borrowed contour can
            near = (cv2.dilate(mu, np.ones((31, 31), np.uint8)) > 0) & ~(cv2.dilate(mu, np.ones((7, 7), np.uint8)) > 0)
            g = cv2.cvtColor(np.ascontiguousarray(band), cv2.COLOR_RGB2GRAY).astype(np.float32)
            hp = np.abs(g - cv2.GaussianBlur(g, (0, 0), 3))
            if near.any() and float(np.median(hp[near])) < 1.6: fix = cv2.dilate(mu, np.ones((5, 5), np.uint8))
            if fix.any(): band[:] = cv2.inpaint(np.ascontiguousarray(band), cv2.dilate(fix, np.ones((3, 3), np.uint8)), 3, cv2.INPAINT_TELEA)
    big = cv2.resize(fr, (OW, OH), interpolation=cv2.INTER_LANCZOS4)
    bl = cv2.GaussianBlur(big, (0, 0), 1.0); big = cv2.addWeighted(big, 1.5, bl, -0.5, 0)
    t = i / FPS
    for g0, g1, L, y in GFX:
        if g0 <= i <= g1: comp(big, L, y)
    while ci < len(CH) - 1 and t >= CH[ci + 1]["t0"]: ci += 1
    c = CH[ci]
    if c["t0"] <= t < c["t1"]:
        act = max([j for j, w in enumerate(c["words"]) if w["s"] - 0.03 <= t] or [0])
        L, y = cap_layer(ci, act if P["cap"] == "karaoke" else -1); comp(big, L, y)
    if STILLS:
        if any(abs(t - x) < 0.5 / FPS for x in STILLS): cv2.imwrite(f"{k}/build/still_{t:.2f}.jpg", cv2.cvtColor(big, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
        continue
    enc.stdin.write(big.tobytes())
enc.stdin.close(); enc.wait()
print(k, "->", out, f"frames {f1 - f0}, lip-synced frames {used_lip}, captions {len(CH)}")
json.dump([{"t0": round(c["t0"], 3), "t1": round(c["t1"], 3), "text": " ".join(STRIP(w["w"]) for w in c["words"])} for c in CH], open(f"{k}/build/captions_es.json", "w"), ensure_ascii=False, indent=0)
