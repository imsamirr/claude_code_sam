"""COM473V2 renderer (song-led cartoon ad). Run from the project folder:
    python edit/build.py H1 [--preview]      -> out/COM473V2_H1.mp4 (then edit/finish.py masters it)
    python edit/build.py H1 --table           -> prints the shot table only (durations, sources) for checking before a render
The picture follows the song: every shot starts on a lyric phrase (edl473song.py). Captions are the lyrics (white outlined words, as in the reference)."""
import difflib, json, math, os, re, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
P = Path(__file__).resolve().parents[1]; os.chdir(P)
sys.path.insert(0, str(P / "edit"))
import edl473song as E
FPS, W, H = 30, 1080, 1920
BPS = 108 / 60
FONT_X = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FONT_S = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
B = P / "build"; (B / "shots").mkdir(parents=True, exist_ok=True); (P / "out").mkdir(exist_ok=True)

def run(cmd): subprocess.run(cmd, check=True)
def sub(t): return re.findall(r"[a-z0-9]+", t.lower().replace("comfortwear", "comfort wear").replace("sitewide", "site wide"))

def load_words(name, idx):
    Wd = json.load(open(f"song/{name}_{idx}_words.json")); out = []
    for a, b, w in Wd:
        for s in sub(w): out.append((s, a, b))
    return out

def align(display, words, off):
    """display text -> [(token, t0, t1)] on the ad timeline, from whisper word times (sung vocal). Unmatched tokens are interpolated."""
    toks = display.split(); dsub = []; owner = []
    for i, t in enumerate(toks):
        for s in sub(t): dsub.append(s); owner.append(i)
    ws = [w[0] for w in words]
    sm = difflib.SequenceMatcher(None, dsub, ws, autojunk=False); t0 = [None] * len(toks); t1 = [None] * len(toks)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            i = owner[a + k]; s, e = words[b + k][1] + off, words[b + k][2] + off
            t0[i] = s if t0[i] is None else min(t0[i], s); t1[i] = e if t1[i] is None else max(t1[i], e)
    known = [i for i in range(len(toks)) if t0[i] is not None]
    for i in range(len(toks)):
        if t0[i] is None:
            p = max([k for k in known if k < i], default=None); n = min([k for k in known if k > i], default=None)
            if p is None: t0[i] = t1[i] = t0[n] - 0.3 * (n - i)
            elif n is None: t0[i] = t1[i] = t1[p] + 0.3 * (i - p)
            else:
                f = (i - p) / (n - p); t0[i] = t1[p] + f * (t0[n] - t1[p]); t1[i] = t0[i] + 0.25
    miss = len(toks) - len(known)
    return [(toks[i], t0[i], max(t1[i], t0[i] + 0.12)) for i in range(len(toks))], miss

def timeline(h):
    hn, hi = E.HOOK_TAKE[h]; hw = load_words(hn, hi); bw = load_words(*E.BODY_TAKE)
    h_in = max(0.0, hw[0][1] - E.HOOK_LEAD); h_out = hw[-1][2] + E.HOOK_TAIL; T0 = h_out - h_in
    hook, m1 = align(E.HOOK_TEXT[h], hw, -h_in); body, m2 = align(E.BODY_TEXT, bw, T0 - E.BODY_IN)
    total = T0 + (E.BODY_OUT - E.BODY_IN)
    return dict(h_in=h_in, h_out=h_out, T0=T0, words=hook + body, nh=len(hook), total=total, miss=(m1, m2), hook_file=f"song/{hn}_{hi}.mp3", body_file=f"song/{E.BODY_TAKE[0]}_{E.BODY_TAKE[1]}.mp3")

def find(words, phrase, start):
    pt = [re.sub(r"[^a-z0-9%]", "", x.lower()) for x in phrase.split()]
    wt = [re.sub(r"[^a-z0-9%]", "", w[0].lower()) for w in words]
    for i in range(start, len(wt) - len(pt) + 1):
        if wt[i:i + len(pt)] == pt: return i
    raise SystemExit(f"phrase not found after word {start}: {phrase!r}")

def shots(h, tl):
    """[(t_start, t_end, spec, opts, word_index)] from the anchors of hook h + body."""
    words = tl["words"]; out = []; cur = 0
    for part, lo in ((E.HOOK[h], 0), (E.BODY, tl["nh"])):
        cur = max(cur, lo)
        for a in part:
            phrase, spec = a[0], a[1]; o = a[2] if len(a) > 2 else {}
            i = find(words, phrase, cur); cur = i
            # cut inside the phrase (study 2026-12-02, rule 10): the picture changes on the second word, so the caption runs across the cut.
            # Step cards and the shot after a card cut on the first word, so "Step N!" sits exactly on its card.
            inside = spec[0] != "card" and out and out[-1][2][0] != "card" and "dt" not in o and i + 1 < len(words)
            t = 0.0 if not out else (words[i + 1][1] - 0.03 if inside else words[i][1] - E.CUT_LEAD + o.get("dt", 0))
            out.append([t, None, spec, o, i])
    for k in range(len(out) - 1): out[k][1] = out[k + 1][0]
    out[-1][1] = tl["total"]
    for k in range(len(out) - 1):                 # a title card is a static frame: at most CARD_MAX s, the next scene starts early
        if out[k][2][0] == "card" and out[k][1] - out[k][0] > E.CARD_MAX: out[k][1] = out[k + 1][0] = out[k][0] + E.CARD_MAX
    for s in out: s[0] = round(s[0] * FPS) / FPS; s[1] = round(s[1] * FPS) / FPS
    for k, s in enumerate(out):                   # "cont": this shot continues the previous shot's clip from where it ended (no jump back, no repeat)
        if s[3].get("cont"):
            pv = out[k - 1]; assert pv[2][0] == "v" and pv[2][1] == s[2][1], f"cont without the same clip before it: {s[2]}"
            st = pv[2][2] + (pv[1] - pv[0]); s[2] = ("v", s[2][1], round(st, 3), round(clip_len(s[2][1]) - st - 0.1, 3))
    return out

_len = {}
def clip_len(name):
    if name not in _len: _len[name] = float(subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration", "-of", "csv=p=0", f"gen/V_{name}.mp4"], capture_output=True, text=True).stdout or 0)
    return _len[name]

# ---------- picture helpers
def txt_img(path, lines, size, font=FONT_X, fill=(255, 255, 255, 255), stroke=6, w=W, pad=30, spacing=10):
    f = ImageFont.truetype(font, size); im = Image.new("RGBA", (w, 10)); d = ImageDraw.Draw(im)
    hs = [d.textbbox((0, 0), l, font=f, stroke_width=stroke) for l in lines]; lh = max(b[3] - b[1] for b in hs) + spacing
    im = Image.new("RGBA", (w, lh * len(lines) + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, l in enumerate(lines):
        d.text((w / 2, pad + k * lh), l, font=f, fill=fill, anchor="ma", stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
    im.save(path); return im.size

def card(n):
    """Step card like the reference: black, thin ornate white frame, 'Step N', a small shoe icon line."""
    p = B / f"card{n}.png"
    im = Image.new("RGB", (W, H), (8, 8, 8)); d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = 150, 420, W - 150, H - 520
    d.rounded_rectangle((x0, y0, x1, y1), radius=36, outline=(240, 240, 240), width=6)
    d.rounded_rectangle((x0 + 22, y0 + 22, x1 - 22, y1 - 22), radius=22, outline=(240, 240, 240), width=2)
    for cx, cy in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):                      # corner flourishes
        d.ellipse((cx - 26, cy - 26, cx + 26, cy + 26), fill=(8, 8, 8), outline=(240, 240, 240), width=4)
        d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=(240, 240, 240))
    f = ImageFont.truetype(FONT_S, 170); d.text((W / 2, (y0 + y1) / 2 - 60), f"Step {n}", font=f, fill=(245, 245, 245), anchor="mm")
    d.line((W / 2 - 150, (y0 + y1) / 2 + 80, W / 2 + 150, (y0 + y1) / 2 + 80), fill=(240, 240, 240), width=4)
    for k in (-1, 0, 1): d.regular_polygon((W / 2 + k * 60, (y0 + y1) / 2 + 140, 14), 4, rotation=45, fill=(240, 240, 240))
    im.save(p); return str(p)

def still_src(name):
    """A keyframe, optionally with in-scene words painted on (E.PAINT: the tag, the seal, the card, the calendar)."""
    src = P / "gen" / f"{name}.png"
    if name not in E.PAINT: return str(src)
    out = B / f"{name}_painted.png"; im = Image.open(src).convert("RGB"); d = ImageDraw.Draw(im); sx = im.width / 1000
    for (cx, cy, text, size, rot, col) in E.PAINT[name]:
        f = ImageFont.truetype(FONT_X, int(size * sx)); lines = text.split("\n")
        tw = max(d.textbbox((0, 0), l, font=f)[2] for l in lines); th = int(size * sx * 1.12) * len(lines)
        lay = Image.new("RGBA", (tw + 40, th + 40), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        for k, l in enumerate(lines): ld.text(((tw + 40) / 2, 20 + k * int(size * sx * 1.12)), l, font=f, fill=col, anchor="ma")
        lay = lay.rotate(rot, expand=True, resample=Image.BICUBIC)
        im.paste(lay, (int(cx * sx - lay.width / 2), int(cy * sx - lay.height / 2)), lay)
    im.save(out); return str(out)

def render_shot(k, s, preview):
    t0, t1, spec, o, _ = s; n = round((t1 - t0) * FPS); d = n / FPS
    import hashlib                                  # shots are cached by content, so the shared body is rendered once for all hooks
    out = B / "shots" / (hashlib.md5(repr((spec, sorted(o.items(), key=str), n, preview, E.PAINT.get(spec[1] if spec[0] == "s" else "", ""))).encode()).hexdigest()[:16] + ".mp4")
    if out.exists() and out.stat().st_size > 1000: return out
    grey = "" if o.get("colour") else ",hue=s=0"
    enc = ["-r", str(FPS), "-frames:v", str(n), "-an", "-c:v", "libx264", "-preset", "veryfast" if preview else "medium", "-crf", "20" if preview else "14", "-pix_fmt", "yuv420p", str(out)]
    if spec[0] == "v" and not (P / "gen" / f"V_{spec[1]}.mp4").exists():      # clip not generated (yet): hold its keyframe instead
        if not preview: raise SystemExit(f"missing clip V_{spec[1]} (no stills in a final render)")
        print("  no clip for", spec[1], "- using its keyframe", flush=True); spec = ("s", "K_" + spec[1]); o = {k: v for k, v in o.items() if k != "slow"}
    if spec[0] == "v":
        _, name, ss, avail = spec; clip = P / "gen" / f"V_{name}.mp4"
        if d > avail + 0.05: raise SystemExit(f"FREEZE: shot {k} needs {d:.2f} s but V_{name} has {avail:.2f} s from {ss:.2f}")
        vf = (f"fps={FPS},trim=duration={d + 0.1:.3f},setpts=PTS-STARTPTS,"
              f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1{grey}")
        if o.get("z"):                               # punch-in: a cut inside one scene changes shot size (z = zoom, fx/fy = where to look)
            z = o["z"]; zw, zh = int(W * z / 2) * 2, int(H * z / 2) * 2
            vf += f",scale={zw}:{zh}:flags=lanczos,crop={W}:{H}:{int((zw - W) * o.get('fx', 0.5))}:{int((zh - H) * o.get('fy', 0.4))}"
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", str(clip), "-vf", vf] + enc)
    else:
        src = card(spec[1]) if spec[0] == "card" else still_src(spec[1])
        z0, z1 = (1.0, 1.0) if spec[0] == "card" else o.get("zoom", (1.0, 1.045)); amp = 0 if spec[0] == "card" else o.get("bob", 7)
        fy = o.get("fy", 0.5); fx = o.get("fx", 0.5)
        vf = (f"scale={W * 2}:{H * 2}:force_original_aspect_ratio=increase:flags=lanczos,crop={W * 2}:{H * 2},"
              f"zoompan=z='{z0}+({z1}-{z0})*on/{max(n - 1, 1)}':x='(iw-iw/zoom)*{fx}':y='(ih-ih/zoom)*{fy}+{amp}*sin(2*PI*on/{FPS}*{BPS})*(zoom-0.999)*20':d={n}:s={W}x{H}:fps={FPS},setsar=1{grey}")
        run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf] + enc)
    return out

def caption_groups(tl, sh):
    """2-4 word groups from the lyric, broken at punctuation; hidden under step cards and the end card."""
    words = tl["words"]; groups = []; cur = []
    hide = [(s[0], s[1]) for s in sh if s[2][0] == "card" or s[3].get("nocap")]
    WEAK = {"a", "an", "the", "on", "in", "of", "with", "to", "for", "and", "your", "that", "its", "is", "are", "our", "by", "like", "you", "not", "if", "as", "from", "it", "was", "were", "but", "so", "no", "at", "off", "plus"}
    def flush():
        """split one clause into 2-4 word groups; a group never ends on a weak word (a, the, with...) when it can be avoided."""
        nonlocal cur
        while cur:
            if len(cur) <= 4: groups.append(cur); cur = []; break
            n = 4 if len(cur) != 5 else 3
            while n > 2 and cur[n - 1][0].lower().strip(".,!?:") in WEAK: n -= 1
            if len(cur) - n == 1: n -= 1
            groups.append(cur[:n]); cur = cur[n:]
    for i, w in enumerate(words):
        if i == tl["nh"]: flush()
        cur.append(w)
        if re.search(r"[.,!?:]$", w[0]): flush()
    flush()
    g2 = []
    for g in groups:                                   # no one-word orphans unless it is a shout
        if g2 and len(g) == 1 and len(g2[-1]) <= 3 and not re.search(r"[.!?]$", g2[-1][-1][0]) and g[0][1] - g2[-1][-1][2] < 0.6: g2[-1] = g2[-1] + g
        else: g2.append(g)
    out = []
    for k, g in enumerate(g2):
        a = g[0][1] - 0.06; b = min(g[-1][2] + 0.5, g2[k + 1][0][1] - 0.06) if k + 1 < len(g2) else g[-1][2] + 0.6
        if any(a < h1 - 0.15 and b > h0 + 0.15 and (min(b, h1) - max(a, h0)) > 0.5 * (b - a) for h0, h1 in hide): continue
        out.append((max(a, 0), b, " ".join(w[0] for w in g)))
    return out

def at(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60); return f"{int(h)}:{int(m):02d}:{s:05.2f}"

def write_ass(h, tl, sh, caps):
    L = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 0", "ScaledBorderAndShadow: yes", "", "[V4+ Styles]",
         "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
         f"Style: Cap,Inter ExtraBold,{E.CAP_SIZE},&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,7,2,2,70,70,{H - E.CAP_Y},1",
         f"Style: Label,Inter ExtraBold,{E.LABEL_SIZE},&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,1,0,1,5,1,8,150,150,{E.LABEL_Y},1",
         f"Style: Offer,Inter ExtraBold,{E.OFFER_SIZE},&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,7,2,8,60,60,{E.OFFER_Y},1",
         "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for a, b, t in caps:
        mid = (a + b) / 2; y = next((s[3]["cap_y"] for s in sh if s[0] <= mid < s[1] and s[3].get("cap_y")), None)   # a caption never covers the shoe: such shots set cap_y
        L.append(f"Dialogue: 0,{at(a)},{at(b)},Cap,,0,0,0,,{'{' + chr(92) + 'an2' + chr(92) + f'pos({W // 2},{y})' + '}' if y else ''}{t}")
    for s in sh:                                   # no top labels of any kind on cartoon ads (user, 2026-12-03); the end card keeps its offer text
        if s[3].get("offer"): L.append(f"Dialogue: 1,{at(s[0] + 0.25)},{at(s[1])},Offer,,0,0,0,,{s[3]['offer']}")
    p = B / f"{h}.ass"; p.write_text("\n".join(L) + "\n"); return p

def write_srt(h, caps):
    def ts(t):
        hh, r = divmod(t, 3600); m, s = divmod(r, 60); return f"{int(hh):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")
    (P / "out" / f"COM473V2_{h}.srt").write_text("".join(f"{k + 1}\n{ts(a)} --> {ts(b)}\n{t}\n\n" for k, (a, b, t) in enumerate(caps)))

def audio(h, tl):
    out = B / f"{h}_audio.wav"; hd = tl["T0"]; bd = E.BODY_OUT - E.BODY_IN; x = 0.06
    fc = (f"[0:a]atrim={tl['h_in']:.3f}:{tl['h_out'] + x:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={hd - 0.25:.3f}:d={0.25 + x:.3f}[a];"
          f"[1:a]atrim={E.BODY_IN - x:.3f}:{E.BODY_OUT:.3f},asetpts=PTS-STARTPTS,afade=t=in:d={x * 2},afade=t=out:st={bd + x - E.FADE_OUT:.3f}:d={E.FADE_OUT},adelay={int((hd - x) * 1000)}:all=1[b];"
          f"[a][b]amix=inputs=2:normalize=0:duration=longest[o]")
    run(["ffmpeg", "-v", "error", "-y", "-i", tl["hook_file"], "-i", tl["body_file"], "-filter_complex", fc, "-map", "[o]", "-ar", "48000", "-ac", "2", "-t", f"{tl['total']:.3f}", str(out)])
    return out

def table(h, tl, sh):
    words = tl["words"]; rows = []
    for k, s in enumerate(sh):
        j = sh[k + 1][4] if k + 1 < len(sh) else len(words)
        rows.append((k, s[0], s[1] - s[0], s[2], " ".join(w[0] for w in words[s[4]:j])))
    return rows

if __name__ == "__main__":
    h = sys.argv[1]; preview = "--preview" in sys.argv
    tl = timeline(h); sh = shots(h, tl)
    print(h, "hook", round(tl["T0"], 2), "s, total", round(tl["total"], 2), "s, unaligned lyric words (hook, body):", tl["miss"])
    for k, t, d, spec, vo in table(h, tl, sh):
        flag = "  <-- SHORT" if d < 1.2 else ("  <-- FREEZE (clip too short)" if spec[0] == "v" and d > spec[3] + 0.05 else ("  <-- STILL" if spec[0] == "s" and k < len(sh) - 1 else ""))
        print(f"{k:3d} {t:7.2f} {d:5.2f} {str(spec):28s} {vo[:70]}{flag}")
    if "--table" in sys.argv: sys.exit()
    if "--upto" in sys.argv:                      # test render of the first N shots
        N = int(sys.argv[sys.argv.index("--upto") + 1]); sh = sh[:N]; tl["total"] = sh[-1][1]
    caps = caption_groups(tl, sh); ass = write_ass(h, tl, sh, caps); write_srt(h, caps); wav = audio(h, tl)
    files = [render_shot(k, s, preview) for k, s in enumerate(sh)]
    (B / f"{h}_list.txt").write_text("".join(f"file '{f.resolve()}'\n" for f in files))
    raw = P / "out" / f"COM473V2_{h}.mp4"
    vf = f"noise=alls=4:allf=t,ass={ass}:fontsdir=/usr/share/fonts/opentype/inter"
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(B / f"{h}_list.txt"), "-i", str(wav), "-vf", vf, "-c:v", "libx264", "-preset", "veryfast" if preview else "medium",
         "-crf", "23" if preview else "19", "-maxrate", "16M", "-bufsize", "32M", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(raw)])
    print("wrote", raw)
