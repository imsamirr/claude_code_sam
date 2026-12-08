"""Check 3: OCR every 5th frame of the finished Spanish master and list any English caption or graphic words still on screen.
    python qa_english.py <k> -> <k>/build/qa_english.json (hits: [t, text, y])
English words = the original's transcript and its graphic texts; words that are also Spanish, brand/product names and
words printed on the footage itself (shoe boxes, calendars, the website screenshot) are reported separately for a look."""
import sys, json, re, subprocess, numpy as np
from rapidocr_onnxruntime import RapidOCR
k = sys.argv[1]; W, H = 720, 1280; ocr = RapidOCR()
NAME = {"com454_ho3": "COM454_HO3", "seniors": "Seniors", "traveling": "Traveling"}[k]
w = lambda t: set(re.sub(r"[^a-z ]", " ", t.lower()).split())
EN = w(" ".join(x["w"] for x in json.load(open(f"{k}/build/words.json")))) | w("best hsa fsa hack for nurses podiatrist physician free shipping sale up to off christmas eligible money back days guarantee for all orders reply comment holiday site wide the perfect gift sore feet black friday sale is here free gifts end of year")
ES = w(open(f"{k}/out/SPANISH3_{NAME}_ES.srt").read() + " " + " ".join(json.load(open("stefanbrain/gfx_words.json")).values().__str__().split()))
KEEP = {"comfortwear", "comfort", "wear", "ortho", "stretch", "cushion", "hsa", "fsa", "dpm", "adams", "sarah", "hoka", "hokas", "brooks", "skechers", "clouds",
        "balance", "new", "europe", "lisbon", "paris", "rome", "london", "barcelona", "edinburgh", "italy", "shoe", "shoes"}
bad = {x for x in EN - ES - KEEP if len(x) >= 3}
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"{k}/out/SPANISH3_{NAME}_ES_final.mp4", "-vf", "select='not(mod(n\\,5))'", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
i = 0; hits = []
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    res, _ = ocr(np.frombuffer(b, np.uint8).reshape(H, W, 3)); t = i * 5 / 30; i += 1
    for box, txt, s in (res or []):
        ws = w(txt) & bad
        if ws and float(s) > 0.6 and (box[2][1] - box[0][1]) > 14: hits.append((round(t, 2), txt, int(box[0][1])))
json.dump(hits, open(f"{k}/build/qa_english.json", "w")); print(k, len(hits), "hits"); [print(x) for x in hits[:60]]
