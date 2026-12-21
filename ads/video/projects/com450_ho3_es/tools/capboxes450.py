"""Per-frame English caption boxes for COM450 (720-px coordinates; the source is 1080 and was OCR'd at 720): OCR lines whose words
match the voice-over said within +-3 s (so logos and footage text stay), anywhere in the frame, outside the graphics handled in
gfx450 (lower third 19.7-21.4 s, sticker 5650-5731, end card from 6170). Each frame gets the union of its OCR'd neighbours (+-2).
    python capboxes450.py -> ho3/build/capboxes.json, ho3/build/capbands.json"""
import json, glob, re, difflib, unicodedata
import numpy as np
k = "ho3"; N = 6470
norm = lambda x: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", x.lower()).encode("ascii", "ignore").decode())
o = {}
for p in glob.glob(f"{k}/build/ocr_*.json"): o.update({int(f): v for f, v in json.load(open(p)).items()})
words = json.load(open(f"{k}/build/words.json"))
def said(t): return [norm(x["w"]) for x in words if t - 3 <= x["s"] <= t + 3]
def match(txt, t):
    vw = said(t); ow = [norm(x) for x in re.split(r"[\s/*]+", txt) if norm(x)]
    if not ow or not vw: return False
    hit = sum(any(a == b or (len(a) >= 3 and difflib.SequenceMatcher(None, a, b).ratio() >= 0.7) or (len(a) >= 4 and a in b) for b in vw) for a in ow)
    return hit >= max(1, 0.5 * len(ow))
def excluded(f, b):
    x0, y0, x1, y1 = b
    if f >= 6170 or 5650 <= f <= 5731: return True
    if 585 <= f <= 645 and y0 > 1000 and x0 < 420: return True
    if 340 <= f <= 400 and y1 < 900: return True                           # HOKA / BROOKS logos printed on the shoes (footage, not captions)           # lower third "Dr. Adams, DPM"
    return False
ob = {}
for f, L in o.items():
    B = []
    for x0, y0, x1, y1, t, s in L:
        if s < 0.55 or (y1 - y0) > 90 or (y1 - y0) < 12: continue
        b = [int(x0), int(y0), int(x1), int(y1)]
        if excluded(f, b) or not match(t, f / 30): continue
        B.append(b)
    ob[f] = B
out = {}
for i in range(N):
    B = [b for j in range(i - 2, i + 3) for b in ob.get(j, [])]
    if B: out[i] = B
json.dump(out, open(f"{k}/build/capboxes.json", "w"))
# bands: caption rows cluster in a few heights; each band gets its own clean-plate pass
cy = np.array([(b[1] + b[3]) / 2 for B in out.values() for b in B])
bands = [(170, 470), (460, 740), (780, 1090), (1080, 1260)]
cnt = {f"{a}-{b}": int(((cy >= a + 30) & (cy < b - 30)).sum()) for a, b in bands}
json.dump(bands, open(f"{k}/build/capbands.json", "w"))
print(len(out), "frames with captions; boxes per band:", cnt, "; outside bands:", int(sum(1 for c in cy if not any(a + 30 <= c < b - 30 for a, b in bands))))
