"""QA (spanish-ads check 3): OCR every 5th frame of a finished cut and list English words from COM55's captions and graphics that survived.
python edit/qa_english.py A -> build/qa_english_A.json"""
import sys, json, re, subprocess, numpy as np
from rapidocr_onnxruntime import RapidOCR
h = sys.argv[1]; W, H = 540, 960; ocr = RapidOCR()
EN = set(re.sub(r"[^a-z ]", " ", " ".join(w[0] for s in json.load(open("reference/COM55_words.json")) for w in s["w"]).lower()).split())
EN |= {"take", "advantage", "discounts", "sitewide", "free", "shipping", "doctor", "recommended", "guarantee", "money", "back", "podiatrist", "rates", "safest", "seniors", "under"}
ES = set(re.sub(r"[^a-záéíóúñü ]", " ", open(f"out/COM578-ES-{h}.srt").read().lower()).split())
bad = {w for w in EN - ES if len(w) >= 4} - {"comfortwear", "balance", "brooks", "bondi", "vionic", "sketchers", "orthofeet", "comfort", "wear"}
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"out/COM578-ES-{h}.mp4", "-vf", f"select='not(mod(n\\,5))',scale={W}:{H}", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
i = 0; hits = []
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    res, _ = ocr(np.frombuffer(b, np.uint8).reshape(H, W, 3)); t = i * 5 / 30; i += 1
    for box, txt, s in (res or []):
        ws = set(re.sub(r"[^a-z ]", " ", txt.lower()).split()) & bad
        if ws and float(s) > 0.6: hits.append((round(t, 2), txt, int(box[0][1] * 2)))
json.dump(hits, open(f"build/qa_english_{h}.json", "w")); print(len(hits), "hits"); [print(x) for x in hits[:60]]
