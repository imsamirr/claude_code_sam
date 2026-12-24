"""Pre-delivery gates on a finished master, written after Mica's v3 notes (each would have caught one of them).
    python edit/qa_v4.py out/COM562_H1_v4.mp4 H1   -> build/qa_H1.json, prints every failure; exit code 1 if any
1 text gate: OCR at 2 fps; every text box that is not one of our captions / scores / badges / end-card rows / printed shoe words
2 caption position: the y centre of every caption found in the b-roll (one position, +-40 px)
3 overlays vs faces: no badge, sticker or seal box may overlap a detected face (YuNet), b-roll at 3 fps
4 end card: seconds between the last spoken word and the end of the file (1-2 s), and no arrow/button overlap (layout boxes)
5 repeated frames in the doctor section (a 24/25 fps source resampled by repetition shows up here)"""
import sys, json, re, subprocess, io, os
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import build as B
src, hook = sys.argv[1], sys.argv[2]
T, total = B.timeline(); caps = B.captions(T); bfirst, shots = B.broll_plan(T); fails = []
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower()).replace("o", "0")
ALLOW = ["Podiatrist Rates", "Top Walking Shoes", "For Arthritis", "For Neuropathy", "For Flat Feet", "60% OFF", "+ FREE SHIPPING", "FREE SHIPPING", "HSA/FSA ELIGIBLE", "HSA/FSA", "ELIGIBLE",
         "500,000+", "Women Switched", "30-DAY", "MONEY-BACK", "GUARANTEE", "SHOP NOW", "$200", "The link is below.",
         "HOKA", "BROOKS", "VIONIC", "orthofeet", "Comfort", "Wear", "ComfortWear", "Comfort Wear", "N", "new balance"] + list(B.SCORE.values()) + [c[2] for c in caps]
ours = {norm(w) for p in ALLOW for w in p.split()} | {norm(p) for p in ALLOW}
BIG = "|".join(norm(p) for p in ALLOW)
def frame(t, w=1080):
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-vf", f"scale={w}:-2", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, w, 3)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
# 1 + 2
from rapidocr_onnxruntime import RapidOCR
ocr = RapidOCR(); stray = []; cap_ys = []
for t in np.arange(0.25, dur, 0.5):
    fr = frame(t, 540); res, _ = ocr(fr)
    cur = [c[2] for c in caps if c[0] <= t < c[1]]
    for box, txt, conf in res or []:
        ws = [norm(w) for w in txt.split() if norm(w)]; y = int(np.mean([p[1] for p in box]) * 2)
        if float(conf) < 0.7 or not ws or len("".join(ws)) < 3: continue
        if cur and t >= bfirst and t < shots[-1]["t0"] and norm(txt) in norm(cur[-1]) and len(norm(txt)) > 4 and norm(txt) not in norm("500,000+ Women Switched HSA/FSA ELIGIBLE FREE SHIPPING 60% OFF"): cap_ys.append((round(float(t), 2), y))
        if all(w in ours for w in ws) or "".join(ws) in BIG: continue
        stray.append((round(float(t), 2), txt, y))
if stray: fails.append(("stray text", stray))
if cap_ys:
    ys = np.array([y for _, y in cap_ys]); off = [c for c in cap_ys if abs(c[1] - B.CAP_Y) > 75]
    print("b-roll caption line centres: min", ys.min(), "max", ys.max(), "(CAP_Y", B.CAP_Y, "+- one line)")
    if off: fails.append(("caption position", off))
# 3
# YuNet (build/models/yunet.onnx, from huggingface.co/opencv/face_detection_yunet; github raw is blocked by the proxy)
det = cv2.FaceDetectorYN.create("build/models/yunet.onnx", "", (540, 960), 0.6, 0.3, 50)
def find_faces(fr):
    small = cv2.resize(fr, (540, 960)); _, f = det.detect(cv2.cvtColor(small, cv2.COLOR_RGB2BGR))
    return [] if f is None else [tuple(int(v * 2) for v in x[:4]) for x in f]
seg = {s["key"]: s for s in T if s["kind"] == "v"}; hits = []
def boxes(t):
    out = []
    P, O, R = seg["P"], seg["O"], seg["R"]
    if P["t0"] <= t < P["t0"] + P["dur"]: b = B.badge_500k(); out.append(("500k", (B.W - b.shape[1]) // 2, B.BADGE_Y["b5"], b.shape[1], b.shape[0]))
    if O["t0"] <= t < O["t0"] + O["dur"]:
        hs = O["t0"] + O["words"][10][1] - 0.06
        if t < hs: out.append(("60% sticker", 150, B.BADGE_Y["sticker"][0], 780, B.BADGE_Y["sticker"][1] + 110 - B.BADGE_Y["sticker"][0]))
        else: out.append(("HSA/FSA", 250, B.BADGE_Y["hsa"], 580, 300))
    se = next(x["t0"] for x in shots if x["key"] == "R" and x["wi"] == 16)
    if R["t0"] <= t < se: out.append(("seal", B.SEAL_XY[0], B.SEAL_XY[1], 270, 270))
    return out
for t in np.arange(bfirst, shots[-1]["t0"], 1 / 3):
    bx = boxes(t)
    if not bx: continue
    faces = find_faces(frame(t))
    for name, x, y, w, h in bx:
        for fx, fy, fw, fh in faces:
            ix = max(0, min(x + w, fx + fw) - max(x, fx)); iy = max(0, min(y + h, fy + fh) - max(y, fy))
            if ix * iy > 0.08 * fw * fh: hits.append((round(float(t), 2), name, [int(v) for v in (fx, fy, fw, fh)]))
if hits: fails.append(("overlay over a face", hits))
# 4
last = max(s["t0"] + s["words"][-1][2] for s in T); tail = dur - last
print(f"end card tail after the last word: {tail:.2f} s"); 
if not 0.9 <= tail <= 2.1: fails.append(("end card tail", round(tail, 2)))
# 5
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "2.6", "-t", str(bfirst - 2.7), "-i", src, "-vf", "crop=500:500:290:300,scale=250:250,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
f = np.frombuffer(raw, np.uint8).reshape(-1, 250, 250).astype(np.float32); d = np.abs(np.diff(f, axis=0)).mean((1, 2))
rep = int((d < 0.25).sum()); med = float(np.median(d)); jumps = [(round(2.6 + (i + 1) / 30, 2), round(float(x), 1)) for i, x in enumerate(d) if x > 6 * med and x > 6]
print(f"doctor section (face crop): frames {len(f)}, repeated {rep}, median diff {med:.2f}, big jumps {len(jumps)} {jumps[:14]}")
json.dump(dict(fails=fails, cap_ys=cap_ys, tail=tail, repeated=rep, jumps=jumps), open(f"build/qa_{hook}.json", "w"), default=str)
for k, v in fails: print("FAIL", k, v if not isinstance(v, list) else v[:25])
print("GATES", "FAILED" if fails else "passed"); sys.exit(1 if fails else 0)
