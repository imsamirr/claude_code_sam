"""COM369 edit engine (from COM459/COM458): hook variant + shared body, COM376 text system, Laura VO, 1080x1920@30.
    python edit/engine4.py H1 [--preview] [--only P1-P3] [--out file]
Shot lists live in edl4.py (HOOKS[h] and BODY), each shot: dict(sec, w=word index/prefix, src, ss, fx, text overlays...)."""
import argparse, hashlib, json, math, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, cv2, soundfile as sf
HERE = Path(__file__).resolve().parent; P = HERE.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(P.parent / "sciatica_v1" / "edit"))
import text376 as T, text483 as T4, fxlib
FPS, W, H = 30, 1080, 1920
BUILD = P / "build" / "shots"; BUILD.mkdir(parents=True, exist_ok=True)
SR = 48000
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower())

VO3 = P / "build" / "takes"
CODE = P.name.upper()                                             # project dir name = ad code (com572 -> COM572)
# COM572 timeline: the hook take, then COM483's own voice (demucs stem of its H1 master) for the unchanged sections,
# and new ElevenLabs takes (same voice, StefanBrain's words) for the changed ones. (take, gap after it)
BODY_TAKES = [("mA", 0.55), ("P4", 0.60), ("P5", 0.70), ("mB", 0.35), ("P7b", 0.70), ("P8", 0.70), ("P9", 0.50), ("mC", 0.35), ("P10x", 0.0)]
END_HOLD = 10.45                   # 0.45 s after "discount." + CW_Endcard_2 (9.94 s) untouched (user 2026-12-21)
BODY_SECS = ["P1", "P2", "P3", "P4", "P5", "P6", "P7a", "P7b", "P8", "P9", "P10a", "P10x"]
TAKE_T = {}
DOC = json.load(open(P / "gen" / "doc" / "doctor_lines.json"))
def doc_t0(name):
    """timeline time at which the lip-synced avatar clip <name> starts (its audio was cut from the VO take at s0)"""
    d = DOC[name]; return TAKE_T[d["take"]] + d["s0"]
def timeline_audio(hook):
    words, off, parts, t = {}, {}, [np.zeros(int(0.15 * SR))], 0.15
    for take, g in [(hook, 0.40)] + BODY_TAKES:
        a, sr = sf.read(VO3 / f"{take}.wav"); a = a if a.ndim == 1 else a.mean(1)
        j = json.load(open(VO3 / f"{take}.json"))
        for sec, ws in j["sections"].items(): off[sec] = t + ws[0]["s"]; words[sec] = [{**w, "s": w["s"] + t, "e": w["e"] + t} for w in ws]
        TAKE_T[take] = t
        parts += [a, np.zeros(int(g * SR))]; t += len(a) / SR + g
    parts.append(np.zeros(int(12.0 * SR)))
    return np.concatenate(parts), words, off, t + END_HOLD     # the end card plays whole after the last word

def wi(words, sec, w):
    if isinstance(w, int): return w
    toks = [norm(x) for x in w.split()]; nth = 1
    if "#" in w: w, nth = w.split("#"); toks = [norm(x) for x in w.split()]; nth = int(nth)
    k = 0
    for i in range(len(words[sec]) - len(toks) + 1):
        if [norm(x["w"]) for x in words[sec][i:i + len(toks)]] == toks:
            k += 1
            if k == nth: return i
    raise KeyError(f"{sec}: {w}")

MIN_SHOT, DISSOLVE = 1.5, 0          # feedback: cuts felt abrupt -> no flash shots, cut inside the breath, 4-frame soft cut
def build(shots, words, total):
    out = []
    for s in shots:
        ws = words[s["sec"]]; i = wi(words, s["sec"], s.get("w", 0)); w = ws[i]
        gap = w["s"] - ws[i - 1]["e"] if i > 0 else 0.1
        s["t"] = w["s"] - max(0.03, min(0.12, gap / 2)) + s.get("dt", 0)     # cut lands in the pause before the word
    shots[0]["t"] = 0.0
    keep = [shots[0]]
    for k, s in enumerate(shots[1:], 1):
        nxt = shots[k + 1]["t"] if k + 1 < len(shots) else total
        if nxt - s["t"] < MIN_SHOT and not s.get("doctor") and not s.get("keep") and s.get("src") != "reference/COM376_HO1.mp4" and k + 1 < len(shots): continue
        if s["t"] - keep[-1]["t"] < MIN_SHOT and not keep[-1].get("doctor") and len(keep) > 1 and not keep[-1].get("hook") and not keep[-1].get("keep"): keep[-1] = s; continue
        keep.append(s)
    shots = keep
    for i, s in enumerate(shots):
        t1 = shots[i + 1]["t"] if i + 1 < len(shots) else total
        f0, f1 = round(s["t"] * FPS), round(t1 * FPS)
        if f1 <= f0: raise ValueError(f"no duration: {s}")
        if s.get("doc"): s["ss"] = max(0.0, f0 / FPS - doc_t0(s["doc"]))
        out.append({**s, "i": i, "f0": f0, "n": f1 - f0, "t0": f0 / FPS})
    return out

def resolve(src):
    p = P / src
    if p.exists(): return str(p)
    q = P.parent / "sciatica_v1" / src
    if q.exists(): return str(q)
    r8 = P.parent / "com458" / src
    if r8.exists(): return str(r8)
    for b in (p, q):
        r = b.with_suffix(".px.mp4")
        if r.exists(): return str(r)
    raise FileNotFoundError(src)

SEGF = P / "build" / "segments.json"; _SEG = json.load(open(SEGF)) if SEGF.exists() else {}
def segments(src):
    """continuous takes inside a source clip (creator jump-cuts split it). cached."""
    if src in _SEG: return _SEG[src]
    w, h, fps = 64, 114, 15
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", src, "-vf", f"fps={fps},scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    F = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).astype(np.float32); n = len(F)
    if n < 3: _SEG[src] = [[0, n / fps]]; return _SEG[src]
    d = np.abs(np.diff(F.mean(3), axis=0)).mean((1, 2))
    Hh = np.array([np.concatenate([np.histogram(f[..., c], 16, (0, 256))[0] for c in range(3)]) for f in F]).astype(np.float32)
    hd = np.array([1 - np.corrcoef(Hh[i], Hh[i + 1])[0, 1] for i in range(n - 1)])
    sc = d / (np.median(d) + 1e-3) + 40 * np.nan_to_num(hd)
    cuts = [i + 1 for i in range(1, n - 2) if sc[i] > 9 and sc[i] == sc[max(0, i - 3):i + 4].max()]
    b = [0] + cuts + [n]; _SEG[src] = [[round(b[i] / fps, 2), round(b[i + 1] / fps, 2)] for i in range(len(b) - 1)]
    json.dump(_SEG, open(SEGF, "w")); return _SEG[src]

CLEAN_LOG = []
def clean_inpoint(s, src):
    """move the in-point so the whole shot sits inside one continuous take (rule from scene_pacing_top_ads.md)"""
    fx = s.get("fx", {})
    if s.get("allow_cuts") or s["src"].startswith(("gen/", "reference/")) or fx.get("rev"): return s.get("ss", 0)
    need = s["n"] / FPS / fx.get("speed", 1.0) + 0.25; ss = s.get("ss", 0)
    segs = segments(src)
    for a, b in segs:
        if a - 0.05 <= ss < b and b - ss >= need: return ss
    # smallest move that fits the shot in one take: slide back inside the same take, or forward to a later take's start
    ok = [(abs(min(b - need, ss) - ss) if a <= ss < b else abs(a - ss), max(a, min(b - need, ss)) if a <= ss < b else a) for a, b in segs if b - a >= need]
    if ok: na = min(ok)[1]; CLEAN_LOG.append((s["src"], ss, na)); return na
    best = max(segs, key=lambda x: x[1] - x[0]); CLEAN_LOG.append((s["src"], ss, f"NO CLEAN TAKE (longest {best[1]-best[0]:.2f}s, need {need:.2f}s)")); return best[0]

_SW = {}
def _src_w(src):
    if src not in _SW:
        try: _SW[src] = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", src], capture_output=True, text=True).stdout.split(",")[0])
        except Exception: _SW[src] = 0
    return _SW[src]

def base_clip(s):
    fx = s.get("fx", {}); src = resolve(s["src"])
    s["ss"] = clean_inpoint(s, src)
    key = hashlib.md5(json.dumps([src, s.get("ss", 0), s["n"], {k: fx.get(k) for k in ("fx", "fy", "z", "speed", "bw", "hflip", "crop", "rev", "blur")}], sort_keys=True).encode()).hexdigest()[:12]
    out = BUILD / f"{key}.mp4"
    if out.exists(): return out
    ch = []
    if fx.get("rev"): ch.append("reverse")
    ch += [f"setpts=PTS/{fx.get('speed', 1.0)}", f"fps={FPS}"]
    if fx.get("crop"): x, y, w, h = fx["crop"]; ch.append(f"crop=iw*{w}:ih*{h}:iw*{x}:ih*{y}")
    z = fx.get("z", 1.0)
    sw = _src_w(src)
    ch += [f"scale=w='if(gt(a,{W}/{H}),-2,{int(W*z)})':h='if(gt(a,{W}/{H}),{int(H*z)},-2)':flags=lanczos",
           f"crop={W}:{H}:(iw-{W})*{fx.get('fx',0.5)}:(ih-{H})*{fx.get('fy',0.5)}"]
    if sw and sw < 1000 and not src.endswith("CW_Endcard_2.mp4"): ch.append("unsharp=5:5:0.6:5:5:0.0")   # low-res source (user 2026-12-21: improve the quality)
    if fx.get("bw"): ch.append("hue=s=0")
    if fx.get("blur"): ch.append(f"gblur=sigma={fx['blur']}")
    ch += ["tpad=stop_mode=clone:stop_duration=30", "format=yuv420p"]
    dur = s["n"] / FPS / fx.get("speed", 1.0) + 1.0
    pre = ["-ss", str(s.get("ss", 0)), "-t", f"{dur + (0 if not fx.get('rev') else 0):.2f}"]
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", *pre, "-i", src, "-vf", ",".join(ch), "-frames:v", str(s["n"]), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", str(out)], capture_output=True, text=True)
    if r.returncode or not out.exists(): raise RuntimeError(f"{s['src']}: {r.stderr[-300:]}")
    return out

def frames(path, n):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE); last = None
    for _ in range(n):
        b = p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        yield last.copy() if last is not None else np.zeros((H, W, 3), np.uint8)
    p.stdout.close(); p.wait()

_TS = None
SCENE = re.compile(r"^(h.?.?ka|ka|hok|on|cloud|oncloud|nike|asics|brooks|brook|rooks|.?brooks.?|n|nb|new ?balance|balance|ghost.*|glycerin.*|adrenaline.*|dna ?loft|loft|nitrogen.*|fresh ?foam.*|let.?s run there|run & walk|run ?& ?walk|neutral|women.?s|\d{1,2}|noble.*|\W+)$", re.I)
def overlay_like(b, allb):
    """burned-in captions sit still on screen while the footage moves: same box (or same centred line) in another sampled frame.
    single-frame hits only count when centred multi-word lines (fast karaoke captions)"""
    x0, y0, x1, y1, t, k = b[:6]; xc = (x0 + x1) / 2
    still = any(o[5] != k and abs(o[1] - y0) < 9 and abs(o[3] - y1) < 9 and abs((o[0] + o[2]) / 2 - xc) < 14 for o in allb)
    karaoke = abs(xc - W / 2) < 90 and any(o[5] != k and abs((o[1] + o[3]) / 2 - (y0 + y1) / 2) < 14 and abs((o[0] + o[2]) / 2 - W / 2) < 90 for o in allb)
    return still or karaoke or (len(t.split()) >= 3 and abs(xc - W / 2) < 60)

def plan_clean(s, base):
    """remove burned-in creator captions found by textscan.py: crop them out with a zoom window if that costs <=1.45x, else inpaint"""
    global _TS
    if _TS is None:
        f = P / "build" / "textscan2.json"; _TS = json.load(open(f)) if f.exists() else {}
    if s.get("keep_text") or s["src"].startswith("gen/") or s["src"].startswith("reference/"): return None
    allb = _TS.get(Path(base).name, [])
    def still_label(b):   # a brand word that sits still on screen across sampled frames = creator label ("Hoka", "Brooks"), not a logo on a moving shoe
        return sum(1 for o in allb if o[5] != b[5] and abs(o[1] - b[1]) < 6 and abs(o[3] - b[3]) < 6 and abs(o[0] - b[0]) < 8) >= 2 and b[3] - b[1] >= 30
    bx = [b for b in allb if overlay_like(b, allb) and (not SCENE.match(b[4].strip()) or still_label(b))]
    s["fx"] = dict(s.get("fx", {}))
    bx += [list(b) + ["manual"] for b in s.get("rm_boxes", [])]
    fx0 = s.get("fx", {})
    if "zc" in fx0:                       # manual framing: only text that stays visible matters; map it to output coords
        z = fx0.get("zoom", (1.0,))[0]; cx, cy = fx0["zc"]; T_ = lambda v, c: c + z * (v - c)
        bx = [[T_(b[0], cx), T_(b[1], cy), T_(b[2], cx), T_(b[3], cy)] + list(b[4:]) for b in bx]
        bx = [b for b in bx if b[3] > 0 and b[1] < H and b[2] > 0 and b[0] < W]
        s["inp_after_zoom"] = True
    if not bx: return None
    big = [b for b in bx if b[3] - b[1] >= 34]; small = [b for b in bx if b[3] - b[1] < 34]
    fx = s.setdefault("fx", {}); s["inp_boxes"] = list(small)
    if not big: return "inpaint-small"
    iv = []
    for a, b in sorted((max(0, b[1] - 22), min(H, b[3] + 22)) for b in big):
        if iv and a <= iv[-1][1]: iv[-1][1] = max(iv[-1][1], b)
        else: iv.append([a, b])
    gaps, prev = [], 0
    for a, b in iv: gaps.append((prev, a)); prev = b
    gaps.append((prev, H)); a, b = max(gaps, key=lambda g: g[1] - g[0])
    z = H / max(b - a, 1) * 1.01; cur = fx.get("zoom", (1.0, 1.0))
    if z <= 1.5 and "zc" not in fx:
        z = max(z, cur[0]); cy = 0.0 if a <= 0 else (float(H) if b >= H else a / (1 - 1 / z))
        fx["zoom"] = (z, z + 0.035); fx["zc"] = (W / 2, cy); return f"crop z{z:.2f} win {a}-{b}"
    s["inp_boxes"] += big
    yb = max(iv, key=lambda v: v[1] - v[0]); yc = (yb[0] + yb[1]) / 2
    return f"INPAINT-BIG {len(big)} ({b - a}px free) cap@{s.get('cap_y')}"

def inpaint_rect(fr, b):
    x0, y0, x1, y1 = max(0, b[0] - 10), max(0, b[1] - 8), min(W, b[2] + 10), min(H, b[3] + 8)
    reg = fr[y0:y1, x0:x1]
    m = fxlib.text_mask(reg)
    if m.mean() < 0.04: m = np.ones(reg.shape[:2], np.uint8)
    m = cv2.dilate(m, np.ones((5, 5), np.uint8))
    sm = cv2.resize(reg, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
    ms = cv2.resize(m, (sm.shape[1], sm.shape[0]), interpolation=cv2.INTER_NEAREST)
    fixed = cv2.resize(cv2.inpaint(sm, ms, 7, cv2.INPAINT_TELEA), (reg.shape[1], reg.shape[0]))
    mm = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 3)[..., None]
    fr[y0:y1, x0:x1] = (fixed * mm + reg * (1 - mm)).astype(np.uint8)
    return fr


# ---- Skechers rule (user, 2026-11-29): blur ONLY the Skechers logos (printed word or "S" swoosh), never hide the shoe.
# Boxes live in BASE-clip coords (1080x1920, before zoom) so the zoom then moves them with the picture.
# Sources: (1) OCR hits whose text matches sk?ch in build/textscan2.json (auto), (2) s["logo_blur"] = {track: [[t, x0, y0, x1, y1], ...]}
# keyframes picked from edit/logo_sheet.py contact sheets (linear interpolation between keyframes, held 0.25 s past the ends).
LOGO_RX = re.compile(r"sk[e3]?ch|skecher|s\s?k\s?e\s?c", re.I)
def _gray_frames(path, n, w=540, h=960):
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", str(path), "-vf", f"scale={w}:{h}", "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
    g = np.frombuffer(raw, np.uint8); m = len(g) // (w * h)
    return g[:m * w * h].reshape(m, h, w)

def _lk_step(a, b, box):
    """move box (half-res coords) from gray frame a to b by the median optical flow of corners inside it"""
    x0, y0, x1, y1 = [int(v) for v in box]; x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(a.shape[1], x1), min(a.shape[0], y1)
    if x1 - x0 < 6 or y1 - y0 < 6: return box
    mask = np.zeros_like(a); mask[y0:y1, x0:x1] = 255
    p = cv2.goodFeaturesToTrack(a, 40, 0.01, 3, mask=mask)
    if p is None or len(p) < 4: return box
    q, st, _ = cv2.calcOpticalFlowPyrLK(a, b, p, None, winSize=(21, 21), maxLevel=3)
    ok = st.ravel() == 1
    if ok.sum() < 4: return box
    dx, dy = np.median((q - p)[ok].reshape(-1, 2), axis=0)
    return [box[0] + dx, box[1] + dy, box[2] + dx, box[3] + dy]

LOGO_CACHE = P / "build" / "logo_ocr.json"
def logo_frames(s, base):
    """per-frame blur boxes (base coords) for this shot: {frame: [[x0,y0,x1,y1], ...]}"""
    n = s["n"]; out = {}
    def add(k, bx): out.setdefault(k, []).append([float(v) for v in bx])
    seeds = s.get("logo_blur") or {}
    g = _gray_frames(base, n) if seeds else None
    for kf in seeds.values():                                   # manual seeds, carried by optical flow between them; a bare [t] ends the track
        kf = sorted(kf, key=lambda r: r[0]); ks = [min(len(g) - 1, int(round(r[0] * FPS))) for r in kf]
        for i, (k0, r) in enumerate(zip(ks, kf)):
            if len(r) < 5: continue
            bx = r[1:5]; hb = [v / 2 for v in bx]; add(k0, bx)
            lo = ks[i - 1] if i else -1; hi = ks[i + 1] if i + 1 < len(ks) else len(g)
            cur = hb
            for k in range(k0 + 1, hi): cur = _lk_step(g[k - 1], g[k], cur); add(k, [v * 2 for v in cur])
            if i == 0:
                cur = hb
                for k in range(k0 - 1, lo, -1): cur = _lk_step(g[k + 1], g[k], cur); add(k, [v * 2 for v in cur])
    # dense OCR for the printed brand name (every 4th frame, held 4 frames either side)
    cache = json.load(open(LOGO_CACHE)) if LOGO_CACHE.exists() else {}
    key = Path(base).name
    if key not in cache and (re.search(r"skech|skx", s["src"], re.I) or s.get("logo_ocr")):
        from rapidocr_onnxruntime import RapidOCR
        ocr = RapidOCR(); hits = []
        for k, fr in enumerate(frames(base, n)):
            if k % 4: continue
            res, _ = ocr(np.ascontiguousarray(fr[:, :, ::-1]), use_cls=False)
            for pts, txt, sc in res or []:
                if LOGO_RX.search(txt):
                    xs, ys = [p[0] for p in pts], [p[1] for p in pts]; hits.append([k, float(min(xs)), float(min(ys)), float(max(xs)), float(max(ys))])
        cache[key] = hits; json.dump(cache, open(LOGO_CACHE, "w"))
    for k, *bx in cache.get(key, []):
        pad = 0.45 * (bx[3] - bx[1])
        for j in range(k - 4, k + 5):
            if 0 <= j < n: add(j, [bx[0] - pad, bx[1] - pad, bx[2] + pad, bx[3] + pad])
    return out

def blur_rect(fr, b):
    x0, y0, x1, y1 = [int(round(v)) for v in b]; x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(W, x1), min(H, y1)
    if x1 - x0 < 4 or y1 - y0 < 4: return fr
    reg = fr[y0:y1, x0:x1].astype(np.float32); k = max(15, (min(x1 - x0, y1 - y0) // 2) | 1)
    sm = cv2.resize(reg, (max(1, (x1 - x0) // 14), max(1, (y1 - y0) // 14)), interpolation=cv2.INTER_AREA)   # pixelate, then smooth: logo unreadable
    bl = cv2.GaussianBlur(cv2.resize(sm, (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR), (k, k), 0)
    m = np.zeros(reg.shape[:2], np.float32); cv2.ellipse(m, (int((x1 - x0) / 2), int((y1 - y0) / 2)), (max(1, int((x1 - x0) / 2 * 0.98)), max(1, int((y1 - y0) / 2 * 0.98))), 0, 0, 360, 1.0, -1)
    m = cv2.GaussianBlur(m, (0, 0), max(2, min(x1 - x0, y1 - y0) / 10))[..., None]
    fr[y0:y1, x0:x1] = (bl * m + reg * (1 - m)).astype(np.uint8)
    return fr

def fx_frame(fr, s, tl):
    fx = s.get("fx", {})
    if not s.get("inp_after_zoom"):
        for b in s.get("inp_boxes", []): fr = inpaint_rect(fr, b)
    for band in fx.get("inpaint", []): fr = fxlib.inpaint_band(fr, *band)
    for b in s.get("_logo", {}).get(int(round(tl * FPS)), []): fr = blur_rect(fr, b)
    if "zoom" in fx:
        z0, z1 = fx["zoom"]; z = z0 + (z1 - z0) * min(1, tl / max(s["n"] / FPS, 1e-3)); cx, cy = fx.get("zc", (W / 2, H / 2))
        fr = cv2.warpAffine(fr, np.float32([[z, 0, cx - z * cx], [0, z, cy - z * cy]]), (W, H), borderMode=cv2.BORDER_REFLECT)
    if s.get("inp_after_zoom"):
        for b in s.get("inp_boxes", []): fr = inpaint_rect(fr, [int(max(0, min(W if i % 2 == 0 else H, v))) for i, v in enumerate(b[:4])])
    f = fr.astype(np.float32)
    if fx.get("flash") and tl < 0.1: f = f + (255 - f) * (1 - tl / 0.1) * fx["flash"]
    if fx.get("leak") is not None: f = fxlib.light_leak(f, tl, side=fx["leak"])
    if fx.get("x"): f = fxlib.red_x(f, tl, 0.08).astype(np.float32)
    return np.clip(f, 0, 255).astype(np.uint8)

def overlays(fr, s, tl, gt, sec_heads):
    if s.get("hook"):
        a = T.hook_box(*s["hook"]); fxlib.blit(fr, a, W / 2, s.get("hook_y", 980), 1.0)
    if s.get("label") and gt < s.get("label_until", 3.0):          # small hook label, top safe area, first 3 s only
        lab = T4.hook_label(tuple(s["label"]))
        fxlib.blit(fr, lab, W / 2, SAFE_TOP + 6 + lab.shape[0] / 2, 1.0, min(1.0, (s.get("label_until", 3.0) - gt) / 0.2))   # top edge inside the 4:5 safe area
    if s.get("doctor") and tl > 0.15: fxlib.blit(fr, T.doctor_label(), 380, 1030, 1.0)
    for st, en, lines in sec_heads:
        if st <= gt < en:
            if lines[0] in T4.CUT:        # competitor intro: name + price over the doctor's chest, the shoe (no background) under it; his face stays clear
                k = fxlib.ease((gt - st) / 0.2)
                fxlib.blit(fr, T4.section(lines), W / 2, 900, 1.0)
                fxlib.blit(fr, T4.shoe_cut(lines[0]), W / 2, 1130, 0.85 + 0.15 * k, k)
            else: fxlib.blit(fr, T4.section(lines), W / 2, SAFE_TOP + 95, 1.0)
    for g in s.get("stickers", []):
        if tl < g.get("t0", 0): continue
        if isinstance(g["img"], str) and g["img"] == "ARROW":      # pulsing red CTA arrow
            fxlib.blit(fr, arrow(), g.get("x", W / 2), g.get("y", 900) + 14 * math.sin(2 * math.pi * 1.6 * tl), 1.0); continue
        fxlib.blit(fr, g["img"], g.get("x", W / 2), g.get("y", 900), g.get("sc", 1.0) * (0.8 + 0.2 * fxlib.ease((tl - g.get("t0", 0)) / 0.15)))

CAP_Y = 1300
SAFE_TOP, SAFE_BOT = 285, 1635        # 4:5 safe area inside 9:16 (1080x1350 centred)
class Pip:
    """keyed avatar frames, read sequentially from gen/doc/<name>.mp4 (green screen), scaled to PW x PH"""
    PW, PH = 626, 1114
    def __init__(self, name): self.name = name; self.p = None; self.k = -1; self.last = None
    def open(self, k):
        if self.p: self.p.kill()
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{k / FPS:.3f}", "-i", str(P / "gen" / "doc" / f"{self.name}.mp4"), "-vf", f"fps={FPS},scale={self.PW}:{self.PH}",
                                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE); self.k = k - 1
    def frame(self, k):
        k = max(0, k)
        if self.p is None or k <= self.k or k > self.k + 60: self.open(k)
        while self.k < k:
            b = self.p.stdout.read(self.PW * self.PH * 3); self.k += 1
            if len(b) == self.PW * self.PH * 3:
                f = np.frombuffer(b, np.uint8).reshape(self.PH, self.PW, 3).astype(np.float32)
                r, g, bl = f[..., 0], f[..., 1], f[..., 2]; d = g - np.maximum(r, bl)
                a = 1 - np.clip((d - 18) / 38, 0, 1); a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)), (0, 0), 1.2)
                f[..., 1] = np.minimum(g, np.maximum(r, bl) + 6)                       # despill
                self.last = np.dstack([f, a * 255])
        return self.last
_PIPS = {}
def pip_blit(fr, name, gt):
    pp = _PIPS.setdefault(name, Pip(name)); im = pp.frame(int(round((gt - doc_t0(name)) * FPS)))
    if im is None: return
    x0, y0 = 0, H - Pip.PH; a = im[..., 3:4] / 255.0
    fr[y0:, x0:x0 + Pip.PW] = (im[..., :3] * a + fr[y0:, x0:x0 + Pip.PW] * (1 - a)).astype(np.uint8)
_ARROW = None
def arrow():
    global _ARROW
    if _ARROW is None:
        from PIL import Image, ImageDraw, ImageFilter
        im = Image.new("RGBA", (220, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        pts = [(80, 10), (140, 10), (140, 130), (200, 130), (110, 245), (20, 130), (80, 130)]
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).polygon([(x + 4, y + 6) for x, y in pts], fill=(0, 0, 0, 140))
        im = Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)), im); d = ImageDraw.Draw(im)
        d.polygon(pts, fill=(232, 20, 30, 255), outline=(255, 255, 255, 255), width=6); _ARROW = np.asarray(im, np.float32)
    return _ARROW

def caption_chunks(words, secs):
    """COM376 rhythm: 2-5 words per caption, break at punctuation, max 2 lines"""
    out = []
    for sec in secs:
        cur = []; ws = words[sec]
        for i, w in enumerate(ws):
            cur.append(w); txt = " ".join(x["w"] for x in cur)
            p = w["w"][-1] in ".,?!:;"; nxt = ws[i + 1]["w"] if i + 1 < len(ws) else None
            if p or nxt is None or len(cur) >= 4 or (len(cur) >= 3 and len(T.wrap(txt + " " + nxt, T.F(T.CAP["size"]), T.CAP["track"], T.CAP["maxw"])) > 2):
                out.append({"s": cur[0]["s"], "e": cur[-1]["e"], "text": re.sub(r"[.,;:]$", "", txt)}); cur = []
    for a, b in zip(out, out[1:]):                       # display form of the approved claim (user note: write "500,000+")
        if b["text"].startswith("500,000") and re.search(r"\bover$", a["text"]): a["text"] = a["text"][:-4].strip()
    for c in out:
        c["text"] = re.sub(r"(?i)(?:\bover )?500,000(?!\+)", "500,000+", c["text"])
    out = [c for c in out if c["text"]]
    for a, b in zip(out, out[1:]): a["e"] = b["s"] if b["s"] - a["e"] < 0.6 else a["e"] + 0.2
    return out

def render(hook, only=None, preview=False, out=None):
    import edl4
    audio, words, off, total = timeline_audio(hook)
    shots = build([dict(x) for x in edl4.HOOKS[hook] + edl4.BODY], words, total)
    heads = []
    for sec, a, b, lines in edl4.SECTIONS:
        st = words[sec][wi(words, sec, a)]["s"] - 0.05; en = words[sec][wi(words, sec, b)]["s"] - 0.05 if b is not None else st + edl4.SUPER_MAX
        heads.append((st, min(en, st + edl4.SUPER_MAX), lines))
    heads.sort(key=lambda h: h[0])
    heads = [(a, min(b, n[0] - 0.02) if n else b, l) for (a, b, l), n in zip(heads, heads[1:] + [None])]   # never two supers at once
    chunks = [c for c in caption_chunks(words, [hook] + BODY_SECS)]
    sel = [s for s in shots if only is None or s["sec"] in only]
    with ThreadPoolExecutor(3) as ex: bases = dict(zip([s["i"] for s in sel], ex.map(base_clip, sel)))
    rep = []
    for s in sel:
        s["_logo"] = logo_frames(s, bases[s["i"]])
        r = plan_clean(s, bases[s["i"]])
        if r: rep.append(f"{s['i']:3d} {s['t0']:6.1f}s {s['sec']} {str(s.get('w'))[:22]:22s} {r}")
    (P / "build" / f"clean_{hook}.txt").write_text("\n".join(rep)); print(len(rep), "shots cleaned;", sum("BIG" in r for r in rep), "big inpaints")
    # audio mix: VO + music bed + sfx
    n = int(total * SR); mix = np.zeros(n); L = min(n, len(audio)); mix[:L] += audio[:L] / (np.sqrt(np.mean(audio[np.abs(audio) > 1e-4] ** 2)) + 1e-9) * 0.12
    mpath = P / "build" / "music.wav"
    if mpath.exists():
        m, _ = sf.read(mpath); m = m if m.ndim == 1 else m.mean(1); m = np.tile(m, int(n / len(m)) + 1)[:n]
        m = m / (np.sqrt(np.mean(m[np.abs(m) > 1e-4] ** 2)) + 1e-9) * 0.12 * 10 ** (edl4.MUSIC_DB / 20); fade = np.ones(n); fade[-int(1.5 * SR):] = np.linspace(1, 0, int(1.5 * SR)); mix += m * fade
    pk = np.abs(mix).max(); mix = mix / pk * 0.9 if pk > 0.9 else mix
    wav = P / "build" / f"mix_{hook}.wav"; sf.write(wav, mix.astype(np.float32), SR)
    f0, f1 = sel[0]["f0"], sel[-1]["f0"] + sel[-1]["n"]
    out = Path(out) if out else P / "out" / f"{CODE}_{hook}{'_preview' if preview or only else ''}.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-ss", f"{f0 / FPS:.3f}", "-t", f"{(f1 - f0) / FPS:.3f}", "-i", str(wav), "-c:v", "libx264", "-preset", "veryfast" if preview else "slow",
                            "-crf", "21" if preview else "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    prev = None
    for s in sel:
        for k, fr in enumerate(frames(bases[s["i"]], s["n"])):
            tl = k / FPS; gt = (s["f0"] + k) / FPS
            fr = fx_frame(fr, s, tl)
            if k < DISSOLVE and prev is not None:
                al = (k + 1) / (DISSOLVE + 1); fr = (prev.astype(np.float32) * (1 - al) + fr.astype(np.float32) * al).astype(np.uint8)
            if k == s["n"] - 1: prev = fr.copy()
            if s.get("pip"): pip_blit(fr, s["pip"], gt)
            overlays(fr, s, tl, gt, heads)
            if not s.get("nocap") and not (s.get("label") and gt < s.get("label_until", 3.0)):
                for c in chunks:
                    if c["s"] - 0.02 <= gt < c["e"]: fxlib.blit(fr, T4.caption(c["text"]), W / 2, s.get("cap_y", CAP_Y)); break
            enc.stdin.write(np.ascontiguousarray(fr).tobytes())
    enc.stdin.close(); enc.wait(); print("wrote", out, f"{(f1 - f0) / FPS:.1f}s", len(sel), "shots")
    return shots

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("hook"); ap.add_argument("--preview", action="store_true"); ap.add_argument("--only"); ap.add_argument("--out")
    a = ap.parse_args(); render(a.hook, a.only.split(",") if a.only else None, a.preview, a.out)
