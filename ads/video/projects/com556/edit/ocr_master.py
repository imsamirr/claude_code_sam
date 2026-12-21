"""Text gate on a finished master: OCR at 2 fps and list every text box that is not one of our captions, hook boxes,
sticker or end-card rows (matched by words against the SRT and hook_text.json). The list must be empty before delivery.
    python edit/ocr_master.py out/COM556_H1_final.mp4 H1"""
import sys, json, re, subprocess, io
import numpy as np
from PIL import Image
from rapidocr_onnxruntime import RapidOCR
src, hook = sys.argv[1], sys.argv[2]
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower()).replace("o", "0")   # o/0 OCR confusions
ours = set()
for line in open(f"out/COM556_{hook}.srt"):
    for w in line.split(): ours.add(norm(w))
ht = json.load(open("edit/hook_text.json"))
phr = [l for l in open(f"out/COM556_{hook}.srt") if not l.strip().isdigit() and "-->" not in l]
for x in ht.get(hook, []) + [l for b in ht.get("_lines", {}).get(hook, []) for l in b]: phr.append(x); [ours.add(norm(w)) for w in x.split()]
phr += ["HOLIDAY SALE 60% OFF FREE SHIPPING", "Holiday Sale: 60% Off", "30-Day Money-Back Guarantee", "HSA/FSA Eligible", "Shop Now"]
BIG = "|".join(norm(x) for x in phr)
for w in "HOLIDAY SALE 60% OFF FREE SHIPPING 30-Day Money-Back Guarantee HSA/FSA Eligible Shop Now Comfort Wear ComfortWear".split(): ours.add(norm(w))
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
ocr = RapidOCR(); bad = []
for t in np.arange(0.25, dur, 0.5):
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", f"{t:.2f}", "-i", src, "-frames:v", "1", "-vf", "scale=540:960", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    res, _ = ocr(np.asarray(Image.open(io.BytesIO(raw)).convert("RGB")))
    for box, txt, conf in res or []:
        ws = [norm(w) for w in txt.split() if norm(w)]
        if float(conf) < 0.7 or not ws or len("".join(ws)) < 3: continue
        if all(w in ours for w in ws) or "".join(ws) in BIG: continue
        bad.append((round(float(t), 2), txt, int(min(p[1] for p in box) * 2)))
for b in bad: print(*b)
json.dump(bad, open(f"build/ocr_master_{hook}.json", "w"))
print(f"{len(bad)} text boxes not ours in {src}")
