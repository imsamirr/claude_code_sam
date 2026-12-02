"""Convert generated PNGs in images/gen to web JPGs in images/ (max 1600px). Skips existing."""
import os, sys
from PIL import Image
src, dst = 'images/gen', 'images'
for f in sorted(os.listdir(src)):
    if not f.endswith('.png'): continue
    out = os.path.join(dst, 'solasculpt-' + f[:-4] + '.jpg')
    if os.path.exists(out) and '--force' not in sys.argv: continue
    im = Image.open(os.path.join(src, f)).convert('RGB'); im.thumbnail((1600, 1600))
    im.save(out, quality=86, optimize=True, progressive=True); print('wrote', out)
