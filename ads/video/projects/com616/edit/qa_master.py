"""Master gates by script (SKILL.md step 6; house_style: text gate, one caption position, no overlay on a face, end tail 1-2 s, word gate, 1080p, pacing).
    python edit/qa_master.py <hook>      -> qa/gates_<hook>.md, exit 1 on a failed gate
Reads out/COM616_<hook>_v1.mp4, build/<hook>_overlays.json, build/<hook>_shots.json, build/<hook>_caps.json."""
import sys, os, re, json, subprocess, difflib, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import edl616 as EDL
hook = sys.argv[1]; M = f"out/COM616_{hook}_v1.mp4"; os.makedirs("qa", exist_ok=True); L = []; fails = []
def say(ok, name, detail):
    L.append(f"- {'PASS' if ok else 'FAIL'} · {name}: {detail}"); print(L[-1], flush=True)
    if not ok: fails.append(name)
pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate:format=duration", "-of", "csv=p=0", M], capture_output=True, text=True).stdout.split()
w, h, fps = pr[0].split(",")[:3]; dur = float(pr[1]); say((w, h, fps) == ("1080", "1920", "30/1"), "format", f"{w}x{h} {fps} fps, {dur:.2f} s")
lu = subprocess.run(["ffmpeg", "-nostats", "-i", M, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", lu)[-1]); say(abs(I + 15) <= 1.0, "loudness", f"{I} LUFS (target -15)")
# ---- OCR text gate + caption position, at 2 fps
from rapidocr_onnxruntime import RapidOCR
import qa_ocr_lib as Q
ocr = RapidOCR(); shots = json.load(open(f"build/{hook}_shots.json")); caps = json.load(open(f"build/{hook}_caps.json")); ovl = json.load(open(f"build/{hook}_overlays.json"))
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", M, "-vf", "fps=2", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE); i = 0; stray = []; capy = []; brand = {}
det = cv2.FaceDetectorYN.create("build/models/yunet.onnx", "", (540, 960), 0.7, 0.3, 50); facehits = []
while True:
    raw = p.stdout.read(1080 * 1920 * 3)
    if len(raw) < 1080 * 1920 * 3: break
    t = i / 2; im = np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3); i += 1
    sh = max((s for s in shots if s["t"] <= t + 1e-3), key=lambda s: s["t"])
    for box, txt, conf in (ocr(im)[0] or []):
        xs = [q[0] for q in box]; ys = [q[1] for q in box]; x0, y0, x1, y1 = int(min(xs)), int(min(ys)), int(max(xs)), int(max(ys)); conf = float(conf)
        yc = (y0 + y1) / 2; inpic = 640 < yc < 1360                       # between the top boxes and the caption: text there is in the picture, not ours
        if inpic and conf >= 0.5 and Q.kind(txt) == "brand": brand.setdefault(sh["anchor"], set()).add(Q.norm(txt)[:14]); continue
        if Q.mine(txt):
            if 1380 < yc < 1640: capy.append((t, y0, y1))
            continue
        if conf < 0.6 or len(Q.norm(txt)) < 4: continue
        kind = Q.kind(txt)
        if kind == "brand": brand.setdefault(sh["anchor"], set()).add(Q.norm(txt)[:14])
        if kind == "STRAY": stray.append((t, sh["anchor"], x0, y0, x1, y1, txt))
    o = min(ovl, key=lambda r: abs(r["t"] - t))
    if o["boxes"]:
        _, faces = det.detect(cv2.resize(im, (540, 960)))
        for f in (faces if faces is not None else []):
            fx, fy, fw, fh = [v * 2 for v in f[:4]]
            for kind, bx, by, bw, bh in o["boxes"]:
                ix = max(0, min(fx + fw, bx + bw) - max(fx, bx)); iy = max(0, min(fy + fh, by + bh) - max(fy, by))
                if ix * iy > 0.15 * fw * fh and fw > 60: facehits.append((t, kind, sh["anchor"], int(fx), int(fy), int(fw), int(fh)))
say(not stray, "text gate (OCR, 2 fps)", "no text that is not ours, a printed brand word, or place signage" if not stray else "; ".join(f"{s[0]}s [{s[1]}] ({s[2]},{s[3]}) '{s[6]}'" for s in stray[:12]))
tops = [c[1] for c in capy]; bots = [c[2] for c in capy]
say(max(bots) <= 1635 and min(tops) >= 285 and (max(bots) - min(tops)) <= 2 * 130 + 40, "one caption position, inside 4:5", f"caption text lines between y {min(tops)} and {max(bots)} on {len(capy)} OCR hits")
say(not facehits, "no overlay on a face", "face detector under every hook, ranking, caption and end-row box: no hit" if not facehits else "; ".join(f"{f[0]}s {f[1]} over a face in [{f[2]}] at ({f[3]},{f[4]},{f[5]}x{f[6]})" for f in facehits[:12]))
# ---- rival logo check: the brand word is readable on the first shot of Hoka and Nike (Skechers is blurred by rule)
for sec, words in (("P1", ("hoka",)), ("P2", ("nike", "airmax", "air", "max"))):
    got = set().union(*[v for k, v in brand.items() if k.startswith(sec)]) if any(k.startswith(sec) for k in brand) else set()
    say(any(any(wd in g for wd in words) for g in got), f"rival logo readable in {sec}", f"OCR on the section's shots: {sorted(got)[:6]}")
sk = set().union(*[v for k, v in brand.items() if k.startswith("P3")]) if any(k.startswith("P3") for k in brand) else set()
say(not any("skech" in g for g in sk), "Skechers word not readable in P3", f"OCR brand words in P3: {sorted(sk)}")
# ---- shots: pacing, repeats
d = sorted(s["d"] for s in shots if s["src"] != "END"); med = d[len(d) // 2]; say(1.55 <= med <= 2.6, "pacing", f"{len(shots)} shots, median {med:.2f} s (reference 2.07 s, +-25 % = 1.55-2.59), shortest {d[0]:.2f} s, longest {d[-1]:.2f} s")
src = [s["src"] for s in shots]; rep = sorted({os.path.basename(x) for x in src if src.count(x) > 1}); say(len(rep) <= 1, "no clip twice", f"sources used twice: {rep} (one creator clip at two different moments is listed in the EDL)" if rep else "every source once")
first = next(s for s in shots if s["anchor"].startswith("P4")); say(first["t"] <= 47, "Comfortwear by ~0:40-0:45", f"reveal shot at {first['t']:.1f} s")
# ---- word gate on the master's own audio (large-v3) + end tail
from faster_whisper import WhisperModel
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", M, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, np.float32)
segs, _ = WhisperModel("large-v3", device="cpu", compute_type="int8").transcribe(x, beam_size=5, word_timestamps=True, condition_on_previous_text=False, language="en")
ws = [wd for s in segs for wd in s.words]
import importlib.util
spec = importlib.util.spec_from_file_location("mv", os.path.join(HERE, "make_vo.py"))
def toks(t):
    out = []
    for p_ in re.split(r"[-\s]", t.replace(",000", "000").replace(" ,000", "000")):
        n = re.sub(r"[^a-z0-9]", "", p_.lower())
        if n: out.append({"3": "three", "4": "four", "5": "five", "7": "seven", "8": "eight", "9": "nine", "10": "ten", "2": "two", "12": "twelve", "30": "thirty", "165": "165", "outsole": "outsole"}.get(n, n))
    return out
script = [r for r in json.load(open("edit/vo_script.json")) if r["id"] in (hook, "P1", "P2", "P3", "P4", "P5")]
a = toks(" ".join(r["text"] for r in script)); b = toks(" ".join(wd.word for wd in ws)); b = " ".join(b).replace("20 000", "20000").replace("500 000", "500000").replace("out sole", "outsole").replace("slickstone", "slick stone").split()
diff = [(a[i1:i2], b[j1:j2]) for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if tag != "equal"]
# a long-form pass can hallucinate a word: each difference is re-heard on its own 12 s window; it stands only if the script's words are missing there too
wm = WhisperModel("large-v3", device="cpu", compute_type="int8"); real = []
bt = []                                              # token -> time
for wd in ws:
    for _ in toks(wd.word): bt.append(wd.start)
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if tag == "equal": continue
    t0 = bt[min(j1, len(bt) - 1)] if bt else 0; seg = x[int(max(0, t0 - 6) * 16000):int((t0 + 6) * 16000)]
    s2, _ = wm.transcribe(seg, beam_size=5, condition_on_previous_text=False, language="en"); loc = " ".join(toks(" ".join(s.text for s in s2))).replace("20 000", "20000").replace("500 000", "500000").replace("out sole", "outsole").replace("slickstone", "slick stone")
    want = " ".join(a[max(0, i1 - 2):i2 + 2])
    if want not in loc: real.append((round(t0, 1), a[i1:i2], b[j1:j2], loc[:160]))
diff = real
say(not diff, "word gate (large-v3 on the master)", "heard words = script" if not diff else f"script vs heard: {diff[:8]}")
tail = dur - ws[-1].end; say(1.0 <= tail <= 2.1, "end tail", f"last word ends {ws[-1].end:.2f} s, file {dur:.2f} s: {tail:.2f} s after the last word")
hk = [wd for wd in ws if wd.end < next(s for s in shots if s["anchor"].startswith("P1"))["t"]]; bd = [wd for wd in ws if wd not in hk]
L.append(f"- INFO · read: hook {round(len(hk) / ((hk[-1].end - hk[0].start) / 60))} wpm, body {round(len(bd) / ((bd[-1].end - bd[0].start) / 60))} wpm (Whisper word count; never time-stretched)")
open(f"qa/gates_{hook}.md", "w").write(f"# COM616 {hook} v1: master gates ({M})\n\n" + "\n".join(L) + "\n")
print("FAILED:", fails if fails else "none"); sys.exit(1 if fails else 0)
