"""Leftover-text check on a master: OCR every frame within 3 frames of every planned cut, every frame of the first 10 s, and one frame in 15 elsewhere.
Reports text that is not one of our captions / on-screen words.    HOOK=H1 python edit/qa_leftover.py out/COM505_H1_v1_final.mp4"""
import sys, re, os, cv2
from rapidocr_onnxruntime import RapidOCR
sys.path.insert(0, os.path.dirname(__file__)); import build as B, edl as E
ocr = RapidOCR(); cap = cv2.VideoCapture(sys.argv[1]); N = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
caps = B.captions(); allc = norm(" ".join(" ".join(c["lines"]) for c in caps))
known = norm(" ".join(B.HEADLINE[0]) + " ".join(E.LOWER_THIRD) + " ".join(E.STICKER) + E.RIBBON + " ".join(E.END_CARD["headline"]) + E.END_CARD["bar"] + " ".join(E.END_CARD["badges"]) + "foamflattensarchdrops comfortwear")
IGN = ("uddly", "running", "8888", "arahi", "clifton", "cufton", "gaviot", "pnrr", "letsfly", "road", "0ff", "6o", "stim", "iands", "hoka", "bondi")      # scene text (shoe-store shelf labels, a T-shirt) and OCR misreads of our own text
ks = set(range(0, min(N, 300))) | set(range(0, N, 15))
for r in B.plan():
    c = int(round(r["t0"] * 30)); ks |= set(range(max(0, c - 3), min(N, c + 4)))
odd = []
for k in sorted(ks):
    cap.set(cv2.CAP_PROP_POS_FRAMES, k); ok, f = cap.read()
    if not ok: continue
    res, _ = ocr(f)
    for box, txt, sc in (res or []):
        n = norm(txt)
        if len(n) < 4 or float(sc) < 0.75 or n in known or n in allc or any(i in n for i in IGN): continue
        if any(n in norm(" ".join(c["lines"])) or norm(" ".join(c["lines"])) in n for c in caps): continue
        odd.append((k, round(k / 30, 2), txt, round(float(sc), 2), int(box[0][1])))
for o in odd: print(o)
print(sys.argv[1], "frames checked", len(ks), "odd", len(odd))
