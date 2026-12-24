"""Every b-roll shot at output framing: first/middle/last frame, OCR for source text (text gate), caption band drawn (cap check).
python edit/shotcheck.py -> build/shotcheck_<n>.jpg + build/shotcheck.txt"""
import sys, subprocess, io, json; sys.path.insert(0, "edit"); sys.argv = ["x"]
import build as B, numpy as np
from PIL import Image, ImageDraw
from rapidocr_onnxruntime import RapidOCR
ocr = RapidOCR(); seen = {}; rows = []
for h in ("H1", "H2", "H3"):
    audio, words, total, tp = B.timeline(h); shots = B.shots_for(h, words, total + 6)
    for s in shots:
        if s["src"].startswith(("DOC:", "END")): continue
        k = (s["src"], round(s["ss"], 2), json.dumps(s["o"], sort_keys=True))
        if k in seen: continue
        seen[k] = 1; f = B.render_shot(s, tp, True); n = s["n"]; ims = []; txt = []
        for fi in (0, n // 2, n - 1):
            r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-vf", f"select=eq(n\\,{fi})", "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
            im = Image.open(io.BytesIO(r)).convert("RGB"); res, _ = ocr(np.asarray(im))
            for box, t, c in (res or []):
                if float(c) > 0.6 and len(t.strip()) > 1: txt.append((t, int(box[0][1])))
            d = ImageDraw.Draw(im); d.rectangle((60, 1470 - 70, 1020, 1470 + 70), outline=(255, 255, 0), width=6); d.rectangle((0, 285, 1079, 1635), outline=(0, 255, 255), width=3)
            ims.append(im.resize((216, 384)))
        rv = s["o"].get("rival")                              # logo check (house_style.md, Rival model gate): the brand word must be readable on the output frame
        if rv and not any(rv[:3] in t.upper().replace("0", "O") for t, _ in txt): print("RIVAL LOGO NOT READ:", s["anchor"], s["src"], rv, flush=True)
        rows.append((f"{h} {s['anchor'][:22]} {s['src'].split('/')[-1][:22]} {n/30:.1f}s", ims, [t for t in txt if not rv]))
out = open("build/shotcheck.txt", "w")
for i in range(0, len(rows), 16):
    sh = Image.new("RGB", (4 * 660, 4 * 410), (20, 20, 20)); d = ImageDraw.Draw(sh)
    for j, (lab, ims, txt) in enumerate(rows[i:i + 16]):
        x0, y0 = (j % 4) * 660, (j // 4) * 410
        for q, im in enumerate(ims): sh.paste(im, (x0 + q * 218, y0 + 22))
        d.text((x0 + 4, y0 + 4), lab + ("  TEXT" if txt else ""), fill=(255, 80, 80) if txt else (255, 255, 0))
    sh.save(f"build/shotcheck_{i // 16}.jpg", quality=82)
for lab, ims, txt in rows:
    if txt: out.write(f"{lab}: {sorted(set(txt), key=lambda x: x[1])[:8]}\n")
print(len(rows), "shots"); print(open("build/shotcheck.txt").read() if out.close() is None else "")
