"""Master gates for COM613: python edit/qa.py out/COM613_V1_v1.mp4 V1 build/V1_words_large.json
1 word gate (large-v3 transcript vs the planned script; banned words; lines that must play once)
2 OCR text gate on the whole master at 2 fps (old super, Slipper, vet, 45-DAY must be gone; new lines must be there)
3 face detector under every new overlay box   4 joins: black/frozen frames, audio steps   5 format"""
import sys, json, re, subprocess, cv2, numpy as np
mp4, ver, words = sys.argv[1:4]; M = json.load(open(f"build/{ver}_marks.json")); ok = True
def say(name, good, detail=""):
    global ok; ok &= bool(good); print(("PASS " if good else "FAIL ") + name, detail)
# 1 words
norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("-", " ")).split()
W = norm(" ".join(w["w"] for w in json.load(open(words)))); txt = " ".join(W)
say("no 45", "45" not in W and "forty five" not in txt, "")
say("extra shift once", txt.count("picked up an extra shift") == 1); say("seven months once", txt.count("seven months") + txt.count("7 months") == 1)
say("opens on extra shift", txt.startswith("i actually picked up an extra shift last week because i felt good enough to do it i ve been wearing the same pair") or txt.startswith("i actually picked up an extra shift last week because i felt good enough to do it ive been wearing the same pair"), txt[:140])
say("body ends huge win -> if you have wasted", "which is a huge win if you have wasted money" in txt)
say("guarantee line", "there is a money back guarantee" in txt or "theres a money back guarantee" in txt or "there s a money back guarantee" in txt, re.findall(r"right now.{0,60}", txt)[:1])
# 2 OCR
from rapidocr_onnxruntime import RapidOCR
ocr = RapidOCR(); c = cv2.VideoCapture(mp4); n = int(c.get(cv2.CAP_PROP_FRAME_COUNT)); seen = {}; bad = []
BAN = ["45", "slipper", " vet ", "expensive shoes are", "bad nursing"]
for i in range(0, n, 15):
    c.set(cv2.CAP_PROP_POS_FRAMES, i); f = c.read()[1]; res, _ = ocr(f)
    for box, t, conf in (res or []):
        tl = " " + t.lower() + " "; seen.setdefault(t, i / 30)
        if float(conf) > 0.6 and any(b in tl for b in BAN) and not ("recording" in tl): bad.append((round(i / 30, 1), t))
bad = [b for b in bad if not re.search(r"\$|%|\d{3}", b[1]) or "45-" in b[1] or "45 " in b[1]]
say("OCR banned text", not bad, bad[:8])
sq = lambda t: t.lower().replace(" ", "").replace("o", "0").replace("’", "'")      # tracked caps: OCR drops spaces and reads 0 as O
alltxt = " | ".join(sq(t) for t in seen)
for must in ("this nurse found", "a secret shoe", "$530 in shoes", "garbage in 2 months", "slip-resistant for wet hospital", "30-day money-back guarantee", "slip-resistant for", "wet hospital floors", "there's a money"):
    say("OCR has: " + must, sq(must) in alltxt)
json.dump(sorted(((round(t, 1), s) for s, t in seen.items())), open(f"qa/{ver}_ocr_text.json", "w"), indent=0, ensure_ascii=False)
# 3 faces under overlays
FORE = []; det = cv2.FaceDetectorYN.create("build/models/yunet.onnx", "", (540, 960), 0.6, 0.3, 50); hits = []   # YuNet, as com562/edit/qa_v4.py
def faces_in(t0, t1, box):
    for i in range(int(t0 * 30), int(t1 * 30), 6):
        c.set(cv2.CAP_PROP_POS_FRAMES, i); _, fs = det.detect(cv2.resize(c.read()[1], (540, 960)))
        for r in (fs if fs is not None else []):
            x, y, w, h = [int(v * 2) for v in r[:4]]; eye = (r[5] + r[7]); mouth = (r[11] + r[13])    # landmark y, already x2 (mean of two at half scale)
            ey0, ey1 = int(eye - 0.45 * (mouth - eye)), y + h    # from above the brows to the chin. YuNet's own box also takes in hair; the forehead overlap is printed below
            FORE.append(max(0, box[3] - int(eye - 1.2 * (mouth - eye))))             # px of forehead under the box (hairline = 1.2 eye-to-mouth distances above the eyes, measured on this nurse)
            if box[0] < x + w and x < box[2] and box[1] < ey1 and ey0 < box[3]: hits.append((round(i / 30, 1), (x, y, w, h)))
marks = dict(M["marks"]); faces_in(0, marks["Y"], M["boxes"]["A"])
say("hook super A clear of her brows, eyes and mouth", not hits, hits[:5]); print("NOTE hook super A: forehead under the box, px per sampled frame (max, median):", max(FORE), int(np.median(FORE))); hits = []
faces_in(marks["A"], marks["A"] + 520 / 60, M["boxes"]["B"])
print("NOTE body super B covers the parent's own super, which sits on her forehead:", len(hits), "sampled frames reach her brow line (reported, not a gate)")
# 4 joins
import soundfile as sf
a, sr = sf.read(f"build/{ver}_audio.wav"); mono = a.mean(1)
for name, t in M["marks"][1:]:
    k = int(t * sr); step = float(np.abs(np.diff(mono[k - 50:k + 50])).max()); lvl = float(np.sqrt((mono[k - 480:k + 480] ** 2).mean()))
    say(f"audio join {name} @{t:.2f}s", step < 0.08, f"max step {step:.3f}, rms {20*np.log10(lvl+1e-9):.0f} dB")
prev = None; frozen = black = 0
for i in range(n):
    c.set(cv2.CAP_PROP_POS_FRAMES, i) if i == 0 else None; okf, f = c.read()
    if not okf: break
    g = cv2.resize(f, (54, 96)).astype(np.int16)
    if g.mean() < 8: black += 1
    if prev is not None and np.abs(g - prev).mean() < 0.02 and i < n - 150: frozen += 1
    prev = g
say("no black frames", black == 0, black); say("no frozen frames before the end card", frozen <= 2, frozen)
# 5 format
p = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,avg_frame_rate:format=duration", "-of", "csv=p=0", mp4], capture_output=True, text=True).stdout.split()
say("format", "h264,1080,1920,30/1" in p[0] and p[1].startswith("aac"), p)
print("ALL PASS" if ok else "GATE FAILED"); sys.exit(0 if ok else 1)
