"""Check 3: OCR every 5th frame of the Spanish master (scaled to 720 wide) and list English caption/graphic words still on screen.
    python qa_english.py <k> -> <k>/build/qa_english.json"""
import sys, json, re, subprocess, numpy as np
from rapidocr_onnxruntime import RapidOCR
k = sys.argv[1]; W, H = 720, 1280; ocr = RapidOCR(); CODE = {"vid1": "DECWK2-VID1-ES", "vid2": "DECWK2-VID2-ES", "ho3": "COM450-HO3-ES"}[k]
w = lambda t: set(re.sub(r"[^a-záéíóúñü ]", " ", t.lower()).split())
EN = w(" ".join(x["w"] for x in json.load(open(f"{k}/build/words.json")))) | w("standing all day in a bigger body aching by heavier woman on her feet in sneakers made for someone else off money back guarantee")
ES = w(open(f"{k}/out/{CODE}.srt").read() + " oferta de fiestas descuento envío gratis garantía días de pie todo el día en un cuerpo grande con dolor a las mujer de mayor peso tenis para alguien más devolución")
KEEP = {"comfortwear", "comfort", "wear", "ortho", "stretch", "cushion", "hoka", "hokas", "brooks", "ghost", "cloud", "clouds", "balance", "new", "bondi", "oncloud", "skechers", "aetrex"}
bad = {x for x in EN - ES - KEEP if len(x) >= 3}
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"{k}/out/{CODE}_1080.mp4", "-vf", "select='not(mod(n\\,5))',scale=720:1280", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
i = 0; hits = []
while True:
    b = p.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    res, _ = ocr(np.frombuffer(b, np.uint8).reshape(H, W, 3)); t = i * 5 / 30; i += 1
    for box, txt, s in (res or []):
        ws = w(txt) & bad
        if ws and float(s) > 0.6 and (box[2][1] - box[0][1]) > 12: hits.append((round(t, 2), txt, int(box[0][1]), sorted(ws)))
json.dump(hits, open(f"{k}/build/qa_english.json", "w")); print(k, i, "frames read,", len(hits), "hits"); [print(x) for x in hits[:80]]
