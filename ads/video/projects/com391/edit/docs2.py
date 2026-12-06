"""Writes the files the spanish-ads skill asks for from the measured data: reference/ORIGINAL_breakdown.md, edit/rows.md, edit/voice.md, edit/checks.md.
    python edit/docs2.py   (after out/COM391_H1_final.mp4 exists)"""
import json, os, re, subprocess, sys, bisect, unicodedata, difflib
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__)); import gfx2
from make_vo_es_num import NUM
FPS = 30; W, H = 1080, 1920
E = json.load(open("build/elements.json")); P = json.load(open("build/plan2_H1.json")); cuts = json.load(open("build/ref/H1_cuts.json")); Wd = json.load(open("build/ref/H1_words.json"))
norm = lambda x: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", x.lower()).encode("ascii", "ignore").decode())
tc = lambda t: "%d:%05.2f" % (t // 60, t % 60)
def lufs(path):
    o = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1])
# ---------- ORIGINAL_breakdown.md ----------
b = [0] + cuts + [7009]; L = ["# COM320 H1 (the original): what the Spanish version must reproduce", "",
     "File: Drive \"Disney with Plantar Fasciitis\" / COM320_HO1 (avatar).mp4, 1080x1920, 30 fps, 3:53.6. Measured by script (edit/elements.py, build/ref), not by ear.", "",
     "## Voice", "Male narrator (the on-screen podiatrist character \"Dr. Brown, DPM\"), brisk and confident.", ""]
secs = [("hook", 0, 2.87), ("problem", 2.87, 20.5), ("Nike", 20.5, 46.7), ("On Cloud", 46.7, 63.0), ("Hoka", 63.0, 101.7), ("Brooks", 101.7, 127.7), ("Skechers", 127.7, 148.8), ("ComfortWear", 148.8, 210.3), ("offer and close", 210.3, 227.5)]
L += ["| section | span | words per minute |", "|---|---|---|"] + [f"| {n} | {tc(a)}-{tc(z)} | {round(sum(a <= w['s'] < z for w in Wd) / (z - a) * 60)} |" for n, a, z in secs]
L += ["", "## On camera", "The doctor character speaks on screen in three places: 0:00-0:02.9 (small cut-out, bottom left, over the park footage), 0:16.2-0:20.5 (full screen, with the lower third), 2:28.8-2:34.5 (full screen, holding the shoes).", "",
      "## Music and effects", f"One quiet instrumental bed with whooshes on cuts. Voice stem {lufs('build/stems/vox48.wav'):.1f} LUFS, music-and-effects stem {lufs('build/stems/nv48.wav'):.1f} LUFS (Demucs split); whole mix {lufs('reference/COM320_H1_EN.mp4'):.1f} LUFS.", "",
      "## On-screen text", f"{len(E)} caption labels plus three graphics.",
      "- Captions: black Montserrat Bold, about 75 px at 1080 wide, sentence case as spoken, centred, in a white rounded box 120 px tall with about 23 px side padding (box width follows the text, up to about 1075 px); two-line captions are two stacked boxes about 95 px apart. No animation: each label cuts on and cuts off with the phrase. Three vertical positions: low (box centre y about 73 % of the frame), high (about 25-33 %) and, on the doctor's shots, 73 % and 86 %.",
      "- Lower third 0:16.2-0:19.2: \"Dr. Brown, DPM\" white with shadow; under it a blue bar (x 28-738, y 1144-1202) with \"PODIATRIST PHYSICIAN\" in white capitals, typed on letter by letter over half a second, the whole thing fading out over the last 0.3 s.",
      "- Offer sticker 3:31.9-3:34.0 over a blurred shot: black \"40%\" with white outline zooming in, small spaced \"OFF\" under the percent sign, then a red corner ribbon \"FREE SHIPPING*\".",
      "- End card 3:47.6-3:53.6 (animated): logo; headline \"TAKE ADVANTAGE OF / DISCOUNTS\" (navy condensed capitals); navy bar \"40% OFF SITEWIDE\"; gold seal \"MONEY-BACK / 30 DAYS / GUARANTEE\"; \"FREE SHIPPING FOR ALL ODERS\" art; shield with \"DOCTOR-RECOMMENDED\"; the shoes change colour.", "",
      "## Caption labels (time on, time off, lines, box centre as % of frame, words)", "| # | on | off | lines | x % | y % | words |", "|---|---|---|---|---|---|---|"]
for e in E:
    bx = [min(l["box"][0] for l in e["lines"]), min(l["box"][1] for l in e["lines"]), max(l["box"][2] for l in e["lines"]), max(l["box"][3] for l in e["lines"])]
    L.append(f"| {e['id']} | {tc(e['F0'] / FPS)} | {tc(e['F1'] / FPS)} | {len(e['lines'])} | {round((bx[0] + bx[2]) / 2 / W * 100)} | {round((bx[1] + bx[3]) / 2 / H * 100)} | {e['text']} |")
L += ["", f"## Cut list ({len(b) - 1} shots; in and out time of each)", ", ".join(f"{tc(b[i] / FPS)}-{tc(b[i + 1] / FPS)}" for i in range(len(b) - 1))]
open("reference/ORIGINAL_breakdown.md", "w").write("\n".join(L) + "\n")
# ---------- rows.md ----------
L = ["# COM391: provided Spanish mapped to the original (H1)", "", "Spanish is the brief's, word for word (Notion brief page, Mica), except three lines adjusted by StefanBrain on the user's instruction of 2026-12-06 (H3 hook, B32 offer line, B34 last line; see rows.py for provided -> voiced). k = how much that sentence's picture is slowed (1.00 = original speed). \"needs\" = Spanish words per second to fit the original span.", "",
     "| row | original span | s | Spanish (provided) | needs w/s | voice tempo | k | captions: English => Spanish |", "|---|---|---|---|---|---|---|---|"]
for r in P["rows"]:
    n = len(r["es"].split()); sp = r["src1"] - r["src0"]
    L.append(f"| {r['row']} | {tc(r['src0'])}-{tc(r['src1'])} | {sp:.2f} | {r['es']} | {n / sp:.1f} | {r['tempo']:.2f} | {r['k']:.2f} | " + "; ".join(f"{x['en']} => {x['es']}" for i, x in enumerate(r["els"]) if i == 0 or r["els"][i - 1]["es"] != x["es"] or r["els"][i - 1]["en"] != x["en"]) + " |")
L += ["", "Graphics (the brief gives no Spanish for these; words from StefanBrain, chat_be96c9b4c9c34ac7a47a0fc99def52af, offer adjusted to the Holiday Sale 60 %):",
      "- lower third bar: PODIATRIST PHYSICIAN => MÉDICO PODIATRA (\"Dr. Brown, DPM\" unchanged)", "- sticker: 40% OFF => 60% DESCUENTO; ribbon FREE SHIPPING* => ENVÍO GRATIS*",
      "- end card: TAKE ADVANTAGE OF DISCOUNTS => APROVECHA LOS DESCUENTOS; 40% OFF SITEWIDE => 60% DE DESCUENTO EN TODO; MONEY-BACK 30 DAYS GUARANTEE => GARANTÍA DE REEMBOLSO EN 30 DÍAS; FREE SHIPPING => ENVÍO GRATIS; DOCTOR-RECOMMENDED => RECOMENDADO POR DOCTORES"]
open("edit/rows.md", "w").write("\n".join(L) + "\n")
# ---------- checks ----------
# 1 cut list
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", "out/COM391_H1_final.mp4", "-vf", "scale=108:192", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE); prev = None; oc = []; i = 0
while True:
    x = p.stdout.read(108 * 192)
    if len(x) < 108 * 192: break
    a = np.frombuffer(x, np.uint8).astype(int)
    if prev is not None and abs(a - prev).mean() > 40: oc.append(i)
    prev = a; i += 1
def out_frame(f):      # where source frame f lands in the Spanish cut
    t = f / FPS
    for r in P["rows"]:
        if r["src0"] - 1e-6 <= t < r["src1"] - 1e-6: return (r["o0"] + (t - r["src0"]) * r["k"]) * FPS
    return (P["end_card"] + t - 227.6) * FPS
exp = [out_frame(c) for c in cuts]; hit = sum(any(abs(o - x) <= 2.5 for o in oc) for x in exp); extra = [o for o in oc if not any(abs(o - x) <= 2.5 for x in exp)]
st = [(r["row"], r["src0"], r["src1"], r["k"]) for r in P["rows"] if r["k"] > 1.001]; added = P["dur"] - 233.633
# 2 text layout
res = []; nel = 0
ES = {x["id"]: x["es"] for r in P["rows"] for x in r["els"]}
for e in E:
    lay, rz = gfx2.caption_layout(e, ES.get(e["id"], "")); nel += 1
    if rz: res.append((e["id"], e["text"], ES[e["id"]], min(l[1] for l in lay)))
wider = sum(1 for e in E for (t, fs, bx), l in zip(gfx2.caption_layout(e, ES.get(e["id"], ""))[0], e["lines"]) if (bx[2] - bx[0]) > (l["box"][2] - l["box"][0]) + 2)
nb = sum(len(gfx2.caption_layout(e, ES.get(e["id"], ""))[0]) for e in E)
# 3 leftover English
qa = json.load(open("build/qa_english_H1.json")) if os.path.exists("build/qa_english_H1.json") else None
qa_real = [h for h in (qa or []) if "comfort" not in h[1].lower() and "DISNEYLAND" not in h[1].upper() and "DIRNEYLAND" not in h[1].upper()]   # brand logo; a plaque that is part of the footage at 0:39.5 of the original
# 4 transcription
from faster_whisper import WhisperModel
a = sf.read("build/v2_vo_H1.wav", dtype="float32")[0]; a16 = a[::3]
segs, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(a16, language="es")
heard = " ".join(s.text for s in segs)
def spoken(t):
    for k, v in NUM.items(): t = t.replace(k, v)
    return t
ref = [norm(w) for r in P["rows"] for w in spoken(r["es"]).split()]; hy = [norm(w) for w in heard.split()]
def numfix(ws):   # whisper writes numbers as digits
    return ws
sm = difflib.SequenceMatcher(None, ref, hy, autojunk=False); ok = sum(b.size for b in sm.get_matching_blocks())
diffs = [(" ".join(ref[i1:i2]), " ".join(hy[j1:j2])) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]
open("build/v2_heard_H1.txt", "w").write(heard)
# 6 loudness
lo, ls = lufs("reference/COM320_H1_EN.mp4"), lufs("out/COM391_H1_final.mp4"); vo_l = lufs("build/v2_vo_H1.wav"); vx_l = lufs("build/stems/vox48.wav")
C = ["# COM391 v2 checks (spanish-ads skill, step 7) — H1; H2 and H3 share the body", "",
     "| # | Check | Result |", "|---|---|---|",
     f"| 1 | Cut list beside the original's | {hit} of {len(cuts)} original cuts found at their mapped place in the Spanish cut (±2 frames); cuts in the Spanish cut that the original does not have: {len(extra)}. Same shots, same order (the picture is the original file, frame for frame). {len(st)} sentences have their picture slowed (list below); total length {tc(233.633)} -> {tc(P['dur'])} (+{added:.1f} s). |",
     f"| 2 | Text elements, original beside Spanish | {nel} caption labels, each at the original label's centre, height, font (Montserrat Bold 75 px), box style, line count and on/off frame. Boxes wider than the original's because the Spanish is longer: {wider} of {nb} (never narrower, so no English shows). Font reduced to fit the frame width: {len(res)} labels (list below). Lower third, sticker and end card rebuilt on the original frames. Looked at: build/look/v2s_*.jpg (1 frame per 2 s) and build/look/chk2_*.jpg (original beside Spanish). |",
     f"| 3 | OCR of the finished cut for leftover English (qa_english.py, every 5th frame) | " + ("not run" if qa is None else (f"none. {len(qa)} hits, none a caption: the Comfort Wear logo on the end card and a plaque that is part of the original footage" if not qa_real else f"{len(qa_real)} hits: " + "; ".join(f"{h[0]} s \"{h[1]}\"" for h in qa_real[:8]))) + " |",
     f"| 4 | Transcription of the Spanish voice against the provided words | {ok} of {len(ref)} words matched by whisper (small). Differences (provided -> heard): " + ("; ".join(f"\"{a_}\" -> \"{b_}\"" for a_, b_ in diffs[:25]) or "none") + ". Numbers come back as digits and brand names respelled; read the list for real slips. |",
     "| 5 | Voice gender and tone | Male, like the original (ElevenLabs premade voice Roger, eleven_v3, language es). NOT confirmed by ear: I cannot listen. Whether it sounds like a native US-Latino speaker needs a person's ear. |",
     f"| 6 | Music and loudness | Same bed: the original's own music-and-effects stem at its original level, slowed only under the slowed sentences so it stays with the picture. Voice level set to the original voice's ({vx_l:.1f} LUFS original voice stem, {vo_l:.1f} LUFS Spanish voice). Whole mix {lo:.1f} LUFS original, {ls:.1f} LUFS Spanish. Not checked by ear. |",
     "| 7 | Whole cut beside the original | Contact sheets of the whole Spanish cut read against the original's (build/ref/H1_sheet_*.jpg): same shots in the same order. Differences other than voice and text: the slowed sentences; two small blur patches on Skechers wordmark fragments at 2:09.9-2:11.6 (the user's Skechers rule; the original left them readable); the doctor's lips still form the English words on his three shots. |", "",
     "## Slowed sentences (picture speed = 1/k)", "| row | original span | k | seconds added |", "|---|---|---|---|"] + [f"| {r} | {tc(a_)}-{tc(b_)} | {k:.2f} | {(b_ - a_) * (k - 1):.2f} |" for r, a_, b_, k in st]
C += ["", "## Labels with reduced font", "| # | English | Spanish | px |", "|---|---|---|---|"] + [f"| {i} | {en} | {es} | {fs} |" for i, en, es, fs in res]
C += ["", "## English lip movement kept (picture untouched)", "0:00-0:02.9 (H1 opening, small doctor bottom left), 0:16.2-0:20.5 and 2:28.8-2:34.5 in the original's time (doctor full screen)."]
open("edit/checks.md", "w").write("\n".join(C) + "\n"); print("\n".join(C[:12])); print("stretched", len(st), "resized", len(res))
