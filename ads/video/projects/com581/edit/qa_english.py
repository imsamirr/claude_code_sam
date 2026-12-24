"""Check 3: OCR of the finished cut on every 5th frame for leftover English (and Christmas/holiday words). A frame is flagged when a text
line holds an English caption word of COM494 H3 that is not also Spanish, a brand or footage text. python edit/qa_english.py <mp4>"""
import sys, re, json, cv2
from rapidocr_onnxruntime import RapidOCR
sys.path.insert(0, "edit"); from lines import SEG, HOOKS
S = json.load(open("reference/states.json"))["states"]
en = set(w for s in S for w in re.findall(r"[a-z']+", s["text"].lower())) | {"biggest", "holiday", "mistake", "running", "shoes", "fail", "hour", "lines", "tested", "survives", "podiatrist", "physician", "christmas", "sale", "sitewide", "shipping", "free", "guarantee", "money", "back", "eligible", "live", "now", "up", "to", "day"}
es = set(w for t in list(SEG.values()) + sum(HOOKS.values(), []) for w in re.findall(r"[a-záéíóúñü']+", t.lower())) | {"hasta", "off", "envío", "gratis", "disponible", "hoy", "menos", "par", "garantía", "días", "elegible", "hsa", "fsa", "doctor", "podología", "dr", "brown", "dpm", "comfortwear", "el", "de", "en", "peor", "error", "disney", "aguanten", "pasar", "son", "eso", "fallan", "filas", "probamos", "cuáles", "aguantan", "verdad", "h"}
ok = {"nike", "air", "max", "hoka", "on", "cloud", "brooks", "ghost", "skechers", "memory", "foam", "standby", "min", "a", "no", "the", "in", "i"}
flag = en - es - ok; o = RapidOCR(); cap = cv2.VideoCapture(sys.argv[1]); n = 0; hits = []
while True:
    ok_, f = cap.read()
    if not ok_: break
    if n % 5 == 0:
        res, _ = o(f)
        for box, txt, sc in (res or []):
            if float(sc) < 0.6: continue
            ws = re.findall(r"[a-záéíóúñü']+", txt.lower()); bad = [w for w in ws if w in flag and len(w) > 2]
            if bad and (box[2][1] - box[0][1]) > 34: hits.append((n, round(n / 30, 2), txt, bad))
    n += 1
print(sys.argv[1], "frames", n, "flagged", len(hits))
for h in hits: print(" ", h)
