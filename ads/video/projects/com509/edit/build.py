"""COM509 builder (60-s text-only opener + voiced body, after the Oobend KyotoStep reference).
    python edit/build.py plan H1            # shot table
    python edit/build.py render H1 [--preview]
Run from the project folder. Out: out/COM509_<H>_final.mp4 (-15 LUFS), _preview540.mp4, .srt, build/<H>_shots.json"""
import hashlib, json, math, re, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = Path(__file__).resolve().parent; P = HERE.parent
sys.path.insert(0, str(HERE)); import edl509 as EDL
FPS, W, H, SR = 30, 1080, 1920, 48000
SHOTS = P / "build" / "shots"; SHOTS.mkdir(parents=True, exist_ok=True); (P / "out").mkdir(exist_ok=True)
FONT = str(P.parent.parent / "fonts" / "TikTokSans-800.ttf")
F = lambda s: ImageFont.truetype(FONT, s)
norm = lambda s: re.sub(r"[^a-z0-9$%]", "", s.lower())
_D = ImageDraw.Draw(Image.new("RGB", (1, 1)))
VO0 = sum(s[3] for s in EDL.SILENT) + 0.1            # voice starts right after the black card
SAFE = (285, 1635)

def vo():
    a, sr = sf.read(HERE / "vo3" / "body_final.wav"); j = json.load(open(HERE / "vo3" / "body_final.json"))
    words = {sec: [{**w, "s": w["s"] + VO0, "e": w["e"] + VO0} for w in ws] for sec, ws in j["sections"].items()}
    return a, words, VO0 + len(a) / sr + EDL.END_HOLD

def find(words, anchor):
    sec, ph = anchor.split("|"); toks = [norm(x) for x in ph.split()]; ws = words[sec]
    for i in range(len(ws) - len(toks) + 1):
        if [norm(x["w"]) for x in ws[i:i + len(toks)]] == toks: return ws[i]
    raise KeyError(anchor)

def plan():
    a, words, total = vo(); out, t = [], 0.0
    for sid, src, ss, d, o in EDL.SILENT:
        out.append(dict(id=sid, src=src, ss=ss, o=o, t=t)); t += d
    for k, (anchor, src, ss, o) in enumerate(EDL.BODY):
        w = find(words, anchor); out.append(dict(id=anchor, src=src, ss=ss, o=o, t=VO0 if k == 0 else w["s"] - 0.05 + o.get("dt", 0)))
    for k, s in enumerate(out):
        t1 = out[k + 1]["t"] if k + 1 < len(out) else total
        s["f0"], s["f1"] = round(s["t"] * FPS), round(t1 * FPS); s["n"] = s["f1"] - s["f0"]; s["d"] = s["n"] / FPS
        assert s["n"] > 0, s["id"]
    return out, words, total, a

def dur_of(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout or 0)

def render_shot(s, preview):
    o = s["o"]; d = s["n"] / FPS
    key = hashlib.md5(json.dumps(["v1", s["src"], s["ss"], s["n"], {k: v for k, v in o.items() if k in ("fx", "fy", "z", "blur", "end", "spd", "cctv")}, preview], sort_keys=True).encode()).hexdigest()[:12]
    out = SHOTS / f"{key}.mp4"
    if out.exists() and out.stat().st_size > 1000: return out
    enc = ["-an", "-c:v", "libx264", "-preset", "veryfast" if preview else "medium", "-crf", "21" if preview else "15", "-pix_fmt", "yuv420p", "-r", str(FPS), "-frames:v", str(s["n"]), str(out)]
    if s["src"] == "BLACK":
        cmd = ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=black:s={W}x{H}:r={FPS}:d={d + 0.2}"] + enc
    else:
        p = (P / s["src"]).resolve(); assert p.exists(), p
        avail = dur_of(p) - s["ss"] - 0.1; spd = o.get("spd", 1.0)
        if avail / spd < d: spd = max(0.5, avail / d)                    # clip shorter than the line: slow it, never freeze
        z = o.get("z", 1.0); fx, fy = o.get("fx", 0.5), o.get("fy", 0.5)
        vf = ["trim=start_frame=2", "setpts=PTS-STARTPTS"] + ([f"setpts=PTS/{spd:.4f}"] if abs(spd - 1) > 1e-3 else [])
        vf += [f"scale={round(W * z)}:{round(H * z)}:force_original_aspect_ratio=increase", f"crop={W}:{H}:(iw-{W})*{fx}:(ih-{H})*{fy}", f"fps={FPS}", "setsar=1"]
        if o.get("cctv"): vf.append("eq=saturation=0.72:contrast=1.06,noise=alls=7:allf=t")
        if o.get("blur"): vf.append("gblur=sigma=22,eq=brightness=-0.10")
        if o.get("end"): vf.append("gblur=sigma=10,eq=brightness=-0.22")
        vf.append("tpad=stop_mode=clone:stop_duration=2")
        cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{s['ss']:.3f}", "-i", str(p), "-vf", ",".join(vf)] + enc
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode or not out.exists(): raise SystemExit(f"shot failed {s['id']}: {r.stderr[-400:]}")
    return out

# ---------------------------------------------------------------- text
def boxed(lines, size, fill=(0, 0, 0), pad=(20, 9), rad=14, gap=-2):
    """each line in its own white rounded box, centred, stacked tight (the reference's silent-part text)"""
    f = F(size); ws = [_D.textlength(l, font=f) for l in lines]; asc, desc = f.getmetrics(); lh = asc + desc + 2 * pad[1]
    im = Image.new("RGBA", (int(max(ws)) + 2 * pad[0] + 8, (lh + gap) * len(lines) - gap + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, (l, w) in enumerate(zip(lines, ws)):
        x = (im.width - w) / 2; y = 4 + i * (lh + gap)
        d.rounded_rectangle((x - pad[0], y, x + w + pad[0], y + lh), rad, fill=(255, 255, 255, 255))
    for i, (l, w) in enumerate(zip(lines, ws)):
        d.text(((im.width - w) / 2, 4 + i * (lh + gap) + pad[1]), l, font=f, fill=fill + (255,))
    return im

def outlined(text, size=66, maxw=860, fill=(255, 255, 255)):
    f = F(size); toks = text.split(); lines, cur = [], []
    for t in toks:
        if cur and _D.textlength(" ".join(cur + [t]), font=f) > maxw: lines.append(cur); cur = [t]
        else: cur.append(t)
    lines.append(cur)
    if len(lines) == 1 and len(toks) >= 4 and _D.textlength(text, font=f) > 600:
        b = min(range(1, len(toks)), key=lambda k: abs(_D.textlength(" ".join(toks[:k]), font=f) - _D.textlength(" ".join(toks[k:]), font=f))); lines = [toks[:b], toks[b:]]
    lines = [" ".join(l) for l in lines]; asc, desc = f.getmetrics(); lh = asc + desc + 6; st = 6
    w = int(max(_D.textlength(l, font=f) for l in lines)) + 40; im = Image.new("RGBA", (w, lh * len(lines) + 40), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    for i, l in enumerate(lines): ds.text(((w - _D.textlength(l, font=f)) / 2, 20 + i * lh + 4), l, font=f, fill=(0, 0, 0, 150), stroke_width=st, stroke_fill=(0, 0, 0, 150))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines): d.text(((w - _D.textlength(l, font=f)) / 2, 20 + i * lh), l, font=f, fill=fill + (255,), stroke_width=st, stroke_fill=(0, 0, 0, 255))
    return im

def chunks(ws, sec=None):
    if sec in getattr(EDL, "CAPS", {}):
        res, i = [], 0
        for n in EDL.CAPS[sec]:
            c = ws[i:i + n]; i += n; txt = re.sub(r"[.,:]$", "", " ".join(w["w"] for w in c)).replace(",", "")
            if txt.lower() not in EDL.SKIP: res.append(dict(text=txt, s=c[0]["s"], e=c[-1]["e"]))
        assert i == len(ws), sec
        return res
    out, cur = [], []
    for i, w in enumerate(ws):
        cur.append(i); txt = " ".join(ws[k]["w"] for k in cur)
        if re.search(r"[.,?!:]$", w["w"]) or len(cur) >= 4 or len(txt) >= 22: out.append(cur); cur = []
    if cur: out.append(cur)
    STOP = {"a", "an", "the", "and", "or", "on", "in", "to", "for", "of", "with", "your", "our", "that", "is", "you", "just", "under", "during", "plus", "while", "like", "having", "get"}
    for k in range(len(out) - 1):
        while len(out[k]) > 1 and norm(ws[out[k][-1]]["w"]) in STOP and not re.search(r"[.,?!:]$", ws[out[k][-1]]["w"]) and len(out[k + 1]) < 5: out[k + 1].insert(0, out[k].pop())
    k = 0
    while k < len(out):
        if len(out[k]) == 1 and len(out) > 1:
            if k > 0 and not re.search(r"[.?!:]$", ws[out[k - 1][-1]]["w"]) and len(out[k - 1]) < 5: out[k - 1] += out[k]; out.pop(k); continue
            if k + 1 < len(out) and not re.search(r"[.?!:]$", ws[out[k][-1]]["w"]) and len(out[k + 1]) < 5: out[k + 1] = out[k] + out[k + 1]; out.pop(k); continue
        k += 1
    return [dict(text=re.sub(r"[.,:]$", "", " ".join(ws[i]["w"] for i in c)).replace(",", ""), s=ws[c[0]]["s"], e=ws[c[-1]]["e"]) for c in out]

def redx(size=520):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im); m = 60
    d.line((m, m, size - m, size - m), fill=(226, 22, 28, 255), width=74); d.line((size - m, m, m, size - m), fill=(226, 22, 28, 255), width=74)
    return im

def site_card(kind):
    if kind == "home":      # the Holiday Sale hero's headline only: the free-gift offer under it and the countdown bar above it stay out of frame
        im = Image.open(P / "gen" / "site_home_tall.png").convert("RGB").crop((0, 400, 1080, 745))
    else:                   # product page: HSA/FSA line and the add-to-cart price; ship-date rows are outside the crop
        im = Image.open(P / "gen" / "site_product_tall.png").convert("RGB").crop((0, 2440, 1080, 2655))
    im = im.resize((980, round(im.height * 980 / 1080)), Image.LANCZOS)
    card = Image.new("RGBA", (im.width + 24, im.height + 24), (0, 0, 0, 0)); d = ImageDraw.Draw(card); d.rounded_rectangle((0, 0, card.width - 1, card.height - 1), 26, fill=(255, 255, 255, 255))
    mask = Image.new("L", im.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 18, fill=255); card.paste(im, (12, 12), mask)
    return card

def badge():
    f = F(46); t = "Podiatrist-recommended"; w = int(_D.textlength(t, font=f)); im = Image.new("RGBA", (w + 150, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, 95), 48, fill=(255, 255, 255, 255)); d.ellipse((16, 14, 84, 82), fill=(22, 163, 74, 255))
    d.line((34, 50, 46, 62, 68, 36), fill=(255, 255, 255, 255), width=9, joint="curve"); d.text((104, 20), t, font=f, fill=(15, 23, 42, 255))
    return im

def end_card(t):
    """t = seconds since the card started; lines build quickly, arrow pulses"""
    L = EDL.END_LINES; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def ctr(txt, y, size, fill, a=255):
        f = F(size); w = _D.textlength(txt, font=f); d.text(((W - w) / 2, y), txt, font=f, fill=fill + (a,), stroke_width=3, stroke_fill=(0, 0, 0, a)); return y + size + 18
    # red sale plate
    f = F(70); w = _D.textlength(L[0], font=f); d.rounded_rectangle(((W - w) / 2 - 36, 420, (W + w) / 2 + 36, 420 + 124), 26, fill=(190, 18, 36, 255)); d.text(((W - w) / 2, 442), L[0], font=f, fill=(255, 255, 255, 255))
    y = ctr(L[1], 580, 62, (255, 255, 255))
    y = 720
    for i, l in enumerate(L[2:5]):
        if t < 0.25 + 0.2 * i: break
        f = F(52); w = _D.textlength(l, font=f); x = (W - w) / 2 + 30
        d.ellipse((x - 74, y + 4, x - 18, y + 60), fill=(22, 163, 74, 255)); d.line((x - 60, y + 34, x - 50, y + 44, x - 32, y + 22), fill=(255, 255, 255, 255), width=7)
        d.text((x, y), l, font=f, fill=(255, 255, 255, 255), stroke_width=3, stroke_fill=(0, 0, 0, 255)); y += 86
    f = F(70); w = _D.textlength(L[5], font=f); d.rounded_rectangle(((W - w) / 2 - 40, 1040, (W + w) / 2 + 40, 1040 + 118), 59, fill=(255, 255, 255, 255)); d.text(((W - w) / 2, 1060), L[5], font=f, fill=(190, 18, 36, 255))
    ctr(L[6], 1200, 54, (255, 255, 255))
    b = 1310 + 22 * math.sin(t * 2 * math.pi * 1.6)                    # pulsing red arrow
    d.polygon([(W / 2 - 34, b), (W / 2 + 34, b), (W / 2 + 34, b + 120), (W / 2 + 84, b + 120), (W / 2, b + 230), (W / 2 - 84, b + 120), (W / 2 - 34, b + 120)], fill=(226, 22, 28, 255), outline=(255, 255, 255, 255), width=5)
    return im

def overlays(hook, shots, words, total):
    """list of (t0, t1, fn(t)->(rgba, x, y))"""
    ov = []; put = lambda im, cy: (im, (W - im.width) // 2, int(cy - im.height / 2))
    def static(t0, t1, im, cy): ov.append((t0, t1, lambda t, r=put(im, cy): r))
    hs = 62
    while max(_D.textlength(l, font=F(hs)) for l in EDL.HOOK_TEXT[hook]) > 800: hs -= 2      # longest line stays inside ~78 % of the width
    hk = boxed(EDL.HOOK_TEXT[hook], hs, fill=(226, 22, 28), pad=(22, 8)); static(0, 3.0, hk, 300 + hk.height / 2)
    static(0, EDL.HOOK_SUB_UNTIL, boxed(EDL.SUB, 48), 1518)
    for s in shots:
        o = s["o"]; t0, t1 = s["f0"] / FPS, s["f1"] / FPS
        if o.get("text"): static(t0, t1, boxed(o["text"], 44), o["ty"])
        if o.get("cctv"):
            def cam(t, lab=o["cctv"], a=t0):
                f = F(30); sec = 41 + (t - a); txt = f"{lab}   2026-09-14  14:32:{int(sec):02d}"; im = Image.new("RGBA", (int(_D.textlength(txt, font=f)) + 60, 50), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
                if int((t - a) * 2) % 2 == 0: d.ellipse((6, 14, 28, 36), fill=(226, 22, 28, 255))
                d.text((40, 6), txt, font=f, fill=(255, 255, 255, 235), stroke_width=2, stroke_fill=(0, 0, 0, 200)); return im, 60, 215
            ov.append((t0, t1, cam))
        if o.get("card"): static(t0, t1, outlined(o["card"], 70), H / 2)
        if o.get("redx"):
            x = redx()
            def fx(t, x=x, a=t0 + o["redx"]):
                k = min(1.0, (t - a) / 0.2); sc = 1.5 - 0.5 * k; im = x.resize((int(x.width * sc),) * 2, Image.LANCZOS); return put(im, 1180)
            ov.append((t0 + o["redx"], t1, fx))
        if o.get("label") and not o.get("same"):
            j = shots.index(s); e = shots[j + 1]["f1"] / FPS if shots[j + 1]["o"].get("same") else t1
            static(t0, e, boxed([o["label"]], 50, pad=(26, 14)), 335)
        if o.get("site"): c = site_card(o["site"]); static(t0, t1, c, 900)
        if o.get("badge"): static(t0, t1, badge(), 340)
        if o.get("end"): ov.append((t0, total, lambda t, a=t0: (end_card(t - a), 0, 0)))
    # captions for the voiced part (white, outlined); none under the end card or the site cards' label line
    caps = []
    endt = next(s["f0"] / FPS for s in shots if s["o"].get("end"))
    for sec, ws in words.items():
        for c in chunks(ws, sec):
            if c["s"] >= endt - 0.05: continue
            caps.append(c)
    for k, c in enumerate(caps):
        e = min(caps[k + 1]["s"], c["e"] + 0.18) if k + 1 < len(caps) else c["e"] + 0.2
        sh = max((s for s in shots if s["f0"] / FPS <= c["s"] + 0.05), key=lambda s: s["f0"]); cy = sh["o"].get("cy", 1340)
        if sh["o"].get("site"): cy = 1340
        static(c["s"], e, outlined(c["text"]), cy); c["e2"] = e
    return ov, caps

def audio(hook, shots, a, total, preview):
    n = int(total * SR) + SR // 2; mix = np.zeros(n)
    i0 = int(VO0 * SR); mix[i0:i0 + len(a)] += a
    amb = np.zeros(n)
    for s in shots:                                                    # street sound of the silent clips, low
        if not s["o"].get("amb"): continue
        p = (P / s["src"]).resolve()
        pcm = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", f"{s['ss']:.3f}", "-t", f"{s['d']:.3f}", "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout
        x = np.frombuffer(pcm, np.float32).astype(np.float64)
        if len(x) < SR // 4: continue
        x = x / (np.sqrt(np.mean(x ** 2)) + 1e-6) * 0.035; f = int(0.08 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
        j = s["f0"] * SR // FPS; amb[j:j + len(x)] += x[:max(0, n - j)]
    mix += amb
    wav = P / "build" / f"{hook}_vo.wav"; sf.write(wav, mix, SR); out = P / "build" / f"{hook}_mix.wav"; music = P / "build" / "music.wav"
    if music.exists():                                                 # music: fuller in the silent opener, ducked under the voice
        vol = f"volume='if(lt(t,{VO0 - 0.3}),0.42,0.13)':eval=frame"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-i", str(music), "-filter_complex",
                        f"[1:a]aresample={SR},{vol},afade=t=in:d=0.3,afade=t=out:st={total - 1.2:.2f}:d=1.2[m];[0:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,volume=-1dB,aresample={SR}[o]",
                        "-map", "[o]", "-t", f"{total:.3f}", str(out)], check=True)
    else:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-af", f"loudnorm=I=-15:TP=-1.5:LRA=11,aresample={SR}", "-t", f"{total:.3f}", str(out)], check=True)
    return out

def render(hook, preview=False):
    shots, words, total, a = plan(); nfr = round(total * FPS)
    files = [render_shot(s, preview) for s in shots]
    lst = P / "build" / f"{hook}_list.txt"; lst.write_text("".join(f"file '{f}'\n" for f in files))
    ov, caps = overlays(hook, shots, words, total); mixf = audio(hook, shots, a, total, preview)
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    out = P / "out" / f"COM509_{hook}_{'preview' if preview else 'final'}.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(mixf),
                            "-c:v", "libx264", "-preset", "veryfast" if preview else "slow", "-crf", "23" if preview else "17", "-pix_fmt", "yuv420p"] + (["-vf", "scale=540:960"] if preview else []) +
                           ["-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    for k in range(nfr):
        buf = dec.stdout.read(W * H * 3)
        if len(buf) < W * H * 3: buf = last
        last = buf; t = k / FPS; act = [o for o in ov if o[0] <= t < o[1]]
        if act:
            fr = Image.frombuffer("RGB", (W, H), buf, "raw", "RGB", 0, 1).convert("RGBA")
            for t0, t1, fn in act:
                im, x, y = fn(t); fr.alpha_composite(im, (max(0, x), max(0, y)))
            buf = fr.convert("RGB").tobytes()
        enc.stdin.write(buf)
    enc.stdin.close(); enc.wait(); dec.kill()
    json.dump([dict(id=s["id"], t=round(s["t"], 2), d=round(s["d"], 2), src=s["src"], ss=s["ss"]) for s in shots], open(P / "build" / f"{hook}_shots.json", "w"), indent=0)
    # SRT: on-screen sentences of the silent part, then the captions
    rows = [(0, EDL.HOOK_SUB_UNTIL, " ".join(EDL.HOOK_TEXT[hook]) + ". " + " ".join(EDL.SUB))]
    rows += [(s["f0"] / FPS, s["f1"] / FPS, " ".join(s["o"].get("text") or [s["o"]["card"]])) for s in shots if s["o"].get("text") or s["o"].get("card")]
    rows += [(c["s"], c["e2"], c["text"]) for c in caps]
    ts = lambda x: f"{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{int(x * 1000 % 1000):03d}"
    (P / "out" / f"COM509_{hook}.srt").write_text("".join(f"{i + 1}\n{ts(s)} --> {ts(e)}\n{t}\n\n" for i, (s, e, t) in enumerate(rows)))
    if not preview:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-vf", "scale=540:960", "-c:v", "libx264", "-crf", "24", "-preset", "medium", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(P / "out" / f"COM509_{hook}_preview540.mp4")], check=True)
    print("wrote", out, f"{total:.1f}s", len(shots), "shots")

if __name__ == "__main__":
    cmd, hook = sys.argv[1], sys.argv[2]
    if cmd == "plan":
        shots, words, total, a = plan()
        for s in shots: print(f"{s['t']:6.2f} {s['d']:5.2f}  {s['id'][:28]:28s} {Path(s['src']).name[:60]}")
        print("total", round(total, 2), "median", round(float(np.median([s['d'] for s in shots])), 2))
    else: render(hook, "--preview" in sys.argv)
