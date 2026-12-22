"""COM450-HO3-ES render (spanish-ads steps 5-6, 8). The original picture frame for frame at its own 1080x1920; only the voice and the
text change:
  1. the podiatrist's Spanish lip-sync (Kie) pasted over her mouth/face only (full-frame shots: the region where the lip clip
     differs from the original; circle insets: inside the circle);
  2. English captions replaced by the temporal clean plate (cleanband.py, 720-px bands, letters masked) where the letters were;
  3. graphics rebuilt in Spanish (gfx450.py): name tag, foot-animation labels, 60% sticker, end card;
  4. Spanish captions in the original's caption style (DejaVu Sans Bold 68 px, 5 px black outline, warm white, 2 lines max,
     centred where the English caption of that moment sat), only while the original shows captions;
  5. mix.wav (Spanish voice over the original music/effects stem).
    python render450.py [t0 t1]   -> ho3/out/COM450-HO3-ES_1080.mp4 + .srt  (t0 t1: preview of that span, ho3/out/preview.mp4)"""
import json, os, re, subprocess, sys, difflib, unicodedata
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__))
import gfx450
K = "ho3"; W, H, FPS = 1080, 1920, 30; N = 6470; CODE = "COM450-HO3-ES"
PREV = len(sys.argv) > 2; T0, T1 = (float(sys.argv[1]), float(sys.argv[2])) if PREV else (0, 1e9)
B = f"{K}/build"; os.makedirs(f"{K}/out", exist_ok=True)
# ---------------- Spanish words on the timeline (script tokens, timed by aligning to the Whisper words of each line) ----------------
norm = lambda x: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", x.lower()).encode("ascii", "ignore").decode())
es = json.load(open(f"{B}/es.json"))["lines"]; vo = json.load(open(f"{B}/vo/vo.json")); TL = json.load(open(f"{B}/timeline.json"))
words = []
for r in TL:
    toks = es[r["id"]].split(); ww = vo[r["id"]]["words"]
    a = [norm(t) for t in toks]; b = [norm(x["w"]) for x in ww]
    tm = [None] * len(toks)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for q in range(blk.size): tm[blk.a + q] = (ww[blk.b + q]["s"], ww[blk.b + q]["e"])
    # unmatched tokens: spread between their matched neighbours
    for i in range(len(toks)):
        if tm[i] is None:
            j0 = max([j for j in range(i) if tm[j]], default=None); j1 = min([j for j in range(i + 1, len(toks)) if tm[j]], default=None)
            s0 = tm[j0][1] if j0 is not None else 0.0; s1 = tm[j1][0] if j1 is not None else vo[r["id"]]["dur"]
            run = [j for j in range((j0 if j0 is not None else -1) + 1, j1 if j1 is not None else len(toks))]
            k = run.index(i); d = (s1 - s0) / len(run); tm[i] = (s0 + k * d, s0 + (k + 1) * d)
    for t, (s, e) in zip(toks, tm):
        words.append({"w": t, "s": r["start"] + s / r["tempo"], "e": r["start"] + e / r["tempo"], "end": False})
    words[-1]["end"] = True
F_CAP = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 68)
STROKE, PITCH, MAXW = 5, 80, 860
FILL, OUTL = (254, 253, 251), (0, 0, 0)
def show(t):
    """caption spelling: the original drops commas/colons and sentence-final periods, keeps ? ! (and Spanish ¿ ¡);
    Skechers is written sk*chers as in the original"""
    if re.search(r"ske?t?ch?ers", t, re.I): return "sk*chers" + re.sub(r"^[^,.;:!?]*", "", t).replace(",", "").replace(".", "")
    t = re.sub(r"\bHoka", "hoka", t)        # the original writes "the hoka's", "like hokas" (user 2026-12-21: copy the original's spellings)
    return re.sub(r"[,;:]+$|\.+$", "", t)
def textw(s): b = F_CAP.getbbox(s); return b[2] - b[0]
def wrap2(ws):
    if textw(" ".join(ws)) <= MAXW: return [" ".join(ws)]
    best = None
    for i in range(1, len(ws)):
        a, b = " ".join(ws[:i]), " ".join(ws[i:])
        if textw(a) <= MAXW and textw(b) <= MAXW:
            sc = abs(textw(a) - textw(b))
            if best is None or sc < best[0]: best = (sc, [a, b])
    return best[1] if best else None
chunks, cur = [], []
for w in words:
    if cur and (wrap2([show(x["w"]) for x in cur + [w]]) is None or len(cur) >= 6 or w["s"] - cur[-1]["e"] > 0.45): chunks.append(cur); cur = []
    cur.append(w)
    brand = re.search(r"hoka|brooks|ske?t?chers", w["w"], re.I)       # the original gives each rival brand its own caption
    if w["end"] or re.search(r"[.?!]$", w["w"]) or (re.search(r"[,:;]$", w["w"]) and (len(cur) >= 3 or brand)): chunks.append(cur); cur = []
if cur: chunks.append(cur)
# ---------------- where and when: the original's caption of that moment ----------------
EV = json.load(open(f"{B}/capevents.json")); EV = [e for e in EV if e["f1"] < 6170]
EV = [e for e in EV if not (340 <= e["f0"] <= 400 and e["box"][1] < 900)]
shown = np.zeros(N + 10, bool)
for e in EV: shown[max(0, e["f0"] - 6):e["f1"] + 7] = True
for a, b in ((586, 682), (5650, 5731), (6170, N + 9)): shown[a:b + 1] = False
SH = json.load(open(f"{B}/shots.json"))
def shot_of(f): return next((s for s in SH if s["f0"] <= f <= s["f1"]), None)
def place(f):
    if 3150 <= f <= 3246: return 1310          # foot-animation shot: OCR unions the callout label with the caption; the caption sits at y 1310
    act = [e for e in EV if e["f0"] - 3 <= f <= e["f1"] + 3]
    if act: return min(act, key=lambda e: abs((e["f0"] + e["f1"]) / 2 - f))["cy"]
    s = shot_of(f); cand = [e for e in EV if s and s["f0"] <= e["f1"] and e["f0"] <= s["f1"]] or EV
    return min(cand, key=lambda e: min(abs(e["f0"] - f), abs(e["f1"] - f)))["cy"]
CH = []
for i, c in enumerate(chunks):
    t0 = c[0]["s"] - 0.03; nxt = chunks[i + 1][0]["s"] - 0.03 if i + 1 < len(chunks) else 1e9
    t1 = nxt if nxt - c[-1]["e"] < 0.6 else c[-1]["e"] + 0.3
    f0, f1 = int(round(t0 * FPS)), int(round(t1 * FPS)) - 1
    lines = wrap2([show(x["w"]) for x in c]) or [" ".join(show(x["w"]) for x in c)]
    CH.append({"f0": f0, "f1": f1, "lines": lines, "cy": place((f0 + f1) // 2), "text": " ".join(x["w"] for x in c)})
cap_at = {}
for k, c in enumerate(CH):
    for f in range(max(0, c["f0"]), min(N, c["f1"] + 1)):
        if shown[f]: cap_at[f] = k
json.dump(CH, open(f"{B}/es_captions.json", "w"), ensure_ascii=False, indent=0)
# ---------------- SRT (one cue per voice line) ----------------
def ts(t): h, r = divmod(t, 3600); m, s = divmod(r, 60); ms = int(round((s % 1) * 1000)); return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{min(ms, 999):03d}"
with open(f"{K}/out/{CODE}.srt", "w") as f:
    for i, r in enumerate(TL):
        nxt = TL[i + 1]["start"] if i + 1 < len(TL) else r["start"] + r["dur"] + 0.5
        f.write(f"{i + 1}\n{ts(r['start'])} --> {ts(min(nxt, r['start'] + r['dur'] + 0.4))}\n{re.sub(r'(?i)ske?t?chers', 'sk*chers', re.sub(r'Hoka', 'hoka', es[r['id']]))}\n\n")
# ---------------- caption drawing ----------------
CACHE = {}
def cap_layer(k):
    if k in CACHE: return CACHE[k]
    c = CH[k]; n = len(c["lines"]); hh = PITCH * n + 60
    L = Image.new("RGBA", (W, hh), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    asc, dsc = F_CAP.getbbox("x")[1], F_CAP.getbbox("x")[3]
    for j, ln in enumerate(c["lines"]):
        xc = (W - textw(ln)) / 2 - F_CAP.getbbox(ln)[0]
        ymid = 30 + PITCH * j + PITCH / 2                                   # x-height centred on the line's middle
        d.text((xc, ymid - (asc + dsc) / 2), ln, font=F_CAP, fill=FILL, stroke_width=STROKE, stroke_fill=OUTL)
    A = np.array(L).astype(np.float32); CACHE[k] = (A, hh); return CACHE[k]
def comp(img, A, y):
    y0, y1 = max(0, y), min(H, y + A.shape[0]); a = A[y0 - y:y1 - y, :, 3:4] / 255.0
    img[y0:y1] = img[y0:y1] * (1 - a) + A[y0 - y:y1 - y, :, 2::-1] * a
# ---------------- clean plate bands (720 px) ----------------
BANDS = []
for b in json.load(open(f"{B}/capbands.json")):
    name = b[0]; p = f"{B}/clean_band_{name}.npy"
    if not os.path.exists(p): print("missing band", name); continue
    j = json.load(open(f"{B}/clean_band_{name}.json"))
    if j["letter_pixels"] == 0: continue
    BANDS.append(dict(name=name, y0=j["y0"], y1=j["y1"], f0=j["f0"], f1=j["f1"], O=np.load(p, mmap_mode="r"), M=np.load(f"{B}/clean_mask_{name}.npy", mmap_mode="r")))
def clean(img, f):
    for b in BANDS:
        if not (b["f0"] <= f < b["f1"]): continue
        m = b["M"][f - b["f0"]]
        if not m.any(): continue
        Y0, Y1 = int(b["y0"] * 1.5), int(b["y1"] * 1.5)
        o = cv2.resize(cv2.cvtColor(np.ascontiguousarray(b["O"][f - b["f0"]]), cv2.COLOR_RGB2BGR), (W, Y1 - Y0), interpolation=cv2.INTER_CUBIC)
        mm = cv2.resize((m > 0).astype(np.float32), (W, Y1 - Y0), interpolation=cv2.INTER_LINEAR)
        mm = cv2.GaussianBlur(cv2.dilate(mm, np.ones((3, 3), np.uint8)), (0, 0), 1.2)[..., None]
        img[Y0:Y1] = img[Y0:Y1] * (1 - mm) + o.astype(np.float32) * mm
# ---------------- lip-sync ----------------
JOBS = json.load(open(f"{B}/lip_jobs.json")); LIP = {}
FACE = json.load(open(f"{B}/lip/faceboxes.json"))
GLITCH = {"D00593": (271,), "D01825": (106, 192), "D02636": (56,)}
def lip_mask(j):
    """full-frame shot: where the lip clip really differs from the original (mouth, jaw), grown and feathered"""
    cp = f"{B}/lip/{j['id']}_mask.png"
    if os.path.exists(cp): return cv2.imread(cp, 0).astype(np.float32) / 255.0
    c1 = cv2.VideoCapture(f"{B}/lip/{j['id']}_lip30.mp4"); c0 = cv2.VideoCapture(f"{K}/reference/ORIGINAL_EN.mp4"); c0.set(cv2.CAP_PROP_POS_FRAMES, j["f0"])
    acc = np.zeros((H // 4, W // 4), np.float32)
    for _ in range(j["f1"] - j["f0"] + 1):
        ok1, a = c1.read(); ok0, b = c0.read()
        if not (ok1 and ok0): break
        d = np.abs(cv2.resize(a, (W // 4, H // 4)).astype(np.float32) - cv2.resize(b, (W // 4, H // 4)).astype(np.float32)).mean(2)
        acc = np.maximum(acc, cv2.GaussianBlur(d, (0, 0), 2))
    m = (acc > 10).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    keep = np.zeros_like(m)
    if n > 1:
        k = 1 + int(np.argmax(st[1:, 4])); x, y, w, h, _ = st[k]
        cv2.ellipse(keep, (int(x + w / 2), int(y + h / 2)), (int(w / 2 + 10), int(h / 2 + 12)), 0, 0, 360, 1, -1)
    mk = cv2.GaussianBlur(cv2.resize(keep.astype(np.float32), (W, H)), (0, 0), 14)
    cv2.imwrite(cp, (np.clip(mk, 0, 1) * 255).astype(np.uint8)); return mk
def lip_frame(f):
    for j in JOBS:
        if j["f0"] <= f <= j["f1"]:
            if j["id"] not in LIP:
                LIP[j["id"]] = dict(cap=cv2.VideoCapture(f"{B}/lip/{j['id']}_lip30.mp4"), next=j["f0"], j=j,
                                    mask=None)
            L = LIP[j["id"]]
            while L["next"] <= f:
                ok, fr = L["cap"].read(); k = L["next"] - j["f0"]
                # single-frame jumps in the lip clip that the original does not have (jumpscan.py vs the original): hold the frame before
                if not ok or k in GLITCH.get(j["id"], ()): fr = L.get("cur")
                L["cur"] = fr; L["next"] += 1
            return L
    return None
def paste_lip(img, f):
    L = lip_frame(f)
    if L is None or L.get("cur") is None: return
    j = L["j"]; fr = L["cur"].astype(np.float32)
    if j["crop"]:
        cx, cy, r = j["crop"]; s = fr.shape[0]; x0, y0 = cx - s // 2, cy - s // 2
        yy, xx = np.mgrid[0:s, 0:s]; m = np.clip((r - 6 - np.hypot(xx - s / 2, yy - s / 2)) / 3, 0, 1)[..., None]
        img[y0:y0 + s, x0:x0 + s] = img[y0:y0 + s, x0:x0 + s] * (1 - m) + fr * m
    else:
        # face only: feathered ellipse around this frame's face box (faceboxes.py), so nothing else of the lip clip is used
        b = FACE.get(j["id"], {}).get(str(f))
        if b is None: return
        x0, y0, x1, y1 = b; w, h = x1 - x0, y1 - y0; cx, cy = (x0 + x1) / 2, y0 + h * 0.58
        X0, Y0, X1, Y1 = max(0, int(cx - w)), max(0, int(cy - h * 1.2)), min(W, int(cx + w)), min(H, int(cy + h * 1.2))
        m = np.zeros((Y1 - Y0, X1 - X0), np.float32)
        cv2.ellipse(m, (int(cx - X0), int(cy - Y0)), (int(w * 0.62), int(h * 0.78)), 0, 0, 360, 1.0, -1)
        m = cv2.GaussianBlur(m, (0, 0), max(3, w * 0.05))[..., None]
        img[Y0:Y1, X0:X1] = img[Y0:Y1, X0:X1] * (1 - m) + fr[Y0:Y1, X0:X1] * m
# ---------------- main loop ----------------
ec, st, lt, fl = gfx450.load()
fa, fb = int(T0 * FPS), min(N, int(T1 * FPS) + 1)
out = f"{K}/out/preview.mp4" if PREV else f"{K}/out/{CODE}_1080.mp4"
src = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"{K}/reference/ORIGINAL_EN.mp4", "-vf", f"select='between(n\\,{fa}\\,{fb - 1})'", "-vsync", "0",
                        "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-ss", f"{fa / FPS:.4f}", "-t", f"{(fb - fa) / FPS:.4f}", "-i", f"{B}/mix.wav",
                        "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
for f in range(fa, fb):
    raw = src.stdout.read(W * H * 3)
    if len(raw) < W * H * 3: break
    orig = np.frombuffer(raw, np.uint8).reshape(H, W, 3); img = orig.astype(np.float32)
    paste_lip(img, f)
    clean(img, f)
    fr8 = np.clip(img, 0, 255).astype(np.uint8)
    if 593 <= f <= 682: fr8 = lt.apply(fr8, f, orig)
    if 3150 <= f <= 3246: fr8 = fl.apply(fr8, f)
    if 5650 <= f <= 5731: fr8 = np.clip(st.apply(fr8, f), 0, 255).astype(np.uint8)
    if f >= 6170: fr8 = np.clip(ec.apply(fr8, f), 0, 255).astype(np.uint8)
    if f in cap_at:
        # the caption sits where the original's caption of this very frame sits (it moves with the original across cuts)
        img = fr8.astype(np.float32); A, hh = cap_layer(cap_at[f]); comp(img, A, int(place(f) - hh / 2)); fr8 = np.clip(img, 0, 255).astype(np.uint8)
    enc.stdin.write(fr8.tobytes())
    if f % 300 == 0: print("frame", f, flush=True)
enc.stdin.close(); enc.wait(); print("done", out)
