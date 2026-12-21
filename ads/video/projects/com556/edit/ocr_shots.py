"""Text gate, per shot: OCR every shot of a hook at output framing (no captions) every 0.4 s and print the text found.
    python edit/ocr_shots.py H1 [--only substring]     -> build/ocr_shots_<H>.json
Our own graphics (SITE, STICK, END) are skipped. Brand words printed on shoes/boxes are reported too: judge them by eye."""
import sys, json, subprocess, io
sys.path.insert(0, "edit"); hook = sys.argv[1]; only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
sys.argv = ["x", "plan", hook]
import build as B
from rapidocr_onnxruntime import RapidOCR
from PIL import Image
import numpy as np
ocr = RapidOCR(); out = []
audio, words, total = B.timeline(hook)
for s in B.shots_for(hook, words, total):
    if s["src"] in ("END", "STICK") or s["src"].startswith("SITE:"): continue
    if only and only not in s["src"]: continue
    o = dict(s["o"]); o.pop("blurk", None); o.pop("flash", None); f = B.render_shot(dict(s, o=o), preview=True); d = s["n"] / 30; hits = []
    for t in np.arange(0.05, d, 0.4):
        raw = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", f"{t:.2f}", "-i", str(f), "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        if not raw: continue
        im = np.asarray(Image.open(io.BytesIO(raw)).convert("RGB").resize((540, 960)))
        res, _ = ocr(im)
        for box, txt, conf in res or []:
            if float(conf) < 0.6 or len(txt.strip()) < 2: continue
            ys = [p[1] * 2 for p in box]; xs = [p[0] * 2 for p in box]
            hits.append(dict(t=round(float(t), 1), text=txt, x0=int(min(xs)), y0=int(min(ys)), x1=int(max(xs)), y1=int(max(ys))))
    if hits:
        out.append(dict(anchor=s["anchor"], src=s["src"].split("/")[-1], ss=s["ss"], o={k: v for k, v in s["o"].items() if k != "blurk"}, hits=hits))
        print(f"{s['anchor'][:32]:32s} {s['src'].split('/')[-1][:40]:40s} " + " | ".join(sorted({f'{h['text']}@y{h['y0']}-{h['y1']}' for h in hits}))[:220], flush=True)
json.dump(out, open(f"build/ocr_shots_{hook}.json", "w"), indent=1)
