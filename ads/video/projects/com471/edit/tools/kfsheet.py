"""Contact sheet of keyframes in story order with ids: python edit/tools/kfsheet.py <out.jpg> id1 id2 ... (cols=6, cell 300x533)"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
P = Path(__file__).resolve().parents[2]; out, ids = sys.argv[1], sys.argv[2:]; C = 6; w, h = 330, 587
S = Image.new("RGB", (w * min(C, len(ids)), h * ((len(ids) + C - 1) // C)), "white")
for k, i in enumerate(ids):
    f = P / "gen3" / f"K_{i}.png"
    if not f.exists(): continue
    im = Image.open(f).convert("RGB").resize((w, h)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 70, 18), fill=(0, 0, 0)); d.text((4, 3), i, fill=(255, 255, 0))
    d.line((0, int(h * 285 / 1920), w, int(h * 285 / 1920)), fill=(0, 255, 255)); d.line((0, int(h * 1635 / 1920), w, int(h * 1635 / 1920)), fill=(0, 255, 255))   # 4:5 area
    S.paste(im, ((k % C) * w, (k // C) * h))
S.save(out, quality=86)
