"""COM616 builder (from COM556/COM389), with a keyed lip-synced doctor for the whole ad: hook take + shared body, hard cuts on the phrase, captions in the base ad's system
(TikTok Sans bold, black on white rounded boxes, green keywords in the hook), end card, mix to -15 LUFS, SRT.
    python edit/build.py plan H1          # shot table with durations (no render)
    python edit/build.py render H1 [--preview]
Run from the project folder (ads/video/projects/com389)."""
import hashlib, json, re, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = Path(__file__).resolve().parent; P = HERE.parent
sys.path.insert(0, str(HERE))
import edl616 as EDL
FPS, W, H, SR = 30, 1080, 1920, 48000
SHOTS = P / "build" / "shots"; SHOTS.mkdir(parents=True, exist_ok=True)
FONT = str(P.parent.parent / "fonts" / "TikTokSans-800.ttf")
norm = lambda s: re.sub(r"[^a-z0-9$%]", "", s.lower())

# ---------------------------------------------------------------- timeline
def fix_words(ws):
    """display-only caption fixes (EDL.CAPTION_FIX), word count kept so every word keeps its time"""
    txt = " ".join(w["w"] for w in ws)
    for pat, rep in EDL.CAPTION_FIX: txt = re.sub(pat, rep, txt, flags=re.I)
    out = txt.split(" "); assert len(out) == len(ws), (len(out), len(ws))
    return [{**w, "w": o.replace("\u00a0", " "), "spoken": w["w"]} for w, o in zip(ws, out)]

TAIL = 1.5                                            # the file ends 1-2 s after the last spoken word (house_style End card)
def timeline(hook):
    words, parts, t, starts = {}, [np.zeros(int(0.08 * SR))], 0.08, {}
    for take, gap in ((hook, 0.26), ("bodyA", 0.22), ("bodyB", 0.0)):
        a, sr = sf.read(HERE / "vo3" / f"{take}_final.wav"); a = a if a.ndim == 1 else a.mean(1)
        j = json.load(open(HERE / "vo3" / f"{take}_final.json")); starts[take] = t
        for sec, ws in j["sections"].items(): words[sec] = fix_words([{**w, "s": w["s"] + t, "e": w["e"] + t} for w in ws])
        parts += [a, np.zeros(int(gap * SR))]; t += len(a) / SR + gap
    last = max(w["e"] for ws in words.values() for w in ws)
    total = last + TAIL
    parts.append(np.zeros(int((TAIL + 1) * SR)))
    timeline.starts = starts
    return np.concatenate(parts), words, total

def find(words, anchor):
    sec, ph = anchor.split("|"); toks = [norm(x) for x in ph.split()]; ws = words[sec]
    for i in range(len(ws) - len(toks) + 1):
        if [norm(x.get("spoken", x["w"])) for x in ws[i:i + len(toks)]] == toks: return sec, i
    raise KeyError(anchor)

def shots_for(hook, words, total):
    out = []
    for anchor, src, ss, o in EDL.HOOKS[hook] + EDL.BODY:
        sec, i = find(words, anchor); w = words[sec][i]
        out.append(dict(anchor=anchor, sec=sec, src=src, ss=ss, o=o, t=max(0.0, w["s"] - 0.05 + o.get("dt", 0))))
    out[0]["t"] = 0.0
    k = 0
    while k < len(out):                                # "even" list bursts share their span equally
        if out[k]["o"].get("even"):
            j = k
            while j < len(out) and out[j]["o"].get("even"): j += 1
            t0, t1 = out[k]["t"], (out[j]["t"] if j < len(out) else total)
            for m in range(k, j): out[m]["t"] = t0 + (t1 - t0) * (m - k) / (j - k)
            k = j
        else: k += 1
    for k, s in enumerate(out):
        t1 = out[k + 1]["t"] if k + 1 < len(out) else total
        s["f0"], s["f1"] = round(s["t"] * FPS), round(t1 * FPS); s["n"] = s["f1"] - s["f0"]
        if s["n"] <= 0: raise ValueError(f"no duration {s['anchor']}")
    return out

# ---------------------------------------------------------------- shots
def dur_of(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout or 0)

def site_strip(kind):
    """1080-wide strip of the live site. home = home page from the logo down (the Holiday Sale hero; the countdown bar above it is left out).
    pbuy = product page from the price down to add-to-cart and "Holiday Sale discount applied"; its two ship-date rows are painted out."""
    out = P / "build" / f"site_{kind}.png"
    if not out.exists():
        if kind == "home":   # Holiday Sale headline + hero image only; the hero's second offer ("+ FREE GIFTS / BUY 2 PAIRS") is cut out
            src = Image.open(P / "gen" / "site_home_tall.png").convert("RGB")
            parts = [src.crop((0, 116, 1080, 372)), src.crop((0, 372, 1080, 745)), src.crop((0, 1220, 1080, 2140))]
            hgt = sum(p.height for p in parts); bg = src.getpixel((20, 500))
            im = Image.new("RGB", (1080, 1920), bg); y = (1920 - hgt) // 2 - 60
            for p_ in parts: im.paste(p_, (0, y)); y += p_.height
        else:
            im = Image.open(P / "gen" / "site_product_tall.png").convert("RGB"); d = ImageDraw.Draw(im)
            d.rectangle((0, 2056, 1080, 2140), fill=(255, 255, 255)); d.rectangle((0, 2650, 1080, 2722), fill=(255, 255, 255))
            im = im.crop((0, 1250, 900, 2850)).resize((1080, 1920), Image.LANCZOS)
        im.save(out)
    return out

def render_shot(s, preview=False):
    o = s["o"]; d = s["n"] / FPS
    key = hashlib.md5(json.dumps(["c616v1", s["src"], s["ss"], s["n"], o, preview], sort_keys=True).encode()).hexdigest()[:12]
    out = SHOTS / f"{key}.mp4"
    if out.exists() and out.stat().st_size > 1000: return out
    enc = ["-an", "-c:v", "libx264", "-preset", "veryfast" if preview else "medium", "-crf", "20" if preview else "15", "-pix_fmt", "yuv420p", "-r", str(FPS), "-frames:v", str(s["n"]), str(out)]
    if s["src"].startswith("SITE:"):
        png = site_strip(s["src"][5:]); ih = Image.open(png).height; pan = max(0, ih - 1920)
        vf = f"crop=1080:1920:0:'min({pan},{pan}*t/{max(d, 0.1):.3f})',scale=1080:1920,fps={FPS}"
        cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{d + 0.2:.3f}", "-i", str(png), "-vf", vf] + enc
    else:
        special = {"END": EDL.END_CARD}.get(s["src"])
        src = special["bg"] if special else s["src"]; ss = special["bg_ss"] if special else s["ss"]
        p = str((P / src).resolve()); avail = dur_of(p) - ss - 0.05
        z = o.get("z", 1.0); fx, fy = o.get("fx", 0.5), o.get("fy", 0.5)
        spd = o.get("spd", 1.0)
        if avail * 1.0 / spd < d: spd = max(0.5, avail / d)          # clip shorter than the line: slow it (never freeze)
        vf = ["trim=start_frame=2", "setpts=PTS-STARTPTS"]          # the first decoded frame after a seek can be a stale one: drop it (it showed as a one-frame flash)
        vf += [f"setpts=PTS/{spd:.4f}"] if abs(spd - 1) > 1e-3 else []
        vf += [f"scale={round(W * z)}:{round(H * z)}:force_original_aspect_ratio=increase:flags=lanczos", f"crop={W}:{H}:(iw-{W})*{fx}:(ih-{H})*{fy}", f"fps={FPS}", "setsar=1"]
        try:                                                     # resolution gate: sources under 1080 on the short side get a mild unsharp after the Lanczos scale
            sw = min(map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().split(",")[:2]))
            if sw < 1000 or z > 1.15: vf.append("unsharp=5:5:0.6:5:5:0.0")
        except Exception: pass
        if o.get("gray"): vf.append("hue=s=0.25,eq=brightness=-0.04")
        for (bx, by, bw, bh) in o.get("blur", []):     # Skechers logos only
            vf.append(f"split[m{bx}][b{bx}];[b{bx}]crop={bw}:{bh}:{bx}:{by},gblur=sigma=14[k{bx}];[m{bx}][k{bx}]overlay={bx}:{by}")
        if s["src"] == "END": vf.append("eq=brightness=-0.06")
        if s["src"] == "STICK": vf.append("gblur=sigma=18,eq=brightness=-0.12")
        vf.append(f"tpad=stop_mode=clone:stop_duration=3")
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", p, ("-filter_complex" if o.get("blur") else "-vf"), ",".join(vf)] + enc
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode or not out.exists(): raise SystemExit(f"shot failed {s['anchor']}: {r.stderr[-400:]}")
    return out

# ---------------------------------------------------------------- captions
CAP = dict(size=84, padx=24, pady=10, rad=20, maxw=900)   # ledger floor: captions >= 83 px
_D = ImageDraw.Draw(Image.new("RGB", (1, 1)))
def chunks(words, sec):
    """caption chunks as set in EDL.CAPS (breaks only); the words must be the section's spoken words in order, or the build stops"""
    ws = words[sec]; groups = [g.split() for g in EDL.CAPS[sec].split("|")]
    flat = [w for g in groups for w in g]; spoken = [w.get("spoken", w["w"]) for w in ws]
    if flat != spoken: raise SystemExit(f"CAPS[{sec}] differs from the recorded script: {[(a, b) for a, b in zip(flat, spoken) if a != b][:4]} {len(flat)} vs {len(spoken)}")
    res, i = [], 0
    for g in groups:
        c = list(range(i, i + len(g))); i += len(g)
        txt = " ".join(ws[k]["w"] for k in c); txt = re.sub(r",(?!\d)", "", re.sub(r"[.,:]$", "", txt)) if not txt.endswith("?") else txt
        res.append(dict(sec=sec, text=txt, s=ws[c[0]]["s"], e=ws[c[-1]]["e"]))
    return res

def cap_image(text, green=()):
    f = ImageFont.truetype(FONT, CAP["size"]); toks = text.split(); lines, cur = [], []
    for t in toks:
        if cur and _D.textlength(" ".join(cur + [t]), font=f) > CAP["maxw"]: lines.append(cur); cur = [t]
        else: cur.append(t)
    lines.append(cur)
    if (len(lines) == 2 or (len(lines) == 1 and len(toks) >= 4 and _D.textlength(text, font=f) > 620)) and len(toks) >= 2:      # two balanced lines, never a one-word orphan
        best = min(range(1, len(toks)), key=lambda k: abs(_D.textlength(" ".join(toks[:k]), font=f) - _D.textlength(" ".join(toks[k:]), font=f)))
        lines = [toks[:best], toks[best:]]
    asc, desc = f.getmetrics(); lh = asc + desc; bh = lh + 2 * CAP["pady"]; pitch = bh - 6
    ws = [_D.textlength(" ".join(l), font=f) for l in lines]; Wd = int(max(ws) + 2 * CAP["padx"]) + 40; Ht = pitch * (len(lines) - 1) + bh + 40
    im = Image.new("RGBA", (Wd, Ht), (0, 0, 0, 0)); sh = Image.new("RGBA", (Wd, Ht), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    for i, w in enumerate(ws):
        x0 = (Wd - w) / 2 - CAP["padx"]; y0 = 20 + i * pitch
        ds.rounded_rectangle((x0, y0 + 4, x0 + w + 2 * CAP["padx"], y0 + bh + 4), CAP["rad"], fill=(0, 0, 0, 70))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(im)
    for i, w in enumerate(ws):
        x0 = (Wd - w) / 2 - CAP["padx"]; y0 = 20 + i * pitch
        d.rounded_rectangle((x0, y0, x0 + w + 2 * CAP["padx"], y0 + bh), CAP["rad"], fill=(255, 255, 255, 255))
    # user 2026-12-07: the green glow made "$60" and "regret" hard to read -> clean solid green on the white box, no glow
    for i, (l, w) in enumerate(zip(lines, ws)):
        x = (Wd - w) / 2; y = 20 + i * pitch + CAP["pady"] - 2
        for t in l:
            g = any(norm(t) == norm(k) for k in green)
            d.text((x, y), t, font=f, fill=(0, 158, 52) if g else (0, 0, 0))
            x += _D.textlength(t + " ", font=f)
    return np.asarray(im, np.float32)

def hook_lines_image(lines, size=80, maxw=1040):
    """parent's hook system, StefanBrain's words exactly: black heavy caps on a plain white box at the top.
    Keeps SB's line breaks when they fit the frame at the floor size (>=78 px); otherwise re-breaks the same words."""
    f = ImageFont.truetype(FONT, size)
    if max(_D.textlength(l, font=f) for l in lines) > maxw - 60: return hook_image(" ".join(lines), size, maxw)
    asc, de = f.getmetrics(); lh = asc + de - 8
    w = max(_D.textlength(l, font=f) for l in lines) + 60; h = lh * len(lines) + 36
    im = Image.new("RGBA", (int(w), int(h)), (255, 255, 255, 255)); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines): d.text(((w - _D.textlength(l, font=f)) / 2, 14 + i * lh), l, font=f, fill=(0, 0, 0))
    return np.asarray(im, np.float32)

def hook_image(text, size=84, maxw=900):
    """parent's hook system: black heavy caps on a plain white box at the top (cap height ~60 px), compact lines"""
    f = ImageFont.truetype(FONT, size); toks = text.split(); import itertools
    best = None
    for n in (1, 2, 3, 4, 5):                                # fewest lines that fit, then the most even break (no orphan word)
        for cuts in itertools.combinations(range(1, len(toks)), n - 1):
            ls = [" ".join(toks[a:b]) for a, b in zip((0,) + cuts, cuts + (len(toks),))]
            wmax = max(_D.textlength(l, font=f) for l in ls)
            if wmax <= maxw - 60 and (best is None or wmax < best[0]): best = (wmax, ls)
        if best: break
    lines = best[1]
    asc, de = f.getmetrics(); lh = asc + de - 8; w = max(_D.textlength(l, font=f) for l in lines) + 60; h = lh * len(lines) + 36
    im = Image.new("RGBA", (int(w), int(h)), (255, 255, 255, 255)); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines): d.text(((w - _D.textlength(l, font=f)) / 2, 14 + i * lh), l, font=f, fill=(0, 0, 0))
    return np.asarray(im, np.float32)

def xmark(size=520):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im); m, wd = 60, 58
    for a, b in (((m, m), (size - m, size - m)), ((size - m, m), (m, size - m))):
        d.line([a, b], fill=(0, 0, 0, 110), width=wd + 14)
    im = im.filter(ImageFilter.GaussianBlur(5)); d = ImageDraw.Draw(im)
    for a, b in (((m, m), (size - m, size - m)), ((size - m, m), (m, size - m))): d.line([a, b], fill=(232, 24, 32, 255), width=wd)
    return im

def end_layers():
    """closing offer rows (StefanBrain's words) top to bottom inside the 4:5 safe area, above the doctor's head; returns the static layer, the arrow sprite and the arrow's y"""
    rows = EDL.END_CARD["rows"]; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def fit(t, size, maxw):
        f = ImageFont.truetype(FONT, size)
        while _D.textlength(t, font=f) > maxw: size -= 2; f = ImageFont.truetype(FONT, size)
        return f
    def row(t, y, size, fg, bg, maxw=1000, padx=30, pady=16, rad=24):
        f = fit(t, size, maxw - 2 * padx); w = _D.textlength(t, font=f); a_, de = f.getmetrics(); h = a_ + de + 2 * pady; x0 = (W - w) / 2 - padx
        d.rounded_rectangle((x0, y, x0 + w + 2 * padx, y + h), rad, fill=bg); d.text(((W - w) / 2, y + pady - 2), t, font=f, fill=fg); return y + h
    y = row(rows[0], 310, 84, (255, 255, 255), (150, 14, 30, 255))
    y = row(rows[1], y + 16, 80, (150, 14, 30), (255, 255, 255, 255))
    y = row(rows[2], y + 16, 78, (0, 0, 0), (255, 255, 255, 245))
    y = row(rows[3], y + 16, 78, (255, 255, 255), (20, 40, 90, 240))
    ar = Image.new("RGBA", (200, 200), (0, 0, 0, 0)); da = ImageDraw.Draw(ar)
    da.polygon([(70, 10), (130, 10), (130, 100), (180, 100), (100, 190), (20, 100), (70, 100)], fill=(232, 24, 32, 255), outline=(255, 255, 255, 255), width=6)
    return np.asarray(im, np.float32), ar, y + 26

def sticker_layers():
    C = EDL.STICKER; f1, f2, f3 = ImageFont.truetype(FONT, 76), ImageFont.truetype(FONT, 230), ImageFont.truetype(FONT, 84)
    def box(t, f, fg, bg, padx, pady, rad):
        w = _D.textlength(t, font=f); a, de = f.getmetrics(); im = Image.new("RGBA", (int(w + 2 * padx) + 40, a + de + 2 * pady + 40), (0, 0, 0, 0))
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((20, 28, im.width - 20, im.height - 12), rad, fill=(0, 0, 0, 120))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(im)
        d.rounded_rectangle((20, 20, im.width - 20, im.height - 20), rad, fill=bg); d.text((20 + padx, 20 + pady - 4), t, font=f, fill=fg); return im
    return (box(C["head"], f1, (150, 14, 30), (255, 255, 255, 255), 40, 18, 26), box(C["big"], f2, (255, 255, 255), (214, 20, 34, 255), 56, 10, 48), box(C["ribbon"], f3, (255, 255, 255), (20, 40, 90, 255), 44, 20, 26))

def blend(frame, layer, x, y, alpha=1.0):
    h, w = layer.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    l = layer[y0 - y:y1 - y, x0 - x:x1 - x]; a = l[..., 3:4] / 255.0 * alpha
    reg = frame[y0:y1, x0:x1].astype(np.float32); frame[y0:y1, x0:x1] = (reg * (1 - a) + l[..., :3] * a).astype(np.uint8)

# ---------------------------------------------------------------- doctor (keyed, lip-synced; build/lip/<seg>.mp4 from gen/lip.py)
class Doc:
    """the doctor's frames on the ad's timeline: each lip-sync segment plays at its place, the last frame is held in the short gaps between takes,
    and a join inside one take gets a 4-frame dissolve (segments meet in speech pauses)"""
    def __init__(self, hook):
        plan = json.load(open(P / "build" / "lip" / "plan.json"))["segs"]; st = timeline.starts; sc = EDL.DOC["scale"]
        self.w, self.h = int(720 * sc) // 2 * 2, int(1280 * sc) // 2 * 2
        self.segs = [dict(id=s["id"], t0=st[s["take"]] + s["s"], t1=st[s["take"]] + s["e"]) for s in plan if s["take"] in (hook, "bodyA", "bodyB")]
        self.segs.sort(key=lambda s: s["t0"]); self.k = -1; self.proc = None; self.cur = None; self.prev = None; self.n = 0
        self.x = EDL.DOC["x"]; self.y = int(EDL.DOC["chin_y"] - EDL.DOC["chin_src"] * sc)
    def _open(self, k):
        if self.proc: self.proc.stdout.close(); self.proc.wait()
        self.k = k; self.n = 0; self.prev = self.cur
        clip = P / "build" / "lip" / f"{self.segs[k]['id']}.mp4"
        clean = P / "build" / "lip" / "clean" / clip.name          # fake subtitles painted out (gen/patch_text.py)
        if clean.exists(): clip = clean
        src = ["-i", str(clip)] if clip.exists() else ["-loop", "1", "-t", "40", "-i", str(P / "gen" / "doc" / "D1_key_1080.jpg")]   # layout stills before a clip exists
        if not clip.exists() and "render" in sys.argv[1:2] and "--preview" not in sys.argv: raise SystemExit(f"missing lip-sync clip {clip}")
        self.proc = subprocess.Popen(["ffmpeg", "-v", "error", *src, "-vf", f"fps={FPS},scale={self.w}:{self.h}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    def frame(self, t):
        k = max((i for i, s in enumerate(self.segs) if s["t0"] <= t + 1e-6), default=0)
        if k != self.k: self._open(k)
        want = max(0, int(round((t - self.segs[k]["t0"]) * FPS)))
        while self.n <= want:
            raw = self.proc.stdout.read(self.w * self.h * 3)
            if len(raw) < self.w * self.h * 3: break                  # clip ended: hold its last frame
            self.cur = np.frombuffer(raw, np.uint8).reshape(self.h, self.w, 3); self.n += 1
        fr = self.cur.astype(np.float32)
        if self.prev is not None and 0 <= want < 4 and k > 0 and self.segs[k]["t0"] - self.segs[k - 1]["t1"] < 0.05:
            a = (want + 1) / 5.0; fr = fr * a + self.prev.astype(np.float32) * (1 - a)
        return fr
    def put(self, out, t):
        fr = self.frame(t); r, g, b = fr[..., 0], fr[..., 1], fr[..., 2]
        d = g - np.maximum(r, b); al = np.clip(1.0 - (d - 18.0) / 42.0, 0, 1)
        al = cv2.GaussianBlur(cv2.erode(al, np.ones((3, 3), np.uint8)), (0, 0), 1.0)
        g2 = np.minimum(g, np.maximum(r, b) + 6); fr = np.dstack([r, g2, b])          # despill
        x, y = self.x, self.y; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + self.w), min(H, y + self.h)
        l = fr[y0 - y:y1 - y, x0 - x:x1 - x]; a = al[y0 - y:y1 - y, x0 - x:x1 - x, None]
        out[y0:y1, x0:x1] = (out[y0:y1, x0:x1] * (1 - a) + l * a).astype(np.uint8)

# ---------------------------------------------------------------- render
def srt_time(t): return f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(round(t % 1 * 1000)) % 1000:03d}"
LEAD = 0.05                                           # captions and picture change on the same frame (house_style Captions)

def fix_loud(out):
    """single-pass loudnorm lands 1-2 LU low on speech with pauses: measure the finished file and correct the level (gain + true-peak limiter), video stream copied"""
    import re as _re
    def meas(f): return float(_re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(["ffmpeg", "-nostats", "-i", str(f), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr)[-1])
    I = meas(out)
    if abs(I + 15) <= 0.4: return I
    tmp = str(out) + ".loud.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-c:v", "copy", "-af", f"volume={-15 - I:.2f}dB,alimiter=limit=0.84:level=disabled", "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-movflags", "+faststart", tmp], check=True)
    import os as _os; _os.replace(tmp, out); return meas(out)

def main():
    mode, hook = sys.argv[1], sys.argv[2]; preview = "--preview" in sys.argv
    if mode == "loud": print("loudness", fix_loud(P / "out" / f"COM616_{hook}_v1.mp4")); return
    audio, words, total = timeline(hook); shots = shots_for(hook, words, total)
    end_t = next(s["t"] for s in shots if s["src"] == "END")
    caps = [c for sec in [hook, "P1", "P2", "P3", "P4", "P5"] for c in chunks(words, sec)]
    for i, c in enumerate(caps):
        nxt = caps[i + 1]["s"] if i + 1 < len(caps) else c["e"] + 0.3
        c["t0"] = max(0.0, c["s"] - LEAD); c["t1"] = nxt - LEAD if nxt - c["e"] < 0.7 else c["e"] + 0.3
    if mode == "plan":
        for s in shots:
            txt = " ".join(c["text"] for c in caps if s["t"] - 0.1 <= c["s"] < s["t"] + s["n"] / FPS - 0.1)
            flag = "  <-- SHORT" if s["n"] / FPS < 1.2 and not s["o"].get("burst") else ("  <-- LONG" if s["n"] / FPS > 3.6 else "")
            print(f"{s['t']:6.2f} {s['n'] / FPS:5.2f}s  {Path(s['src']).name[:44]:44s} | {txt[:74]}{flag}")
        d = sorted(s["n"] / FPS for s in shots if s["src"] != "END"); print(f"total {total:.1f}s, {len(shots)} shots, median {d[len(d) // 2]:.2f}s, min {d[0]:.2f}s; Comfortwear named at {words['P4'][2]['s']:.1f}s")
        print("captions:", " / ".join(c["text"] for c in caps))
        return
    only = None
    if mode == "stills":                               # one frame per shot (its middle) with every layer, for the layout checks: build/stills_<hook>/NNN.jpg
        only = {(s["f0"] + s["f1"]) // 2: k for k, s in enumerate(shots)}; only.update({s["f0"] + 2: 1000 + k for k, s in enumerate(shots)})
        (P / "build" / f"stills_{hook}").mkdir(exist_ok=True)
    files = [render_shot(s, preview or mode == "stills") for s in shots]
    lst = P / "build" / f"{hook}_concat.txt"; lst.write_text("".join(f"file '{f}'\n" for f in files))
    (P / "out").mkdir(exist_ok=True); tag = "_preview" if preview else ""
    out = P / "out" / f"COM616_{hook}_v1{tag}.mp4"; enc = None
    if mode == "render":
        wav = P / "build" / f"{hook}_vo.wav"; sf.write(wav, audio[:int(total * SR)], SR)
        music = P / "build" / "music.wav"; mix = P / "build" / f"{hook}_mix.wav"
        if music.exists():
            ma, _ = sf.read(music); ma = ma if ma.ndim == 1 else ma.mean(1); va = audio[np.abs(audio) > 1e-3]
            rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); mdb = rms(va) - EDL.MUSIC_UNDER_VO - rms(ma)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-stream_loop", "-1", "-i", str(music), "-filter_complex",
                            f"[1:a]volume={mdb:.2f}dB,afade=t=out:st={total - 1.2:.2f}:d=1.2[m];[0:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11[a]", "-map", "[a]", "-ar", str(SR), "-t", f"{total:.3f}", str(mix)], check=True)
        else:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", str(SR), str(mix)], check=True)
        scale = ["-vf", "scale=540:960"] if preview else []
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(mix), *scale,
                                "-c:v", "libx264", "-preset", "veryfast" if preview else "slow", "-crf", "24" if preview else "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    ln = EDL.TEXT[hook]; hook1, hook2 = hook_lines_image(ln[0]), hook_lines_image(ln[1])
    b2 = next(x for x in shots if x["o"].get("beat2")); B2S = b2["f0"] / FPS; HOOK_T = next(s["f0"] for s in shots if s["sec"] == "P1") / FPS
    rank = {sec: (words[sec][0]["s"] - LEAD, hook_image(txt, 80, 1040)) for sec, txt in EDL.TEXT["rank"].items()}; RANK_HOLD = 3.4
    endL, arrow, arrow_y = end_layers(); doc = Doc(hook); nframes = shots[-1]["f1"]; capimg = {}; layout = []; ovl = []
    for fi in range(nframes):
        raw = dec.stdout.read(W * H * 3)
        if len(raw) < W * H * 3: break
        t = fi / FPS
        if only is not None and fi not in only:
            doc.frame(t); continue
        fr = np.frombuffer(raw, np.uint8).reshape(H, W, 3).copy()
        s = next(x for x in shots if x["f0"] <= fi < x["f1"]); o = s["o"]; lt = (fi - s["f0"]) / FPS
        for tr in o.get("blurk", []):                                # Skechers logos only: tracked boxes (t, cx, cy, w, h), pixelate + blur in a feathered ellipse
            ks = [k for k in tr if len(k) == 5]
            if not ks or lt < ks[0][0] - 0.05: continue
            lt2 = min(lt, ks[-1][0])                                  # a shot held longer than its measured track keeps the last box
            j = max(0, min(len(ks) - 2, next((i for i in range(len(ks) - 1) if ks[i + 1][0] >= lt2), len(ks) - 2)))
            k0, k1 = ks[j], ks[min(j + 1, len(ks) - 1)]; u = 0 if k1[0] == k0[0] else min(1, max(0, (lt2 - k0[0]) / (k1[0] - k0[0])))
            cx, cy, bw, bh = [k0[i] + (k1[i] - k0[i]) * u for i in range(1, 5)]
            x0, y0 = int(max(0, cx - bw / 2)), int(max(0, cy - bh / 2)); x1, y1 = int(min(W, cx + bw / 2)), int(min(H, cy + bh / 2))
            if x1 - x0 < 4 or y1 - y0 < 4: continue
            reg = fr[y0:y1, x0:x1]; sm = cv2.resize(reg, (max(1, (x1 - x0) // 14), max(1, (y1 - y0) // 14)), interpolation=cv2.INTER_AREA)
            pix = cv2.GaussianBlur(cv2.resize(sm, (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR), (0, 0), 6)
            m = np.zeros((y1 - y0, x1 - x0), np.float32); cv2.ellipse(m, ((x1 - x0) // 2, (y1 - y0) // 2), ((x1 - x0) // 2, (y1 - y0) // 2), 0, 0, 360, 1, -1)
            m = cv2.GaussianBlur(m, (0, 0), max(2, (x1 - x0) / 12))[..., None]
            fr[y0:y1, x0:x1] = (reg * (1 - m) + pix * m).astype(np.uint8)
        if o.get("blur_tags"):                                       # generated Skechers POV: blur every small bright label on the dark tongue, found per frame
            hsv = cv2.cvtColor(fr, cv2.COLOR_RGB2HSV); m = ((hsv[..., 2] > 120) & (hsv[..., 1] < 55)).astype(np.uint8)
            n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8); dark = cv2.cvtColor(fr, cv2.COLOR_RGB2GRAY) < 60
            for k in range(1, n):
                x, y, w_, h_, a_ = st[k]
                if not (200 <= a_ <= 9000 and 30 <= w_ <= 240 and 10 <= h_ <= 130 and w_ >= 1.5 * h_): continue
                x0, y0, x1, y1 = max(0, x - 22), max(0, y - 22), min(W, x + w_ + 22), min(H, y + h_ + 22)
                if dark[y0:y1, x0:x1].mean() < 0.3: continue
                reg = fr[y0:y1, x0:x1]; sm = cv2.resize(reg, (max(1, (x1 - x0) // 10), max(1, (y1 - y0) // 10)), interpolation=cv2.INTER_AREA)
                fr[y0:y1, x0:x1] = cv2.GaussianBlur(cv2.resize(sm, (x1 - x0, y1 - y0)), (0, 0), 5)
        if o.get("flash") and fi - s["f0"] < 8:                       # the one accent: warm light flash into the product reveal
            a = (1 - (fi - s["f0"]) / 8) * 0.8; fr = (fr.astype(np.float32) * (1 - a) + np.array([255, 244, 225]) * a).astype(np.uint8)
        doc.put(fr, t)                                                # the doctor sits under every text layer
        boxes = []
        if s["src"] == "END":
            k = min(1.0, lt / 0.25); blend(fr, endL, 0, int((1 - k) * 60), alpha=k)
            bob = int(12 * np.sin(lt * 2 * np.pi * 1.6)); blend(fr, np.asarray(arrow, np.float32), 760, arrow_y + bob, alpha=k)
        elif t < HOOK_T:
            hi = hook1 if t < B2S else hook2
            blend(fr, hi, (W - hi.shape[1]) // 2, 340); boxes.append(("hook", (W - hi.shape[1]) // 2, 340, hi.shape[1], hi.shape[0]))
        else:
            for sec, (t0, im) in rank.items():
                if t0 <= t < t0 + RANK_HOLD:
                    k = min(1.0, (t - t0) / 0.12); blend(fr, im, (W - im.shape[1]) // 2, 340, alpha=k); boxes.append(("rank", (W - im.shape[1]) // 2, 340, im.shape[1], im.shape[0]))
        for c in caps:                                                # spoken-word captions from the first word (the hook supers are not the spoken words), one position
            if c["t0"] <= t < c["t1"]:
                if c["text"] not in capimg: capimg[c["text"]] = cap_image(c["text"])
                im = capimg[c["text"]]; blend(fr, im, (W - im.shape[1]) // 2, EDL.CAP_Y - im.shape[0] // 2)
                boxes.append(("cap", (W - im.shape[1]) // 2 + 20, EDL.CAP_Y - im.shape[0] // 2 + 20, im.shape[1] - 40, im.shape[0] - 40)); break
        if fi % 6 == 0: ovl.append(dict(t=round(t, 2), shot=s["anchor"], boxes=boxes))
        if only is not None:
            k = only[fi]; Image.fromarray(fr).save(P / "build" / f"stills_{hook}" / f"{k:04d}.jpg", quality=88)
            if k < 1000: layout.append(dict(shot=k, t=round(t, 2), anchor=s["anchor"], boxes=boxes))
        else: enc.stdin.write(fr.tobytes())
    dec.stdout.close(); dec.wait()
    if only is not None:
        json.dump(layout, open(P / "build" / f"stills_{hook}" / "layout.json", "w")); print("stills", len(only)); return
    enc.stdin.close(); enc.wait()
    with open(P / "out" / f"COM616_{hook}_v1.srt", "w") as fh:
        for n, c in enumerate(caps, 1): fh.write(f"{n}\n{srt_time(c['t0'])} --> {srt_time(c['t1'])}\n{c['text']}\n\n")
    json.dump([dict(t=round(s["t"], 2), d=round(s["n"] / FPS, 2), src=s["src"], anchor=s["anchor"], ss=s["ss"]) for s in shots], open(P / "build" / f"{hook}_shots.json", "w"), indent=0)
    json.dump([dict(text=c["text"], t0=round(c["t0"], 3), t1=round(c["t1"], 3)) for c in caps], open(P / "build" / f"{hook}_caps.json", "w"), indent=0)
    json.dump(ovl, open(P / "build" / f"{hook}_overlays.json", "w"))
    if not preview: print("loudness", fix_loud(out))
    print("wrote", out, f"{total:.1f}s")

if __name__ == "__main__": main()
