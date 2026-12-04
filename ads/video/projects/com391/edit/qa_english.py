"""QA: OCR the finished Spanish cut (every 10th frame) and list any on-screen English caption words that survived."""
import sys, json, re, subprocess, numpy as np
from rapidocr_onnxruntime import RapidOCR
h = sys.argv[1]; W, H = 540, 960; ocr = RapidOCR()
EN = set(re.sub(r"[^a-z ]", " ", " ".join(x["w"] for x in json.load(open("build/ref/H1_words.json"))).lower()).split())
ES = set(re.sub(r"[^a-záéíóúñü ]", " ", open(f"out/COM391_{h}.srt").read().lower()).split())
bad = {w for w in EN - ES if len(w) >= 4} - {"disney", "nike", "hoka", "hokas", "brooks", "ghost", "cloud", "magic", "kingdom", "animal", "epcot", "comfortwear"}
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"out/COM391_{h}_final.mp4", "-vf", f"select='not(mod(n\\,10))',scale={W}:{H}", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
i = 0; hits = []
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    res, _ = ocr(np.frombuffer(b, np.uint8).reshape(H, W, 3)); t = i * 10 / 30; i += 1
    for box, txt, s in (res or []):
        ws = set(re.sub(r"[^a-z ]", " ", txt.lower()).split()) & bad
        if ws and float(s) > 0.6: hits.append((round(t, 2), txt, int(box[0][1] * 2)))
json.dump(hits, open(f"build/qa_english_{h}.json", "w")); print(len(hits), "hits"); [print(x) for x in hits[:80]]
