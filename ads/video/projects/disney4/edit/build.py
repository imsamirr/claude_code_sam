"""DISNEY4 builder. The source ad's own voice track drives the timeline (edit/timeline.py); every row of edit/edl.py is one source shot,
cut hard to the next, drawn from the caption-free library original (build/align.json) or from the source frames (old caption cropped out or painted over).
    python edit/build.py plan              -> printed shot table
    python edit/build.py render [a b]      -> build/video.mp4 (+ build/master_preview.mp4 with audio); optional output time range for a test
House style (COM451 study): hard cuts, outlined white captions that move off the subject, presenter cut-out + headline box in the hook, marks on footage, one accent per section change, end card held through the close."""
import json, os, subprocess, sys, math
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(__file__)); import edl as E, text as TX, timeline as TL
FPS, W, H = 30, 1080, 1920
ALIGN = json.load(open("build/align.json")) if os.path.exists("build/align.json") else {}
WORDS = json.load(open(TL.WORDS_F))
HK = json.load(open("edit/hooks.json")).get(TL.HOOK)
HEADLINE = (HK["headline"], HK["red"]) if HK else E.HEADLINE
HOOK_END = TL.HD - 0.007; CARD_T0 = E.CARD_T0 + TL.SHIFT; TAG = f"_{TL.HOOK}" if TL.HOOK else ""

class Reader:
    """sequential frame reader with a small seek tolerance"""
    def __init__(self, path, fps=None): self.path = path; self.c = cv2.VideoCapture(path); self.k = -1; self.last = None
    def get(self, k):
        k = max(0, int(k))
        if k <= self.k and self.last is not None and k == self.k: return self.last
        if k < self.k or k > self.k + 40: self.c.set(cv2.CAP_PROP_POS_FRAMES, k); self.k = k - 1
        while self.k < k:
            ok, f = self.c.read()
            if not ok: break
            self.last = f; self.k += 1
        return self.last
_R = {}
def rd(path):
    if path not in _R: _R[path] = Reader(path)
    return _R[path]
SRC = "reference/SOURCE.mp4"
def src_frame(fs): return rd(SRC).get(fs)

def fit(im, z=1.0, ax=0.5, ay=0.5):
    """scale-crop any frame to 1080x1920, optional extra zoom anchored at (ax, ay) in 0..1"""
    if im is None: return np.full((H, W, 3), 128, np.uint8)
    h, w = im.shape[:2]; s = max(W / w, H / h) * z; nw, nh = int(math.ceil(w * s)), int(math.ceil(h * s))
    im = cv2.resize(im, (nw, nh), interpolation=cv2.INTER_LANCZOS4 if s > 1 else cv2.INTER_AREA)
    x0 = int(round((nw - W) * ax)); y0 = int(round((nh - H) * ay)); return im[y0:y0 + H, x0:x0 + W].copy()

def cap_box_mask(sf):
    """mask (720x1280) of the source's white caption box (and its text) in the band 73-88 % of the height"""
    y0, y1 = int(1280 * .73), int(1280 * .885); band = sf[y0:y1]; g = band.min(2)
    white = (g > 228).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(white, 8); m = np.zeros((1280, 720), np.uint8)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if w > 110 and 26 < h < 130 and a > 0.55 * w * h: m[y0 + y - 6:y0 + y + h + 6, max(0, x - 6):x + w + 6] = 255
    return m
def paint_out(sf, top=False):
    m = cap_box_mask(sf)
    if top: m[int(1280 * .745):int(1280 * .865), 90:640] = 255          # hook shot: the whole caption band (the box animates between captions); the presenter cut-out covers most of it
    if not m.any(): return sf
    return cv2.inpaint(sf, m, 5, cv2.INPAINT_TELEA)

def lib_frame(n, fs):
    a = ALIGN[str(n)]; k = a["ka"] + (fs - a["fa"]) * a["speed"]; k = min(max(0, k), a["nlib"] - 1)
    f = rd(a["cut"]).get(int(round(k)))
    Ta = np.float32(a["Ta"]); Tb = np.float32(a["Tb"]) if a.get("Tb") else Ta
    if a.get("lock"): Tb = Ta
    u = 0 if a.get("fb", a["fa"]) == a["fa"] else np.clip((fs - a["fa"]) / max(1, a["fb"] - a["fa"]), 0, 1)
    T = (Ta * (1 - u) + Tb * u) * 1.5                                       # source 720x1280 -> 1080x1920
    return cv2.warpAffine(f, T, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)

class Pip:
    """keyed avatar (green screen clip), scaled so the 1080x1920 avatar frame is PW x PH"""
    def __init__(self, name, pw, ph): self.r = rd(f"gen/doc/{name}.mp4"); self.pw, self.ph = pw, ph
    def frame(self, k):
        f = self.r.get(k)
        if f is None: return None
        f = cv2.resize(f, (self.pw, self.ph), interpolation=cv2.INTER_AREA).astype(np.float32)
        b, g, r = f[..., 0], f[..., 1], f[..., 2]; d = g - np.maximum(r, b)
        a = 1 - np.clip((d - 18) / 38, 0, 1); a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)), (0, 0), 1.0)
        f[..., 1] = np.minimum(g, np.maximum(r, b) + 6); return np.dstack([f, a * 255])
def blit_bgr(fr, ov, x, y, alpha=1.0): TX.blit(fr, ov, x, y, alpha)
def rgba2bgra(o): return o[..., [2, 1, 0, 3]]

# ---------------- plan ----------------
def plan():
    rows = []
    for r in E.ROWS:
        s0, s1, kind = r[0], r[1], r[2]; o = r[3] if len(r) > 3 else {}
        t0, t1 = round(TL.src2out(s0) * FPS) / FPS, round(TL.src2out(s1) * FPS) / FPS      # cuts on the frame grid
        if rows: t0 = rows[-1]["t1"]                                     # rows butt together even when a row skips its first source frame
        if t1 - t0 < 0.02: continue
        rows.append({"s0": s0, "s1": s1, "t0": round(t0, 5), "t1": round(t1, 5), "kind": kind, "o": o})
    rows[-1]["t1"] = round(TL.OUT_END, 3)
    return rows
def captions():
    """2-5 words per caption, break at punctuation; times from the word track"""
    caps = []; toks = []
    for w in WORDS:                                                   # glue "20" + ",000", "60" + "%", "plus" + "-size"
        if toks and (w["w"][0] in ",%-" or toks[-1]["w"].endswith("-")): toks[-1] = {"w": toks[-1]["w"] + w["w"], "s": toks[-1]["s"], "e": w["e"]}
        else: toks.append(dict(w))
    phrases = []; cur = []
    for w in toks:
        if cur and w["s"] - cur[-1]["e"] > 0.32: phrases.append(cur); cur = []
        cur.append(w)
        if w["w"][-1] in ".?!,": phrases.append(cur); cur = []
    if cur: phrases.append(cur)
    merged = []
    for p in phrases:                                                 # a one-word phrase joins its neighbour when they touch
        if merged and (len(p) == 1 or len(merged[-1]) == 1) and p[0]["s"] - merged[-1][-1]["e"] < 0.32 and len(merged[-1]) + len(p) <= 5 and merged[-1][-1]["w"][-1] not in ".?!": merged[-1] = merged[-1] + p
        else: merged.append(p)
    for p in merged:
        n = max(1, math.ceil(len(p) / 5)); size = len(p) / n
        for i in range(n):
            ch = p[int(round(i * size)):int(round((i + 1) * size))]
            if ch: caps.append({"t0": ch[0]["s"], "t1": ch[-1]["e"], "words": [w["w"] for w in ch]})
    for a, b in zip(caps, caps[1:]): a["t1"] = min(max(a["t1"] + 0.25, a["t1"]), b["t0"]) if b["t0"] - a["t1"] < 0.6 else a["t1"] + 0.25
    for c in caps:
        txt = " ".join(c["words"]).lower().replace(" %", "%").replace(" ,", ",").replace("- ", "-").replace(" -", "-")
        for a, b in E.CAP_FIX.items(): txt = txt.replace(a, b)
        ws = txt.split(" ")
        if len(txt) > 17 and len(ws) >= 3:
            best = min(range(1, len(ws)), key=lambda k: abs(len(" ".join(ws[:k])) - len(" ".join(ws[k:])))); c["lines"] = [" ".join(ws[:best]), " ".join(ws[best:])]
        else: c["lines"] = [txt]
    return caps

# ---------------- render ----------------
def render(a=None, b=None, step=1, sheet=None):
    rows = plan(); caps = captions(); N = int(round(TL.OUT_END * FPS)); k0 = int((a or 0) * FPS); k1 = min(N, int(b * FPS)) if b else N
    out = f"build/video{TAG}.mp4" if a is None else "build/test.mp4"; tiles = []
    ff = None if sheet else subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    head = rgba2bgra(TX.headline(*HEADLINE)[0]); head_y = TX.headline(*HEADLINE)[2]
    pip = Pip("D_hook" + TAG, *E.PIP_SIZE); pips = {}
    stick = rgba2bgra(TX.sticker(*E.STICKER)); rib = rgba2bgra(TX.ribbon(E.RIBBON)); ec = TX.endcard(E.END_CARD["headline"], E.END_CARD["bar"], E.END_CARD["badges"]); ecard = rgba2bgra(ec[0]); arrow = rgba2bgra(TX.arrow_down())
    xm = rgba2bgra(TX.xmark()); tk = rgba2bgra(TX.tick()); ar_s = rgba2bgra(TX.arrow_down(0.8))
    ri = 0; frozen = None
    for k in range(k0, k1, step):
        t = k / FPS
        while ri < len(rows) - 1 and t >= rows[ri]["t1"] - 1e-4: ri += 1
        r = rows[ri]; o = r["o"]; kind = r["kind"]; st = TL.out2src(t); fs = int(round(st * 30)); fs = min(fs, 4092); rel = t - r["t0"]
        if kind == "lib": fr = lib_frame(o["n"], fs)
        elif kind == "src":
            fs = max(int(math.ceil(r["s0"] * 30 - 0.02)), min(fs, int(math.ceil(r["s1"] * 30 - 0.02)) - 1))     # never a frame of the neighbouring shot
            sf = src_frame(fs)
            if o.get("paint"): sf = paint_out(sf, top=t < HOOK_END)
            if o.get("flat"):                                                 # flat-colour animation: refill the caption band from the row's own background
                sf = sf.copy(); y0, y1 = int(1280 * .74), int(1280 * .88); sf[y0:y1, 40:680] = sf[y0:y1, 12:13]
            fr = fit(sf, o.get("z", 1.0), o.get("ax", 0.5), o.get("ay", 0.0))
        elif kind == "doc":
            dk = int(round((t - o["d0"] - TL.SHIFT) * FPS)); z = o.get("z", 1.0)
            fr = fit(rd(f"gen/doc/{o['name']}.mp4").get(dk), z, 0.5, o.get("ay", 0.3))
        elif kind == "split":
            sf = src_frame(fs); fr = fit(sf)                                              # animation fills the frame; the old small doctor + caption are replaced
            y_cut = E.SPLIT_Y; bgc = fr[y_cut - 30:y_cut - 6, 40:1040].reshape(-1, 3).mean(0); fr[y_cut:] = bgc.astype(np.uint8)
            name = o["name"]; pp = pips.setdefault(name, Pip(name, *E.SPLIT_PIP)); im = pp.frame(int(round((t - o["d0"] - TL.SHIFT) * FPS)))
            if im is not None: blit_bgr(fr, im, (W - E.SPLIT_PIP[0]) // 2, H - E.SPLIT_PIP[1] + E.SPLIT_DROP)
        elif kind == "pack":
            if frozen is None:
                sf = src_frame(int(o["frame_t"] * 30)); m = cap_box_mask(sf); bg = sf[40:80, 40:680].reshape(-1, 3).mean(0).astype(np.uint8); sf = sf.copy(); sf[m > 0] = bg
                sf[int(1280 * .70):] = bg; frozen = fit(sf, 1.0); frozen = np.vstack([frozen[220:], np.tile(frozen[-1:], (220, 1, 1))])
            fr = frozen.copy()
        if rel >= o.get("bw_from", 1e9): g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY); fr = cv2.addWeighted(fr, 0.25, cv2.cvtColor(g, cv2.COLOR_GRAY2BGR), 0.75, 0)
        if o.get("dim"): fr = (fr * o["dim"]).astype(np.uint8)
        # accents: one per section change
        if o.get("flash") and rel < 8 / FPS:
            u = 1 - rel * FPS / 8; fr = np.clip(fr.astype(np.float32) + np.array([170, 215, 255], np.float32) * u ** 1.5, 0, 255).astype(np.uint8)
        if o.get("zblur") and rel < 4 / FPS:
            u = 1 - rel * FPS / 4; z = 1 + 0.22 * u; big = cv2.resize(fr, None, fx=z, fy=z); y0 = (big.shape[0] - H) // 2; x0 = (big.shape[1] - W) // 2
            fr = cv2.addWeighted(cv2.GaussianBlur(big[y0:y0 + H, x0:x0 + W], (0, 0), 14 * u + 0.1), 0.6, fr, 0.4, 0)
        # marks on footage
        for mk in o.get("marks", []):
            if not mk.get("from", 0) <= rel < mk.get("to", 99): continue
            pop = min(1, (rel - mk.get("from", 0)) * FPS / 5); ov = {"x": xm, "tick": tk, "arrow": ar_s}[mk["type"]]
            if mk["type"] == "arrow" and mk.get("rot"): ov = np.ascontiguousarray(np.rot90(ov, mk["rot"]))
            sc = mk.get("s", 1.0) * (1.25 - 0.25 * pop)
            ov2 = cv2.resize(ov, None, fx=sc, fy=sc) if abs(sc - 1) > 0.01 else ov
            bob = int(10 * math.sin(rel * 9)) if mk["type"] == "arrow" else 0
            blit_bgr(fr, ov2, int(mk["x"] - ov2.shape[1] / 2), int(mk["y"] - ov2.shape[0] / 2) + bob, pop)
        # hook: presenter cut-out bottom-left + headline box + lower third
        if t < HOOK_END:
            im = pip.frame(k)
            if im is not None: blit_bgr(fr, im, E.PIP_X, H - E.PIP_SIZE[1] + E.PIP_DROP)
            blit_bgr(fr, head, 0, head_y)
            if t < E.LT_END:
                lt = TX.lower_third(*E.LOWER_THIRD, prog=min(1, t / 0.7)); blit_bgr(fr, rgba2bgra(lt[0]), lt[1], lt[2], min(1, (E.LT_END - t) * 6))
        # offer sticker (no caption while it is up)
        sticker_on = kind == "pack"
        if sticker_on:
            if rel < 3 / FPS: pass
            u = min(1, rel * FPS / 8); sc = (2.2 - 1.2 * (1 - (1 - u) ** 3)) * E.STICKER_S; ov = cv2.resize(stick, None, fx=sc, fy=sc)
            blit_bgr(fr, ov, int(W / 2 - ov.shape[1] / 2), int(E.STICKER_Y - ov.shape[0] / 2), min(1, u * 1.5))
            if rel > 0.55: blit_bgr(fr, rib, (W - rib.shape[1]) // 2, E.STICKER_Y + 290, min(1, (rel - 0.55) * 8))
        # end card over the last scenes
        card_on = t >= CARD_T0
        if card_on:
            u = min(1, (t - CARD_T0) / 0.5); fr = (fr * (1 - 0.45 * u)).astype(np.uint8)
            blit_bgr(fr, ecard, 0, ec[2] + int(40 * (1 - u)), u)
            if u >= 1: blit_bgr(fr, arrow, W // 2 - 110, 1330 + int(22 * math.sin((t - CARD_T0) * 7)))
        # captions
        if t >= E.LT_END and not sticker_on and not card_on:
            c = next((c for c in caps if c["t0"] - 0.04 <= t < c["t1"]), None)
            if c:
                cy = o.get("cy", E.CAP_Y) if t >= HOOK_END else E.CAP_Y_HOOK
                im, x, y = TX.caption(c["lines"], cy, E.CAP_COLORS); blit_bgr(fr, rgba2bgra(im), x, y)
        if sheet:
            im = cv2.resize(fr, (270, 480), interpolation=cv2.INTER_AREA); cv2.rectangle(im, (0, 0), (92, 24), (0, 0, 0), -1); cv2.putText(im, f"{t:.1f}", (3, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2); tiles.append(im); continue
        ff.stdin.write(np.ascontiguousarray(fr).tobytes())
        if (k - k0) % 300 == 0: print("frame", k, "/", k1, flush=True)
    if sheet:
        for i in range(0, len(tiles), 16):
            row = tiles[i:i + 16] + [np.zeros_like(tiles[0])] * (16 - len(tiles[i:i + 16]))
            cv2.imwrite(f"build/sheets/{sheet}_{i // 16:02d}.jpg", np.vstack([np.hstack(row[:8]), np.hstack(row[8:])]), [cv2.IMWRITE_JPEG_QUALITY, 82])
        print("sheets", (len(tiles) + 15) // 16); return
    ff.stdin.close(); ff.wait()
    if a is None:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-i", TL.AUDIO, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", f"build/master_raw{TAG}.mp4"], check=True)
    print("wrote", out)
if __name__ == "__main__":
    if sys.argv[1] == "plan":
        for r in plan(): print(f"{r['t0']:7.2f} {r['t1'] - r['t0']:5.2f} {r['kind']:5s} {r['o']}")
        for c in captions(): print(f"  {c['t0']:7.2f}-{c['t1']:7.2f} {' / '.join(c['lines'])}")
    elif sys.argv[1] == "sheet": render(float(sys.argv[2]), float(sys.argv[3]), int(float(sys.argv[4]) * FPS), sys.argv[5])
    else: render(*[float(x) for x in sys.argv[2:4]])
