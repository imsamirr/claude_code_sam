"""OCR the finished master every 0.5 s and list text that is not ours (captions, labels, hook text, end card).
User note 2026-12-21: "Make sure the b-roll clips you select, you hide the text from the original clips".
    python edit/qa_text.py out/COM572_H1_final.mp4 H1 > build/qa_text_H1.txt"""
import sys, re, json, subprocess, difflib, numpy as np
from rapidocr_onnxruntime import RapidOCR
sys.path.insert(0, "edit"); import edl572 as E
f, hook = sys.argv[1], sys.argv[2]
ours = " ".join(w["w"] for sec in [hook] + E.BODY_SECS for w in E.WORDS[sec]) + " " + " ".join(" ".join(v) for v in E.LABEL.values())
ours += " On Clouds ($150) Brooks ($140) New Balance ($120) SOFT FOAM COMPRESSES FLAT 1. ARCH SUPPORT 2. WIDE TOE-BOX 3. NON-SLIP GRIP"
ours = re.sub(r"[^a-z0-9 ]", "", ours.lower()).split()
brand = re.compile(r"^(brooks|n|nb|new ?balance|on|cloud|ghost.*|glycerin.*|dna ?loft|loft|nitrogen.*|comfort.?wear|comfort|wear|\d{1,2})$", re.I)
ocr = RapidOCR(); dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
end_card = dur - 10.0
for t in np.arange(0.2, end_card, 0.5):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", f, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3)
    res, _ = ocr(fr, use_cls=False)
    for pts, txt, sc in res or []:
        if float(sc) < 0.7: continue
        toks = re.sub(r"[^a-z0-9 ]", "", txt.lower()).split()
        if not toks or all(brand.match(x) for x in toks): continue
        hit = sum(1 for x in toks if x in ours or difflib.get_close_matches(x, ours, 1, 0.8)) / len(toks)
        if hit < 0.6: print(f"{t:6.1f}s  y={int(pts[0][1]):4d}  {txt}", flush=True)
