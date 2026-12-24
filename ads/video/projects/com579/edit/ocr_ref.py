"""OCR of the original, every 3rd frame: python edit/ocr_ref.py <part> <nparts> -> build/ocr_<part>.json"""
import cv2, json, sys
from rapidocr_onnxruntime import RapidOCR
part, n = int(sys.argv[1]), int(sys.argv[2]); ocr = RapidOCR()
cap = cv2.VideoCapture("reference/COM472_H1_atria.mp4"); out = {}; i = 0
while True:
    ok, f = cap.read()
    if not ok: break
    if i % 3 == 0 and (i // 3) % n == part:
        r, _ = ocr(f)
        out[i] = [[[int(min(p[0] for p in b)), int(min(p[1] for p in b)), int(max(p[0] for p in b)), int(max(p[1] for p in b))], t, round(float(s), 2)] for b, t, s in (r or [])]
    i += 1
json.dump(out, open(f"build/ocr_{part}.json", "w"))
