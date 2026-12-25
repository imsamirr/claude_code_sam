"""Contact sheet of the layout stills: python edit/sheet.py <hook> [first|mid] [cols] [thumb width] -> build/stills_<hook>_<which>.jpg (4:5 safe box drawn)"""
import sys, glob, os
from PIL import Image, ImageDraw
h = sys.argv[1]; which = sys.argv[2] if len(sys.argv) > 2 else "mid"; cols = int(sys.argv[3]) if len(sys.argv) > 3 else 10; tw = int(sys.argv[4]) if len(sys.argv) > 4 else 216
fs = sorted(f for f in glob.glob(f"build/stills_{h}/*.jpg") if (int(os.path.basename(f)[:4]) >= 1000) == (which == "first"))
th = tw * 16 // 9; rows = (len(fs) + cols - 1) // cols; sh = Image.new("RGB", (cols * tw, rows * th), (0, 0, 0)); d = ImageDraw.Draw(sh)
for i, f in enumerate(fs):
    im = Image.open(f).resize((tw, th), Image.LANCZOS); x, y = (i % cols) * tw, (i // cols) * th; sh.paste(im, (x, y))
    d.rectangle((x, y + th * 285 // 1920, x + tw - 1, y + th * 1635 // 1920), outline=(255, 220, 0)); d.text((x + 4, y + 4), str(int(os.path.basename(f)[:4]) % 1000), fill=(255, 255, 0))
sh.save(f"build/stills_{h}_{which}.jpg", quality=85); print(len(fs))
