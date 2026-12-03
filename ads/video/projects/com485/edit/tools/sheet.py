import sys, glob, os
from PIL import Image, ImageDraw
ids = sys.argv[2:]; out = sys.argv[1]; W, H = 270, 480; cols = 8
ims = []
for i in ids:
    f = f"gen2/{i}.png"
    if os.path.exists(f): ims.append((i, Image.open(f).convert("RGB").resize((W, H))))
rows = (len(ims) + cols - 1) // cols; S = Image.new("RGB", (W * cols, (H + 22) * rows), "white"); d = ImageDraw.Draw(S)
for k, (i, im) in enumerate(ims):
    x, y = (k % cols) * W, (k // cols) * (H + 22); S.paste(im, (x, y + 22)); d.text((x + 4, y + 4), i, fill="black")
S.save(out, quality=88); print(out, len(ims))
