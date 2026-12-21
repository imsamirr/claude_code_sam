"""COM556 builder (from COM389): hook take + shared body, hard cuts on the phrase, captions in the base ad's system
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
import edl556 as EDL
FPS, W, H, SR = 30, 1080, 1920, 48000
SHOTS = P / "build" / "shots"; SHOTS.mkdir(parents=True, exist_ok=True)
FONT = str(P.parent.parent / "fonts" / "TikTokSans-800.ttf")
norm = lambda s: re.sub(r"[^a-z0-9$%]", "", s.lower())

# ---------------------------------------------------------------- timeline
def timeline(hook):
    words, parts, t = {}, [np.zeros(int(0.08 * SR))], 0.08
    for take, gap in ((hook, 0.26), ("bodyA", 0.24), ("bodyB", 0.0)):
        a, sr = sf.read(HERE / "vo3" / f"{take}_final.wav"); a = a if a.ndim == 1 else a.mean(1)
        j = json.load(open(HERE / "vo3" / f"{take}_final.json"))
        for sec, ws in j["sections"].items(): words[sec] = [{**w, "s": w["s"] + t, "e": w["e"] + t} for w in ws]
        parts += [a, np.zeros(int(gap * SR))]; t += len(a) / SR + gap
    total = t + 4.2                                   # end card holds through the CTA line + ~4 s
    parts.append(np.zeros(int(4.4 * SR)))
    return np.concatenate(parts), words, total

def find(words, anchor):
    sec, ph = anchor.split("|"); toks = [norm(x) for x in ph.split()]; ws = words[sec]
    for i in range(len(ws) - len(toks) + 1):
        if [norm(x["w"]) for x in ws[i:i + len(toks)]] == toks: return sec, i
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
    key = hashlib.md5(json.dumps(["v4", s["src"], s["ss"], s["n"], o, preview], sort_keys=True).encode()).hexdigest()[:12]
    out = SHOTS / f"{key}.mp4"
    if out.exists() and out.stat().st_size > 1000: return out
    enc = ["-an", "-c:v", "libx264", "-preset", "veryfast" if preview else "medium", "-crf", "20" if preview else "15", "-pix_fmt", "yuv420p", "-r", str(FPS), "-frames:v", str(s["n"]), str(out)]
    if s["src"].startswith("SITE:"):
        png = site_strip(s["src"][5:]); ih = Image.open(png).height; pan = max(0, ih - 1920)
        vf = f"crop=1080:1920:0:'min({pan},{pan}*t/{max(d, 0.1):.3f})',scale=1080:1920,fps={FPS}"
        cmd = ["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{d + 0.2:.3f}", "-i", str(png), "-vf", vf] + enc
    else:
        special = {"END": EDL.END_CARD, "STICK": EDL.STICKER}.get(s["src"])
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
    """2-4 word caption chunks, broken at punctuation; no one-word orphans"""
    ws = words[sec]; out, cur = [], []
    for i, w in enumerate(ws):
        cur.append(i); txt = " ".join(ws[k]["w"] for k in cur)
        end = bool(re.search(r"[.,?!]$", w["w"]))
        if end or len(cur) >= 4 or len(txt) >= 21: out.append(cur); cur = []
    if cur: out.append(cur)
    STOP = {"a", "an", "the", "and", "or", "on", "in", "at", "to", "for", "of", "by", "with", "my", "your", "their", "our", "those", "these", "that", "as", "is", "was", "are", "be", "not", "do", "you", "they", "i", "so", "but", "from", "than", "which", "where", "how", "what", "can", "will", "have", "had", "get", "full", "during", "before", "after", "right", "every", "under", "over", "two", "three", "nine", "hands-down", "completely"}
    for k in range(len(out) - 1):                                  # a caption never ends on a dangling function word
        while len(out[k]) > 1 and norm(ws[out[k][-1]]["w"]) in {norm(x) for x in STOP} and not re.search(r"[.,?!]$", ws[out[k][-1]]["w"]) and len(out[k + 1]) < 5:
            out[k + 1].insert(0, out[k].pop())
    k = 0
    while k < len(out):                                            # merge one-word chunks into a neighbour
        if len(out[k]) == 1 and len(out) > 1:
            prev_ok = k > 0 and not re.search(r"[.?!]$", ws[out[k - 1][-1]]["w"]) and len(out[k - 1]) < 5
            if prev_ok: out[k - 1] += out[k]; out.pop(k); continue
            if k + 1 < len(out) and not re.search(r"[.?!]$", ws[out[k][-1]]["w"]) and len(out[k + 1]) < 5: out[k + 1] = out[k] + out[k + 1]; out.pop(k); continue
        k += 1
    res = []
    for c in out:
        txt = " ".join(ws[k]["w"] for k in c); txt = re.sub(r"[.,]$", "", txt).replace(",", "") if not txt.endswith("?") else txt
        res.append(dict(sec=sec, text=txt, s=ws[c[0]]["s"], e=ws[c[-1]]["e"]))
    return res

def cap_image(text, green=()):
    f = ImageFont.truetype(FONT, CAP["size"]); toks = text.split(); lines, cur = [], []
    for t in toks:
        if cur and _D.textlength(" ".join(cur + [t]), font=f) > CAP["maxw"]: lines.append(cur); cur = [t]
        else: cur.append(t)
    lines.append(cur)
    if len(lines) == 1 and len(toks) >= 4 and _D.textlength(text, font=f) > 560:      # two balanced lines like the base ad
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
    """end card rows (words from StefanBrain) inside the 4:5 safe area; returns static RGBA layer + arrow sprite"""
    C = EDL.END_CARD; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def fit(t, size, maxw, font=FONT):
        f = ImageFont.truetype(font, size)
        while _D.textlength(t, font=f) > maxw: size -= 2; f = ImageFont.truetype(font, size)
        return f
    def row(t, y, size, fg, bg, maxw=940, padx=34, pady=20, rad=26):
        f = fit(t, size, maxw - 2 * padx); w = _D.textlength(t, font=f); a, de = f.getmetrics(); h = a + de + 2 * pady
        x0 = (W - w) / 2 - padx
        if bg: d.rounded_rectangle((x0, y, x0 + w + 2 * padx, y + h), rad, fill=bg)
        d.text(((W - w) / 2, y + pady - 2), t, font=f, fill=fg); return y + h
    offer_a, _, offer_b = C["offer"].partition(": ")
    y = row(offer_a.upper(), 330, 78, (255, 255, 255), (150, 14, 30, 255))
    y = row(offer_b, y + 18, 104, (150, 14, 30), (255, 255, 255, 255))
    y = row(C["guarantee"], y + 28, 56, (0, 0, 0), (255, 255, 255, 240), pady=14, rad=18)
    row(C["trust"], y + 16, 46, (255, 255, 255), (20, 40, 90, 235), pady=12, rad=16)
    row(C["cta"], 1470, 74, (255, 255, 255), (232, 24, 32, 255), maxw=640, padx=60, pady=24, rad=60)
    ar = Image.new("RGBA", (200, 200), (0, 0, 0, 0)); da = ImageDraw.Draw(ar)
    da.polygon([(70, 10), (130, 10), (130, 100), (180, 100), (100, 190), (20, 100), (70, 100)], fill=(232, 24, 32, 255), outline=(255, 255, 255, 255), width=6)
    return np.asarray(im, np.float32), ar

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

# ---------------------------------------------------------------- render
def srt_time(t): return f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(round(t % 1 * 1000)) % 1000:03d}"

def main():
    mode, hook = sys.argv[1], sys.argv[2]; preview = "--preview" in sys.argv
    audio, words, total = timeline(hook); shots = shots_for(hook, words, total)
    end_t = next(s["t"] for s in shots if s["src"] == "END")
    caps = [c for sec in [hook, "P1", "P2", "P3", "P4", "P5"] for c in chunks(words, sec)]
    for i, c in enumerate(caps):
        nxt = caps[i + 1]["s"] if i + 1 < len(caps) else c["e"] + 0.3
        c["t0"] = max(0.0, c["s"] - 0.04); c["t1"] = nxt - 0.04 if nxt - c["e"] < 0.7 else c["e"] + 0.3
    if mode == "plan":
        for s in shots:
            txt = " ".join(c["text"] for c in caps if s["t"] - 0.1 <= c["s"] < s["t"] + s["n"] / FPS - 0.1)
            flag = "  <-- SHORT" if s["n"] / FPS < 1.2 and not s["o"].get("burst") else ""
            print(f"{s['t']:6.2f} {s['n'] / FPS:5.2f}s  {Path(s['src']).name[:46]:46s} | {txt[:70]}{flag}")
        d = sorted(s["n"] / FPS for s in shots if s["src"] != "END"); print(f"total {total:.1f}s, {len(shots)} shots, median {d[len(d) // 2]:.2f}s, min {d[0]:.2f}s")
        return
    files = [render_shot(s, preview) for s in shots]
    lst = P / "build" / f"{hook}_concat.txt"; lst.write_text("".join(f"file '{f}'\n" for f in files))
    (P / "out").mkdir(exist_ok=True); tag = "_preview" if preview else ""
    wav = P / "build" / f"{hook}_vo.wav"; sf.write(wav, audio[:int(total * SR)], SR)
    music = P / "build" / "music.wav"; mix = P / "build" / f"{hook}_mix.wav"
    if music.exists():
        ma, _ = sf.read(music); ma = ma if ma.ndim == 1 else ma.mean(1); va = audio[np.abs(audio) > 1e-3]
        rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); mdb = rms(va) - EDL.MUSIC_UNDER_VO - rms(ma)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-stream_loop", "-1", "-i", str(music), "-filter_complex",
                        f"[1:a]volume={mdb:.2f}dB,afade=t=out:st={total - 1.5:.2f}:d=1.5[m];[0:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11[a]", "-map", "[a]", "-ar", str(SR), "-t", f"{total:.3f}", str(mix)], check=True)
    else:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", str(SR), str(mix)], check=True)
    out = P / "out" / f"COM556_{hook}{tag}.mp4"
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    scale = ["-vf", "scale=540:960"] if preview else []
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(mix), *scale,
                            "-c:v", "libx264", "-preset", "veryfast" if preview else "slow", "-crf", "24" if preview else "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    ln = EDL.HOOK_TEXT["_lines"][hook]; hook1, hook2 = hook_lines_image(ln[0]), hook_lines_image(ln[1])
    b2 = next(x for x in shots if x["o"].get("beat2")); B2S, HOOK_T = b2["f0"] / FPS, b2["f1"] / FPS   # question box until the shoe shot, second beat during it (Kyro369v2 hook2)
    endL, arrow = end_layers(); X = xmark(); SH, SB_, SR_ = sticker_layers()
    stick = next((x for x in shots if x["src"] == "STICK"), None); green = EDL.GREEN.get(hook, ())
    nframes = shots[-1]["f1"]; hook_end = next(s["f0"] for s in shots if s["sec"] == "P1"); capimg = {}
    for fi in range(nframes):
        raw = dec.stdout.read(W * H * 3)
        if len(raw) < W * H * 3: break
        fr = np.frombuffer(raw, np.uint8).reshape(H, W, 3).copy(); t = fi / FPS
        s = next(x for x in shots if x["f0"] <= fi < x["f1"]); o = s["o"]; lt = (fi - s["f0"]) / FPS
        for tr in o.get("blurk", []):                                # Skechers logos only: tracked boxes (t, cx, cy, w, h), pixelate + blur in a feathered ellipse
            ks = [k for k in tr if len(k) == 5]
            if not ks or lt < ks[0][0] - 0.05 or lt > ks[-1][0] + 0.1: continue
            j = max(0, min(len(ks) - 2, next((i for i in range(len(ks) - 1) if ks[i + 1][0] >= lt), len(ks) - 2)))
            k0, k1 = ks[j], ks[min(j + 1, len(ks) - 1)]; u = 0 if k1[0] == k0[0] else min(1, max(0, (lt - k0[0]) / (k1[0] - k0[0])))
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
            n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
            dark = cv2.cvtColor(fr, cv2.COLOR_RGB2GRAY) < 60
            for k in range(1, n):
                x, y, w_, h_, a_ = st[k]
                if not (200 <= a_ <= 9000 and 30 <= w_ <= 240 and 10 <= h_ <= 130 and w_ >= 1.5 * h_): continue   # tongue labels are wide rectangles
                x0, y0, x1, y1 = max(0, x - 22), max(0, y - 22), min(W, x + w_ + 22), min(H, y + h_ + 22)
                if dark[y0:y1, x0:x1].mean() < 0.3: continue         # must sit on the black shoe, not on socks, jeans or stone
                reg = fr[y0:y1, x0:x1]; sm = cv2.resize(reg, (max(1, (x1 - x0) // 10), max(1, (y1 - y0) // 10)), interpolation=cv2.INTER_AREA)
                fr[y0:y1, x0:x1] = cv2.GaussianBlur(cv2.resize(sm, (x1 - x0, y1 - y0)), (0, 0), 5)
        if o.get("mark") == "x":
            k = min(1.0, lt / 0.2); sz = int(520 * (1.5 - 0.5 * k)); xi = np.asarray(X.resize((sz, sz), Image.LANCZOS), np.float32)
            blend(fr, xi, (W - sz) // 2, 1010 - sz // 2, alpha=k)
        if o.get("flash") and fi - s["f0"] < 8:                       # one accent: warm light flash into the product reveal (house style)
            a = (1 - (fi - s["f0"]) / 8) * 0.8; fr = (fr.astype(np.float32) * (1 - a) + np.array([255, 244, 225]) * a).astype(np.uint8)
        if False:
            a = (1 - (fi - hook_end) / 7) * 0.85; fr = (fr.astype(np.float32) * (1 - a) + 255 * a).astype(np.uint8)
        if s["src"] == "END":
            k = min(1.0, lt / 0.25); blend(fr, endL, 0, int((1 - k) * 60), alpha=k)
            bob = int(14 * np.sin(lt * 2 * np.pi * 1.6)); a = np.asarray(arrow, np.float32); blend(fr, a, (W - 200) // 2, 1262 + bob, alpha=k)
        elif s["src"] == "STICK":                                   # offer sticker: scale in from oversize, then the ribbon; no caption while it is up
            def pop(img, cy, t0):
                if lt < t0: return
                k = min(1.0, (lt - t0) / 0.27); sc = 1.7 - 0.7 * k
                im2 = img.resize((int(img.width * sc), int(img.height * sc)), Image.LANCZOS) if k < 1 else img
                blend(fr, np.asarray(im2, np.float32), (W - im2.width) // 2, cy - im2.height // 2, alpha=min(1.0, k * 1.5))
            pop(SH, 660, 0.0); pop(SB_, 900, 0.12); pop(SR_, 1170, 0.75)
        elif t < HOOK_T:
            hi = hook1 if t < B2S else hook2
            blend(fr, hi, (W - hi.shape[1]) // 2, 360)            # top 19-30 % like the reference; covers its burned box (y 381-554) on the reused beat
        else:
            for c in caps:
                if stick and stick["t"] - 0.06 <= c["s"] < stick["t"] + stick["n"] / FPS - 0.06: continue
                if c["t0"] <= t < c["t1"] and c["s"] < end_t - 0.05 and c["e"] > HOOK_T:
                    g = green if c["sec"] == hook else ()
                    key = (c["text"], bool(g))
                    if key not in capimg: capimg[key] = cap_image(c["text"], g)
                    im = capimg[key]; cy = o.get("cap_y", 560 if o.get("cap") == "top" else 1340)
                    blend(fr, im, (W - im.shape[1]) // 2, cy - im.shape[0] // 2); break
        enc.stdin.write(fr.tobytes())
    enc.stdin.close(); enc.wait(); dec.wait()
    with open(P / "out" / f"COM556_{hook}.srt", "w") as fh:
        n = 0
        for c in caps:
            if c["s"] >= end_t - 0.05: continue
            n += 1; fh.write(f"{n}\n{srt_time(c['t0'])} --> {srt_time(c['t1'])}\n{c['text']}\n\n")
    json.dump([dict(t=round(s["t"], 2), d=round(s["n"] / FPS, 2), src=s["src"], anchor=s["anchor"]) for s in shots], open(P / "build" / f"{hook}_shots.json", "w"), indent=0)
    print("wrote", out, f"{total:.1f}s")

if __name__ == "__main__": main()
