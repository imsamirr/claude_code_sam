"""COM527 builder (copied from COM514's) (built as COM511 for v1) (adapted from COM389's): hook take + four body takes, hard cuts on the phrase, presenter shots
lip-synced to the timeline (DOC:<seg>), reference-style captions (black bold on white rounded boxes), score labels on the
presenter's rival shots, numbered feature supers, hook headline 0-3 s, offer sticker + end card, Skechers logo blur,
mix to -15 LUFS, SRT.
    python edit/build.py plan H1              # shot table with durations (no render)
    python edit/build.py docaudio             # cut the presenter audio segments (gen/doc/<seg>.wav) for lip-sync
    python edit/build.py render H1 [--preview]
Run from ads/video/projects/com527."""
import hashlib, json, re, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = Path(__file__).resolve().parent; P = HERE.parent
sys.path.insert(0, str(HERE))
import edl538 as EDL
FPS, W, H, SR = 30, 1080, 1920, 48000
SHOTS = P / "build" / "shots"; SHOTS.mkdir(parents=True, exist_ok=True)
FONTS = P.parent.parent / "fonts"
FONT = str(FONTS / "TikTokSans-800.ttf"); HEAVY = str(FONTS / "Montserrat-900.ttf")
norm = lambda s: re.sub(r"[^a-z0-9$%]", "", s.lower())
TAKES = ["body"]
GAP_HOOK, GAP_BODY, END_HOLD = 0.24, 0.42, 0.5

# ---------------------------------------------------------------- timeline
def timeline(hook):
    """VO of hook + body takes; words[sec] with timeline times; takepos[take] = timeline start of that take"""
    words, parts, t, takepos = {}, [np.zeros(int(0.06 * SR))], 0.06, {}
    seq = [(hook, GAP_HOOK)] + [(k, GAP_BODY if i < len(TAKES) - 1 else 0.0) for i, k in enumerate(TAKES)]
    for take, gap in seq:
        a, sr = sf.read(HERE / "vo3" / f"{take}_final.wav"); a = a if a.ndim == 1 else a.mean(1)
        j = json.load(open(HERE / "vo3" / f"{take}_final.json")); takepos[take] = t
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
    k = 0
    while k < len(out):                                # "even" list bursts share their span equally
        if out[k]["o"].get("even"):
            j = k
            while j < len(out) and out[j]["o"].get("even"): j += 1
            t0, t1 = out[k]["t"], (out[j]["t"] if j < len(out) else total)
            for m in range(k, j): out[m]["t"] = t0 + (t1 - t0) * (m - k) / (j - k)
            k = j
        else: k += 1
    lim = getattr(EDL, "AUTOSPLIT", None)
    if lim:                                            # same take continues with a punch-in at the word nearest the middle
        allw = sorted(w["s"] - 0.06 for ws in words.values() for w in ws)
        k = 0
        while k < len(out):
            s = out[k]; t1 = out[k + 1]["t"] if k + 1 < len(out) else total
            if (t1 - s["t"]) > lim and not s["src"].startswith(("DOC:", "END", "STICK")) and not s["o"].get("nosplit"):
                mid = (s["t"] + t1) / 2; c = [w for w in allw if s["t"] + 1.0 <= w <= t1 - 1.0]
                if c:
                    w = min(c, key=lambda x: abs(x - mid)); o2 = dict(s["o"]); o2.pop("mark", None) if not s["o"].get("mark_both") else None
                    o2["z"] = round(min(1.45, s["o"].get("z", 1.0) * 1.18), 3); o2["fy"] = s["o"].get("fy", 0.5); o2["burst"] = 1
                    out.insert(k + 1, dict(anchor=s["anchor"] + "+", sec=s["sec"], src=s["src"], ss=s["ss"] + (w - s["t"]) * s["o"].get("spd", 1.0), o=o2, t=w)); continue
            k += 1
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
    seg = s["src"][4:]; m = json.load(open(P / "gen" / "doc" / "segments.json"))[seg]
    v2 = P / "gen" / "doc2" / f"{seg}.mp4"          # v2: Kling avatar re-sync (same audio, same in-points); v1 OmniHuman clips jumped
    v1 = P / "gen" / "doc" / f"{seg}.mp4"
    if not v1.exists(): v1 = P / "gen" / "doc" / f"src_{seg}.mp4"; print("WARNING no lip-sync yet, using source take for", seg)
    return s["t"] - (takepos[m["take"]] + m["take_t0"]), v2 if v2.exists() else v1

# ---------------------------------------------------------------- shots
def dur_of(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout or 0)

def dims_of(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip().split(",")
    return int(r[0]), int(r[1])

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
        if s["src"] == "END": src, ss = EDL.END_CARD["video"], 0.0
        elif s["src"] == "STICK": src, ss = EDL.STICKER["bg"], EDL.STICKER["bg_ss"]
        else: src, ss = s["src"], s["ss"]
        p = (P / src).resolve()
    key = hashlib.md5(json.dumps(["v5", str(p), round(ss, 3), s["n"], o, preview, p.stat().st_mtime if p.exists() else 0], sort_keys=True).encode()).hexdigest()[:12]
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
        sw, sh = dims_of(p); grow = max(W * z / sw, H * z / sh)          # resolution gate (SKILL.md step 8): Lanczos + unsharp on enlarged shots
        vf += [f"scale={round(W * z)}:{round(H * z)}:force_original_aspect_ratio=increase:flags=lanczos+accurate_rnd+full_chroma_int", f"crop={W}:{H}:(iw-{W})*{fx}:(ih-{H})*{fy}", f"fps={FPS}", "setsar=1"]
        if grow > 1.05: vf.append(f"unsharp=5:5:{0.45 if grow < 1.3 else 0.7 if grow < 1.7 else 0.85}:5:5:0.0")
        if o.get("gray"): vf.append("hue=s=0.25,eq=brightness=-0.04")
        if s["src"] == "STICK": vf.append("gblur=sigma=18,eq=brightness=-0.12")
        vf.append("tpad=stop_mode=clone:stop_duration=3")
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

CAPAUTO = {}
CAP = dict(size=84, padx=28, pady=12, rad=24, maxw=920)          # v2 (user 2026-12-15 "make the text bigger"): 66 -> 84 px
_D = ImageDraw.Draw(Image.new("RGB", (1, 1)))
STOP = {"a", "an", "the", "and", "or", "on", "in", "at", "to", "for", "of", "by", "with", "my", "your", "their", "our", "those", "these", "that", "as", "is", "was", "are", "be", "not", "do", "you", "they", "i", "so", "but", "from", "than", "which", "where", "how", "what", "can", "will", "have", "had", "get", "right", "every", "under", "over", "just", "it's", "its", "you've", "you're", "i'm", "i'll", "there", "this"}
def chunks(words, sec):
    """reference captions: 2-3 words (<= ~20 characters), broken at punctuation; names and offer phrases stay whole; no dangling function word"""
    ws = words[sec]; toks = [norm(w["w"]) for w in ws]; glue = set(); gstart = set()
    for ph in ("HSA and FSA eligible", "Ortho Stretch Cushion Shoe", "30-day money-back guarantee", "On Clouds", "Dr. Paul"):
        pt = [norm(x) for x in ph.split()]
        for i in range(len(toks) - len(pt) + 1):
            if toks[i:i + len(pt)] == pt: glue.update(range(i, i + len(pt) - 1)); gstart.add(i)
    punct = lambda i: bool(re.search(r"[.,?!:]$", ws[i]["w"])); L = lambda c: len(" ".join(ws[k]["w"] for k in c))
    out, cur = [], []
    for i in range(len(ws)):
        if i in gstart and cur: out.append(cur); cur = []
        cur.append(i)
        if i in glue: continue
        nxt = len(ws[i + 1]["w"]) if i + 1 < len(ws) else 0
        if punct(i) or len(cur) >= 3 or L(cur) + 1 + nxt > 20: out.append(cur); cur = []
    if cur: out.append(cur)
    stop = {norm(x) for x in STOP}
    for k in range(len(out) - 1):                       # a dangling function word moves to the next chunk when that stays short
        last = out[k][-1]
        if len(out[k]) > 1 and toks[last] in stop and not punct(last) and last - 1 not in glue and out[k + 1][0] not in gstart and len(out[k + 1]) <= 2 and L([last] + out[k + 1]) <= 22:
            out[k + 1].insert(0, out[k].pop())
    k = 0
    while k < len(out):                                  # one-word orphans join a neighbour (unless they are a sentence of their own)
        if len(out[k]) == 1 and not (punct(out[k][0]) and (k == 0 or punct(out[k - 1][-1]))):
            if k + 1 < len(out) and not punct(out[k][0]) and L(out[k] + out[k + 1]) <= 24: out[k + 1] = out[k] + out[k + 1]; out.pop(k); continue
            if k > 0 and not punct(out[k - 1][-1]) and L(out[k - 1] + out[k]) <= 24: out[k - 1] += out[k]; out.pop(k); continue
        k += 1
    res = []
    for c in out:
        txt = " ".join(ws[k]["w"] for k in c); txt = re.sub(r"[.,:]$", "", txt) if not txt.endswith("?") else txt
        for x, y in getattr(EDL, "CAPTION_FIX", {}).items(): txt = txt.replace(x, y)          # on-screen wording the user asked for (the voice is unchanged)
        res.append(dict(sec=sec, text=txt, s=ws[c[0]]["s"], e=ws[c[-1]]["e"]))
    return res

def cutout(png, width):
    """whole-shoe cut-out from a chroma-green product image: key the green, despill, crop to the shoe, soft shadow; RGBA float32 at `width` px"""
    a = np.asarray(Image.open(P / png).convert("RGB"), np.float32); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    k = np.clip((g - np.maximum(r, b) - 18) / 50, 0, 1); alpha = 1 - k; g2 = np.minimum(g, np.maximum(r, b) + 6)
    rgba = np.dstack([r, g2, b, alpha * 255]).astype(np.uint8); im = Image.fromarray(rgba, "RGBA")
    al = Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2)); im.putalpha(al)
    im = im.crop(al.point(lambda v: 255 if v > 40 else 0).getbbox()); im = im.resize((width, round(width * im.height / im.width)), Image.LANCZOS)
    pad = 40; out = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0)); sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 150), (pad, pad + 14), im.split()[3]); out = Image.alpha_composite(out, sh.filter(ImageFilter.GaussianBlur(14))); out.alpha_composite(im, (pad, pad))
    return np.asarray(out, np.float32)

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
    """reference caption system (podcast clip): white bold sentence case, no box, dark outline + soft shadow; 84 px (floor 83)"""
    size = CAP["size"]; f = ImageFont.truetype(FONT, size)
    while max(_D.textlength(w, font=f) for w in text.split()) > CAP["maxw"]: size -= 4; f = ImageFont.truetype(FONT, size)
    lines = [" ".join(l) for l in wrap(text, f, CAP["maxw"])]; asc, desc = f.getmetrics(); lh = asc + desc + 6
    Wd = int(max(_D.textlength(l, font=f) for l in lines)) + 80; Ht = lh * len(lines) + 60
    sh = Image.new("RGBA", (Wd, Ht), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    for i, l in enumerate(lines): ds.text(((Wd - _D.textlength(l, font=f)) / 2, 30 + i * lh + 5), l, font=f, fill=(0, 0, 0, 200), stroke_width=7, stroke_fill=(0, 0, 0, 200))
    im = sh.filter(ImageFilter.GaussianBlur(7)); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines): d.text(((Wd - _D.textlength(l, font=f)) / 2, 30 + i * lh), l, font=f, fill=(255, 255, 255, 255), stroke_width=5, stroke_fill=(0, 0, 0, 255))
    return np.asarray(im, np.float32)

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
    f = ImageFont.truetype(HEAVY, 82); lines = wrap(text, f, 960)          # ledger: hook text >= 78 px
    if len(lines) > 4: f = ImageFont.truetype(HEAVY, 78); lines = wrap(text, f, 980)
    cols = {norm(w): (214, 20, 34) for w in red}
    return np.asarray(boxes(lines, f, padx=22, pady=8, rad=10, colors=cols), np.float32)

def lower_third(name, cred):
    f1, f2 = ImageFont.truetype(HEAVY, 66), ImageFont.truetype(FONT, 52)
    w = int(max(_D.textlength(name, font=f1), _D.textlength(cred, font=f2))) + 80; im = Image.new("RGBA", (w + 30, 226), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 10, w + 10, 216), 20, fill=(255, 255, 255, 245)); d.rectangle((10, 10, 28, 216), fill=(20, 40, 90, 255))
    d.text((52, 26), name, font=f1, fill=(20, 40, 90)); d.text((52, 124), cred, font=f2, fill=(60, 60, 60))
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

def tag_img(text):
    """hanging price tag on a rival shoe (the reference's $149.99 tag); digits, our drawing"""
    f = ImageFont.truetype(HEAVY, 86); w = int(_D.textlength(text, font=f)) + 120; h = 150
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((24, 28, w + 16, h + 24), 22, fill=(0, 0, 0, 110)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((16, 16, w + 16, h + 16), 22, fill=(250, 246, 235, 255), outline=(120, 110, 90, 255), width=4)
    d.ellipse((40, 16 + h // 2 - 14, 68, 16 + h // 2 + 14), fill=(90, 90, 90, 255)); d.text((88, 16 + (h - 104) // 2), text, font=f, fill=(20, 20, 20))
    return np.asarray(im, np.float32)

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

def badge_img(top, big):
    """small calendar tile drawn over b-roll (v2: the full-screen calendar card was replaced by b-roll, user 2026-12-21)"""
    w, h = 300, 330; im = Image.new("RGBA", (w + 30, h + 30), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((18, 24, w + 18, h + 24), 34, fill=(0, 0, 0, 120)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((10, 10, w + 10, h + 10), 34, fill=(255, 255, 255, 255)); d.rounded_rectangle((10, 10, w + 10, 120), 34, fill=(205, 22, 34, 255)); d.rectangle((10, 80, w + 10, 120), fill=(205, 22, 34, 255))
    f1, f2 = ImageFont.truetype(HEAVY, 64), ImageFont.truetype(HEAVY, 170)
    d.text((10 + (w - _D.textlength(top, font=f1)) / 2, 24), top, font=f1, fill="white"); d.text((10 + (w - _D.textlength(big, font=f2)) / 2, 118), big, font=f2, fill=(30, 30, 30))
    return np.asarray(im, np.float32)

def blend(frame, layer, x, y, alpha=1.0):
    h, w = layer.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    l = layer[y0 - y:y1 - y, x0 - x:x1 - x]; a = l[..., 3:4] / 255.0 * alpha
    reg = frame[y0:y1, x0:x1].astype(np.float32); frame[y0:y1, x0:x1] = (reg * (1 - a) + l[..., :3] * a).astype(np.uint8)

def logo_blur(fr, box):
    """Skechers rule: pixelate + blur inside a feathered ellipse over the logo only"""
    x0, y0, x1, y1 = [int(v) for v in box]; x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(W, x1), min(H, y1)
    if x1 - x0 < 6 or y1 - y0 < 6: return
    reg = Image.fromarray(fr[y0:y1, x0:x1]); sm = reg.resize((max(1, (x1 - x0) // 14), max(1, (y1 - y0) // 14)), Image.BILINEAR).resize(reg.size, Image.NEAREST).filter(ImageFilter.GaussianBlur(6))
    m = Image.new("L", reg.size, 0); ImageDraw.Draw(m).ellipse((2, 2, reg.size[0] - 2, reg.size[1] - 2), fill=255); m = m.filter(ImageFilter.GaussianBlur(4))
    fr[y0:y1, x0:x1] = np.asarray(Image.composite(sm, reg, m))

# ---------------------------------------------------------------- render
def srt_time(t): return f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(round(t % 1 * 1000)) % 1000:03d}"

def captions(hook, words, shots):
    secs = [hook] + [s for t in TAKES for s in json.load(open(HERE / "vo3" / f"{t}_final.json"))["sections"]]
    caps = [c for sec in secs for c in chunks(words, sec)]
    for i, c in enumerate(caps):
        nxt = caps[i + 1]["s"] if i + 1 < len(caps) else c["e"] + 0.3
        c["t0"] = max(0.0, c["s"] - 0.06); c["t1"] = nxt - 0.06 if nxt - c["e"] < 0.7 else c["e"] + 0.3      # same 0.06 s lead as the shots: caption and picture change on the same frame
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
    out = P / "out" / f"COM538_{hook}{tag}.mp4"
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    scale = ["-vf", "scale=540:960"] if preview else []
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(mix), *scale,
                            "-c:v", "libx264", "-preset", "veryfast" if preview else "slow", "-crf", "24" if preview else "15", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    SH = SB_ = SR_ = None
    stick = next((x for x in shots if x["src"] == "STICK"), None)
    logos = json.load(open(P / "build" / "logo_tracks.json")) if (P / "build" / "logo_tracks.json").exists() else {}
    global CAPAUTO
    CAPAUTO = json.load(open(P / "build" / "cap_auto.json")) if (P / "build" / "cap_auto.json").exists() else {}
    nframes = shots[-1]["f1"]; hook_end = next(s["f0"] for s in shots if s["sec"] == "P1"); cache = {}
    HL = EDL.HEADLINE.get(hook); spdc = {}
    def img(key, fn):
        if key not in cache: cache[key] = fn()
        return cache[key]
    ovl = []                                               # product cut-outs over a presenter shot (EDL.OVERLAYS), each from its word to the next
    for a0, a1, png in getattr(EDL, "OVERLAYS", {}).get(hook, []):
        s0, i0 = find(words, a0); t_end = (lambda q: words[q[0]][q[1]]["s"] - 0.06)(find(words, a1)) if a1 else words[s0][-1]["e"] + 0.25
        ovl.append((words[s0][i0]["s"] - 0.06, t_end, cutout(png, EDL.OVERLAY_BOX["w"])))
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
        bd = o.get("badge")
        if bd and lt >= bd.get("at", 0):
            im = img(("bd", bd["top"], bd["big"]), lambda: badge_img(bd["top"], bd["big"])); k = min(1.0, (lt - bd.get("at", 0)) / 0.2); sc = 1.25 - 0.25 * k
            im2 = np.asarray(Image.fromarray(im.astype(np.uint8)).resize((int(im.shape[1] * sc), int(im.shape[0] * sc)), Image.LANCZOS), np.float32)
            blend(fr, im2, bd.get("x", 540) - im2.shape[1] // 2, bd.get("y", 760) - im2.shape[0] // 2, alpha=k)
        tg = o.get("tag")
        if tg and lt >= tg.get("at", 0):
            im = img(("tag", tg["text"]), lambda: tag_img(tg["text"])); k = min(1.0, (lt - tg.get("at", 0)) / 0.15)
            blend(fr, im, tg.get("x", 540) - im.shape[1] // 2, tg.get("y", 900) - im.shape[0] // 2, alpha=k)
        mk = o.get("mark")
        if mk and lt >= mk.get("at", 0) and s["src"] not in ("END", "STICK"):
            im = img(("mk", mk["kind"], mk["r"]), lambda: mark_img(mk["kind"], mk["r"])); k = min(1.0, (lt - mk.get("at", 0)) / 0.12)
            blend(fr, im, mk["x"] - im.shape[1] // 2, mk["y"] - im.shape[0] // 2, alpha=k)
        for o0, o1, oim in ovl:
            if o0 <= t < o1:
                k = min(1.0, (t - o0) / 0.13); sc = 1.12 - 0.12 * k
                im2 = oim if k >= 1 else np.asarray(Image.fromarray(oim.astype(np.uint8), "RGBA").resize((int(oim.shape[1] * sc), int(oim.shape[0] * sc)), Image.LANCZOS), np.float32)
                blend(fr, im2, EDL.OVERLAY_BOX["cx"] - im2.shape[1] // 2, EDL.OVERLAY_BOX["cy"] - im2.shape[0] // 2, alpha=min(1.0, k * 1.6))
        if s["src"] == "END": pass                         # the user's end card, nothing drawn over it
        elif s["src"] == "STICK":
            def pop(im_, cy, t0):
                if lt < t0: return
                k = min(1.0, (lt - t0) / 0.27); sc = 1.7 - 0.7 * k
                im2 = im_.resize((int(im_.width * sc), int(im_.height * sc)), Image.LANCZOS) if k < 1 else im_
                blend(fr, np.asarray(im2, np.float32), (W - im2.width) // 2, cy - im2.height // 2, alpha=min(1.0, k * 1.5))
            pop(SH, 640, 0.0); pop(SB_, 880, 0.12); pop(SR_, 1150, 0.7)
        else:
            hl_on = HL and t < HL.get("until", 3.0)
            if hl_on:
                im = img(("hl", hook), lambda: headline(HL["text"], HL["red"])); blend(fr, im, (W - im.shape[1]) // 2, HL.get("y", 300))
            lt3 = EDL.LOWER3.get(hook)
            if lt3 and lt3["t0"] <= t < lt3["t1"]:
                im = img(("lt3", hook), lambda: lower_third(*lt3["text"])); blend(fr, im, lt3.get("x", 40), lt3.get("y", 1180), alpha=min(1.0, (t - lt3["t0"]) / 0.2))
            lab = o.get("label")
            if lab and lt >= lab.get("at", 0):
                im = img(("lab", lab["name"], lab["score"]), lambda: score_label(lab)); k = min(1.0, (lt - lab.get("at", 0)) / 0.15)
                blend(fr, im, (W - im.shape[1]) // 2, lab.get("y", 1180), alpha=k)
            sup = o.get("super")
            if sup:
                im = img(("sup", sup), lambda: super_label(sup)); blend(fr, im, (W - im.shape[1]) // 2, o.get("sup_y", 320))
            if not hl_on and not (lab and lt >= lab.get("at", 0) and not lab.get("caps")):
                for c in caps:
                    if stick and stick["t"] - 0.06 <= c["s"] < stick["t"] + stick["n"] / FPS - 0.06: continue
                    if c["t0"] <= t < c["t1"] and c["s"] < end_t - 0.05:
                        im = img(("cap", c["text"]), lambda: cap_image(c["text"])); cy = o.get("cap_y", 520 if o.get("cap") == "top" else CAPAUTO.get(s["anchor"] + "|" + s["src"], 1470))
                        blend(fr, im, (W - im.shape[1]) // 2, cy - im.shape[0] // 2); break
        enc.stdin.write(fr.tobytes())
    enc.stdin.close(); enc.wait(); dec.wait()
    with open(P / "out" / f"COM538_{hook}.srt", "w") as fh:
        n = 0
        for c in caps:                                   # the SRT keeps the lines spoken over the end card (nothing is drawn on the card itself)
            n += 1; fh.write(f"{n}\n{srt_time(c['t0'])} --> {srt_time(c['t1'])}\n{c['text']}\n\n")
    json.dump([dict(t=round(s["t"], 2), d=round(s["n"] / FPS, 2), src=s["src"], anchor=s["anchor"]) for s in shots], open(P / "build" / f"{hook}_shots.json", "w"), indent=0)
    print("wrote", out, f"{total:.1f}s")

if __name__ == "__main__": main()
