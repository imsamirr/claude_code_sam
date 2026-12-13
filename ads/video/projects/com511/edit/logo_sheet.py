"""Contact sheets for Skechers logo marking. Lists every shot whose source or section touches Skechers (path, OCR, or VO says
"Skechers"), renders its BASE clip every 0.5 s with a 100 px grid, so logo boxes can be read off as base coords.
    python edit/logo_sheet.py H1 [--sec P5]   -> build/logo/<shot>.jpg + a list of candidates"""
import re, sys, json
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw
import engine4 as E, edl4
h = sys.argv[1] if len(sys.argv) > 1 else "H1"
OUT = E.P / "build" / "logo"; OUT.mkdir(parents=True, exist_ok=True)
audio, words, off, total = E.timeline_audio(h)
shots = E.build([dict(x) for x in edl4.HOOKS[h] + edl4.BODY], words, total)
ts = json.load(open(E.P / "build" / "textscan2.json")) if (E.P / "build" / "textscan2.json").exists() else {}
for s in shots:
    vo = " ".join(w["w"] for w in words[s["sec"]])
    base = E.base_clip(s)
    if "--only" in sys.argv and s["sb"] not in sys.argv[sys.argv.index("--only") + 1].split(","): continue
    hit = re.search(r"skech|skx", s["src"], re.I) or any(E.LOGO_RX.search(str(b[4])) for b in ts.get(Path(base).name, [])) or (s["sec"] == "P5")
    if not hit: continue
    n = s["n"]; step = max(1, int(E.FPS * float(next((a.split("=")[1] for a in sys.argv if a.startswith("--step=")), 0.5)))); tiles = []
    for k, fr in enumerate(E.frames(base, n)):
        if k % step: continue
        im = Image.fromarray(fr).resize((360, 640)); d = ImageDraw.Draw(im)
        for x in range(0, 1080, 100):
            d.line([(x / 3, 0), (x / 3, 640)], fill=(255, 255, 0) if x % 500 == 0 else (110, 110, 110))
            if x % 200 == 0: d.text((x / 3 + 2, 620), str(x), fill=(255, 255, 0))
        for y in range(0, 1920, 100):
            d.line([(0, y / 3), (360, y / 3)], fill=(255, 255, 0) if y % 500 == 0 else (110, 110, 110))
            if y % 200 == 0: d.text((2, y / 3 + 2), str(y), fill=(255, 255, 0))
        d.text((4, 4), f"t={k / E.FPS:.1f}", fill=(255, 0, 0)); tiles.append(im)
    sheet = Image.new("RGB", (360 * min(5, len(tiles)), 640 * ((len(tiles) + 4) // 5)))
    for i, t in enumerate(tiles): sheet.paste(t, ((i % 5) * 360, (i // 5) * 640))
    sheet.save(OUT / f"{s['sb']}.jpg", quality=80); print(s["sb"], s["src"], f"{n / E.FPS:.1f}s", "->", OUT / f"{s['sb']}.jpg")
