"""Check 3: OCR the finished Spanish cut on every 5th frame and list English words from COM483's script/text that show on screen.
python edit/qa_english.py <mp4> <tag>  -> build/qa_english_<tag>.json"""
import sys, json, re, subprocess, numpy as np
from rapidocr_onnxruntime import RapidOCR
f, tag = sys.argv[1], sys.argv[2]; W, H = 540, 960; ocr = RapidOCR()
en = " ".join(w["w"] for t in ("H1", "H2", "H3", "bodyA", "bodyB", "bodyC") for ws in json.load(open(f"edit/vo3/{t}_final.json"))["sections"].values() for w in ws)
en += " holiday sale sitewide free shipping money back guarantee eligible arch support wide toe box non slip grip plus sized women stop packing"
EN = set(re.sub(r"[^a-z ]", " ", en.lower()).split())
ES = set(re.sub(r"[^a-záéíóúñü ]", " ", " ".join(json.load(open("edit/es_script.json")).values()).lower()).split())
FOOT = {"disney", "hoka", "hokas", "skechers", "crocs", "clouds", "cloud", "comfortwear", "memory", "foam", "bondi", "happiest", "place", "earth", "resort", "shuttle", "wear", "comfort"}
bad = {w for w in EN - ES if len(w) >= 4} - FOOT
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f, "-vf", f"select='not(mod(n\\,5))',scale={W}:{H}", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
i = 0; hits = []
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    res, _ = ocr(np.frombuffer(b, np.uint8).reshape(H, W, 3)); t = i * 5 / 30; i += 1
    for box, txt, s in (res or []):
        ws = set(re.sub(r"[^a-z ]", " ", txt.lower()).split()) & bad
        if ws and float(s) > 0.6: hits.append((round(t, 2), txt, int(box[0][1] * 2), sorted(ws)))
json.dump(hits, open(f"build/qa_english_{tag}.json", "w")); print(i, "frames,", len(hits), "hits"); [print(x) for x in hits[:60]]
