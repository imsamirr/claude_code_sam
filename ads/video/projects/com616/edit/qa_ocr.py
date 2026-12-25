"""Text gate: OCR frames and list every text that is not ours (captions, hook supers, ranking boxes, end rows) and not a brand word printed on a shoe or box.
    python edit/qa_ocr.py stills <hook>            (layout stills)
    python edit/qa_ocr.py master <mp4> <hook> [fps=2]
Prints one line per stray text with frame/time, box and text; exit 1 if any. Also prints the y range of our spoken captions (one-position check)."""
import sys, json, re, glob, os, subprocess, numpy as np, cv2
from rapidocr_onnxruntime import RapidOCR
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import edl616 as EDL
ocr = RapidOCR(); norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
mode = sys.argv[1]; hook = sys.argv[2] if mode == "stills" else sys.argv[3]
ours = set()
for sec, txt in EDL.CAPS.items():
    t = txt
    for pat, rep in EDL.CAPTION_FIX: t = re.sub(pat, rep, t, flags=re.I)
    for g in t.split("|"): ours.add(norm(g))
for k in ("H1", "H2", "H3"):
    for hit in EDL.TEXT[k]: ours.add(norm(" ".join(hit))); [ours.add(norm(l)) for l in hit]
for v in list(EDL.TEXT["rank"].values()) + EDL.TEXT["end_rows"]: ours.add(norm(v))
ALL = "".join(sorted(ours))
BRAND = ("hoka", "nike", "airmax", "air", "max", "skechers", "comfort", "wear", "comfortwear", "bondi", "clifton", "swiftwick")
import difflib
OC = str.maketrans("0o1il5s", "oooiiss")
OURS = [o.translate(OC) for o in ours]; ALLT = ALL.translate(OC)
def mine(t):
    n = norm(t).translate(OC)
    if len(n) < 2 or n in ALLT: return True
    for o in OURS:
        if n in o or o in n: return True
        mb = difflib.SequenceMatcher(None, n, o, autojunk=False).get_matching_blocks()
        if sum(b.size for b in mb) >= 0.8 * len(n) and len(n) >= 5: return True
    return False
def frames():
    if mode == "stills":
        for f in sorted(glob.glob(f"build/stills_{hook}/*.jpg")): yield os.path.basename(f), cv2.imread(f)
    else:
        fps = float(sys.argv[4]) if len(sys.argv) > 4 else 2
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", sys.argv[2], "-vf", f"fps={fps}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE); i = 0
        while True:
            raw = p.stdout.read(1080 * 1920 * 3)
            if len(raw) < 1080 * 1920 * 3: break
            yield f"{i / fps:.1f}s", np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3); i += 1
stray, capy = [], []
for name, im in frames():
    res, _ = ocr(im)
    for box, txt, conf in res or []:
        conf = float(conf)
        xs = [p[0] for p in box]; ys = [p[1] for p in box]; x0, y0, x1, y1 = int(min(xs)), int(min(ys)), int(max(xs)), int(max(ys))
        if mine(txt):
            if 1380 < (y0 + y1) / 2 < 1640: capy.append((y0 + y1) / 2)
            continue
        if conf < 0.6 or len(norm(txt)) < 3: continue
        tag = "brand-on-product" if any(b in norm(txt) for b in BRAND) else "STRAY"
        stray.append((name, tag, x0, y0, x1, y1, txt, round(float(conf), 2)))
for s in stray: print(*s)
n = sum(1 for s in stray if s[1] == "STRAY")
if capy: print("caption line centres y", round(min(capy)), "-", round(max(capy)))
print("STRAY", n); sys.exit(1 if n else 0)
