"""COM555 builder (copied from COM514's) (built as COM511 for v1) (adapted from COM389's): hook take + four body takes, hard cuts on the phrase, presenter shots
lip-synced to the timeline (DOC:<seg>), reference-style captions (black bold on white rounded boxes), score labels on the
presenter's rival shots, numbered feature supers, hook headline 0-3 s, offer sticker + end card, Skechers logo blur,
mix to -15 LUFS, SRT.
    python edit/build.py plan H1              # shot table with durations (no render)
    python edit/build.py docaudio             # cut the presenter audio segments (gen/doc/<seg>.wav) for lip-sync
    python edit/build.py render H1 [--preview]
Run from ads/video/projects/com555."""
import hashlib, json, re, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = Path(__file__).resolve().parent; P = HERE.parent
sys.path.insert(0, str(HERE))
import edl569 as EDL
FPS, W, H, SR = 30, 1080, 1920, 48000
SHOTS = P / "build" / "shots"; SHOTS.mkdir(parents=True, exist_ok=True)
FONTS = P.parent.parent / "fonts"
FONT = str(FONTS / "TikTokSans-800.ttf"); HEAVY = str(FONTS / "Montserrat-900.ttf")
norm = lambda s: re.sub(r"[^a-z0-9$%]", "", s.lower())
TAKES = ["bodyA2", "bodyB2"]          # v2: StefanBrain's trimmed body (edit/cut_body.py)
GAP_HOOK, GAP_BODY, END_HOLD = 0.30, 0.42, 4.6
MAXSHOT = 2.5

# ---------------------------------------------------------------- timeline
def timeline(hook):
    """VO of hook + body takes; words[sec] with timeline times; takepos[take] = timeline start of that take"""
    words, parts, t, takepos = {}, [np.zeros(int(0.06 * SR))], 0.06, {}
    seq = [(hook, GAP_HOOK)] + [(k, GAP_BODY if i < len(TAKES) - 1 else 0.0) for i, k in enumerate(TAKES)]
    for take, gap in seq:
        a, sr = sf.read(P / "vo3" / f"{take}_final.wav"); a = a if a.ndim == 1 else a.mean(1)
        j = json.load(open(P / "vo3" / f"{take}_final.json")); takepos[take] = t
        if "h3b_offset" in j: takepos["H3a"], takepos["H3b"] = t, t + j["h3b_offset"]
        for sec, ws in j["sections"].items(): words[sec] = [{**w, "s": w["s"] + t, "e": w["e"] + t, "take": take} for w in ws]
        parts += [a, np.zeros(int(gap * SR))]; t += len(a) / SR + gap
    total = t + END_HOLD
    parts.append(np.zeros(int((END_HOLD + 0.3) * SR)))
    return np.concatenate(parts), words, total, takepos

def find(words, anchor):
    sec, ph = anchor.split("|"); toks = [norm(x) for x in ph.split()]; ws = words[sec]
    for i in range(len(ws) - len(toks) + 1):
        if [norm(x["w"]) for x in ws[i:i + len(toks)]] == toks: return sec, i
    raise KeyError(anchor)

def shots_for(hook, words, total):
    out = []
    for anchor, src, ss, o in EDL.HOOKS[hook] + EDL.BODY:
        sec, i = find(words, anchor); w = words[sec][i]
        out.append(dict(anchor=anchor, sec=sec, src=src, ss=ss, o=o, t=max(0.0, w["s"] - 0.06 + o.get("dt", 0))))
    out[0]["t"] = 0.0
    # COM555: long shots are split at a word start near the middle, the second part a 1.22x punch-in on the same continuous take
    starts = sorted(w["s"] - 0.06 for sec in words for w in words[sec])
    def split(out):
        res = []
        for k, sh in enumerate(out):
            t1 = out[k + 1]["t"] if k + 1 < len(out) else total
            o = sh["o"]; d = t1 - sh["t"]
            if d > MAXSHOT and sh["src"] not in ("END", "STICK") and not (o.get("title") or o.get("fit") or o.get("nosplit")):
                mid = sh["t"] + d / 2; cand = [x for x in starts if sh["t"] + 1.2 <= x <= t1 - 1.2]
                if cand:
                    c = min(cand, key=lambda x: abs(x - mid)); res.append(sh)
                    o2 = {k2: v for k2, v in o.items() if k2 not in ("mark", "zoomblur", "flash", "label", "super")}
                    o2["z"] = round(o.get("z", 1.0) * 1.22, 3); o2.setdefault("fy", 0.35)
                    res.append(dict(sh, o=o2, t=c, ss=sh["ss"] + (c - sh["t"]) * o.get("spd", 1.0), anchor=sh["anchor"] + " +punch"))
                    continue
            res.append(sh)
        return res
    for _ in range(3): out = split(out)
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

# ---------------------------------------------------------------- presenter (lip-synced segments)
def doc_span(seg, words):
    """timeline span of a presenter segment = first word start - 0.15 .. last word end + 0.35 of its sections (cut at the phrase given)"""
    d = EDL.DOC[seg]; ws = [w for sec in d["secs"] for w in words[sec]]
    if d.get("frm"):
        sec, i = find(words, d["frm"]); first = words[sec][i]; ws = [w for w in ws if w["s"] >= first["s"]]
    if d.get("until"):
        sec, i = find(words, d["until"]); last = words[sec][i - 1]; ws = [w for w in ws if w["s"] <= last["s"]]
    return ws[0]["s"] - 0.15, ws[-1]["e"] + 0.35, ws[0]["take"]

def docaudio():
    """cut each presenter segment's audio from its own take (take-relative), so the lip-sync clip lines up with the timeline"""
    (P / "gen" / "doc").mkdir(parents=True, exist_ok=True); meta = {}
    for hook in ("H1", "H2", "H3"):
        audio, words, total, takepos = timeline(hook)
        for seg, d in EDL.DOC.items():
            if d["secs"][0].startswith("H") and d["secs"][0] != hook: continue
            if seg in meta: continue
            t0, t1, take = doc_span(seg, words); a, sr = sf.read(HERE / "vo3" / f"{take}_final.wav")
            r0, r1 = max(0.0, t0 - takepos[take]), t1 - takepos[take]
            seg_a = a[int(r0 * sr):int(r1 * sr)]
            pad = max(0.0, 2.0 - len(seg_a) / sr)
            seg_a = np.concatenate([seg_a, np.zeros(int(pad * sr))])
            sf.write(P / "gen" / "doc" / f"{seg}.wav", seg_a, sr)
            meta[seg] = dict(take=take, take_t0=round(r0, 3), dur=round(len(seg_a) / sr, 3), key=d.get("key", ""))
            print(seg, take, f"{r0:.2f}-{r1:.2f}", f"{len(seg_a) / sr:.1f}s")
    json.dump(meta, open(P / "gen" / "doc" / "segments.json", "w"), indent=1)
    print("total presenter seconds", round(sum(m["dur"] for m in meta.values()), 1))

def doc_inpoint(s, takepos):
    """COM569: clip time 0 = take time m["ss"] (gen/avatar/segments.json); the lips stay on the words"""
    seg = s["src"][4:]; m = EDL.DOCSEG[seg]
    return s["t"] - (takepos[m["take"]] + m["ss"]), P / "gen" / "avatar" / f"{seg}.mp4"

# ---------------------------------------------------------------- shots
def dur_of(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout or 0)

def site_strip(kind):
    """1080-wide strip of the live site captured today (gen/site). home = from the logo down (countdown bar left out); product = price block"""
    out = P / "build" / f"site_{kind}.png"
    if not out.exists():
        im = Image.open(P / "gen" / "site" / f"site_{kind}_tall.png").convert("RGB")
        x0, y0, x1, y1 = EDL.SITE_CROP[kind]; im = im.crop((x0, y0, x1, y1))
        for r in EDL.SITE_PAINT.get(kind, []): ImageDraw.Draw(im).rectangle(r, fill=(255, 255, 255))
        im = im.resize((1080, round(1080 * im.height / im.width)), Image.LANCZOS); im.save(out)
    return out

def render_shot(s, takepos, preview=False):
    o = s["o"]; d = s["n"] / FPS
    if s["src"].startswith("DOC:"):
        ss, p = doc_inpoint(s, takepos); ss = max(0.0, ss)
    else:
        if s["src"] == "END": src, ss = EDL.END_CARD["video"], EDL.END_CARD.get("ss", 0.0)
        elif s["src"] == "STICK": src, ss = EDL.STICKER["bg"], EDL.STICKER["bg_ss"]
        else: src, ss = s["src"], s["ss"]
        p = (P / src).resolve()
    key = hashlib.md5(json.dumps(["v4", str(p), round(ss, 3), s["n"], o, preview, p.stat().st_mtime if p.exists() else 0], sort_keys=True).encode()).hexdigest()[:12]
    out = SHOTS / f"{key}.mp4"
    if out.exists() and out.stat().st_size > 1000: return out
    enc = ["-an", "-c:v", "libx264", "-preset", "veryfast" if preview else "medium", "-crf", "20" if preview else "15", "-pix_fmt", "yuv420p", "-r", str(FPS), "-frames:v", str(s["n"]), str(out)]
    if s["src"].startswith("SITE:"):
        png = site_strip(s["src"][5:]); ih = Image.open(png).height; pan = max(0, ih - 1920)
        vf = f"pad=1080:max(ih\\,1920):0:0:white,crop=1080:1920:0:'min({pan},{pan}*t/{max(d, 0.1):.3f})',fps={FPS}"
        cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{d + 0.2:.3f}", "-i", str(png), "-vf", vf] + enc
    else:
        avail = dur_of(p) - ss - 0.05
        z = o.get("z", 1.0); fx, fy = o.get("fx", 0.5), o.get("fy", 0.5); spd = o.get("spd", 1.0)
        if s["src"].startswith("DOC:"): spd = 1.0                    # lips stay on the words
        elif avail / spd < d: spd = max(0.6, avail / d)              # clip shorter than the line: slow it (never freeze)
        vf = ["trim=start_frame=2", "setpts=PTS-STARTPTS"] if not s["src"].startswith(("DOC:", "END")) else []
        vf += [f"setpts=PTS/{spd:.4f}"] if abs(spd - 1) > 1e-3 else []
        if o.get("hflip"): vf.append("hflip")
        vf += [f"scale={round(W * z)}:{round(H * z)}:force_original_aspect_ratio=increase", f"crop={W}:{H}:(iw-{W})*{fx}:(ih-{H})*{fy}", f"fps={FPS}", "setsar=1"]
        if o.get("gray"): vf.append("hue=s=0.25,eq=brightness=-0.04")
        if s["src"] == "STICK": vf.append("gblur=sigma=18,eq=brightness=-0.12")
        vf.append("tpad=stop_mode=clone:stop_duration=3")
        if o.get("fit"):
            pre = [x for x in vf if x.startswith(("trim", "setpts"))]
            post = [x for x in vf if x.startswith(("hue", "gblur", "tpad"))]
            fz = o.get("fit_z", 1.0)
            fc = (",".join(pre + ["split[a][b]"]) + f";[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=30,eq=brightness=-0.08[bg];"
                  f"[b]scale={round(W * fz)}:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2-{o.get('fit_dy', 0)},fps={FPS},setsar=1" + ("," + ",".join(post) if post else ""))
            cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", str(p), "-filter_complex", fc] + enc
        else:
            cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", str(p), "-vf", ",".join(vf)] + enc
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode or not out.exists(): raise SystemExit(f"shot failed {s['anchor']}: {r.stderr[-400:]}")
    return out

# ---------------------------------------------------------------- text
def eff_spd(s):
    o = s["o"]; spd = o.get("spd", 1.0)
    if s["src"].startswith(("DOC:", "SITE:", "END", "STICK")): return spd
    avail = dur_of(P / s["src"]) - s["ss"] - 0.05; d = s["n"] / FPS
    return max(0.6, avail / d) if avail / spd < d else spd

CAP = dict(size=86, padx=28, pady=12, rad=24, maxw=900)          # v2 (user 2026-12-15 "make the text bigger"): 66 -> 84 px
_D = ImageDraw.Draw(Image.new("RGB", (1, 1)))
STOP = {"a", "an", "the", "and", "or", "on", "in", "at", "to", "for", "of", "by", "with", "my", "your", "their", "our", "those", "these", "that", "as", "is", "was", "are", "be", "not", "do", "you", "they", "i", "so", "but", "from", "than", "which", "where", "how", "what", "can", "will", "have", "had", "get", "right", "every", "under", "over", "just", "it's", "its", "you've", "you're", "i'm", "i'll", "there", "this"}
GLUE = [("new", "balance"), ("fresh", "foam", "880"), ("on", "clouds"), ("hsa", "and", "fsa", "eligible"), ("step", "5000"), ("1000", "women")]
NOEND = None
def chunks(words, sec):
    """v2 (Mica: "caption ends on AND IF THEY'RE", "FULLY HSA" without FSA, a small long caption): 2-5 word chunks of at most ~24
    characters so nothing shrinks, names kept whole (New Balance, Fresh Foam 880, HSA and FSA eligible), never ending on a function
    word or mid-phrase, broken at punctuation; one-word orphans merged when the result still fits."""
    global NOEND
    if NOEND is None: NOEND = {norm(x) for x in STOP} | {"if", "theyre", "heavier", "when", "who", "very"}
    ws = words[sec]; n = len(ws); groups, i = [], 0
    while i < n:
        g = [i]
        for pat in GLUE:
            if [norm(ws[k]["w"]) for k in range(i, min(n, i + len(pat)))] == list(pat): g = list(range(i, i + len(pat))); break
        groups.append(g); i = g[-1] + 1
    txt = lambda idx: " ".join(ws[k]["w"] for k in idx)
    out, cur = [], []
    for g in groups:
        if cur and len(cur) >= 2 and norm(ws[g[0]]["w"]) in {"whose", "one", "what", "who", "when", "which", "because", "but", "so"}:
            out.append(cur); cur = []                         # break before a new clause
        if cur and (len(txt(cur + g)) > 26 or len(cur + g) > 5):
            back = []
            while len(cur) > 1 and norm(ws[cur[-1]]["w"]) in NOEND and not re.search(r"[.,?!:]$", ws[cur[-1]]["w"]): back.insert(0, cur.pop())
            out.append(cur); cur = back
        cur = cur + g
        if re.search(r"[.,?!:]$", ws[g[-1]]["w"]): out.append(cur); cur = []
    if cur: out.append(cur)
    k = 0
    while k < len(out):                                     # one-word orphans: merge when it still fits
        if len(out[k]) == 1 and len(out) > 1:
            if k > 0 and not re.search(r"[.?!:]$", ws[out[k - 1][-1]]["w"]) and len(txt(out[k - 1] + out[k])) <= 28: out[k - 1] += out[k]; out.pop(k); continue
            if k + 1 < len(out) and not re.search(r"[.?!:]$", ws[out[k][-1]]["w"]) and len(txt(out[k] + out[k + 1])) <= 28: out[k + 1] = out[k] + out[k + 1]; out.pop(k); continue
        k += 1
    res = []
    for c in out:
        t = txt(c); t = re.sub(r"[.,:]$", "", t) if not t.endswith("?") else t
        res.append(dict(sec=sec, text=t, s=ws[c[0]]["s"], e=ws[c[-1]]["e"]))
    return res

def boxes(lines, f, fg=(0, 0, 0), bg=(255, 255, 255, 255), padx=24, pady=10, rad=20, colors=None):
    """stacked rounded white boxes (the reference's caption look) with a soft shadow; colors = {word: rgb}"""
    asc, desc = f.getmetrics(); lh = asc + desc; bh = lh + 2 * pady; pitch = bh - 4
    ws = [_D.textlength(" ".join(l), font=f) for l in lines]; Wd = int(max(ws) + 2 * padx) + 40; Ht = pitch * (len(lines) - 1) + bh + 40
    im = Image.new("RGBA", (Wd, Ht), (0, 0, 0, 0)); sh = Image.new("RGBA", (Wd, Ht), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    for i, w in enumerate(ws):
        x0 = (Wd - w) / 2 - padx; y0 = 20 + i * pitch; ds.rounded_rectangle((x0, y0 + 4, x0 + w + 2 * padx, y0 + bh + 4), rad, fill=(0, 0, 0, 60))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(im)
    for i, w in enumerate(ws):
        x0 = (Wd - w) / 2 - padx; y0 = 20 + i * pitch; d.rounded_rectangle((x0, y0, x0 + w + 2 * padx, y0 + bh), rad, fill=bg)
    for i, (l, w) in enumerate(zip(lines, ws)):
        x = (Wd - w) / 2; y = 20 + i * pitch + pady - 2
        for t in l:
            c = (colors or {}).get(norm(t), fg); d.text((x, y), t, font=f, fill=c); x += _D.textlength(t + " ", font=f)
    return im

def wrap(text, f, maxw):
    toks = text.split(); lines, cur = [], []
    for t in toks:
        if cur and _D.textlength(" ".join(cur + [t]), font=f) > maxw: lines.append(cur); cur = [t]
        else: cur.append(t)
    lines.append(cur)
    if len(lines) == 1 and len(toks) >= 4 and _D.textlength(text, font=f) > 600:
        best = min(range(1, len(toks)), key=lambda k: abs(_D.textlength(" ".join(toks[:k]), font=f) - _D.textlength(" ".join(toks[k:]), font=f)))
        lines = [toks[:best], toks[best:]]
    return lines

def cap_image(text):
    """COM284's caption system at the house size: white heavy caps, black outline and soft shadow, no box, max 2 lines"""
    text = text.upper(); size = CAP["size"]; f = ImageFont.truetype(HEAVY, size)
    while max(_D.textlength(w, font=f) for w in text.split()) > CAP["maxw"] or len(wrap(text, f, CAP["maxw"])) > 2: size -= 4; f = ImageFont.truetype(HEAVY, size)
    lines = [" ".join(l) for l in wrap(text, f, CAP["maxw"])]; a, de = f.getmetrics(); lh = a + de - 6; st = 7
    Wd = int(max(_D.textlength(l, font=f) for l in lines)) + 4 * st + 30; Ht = lh * len(lines) + 4 * st + 30
    sh = Image.new("RGBA", (Wd, Ht), (0, 0, 0, 0)); im = Image.new("RGBA", (Wd, Ht), (0, 0, 0, 0))
    for i, l in enumerate(lines):
        x = (Wd - _D.textlength(l, font=f)) / 2; y = 15 + st + i * lh
        ImageDraw.Draw(sh).text((x + 3, y + 5), l, font=f, fill=(0, 0, 0, 150), stroke_width=st, stroke_fill=(0, 0, 0, 150))
        ImageDraw.Draw(im).text((x, y), l, font=f, fill=(255, 255, 255), stroke_width=st, stroke_fill=(0, 0, 0))
    out = Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)), im)
    return np.asarray(out, np.float32)

def outlined(text, size, fill, stroke=7, font=HEAVY, maxw=980):
    f = ImageFont.truetype(font, size)
    while _D.textlength(text, font=f) > maxw: size -= 4; f = ImageFont.truetype(font, size)
    w = int(_D.textlength(text, font=f)) + 4 * stroke; a, de = f.getmetrics(); im = Image.new("RGBA", (w, a + de + 4 * stroke), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((2 * stroke, stroke), text, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))
    return im

def score_label(lab):
    """reference score label: small spoken-words box + brand name in white heavy caps + big 'N/10' (score red, ours green)"""
    name = outlined(lab["name"], 94, (255, 255, 255), maxw=1000); sc, col = lab["score"], ((40, 190, 70) if lab.get("ours") else (226, 24, 32))
    big_a = outlined(sc, 180, col); big_b = outlined("/10", 180, (255, 255, 255))
    Wd = max(name.width, big_a.width + big_b.width) + 20; Ht = name.height + big_a.height - 10
    im = Image.new("RGBA", (Wd, Ht), (0, 0, 0, 0)); im.alpha_composite(name, ((Wd - name.width) // 2, 0))
    x = (Wd - big_a.width - big_b.width) // 2; im.alpha_composite(big_a, (x, name.height - 10)); im.alpha_composite(big_b, (x + big_a.width - 8, name.height - 10))
    return np.asarray(im, np.float32)

def headline(text, red):
    """hook headline box: up to 3 lines of black heavy caps on white boxes, persona/condition words in red (reference look)"""
    if "/" in text:                                                         # StefanBrain's own line breaks
        lines = [l.split() for l in text.split("/")]; size = 86
        while size > 78 and max(_D.textlength(" ".join(l), font=ImageFont.truetype(HEAVY, size)) for l in lines) > 990: size -= 2
        f = ImageFont.truetype(HEAVY, size); text = text.replace("/", " ")
    else:
        f = ImageFont.truetype(HEAVY, 82); lines = wrap(text, f, 960)          # ledger: hook text >= 78 px
        if len(lines) > 4: f = ImageFont.truetype(HEAVY, 78); lines = wrap(text, f, 980)
    cols = {norm(w): (214, 20, 34) for w in red}
    return np.asarray(boxes(lines, f, padx=22, pady=8, rad=10, colors=cols), np.float32)

def lower_third(name, cred):
    """base ad COM284 name card: white bold name with a dark shadow, credential in white caps on a blue bar"""
    f1, f2 = ImageFont.truetype(HEAVY, 58), ImageFont.truetype(HEAVY, 36)
    w = int(max(_D.textlength(name, font=f1), _D.textlength(cred, font=f2) + 32)) + 30; im = Image.new("RGBA", (w + 20, 150), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((12, 8), name, font=f1, fill=(0, 0, 0, 170)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(4)))
    d = ImageDraw.Draw(im); d.text((8, 2), name, font=f1, fill=(255, 255, 255))
    cw = _D.textlength(cred, font=f2) + 32; d.rectangle((8, 84, 8 + cw, 138), fill=(23, 96, 176, 255)); d.text((24, 90), cred, font=f2, fill=(255, 255, 255))
    return np.asarray(im, np.float32)

def super_label(text):
    f = ImageFont.truetype(HEAVY, 74)
    while _D.textlength(text, font=f) > 960: f = ImageFont.truetype(HEAVY, f.size - 4)
    return np.asarray(boxes([text.split()], f, fg=(255, 255, 255), bg=(20, 40, 90, 245), padx=30, pady=12, rad=16), np.float32)

def sticker_layers():
    C = EDL.STICKER; f1, f2, f3 = ImageFont.truetype(HEAVY, 70), ImageFont.truetype(HEAVY, 150), ImageFont.truetype(HEAVY, 74)
    def box(t, f, fg, bg, padx, pady, rad):
        w = _D.textlength(t, font=f); a, de = f.getmetrics(); im = Image.new("RGBA", (int(w + 2 * padx) + 40, a + de + 2 * pady + 40), (0, 0, 0, 0))
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((20, 28, im.width - 20, im.height - 12), rad, fill=(0, 0, 0, 120))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(im)
        d.rounded_rectangle((20, 20, im.width - 20, im.height - 20), rad, fill=bg); d.text((20 + padx, 20 + pady - 4), t, font=f, fill=fg); return im
    return (box(C["head"], f1, (150, 14, 30), (255, 255, 255, 255), 40, 16, 26), box(C["big"], f2, (255, 255, 255), (214, 20, 34, 255), 50, 6, 48), box(C["ribbon"], f3, (255, 255, 255), (20, 40, 90, 255), 40, 18, 26))

def title_img(text, n):
    """typed white caps title (COM451 / COM284 'THE SAME ANSWER KEPT COMING UP'), first n characters"""
    f = ImageFont.truetype(HEAVY, 96); lines = [" ".join(l) for l in wrap(text, f, 940)]
    full = "\n".join(lines); shown = full[:n]; a, de = f.getmetrics(); lh = a + de
    im = Image.new("RGBA", (W, lh * len(lines) + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, l in enumerate(shown.split("\n")):
        x = (W - _D.textlength(lines[i], font=f)) / 2; d.text((x, 30 + i * lh), l, font=f, fill=(255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0))
    return np.asarray(im, np.float32)

def end_card_img():
    """house end card: white rounded panel with the offer lines (StefanBrain), brand blue header; pulsing red arrow drawn per frame"""
    C = EDL.END_CARD; sz = C.get("sizes", [110, 96, 70, 70, 70, 64]); cols = C.get("colors", [(214, 20, 34), (214, 20, 34), (20, 40, 90), (20, 20, 20), (20, 20, 20), (20, 40, 90)])
    lines = [(t, ImageFont.truetype(HEAVY, sz[i]), cols[i]) for i, t in enumerate(C["lines"])]
    ws = []
    for t, f, c in lines:
        while _D.textlength(t, font=f) > 900: f = ImageFont.truetype(HEAVY, f.size - 4)
        ws.append((t, f, c))
    hs = [sum(f.getmetrics()) + 18 for _, f, _ in ws]; Ht = sum(hs) + 80; Wd = 1000
    im = Image.new("RGBA", (Wd + 40, Ht + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((20, 28, Wd + 20, Ht + 28), 36, fill=(0, 0, 0, 120)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((20, 20, Wd + 20, Ht + 20), 36, fill=(255, 255, 255, 248)); y = 60
    for (t, f, c), h in zip(ws, hs):
        d.text((20 + (Wd - _D.textlength(t, font=f)) / 2, y), t, font=f, fill=c); y += h
    return np.asarray(im, np.float32)

def arrow_img():
    im = Image.new("RGBA", (220, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = [(70, 10), (150, 10), (150, 110), (205, 110), (110, 210), (15, 110), (70, 110)]
    d.polygon(pts, fill=(255, 255, 255, 255)); d.polygon([(80, 22), (140, 22), (140, 122), (180, 122), (110, 195), (40, 122), (80, 122)], fill=(222, 24, 32, 255))
    return np.asarray(im, np.float32)

_PIP = {}
def pip_frame(seg, k):
    from pathlib import Path as _P
    f = P / "build" / "pip" / seg / f"{k:05d}.png"
    if not f.exists():
        fs = sorted((P / "build" / "pip" / seg).glob("*.png")); f = fs[-1] if fs else None
        if f is None: return None
    if f not in _PIP:
        if len(_PIP) > 40: _PIP.clear()
        _PIP[f] = np.asarray(Image.open(f).convert("RGBA"), np.float32)
    return _PIP[f]

def mark_img(kind, r):
    """footage mark (house style): red X over the bad option, green tick on ours; white outline so it reads on any shot"""
    sz = 2 * r + 40; im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = sz / 2
    if kind == "x":
        for col, w in (((255, 255, 255, 255), 64), ((222, 24, 32, 255), 44)):
            d.line((c - r, c - r, c + r, c + r), fill=col, width=w); d.line((c - r, c + r, c + r, c - r), fill=col, width=w)
    else:
        pts = [(c - r, c), (c - r * 0.25, c + r * 0.7), (c + r, c - r * 0.75)]
        for col, w in (((255, 255, 255, 255), 64), ((40, 190, 70, 255), 44)): d.line(pts, fill=col, width=w, joint="curve")
    return np.asarray(im, np.float32)

def blend(frame, layer, x, y, alpha=1.0):
    h, w = layer.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    l = layer[y0 - y:y1 - y, x0 - x:x1 - x]; a = l[..., 3:4] / 255.0 * alpha
    reg = frame[y0:y1, x0:x1].astype(np.float32); frame[y0:y1, x0:x1] = (reg * (1 - a) + l[..., :3] * a).astype(np.uint8)

def logo_blur(fr, box):
    """Skechers rule: hide the logo only, never the shoe. v2 (Mica: "visible smudge"): the logo strokes (pixels that stand out from
    the shoe's own colour inside the box) are filled from the fabric around them (cv2.inpaint), then a light feathered blur, so the
    spot reads as plain shoe fabric instead of a blurred patch."""
    import cv2
    x0, y0, x1, y1 = [int(v) for v in box]; x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(W, x1), min(H, y1)
    if x1 - x0 < 6 or y1 - y0 < 6: return
    reg = fr[y0:y1, x0:x1].copy(); h, w = reg.shape[:2]
    ell = np.zeros((h, w), np.uint8); cv2.ellipse(ell, (w // 2, h // 2), (max(1, w // 2 - 2), max(1, h // 2 - 2)), 0, 0, 360, 255, -1)
    med = np.median(reg[ell > 0].reshape(-1, 3), 0); dev = np.linalg.norm(reg.astype(np.float32) - med, axis=2)
    strokes = ((dev > max(28.0, np.percentile(dev[ell > 0], 70))) & (ell > 0)).astype(np.uint8) * 255
    strokes = cv2.dilate(strokes, np.ones((5, 5), np.uint8))
    fill = cv2.inpaint(reg, strokes, 6, cv2.INPAINT_TELEA)
    fill = cv2.GaussianBlur(fill, (0, 0), max(2.0, min(w, h) / 14))
    m = cv2.GaussianBlur(ell.astype(np.float32) / 255.0, (0, 0), max(2.0, min(w, h) / 10))[..., None]
    fr[y0:y1, x0:x1] = (fill.astype(np.float32) * m + reg.astype(np.float32) * (1 - m)).clip(0, 255).astype(np.uint8)

# ---------------------------------------------------------------- render
def srt_time(t): return f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(round(t % 1 * 1000)) % 1000:03d}"

def captions(hook, words, shots):
    secs = [s for t in [hook] + TAKES for s in json.load(open(P / "vo3" / f"{t}_final.json"))["sections"]]
    caps = [c for sec in secs for c in chunks(words, sec)]
    for i, c in enumerate(caps):
        nxt = caps[i + 1]["s"] if i + 1 < len(caps) else c["e"] + 0.3
        c["t0"] = 0.0 if i == 0 else max(0.0, c["s"] - 0.04); c["t1"] = nxt - 0.04 if nxt - c["e"] < 0.7 else c["e"] + 0.3
    return caps

def main():
    mode = sys.argv[1]
    if mode == "docaudio": return docaudio()
    hook = sys.argv[2]; preview = "--preview" in sys.argv
    audio, words, total, takepos = timeline(hook); shots = shots_for(hook, words, total)
    end_t0 = next(s["t"] for s in shots if s["src"] == "END")
    if end_t0 + EDL.END_CARD["dur"] > total:          # v2: the user's end card plays whole (9.95 s)
        extra = end_t0 + EDL.END_CARD["dur"] - total; audio = np.concatenate([audio, np.zeros(int((extra + 0.3) * SR))]); total += extra
        shots = shots_for(hook, words, total)
    caps = captions(hook, words, shots)
    end_t = next(s["t"] for s in shots if s["src"] == "END")
    if mode == "plan":
        for s in shots:
            txt = " / ".join(c["text"] for c in caps if s["t"] - 0.1 <= c["s"] < s["t"] + s["n"] / FPS - 0.1)
            flag = "  <-- SHORT" if s["n"] / FPS < 1.2 and not s["o"].get("burst") else ""
            print(f"{s['t']:6.2f} {s['n'] / FPS:5.2f}s  {Path(s['src']).name[:40]:40s} | {txt[:90]}{flag}")
        d = sorted(s["n"] / FPS for s in shots if s["src"] != "END"); used = [s["src"] for s in shots if not s["src"].startswith(("DOC:", "SITE:", "END", "STICK"))]
        dup = sorted({u for u in used if used.count(u) > 1})
        print(f"total {total:.1f}s, {len(shots)} shots, median {d[len(d) // 2]:.2f}s, min {d[0]:.2f}s; clips used twice: {dup}")
        return
    files = [render_shot(s, takepos, preview) for s in shots]
    lst = P / "build" / f"{hook}_concat.txt"; lst.write_text("".join(f"file '{f}'\n" for f in files))
    (P / "out").mkdir(exist_ok=True); tag = "_preview" if preview else "_raw"
    wav = P / "build" / f"{hook}_vo.wav"; sf.write(wav, audio[:int(total * SR)], SR)
    music = P / "build" / "music.wav"; mix = P / "build" / f"{hook}_mix.wav"
    if music.exists():
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-stream_loop", "-1", "-i", str(music), "-filter_complex",
                        f"[1:a]volume={EDL.MUSIC_DB}dB,afade=t=out:st={total - 1.5:.2f}:d=1.5[m];[0:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11[a]", "-map", "[a]", "-ar", str(SR), "-t", f"{total:.3f}", str(mix)], check=True)
    else:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", str(SR), str(mix)], check=True)
    out = P / "out" / f"COM569_{hook}{tag}.mp4"
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    scale = ["-vf", "scale=540:960"] if preview else []
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(mix), *scale,
                            "-c:v", "libx264", "-preset", "veryfast" if preview else "slow", "-crf", "24" if preview else "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    SH, SB_, SR_ = sticker_layers() if hasattr(EDL, "STICKER") else (None, None, None)
    stick = next((x for x in shots if x["src"] == "STICK"), None)
    logos = json.load(open(P / "build" / "logo_tracks.json")) if (P / "build" / "logo_tracks.json").exists() else {}
    nframes = shots[-1]["f1"]; hook_end = next(s["f0"] for s in shots if s["sec"] == "P1"); cache = {}
    HL = EDL.HEADLINE.get(hook); spdc = {}
    segm = EDL.DOCSEG
    pips = [(seg, takepos[segm[seg]["take"]] + segm[seg]["ss"], segm[seg]["dur"]) for seg in EDL.PIP if segm[seg]["take"] in takepos]
    pips = [(sg, 0.0 if p0 < 0.12 else p0, pd) for sg, p0, pd in pips]          # v2 (Mica: "Dr. Rodriguez only enters at 3 s"): on screen from frame 0
    lt3 = EDL.LOWER3.get(hook)
    if lt3 and lt3.get("at"): lt3 = dict(t0=takepos[lt3["at"]] + 0.15, t1=takepos[lt3["at"]] + lt3["d"])
    ARW = arrow_img(); ECARD = None if EDL.END_CARD.get("user") else end_card_img()
    def img(key, fn):
        if key not in cache: cache[key] = fn()
        return cache[key]
    for fi in range(nframes):
        raw = dec.stdout.read(W * H * 3)
        if len(raw) < W * H * 3: break
        fr = np.frombuffer(raw, np.uint8).reshape(H, W, 3).copy(); t = fi / FPS
        s = next(x for x in shots if x["f0"] <= fi < x["f1"]); o = s["o"]; lt = (fi - s["f0"]) / FPS
        # Skechers logos: boxes per source frame (build/logo_tracks.json, made by edit/logos.py)
        tr = logos.get(s["src"])
        if tr:
            if s["src"].startswith("DOC:"): st = max(0.0, doc_inpoint(s, takepos)[0]) + lt
            else: st = s["ss"] + 2 / 30 + lt * spdc.setdefault(id(s), eff_spd(s))
            z = o.get("z", 1.0); sc = max(W * z / tr["w"], H * z / tr["h"])
            ox, oy = (tr["w"] * sc - W) * o.get("fx", 0.5), (tr["h"] * sc - H) * o.get("fy", 0.5)
            for b in tr.get(str(round(st * 30)), []):
                logo_blur(fr, (b[0] * sc - ox, b[1] * sc - oy, b[2] * sc - ox, b[3] * sc - oy))
        if o.get("flash") and lt < 8 / FPS:
            a = (1 - lt * FPS / 8) * 0.8; fr = (fr.astype(np.float32) * (1 - a) + np.array([255, 244, 225]) * a).astype(np.uint8)
        if o.get("zoomblur") and lt < 4 / FPS:
            fr = np.array(Image.fromarray(fr).filter(ImageFilter.GaussianBlur(10 * (1 - lt * FPS / 4))))
        mk = o.get("mark")
        if mk and lt >= mk.get("at", 0) and s["src"] not in ("END", "STICK"):
            im = img(("mk", mk["kind"], mk["r"]), lambda: mark_img(mk["kind"], mk["r"])); k = min(1.0, (lt - mk.get("at", 0)) / 0.12)
            blend(fr, im, mk["x"] - im.shape[1] // 2, mk["y"] - im.shape[0] // 2, alpha=k)
        if o.get("dim"): fr = (fr.astype(np.float32) * o["dim"]).astype(np.uint8)
        for seg, p0, pd in pips:                           # Dr. Sara Adams cut out in the corner (reference hook layout)
            if p0 <= t < p0 + pd - 0.05:
                pf = pip_frame(seg, int(round((t - p0) * 30)))
                if pf is not None: blend(fr, pf, EDL.PIP[seg].get("x", -60), H - pf.shape[0] + EDL.PIP[seg].get("dy", 0))
        if o.get("title"):
            tt = o["title"]; n = int(len(tt) * min(1.0, lt / 0.7)) + 1
            im = img(("ttl", n), lambda: title_img(tt, n)); blend(fr, im, 0, o.get("title_y", 760))
        if s["src"] == "END":                              # house end card over our shoe, pulsing red arrow toward the link
            if EDL.END_CARD.get("user"): pass                  # the user's end card plays whole and untouched
            elif lt > 0.4:
                ph = 0.5 + 0.5 * np.sin((lt - 0.4) * 2 * np.pi * 1.4); blend(fr, ARW, (W - ARW.shape[1]) // 2, EDL.END_CARD.get("arrow_y", 1330) + int(18 * ph))
        elif s["src"] == "STICK":
            def pop(im_, cy, t0):
                if lt < t0: return
                k = min(1.0, (lt - t0) / 0.27); sc = 1.7 - 0.7 * k
                im2 = im_.resize((int(im_.width * sc), int(im_.height * sc)), Image.LANCZOS) if k < 1 else im_
                blend(fr, np.asarray(im2, np.float32), (W - im2.width) // 2, cy - im2.height // 2, alpha=min(1.0, k * 1.5))
            pop(SH, 640, 0.0); pop(SB_, 880, 0.12); pop(SR_, 1150, 0.7)
        else:
            hl_on = bool(HL) and t < HL.get("until", 3.0)
            if hl_on:
                im = img(("hl", hook), lambda: headline(HL["text"], HL["red"])); blend(fr, im, (W - im.shape[1]) // 2, HL.get("y", 300))
            if lt3 and lt3["t0"] <= t < lt3["t1"]:
                im = img(("lt3", hook), lambda: lower_third("Dr. Rodriguez, DPM", "PODIATRIST PHYSICIAN"))
                x3 = 420 if any(p0 <= t < p0 + pd for _, p0, pd in pips) else (W - im.shape[1]) // 2
                blend(fr, im, x3, 1250 if x3 == 420 else 1150, alpha=min(1.0, (t - lt3["t0"]) / 0.2))
            lab = o.get("label")
            if lab and lt >= lab.get("at", 0):
                im = img(("lab", lab["name"], lab["score"]), lambda: score_label(lab)); k = min(1.0, (lt - lab.get("at", 0)) / 0.15)
                blend(fr, im, (W - im.shape[1]) // 2, lab.get("y", 1180), alpha=k)
            sup = o.get("super")
            if sup:
                im = img(("sup", sup), lambda: super_label(sup)); blend(fr, im, (W - im.shape[1]) // 2, o.get("sup_y", 320))
            if not hl_on and not o.get("title") and not (lab and lt >= lab.get("at", 0) and not lab.get("caps")):
                for c in caps:
                    if stick and stick["t"] - 0.06 <= c["s"] < stick["t"] + stick["n"] / FPS - 0.06: continue
                    if c["t0"] <= t < c["t1"] and c["s"] < end_t - 0.05:
                        im = img(("cap", c["text"]), lambda: cap_image(c["text"])); cy = o.get("cap_y", 520 if o.get("cap") == "top" else 1360)
                        blend(fr, im, (W - im.shape[1]) // 2, cy - im.shape[0] // 2); break
        enc.stdin.write(fr.tobytes())
    enc.stdin.close(); enc.wait(); dec.wait()
    with open(P / "out" / f"COM569_{hook}.srt", "w") as fh:
        n = 0
        for c in caps:
            if c["s"] >= end_t - 0.05: continue
            n += 1; fh.write(f"{n}\n{srt_time(c['t0'])} --> {srt_time(c['t1'])}\n{c['text']}\n\n")
    json.dump([dict(t=round(s["t"], 2), d=round(s["n"] / FPS, 2), src=s["src"], anchor=s["anchor"]) for s in shots], open(P / "build" / f"{hook}_shots.json", "w"), indent=0)
    print("wrote", out, f"{total:.1f}s")

if __name__ == "__main__": main()
