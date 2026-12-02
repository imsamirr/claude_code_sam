"""Contact sheets of the keyframes (gen2/K_*.png) in scene order, labelled: python edit/kfsheet.py [ids...] -> build/kf_sheet_N.jpg"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
from scenes469 import CLIPS
P = Path(__file__).resolve().parent.parent; ids = sys.argv[1:] or [c[0] for c in CLIPS]
ims = []
for i in ids:
    f = P / "gen2" / f"K_{i}.png"
    if not f.exists(): continue
    im = Image.open(f).convert("RGB"); im = im.resize((270, 480)); d = ImageDraw.Draw(im); d.rectangle((0, 0, 70, 22), fill="black"); d.text((4, 4), i, fill="yellow"); ims.append(im)
per = 12
for k in range(0, len(ims), per):
    g = ims[k:k + per]; S = Image.new("RGB", (270 * 6, 480 * ((len(g) + 5) // 6)))
    for j, im in enumerate(g): S.paste(im, ((j % 6) * 270, (j // 6) * 480))
    S.save(P / "build" / f"kf_sheet_{k // per}.jpg", quality=85); print("build/kf_sheet_%d.jpg" % (k // per), len(g))
