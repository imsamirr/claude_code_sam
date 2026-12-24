"""Checks on a finished version (spanish-ads step 7). python edit/qa.py H1 [ocr|voice|scan|all] -> qa/<V>_qa.json
ocr   : every 5th frame, any English caption word left (check 3) and the brand spellings shown
voice : Whisper medium on the mixed voice track against the brief's words (check 4)
scan  : repeated frames and frame-difference jumps on the presenter section of the master, beside the original's own (check 10)"""
import sys, os, json, re, subprocess, numpy as np, cv2
sys.path.insert(0, os.path.dirname(__file__))
V = sys.argv[1]; what = sys.argv[2] if len(sys.argv) > 2 else "all"; out = {}; qf = f"qa/{V}_qa.json"
if os.path.exists(qf): out = json.load(open(qf))
PL = json.load(open(f"build/plan_{V}.json")); MP4 = f"out/COM579_{V}_video.mp4"
EN = set("the and with your our for you this that these they were what was all not made shoes shoe women woman heavy weight foam feet pain days work test tested real runners under over into still feel like their them every day free risk money back guarantee right now can keeps steady wet floors less strain step wore years months asked keep pairs ordered backups switch have held firm entire later confirmed collapsed hour said first stable supportive did happened deeply skeptical honey find works spent hundreds trying through full dealing five ran heavier specifically swell wide boxes narrow toe concrete hard heel takes goes flat bodies lightweight designed flattened insoles memory ripped sole midday squeezed toes too compressed within weeks cushioning failed bigger one's".split())
if what in ("ocr", "all"):
    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR(); cap = cv2.VideoCapture(MP4); i = 0; hits = []; brands = {}
    while True:
        ok, f = cap.read()
        if not ok: break
        if i % 5 == 0:
            r, _ = ocr(cv2.resize(f, (720, 1280)))
            for b, t, s in (r or []):
                if float(s) < 0.6: continue
                ws = [w for w in re.findall(r"[a-z']+", t.lower()) if w in EN]
                for bn in ("hoka", "h0ka", "sk*chers", "skechers", "brooks", "balance", "orthofeet", "comfortwear"):
                    if bn in t.lower(): brands[bn] = brands.get(bn, 0) + 1
                if len(ws) >= 2 or (len(ws) == 1 and len(t.split()) == 1 and len(t) > 3): hits.append((round(i / 30, 2), t))
        i += 1
    out["ocr_frames"] = i // 5; out["english_hits"] = hits; out["brands_seen"] = brands
    print(V, "OCR frames", i // 5, "English-looking hits", len(hits)); [print("  ", h) for h in hits[:60]]; print("  brands", brands)
if what in ("voice", "all"):
    import soundfile as sf, difflib
    from faster_whisper import WhisperModel
    from lines import TXT, say, ROWS
    y, sr = sf.read(f"build/vox_{V}.wav"); import librosa; y = librosa.resample(y, orig_sr=sr, target_sr=16000).astype(np.float32)
    wm = WhisperModel("medium", device="cpu", compute_type="int8"); segs, _ = wm.transcribe(y, language="es"); hyp = " ".join(s.text for s in segs).strip()
    keys = [k for k, _ in PL["voice"]]; want = " ".join(TXT[k] for k in keys)
    n = lambda t: [re.sub(r"[^a-z0-9áéíóúñü]", "", w) for w in t.lower().split() if re.sub(r"[^a-z0-9áéíóúñü]", "", w)]
    a, b = n(want), n(hyp); sm = difflib.SequenceMatcher(a=a, b=b); diffs = [(" ".join(a[i1:i2]), " ".join(b[j1:j2])) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]
    out["voice_hyp"] = hyp; out["voice_match"] = round(sm.ratio(), 3); out["voice_diffs"] = diffs
    print(V, "voice match", out["voice_match"]); [print("   brief:", d[0], "| heard:", d[1]) for d in diffs]
if what in ("scan", "all"):
    def gray(path, a, b, crop):
        cap = cv2.VideoCapture(path); cap.set(cv2.CAP_PROP_POS_FRAMES, a); fr = []
        for _ in range(b - a):
            ok, f = cap.read()
            if not ok: break
            h, w = f.shape[:2]; x0, y0, x1, y1 = [int(c * w / 720) for c in crop]; fr.append(cv2.resize(cv2.cvtColor(f[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY), (150, 150)).astype(np.float32))
        return fr
    def stats(fr):
        d = np.array([np.abs(a - b).mean() for a, b in zip(fr[:-1], fr[1:])]); med = np.median(d)
        return dict(frames=len(fr), repeats=int((d < 0.25).sum()), repeat_pct=round(float((d < 0.25).mean() * 100), 1), median_diff=round(float(med), 2), jumps=[int(i + 1) for i in np.where((d > 4 * med) & (d > 8))[0]])
    CROP = (420, 600, 720, 1280)   # the presenter, bottom right
    lip = [p for p in PL["hook"] if p.get("lip")]; a, b = int(round(lip[0]["t0"] * 30)), int(round(lip[-1]["t1"] * 30))
    out["scan_master"] = stats(gray(MP4, a, b, CROP)); out["scan_original"] = stats(gray("reference/COM472_H1_atria.mp4", lip[0]["a"], lip[-1]["b"], CROP))
    print(V, "presenter section", a, b, "ours", out["scan_master"], "| original", out["scan_original"])
json.dump(out, open(qf, "w"), ensure_ascii=False, indent=1)
