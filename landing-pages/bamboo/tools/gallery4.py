"""The other four gallery photos of every Solid colour (close-up, folded set, fitted corner, pillowcase), recoloured
the same way as the main photo (main1097.py) and pinned to the same lit shade (colors_main.json), so all five
photos of a colour show one colour. No matte, no grain (round 3's look was rejected as dull).
usage: gallery4.py SCRATCH OUTDIR [--only Sage,White] [--kinds closeup,folded,fitted,pillow] [--nooverlay]
SCRATCH holds gen/<kind>.jpg (the four teal studio bases) and ours/<Colour><n>.jpg."""
import argparse, json, os, subprocess, sys, numpy as np
from PIL import Image, ImageFilter
from skimage import color
from scipy import ndimage as ndi
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from recolor import fabric_mask, guided
from colors import SRC
from main1097 import render, target_stats, Q
from rebuild import SCENES, FILE, crop

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('scratch'); ap.add_argument('outdir')
    ap.add_argument('--only', default=''); ap.add_argument('--kinds', default='closeup,folded,fitted,pillow')
    ap.add_argument('--nooverlay', action='store_true')
    a = ap.parse_args(); S = a.scratch
    cols = json.load(open(os.path.join(HERE, 'colors_main.json')))
    only = [x.strip() for x in a.only.split(',') if x.strip()]
    os.makedirs(a.outdir, exist_ok=True)
    tg = {}
    for kind in a.kinds.split(','):
        base, ref, mk, close, dev, con, cr = SCENES[kind]
        rgb = np.asarray(Image.open(os.path.join(S, base)).convert('RGB')).astype(float) / 255
        lab = color.rgb2lab(rgb)
        mask = fabric_mask(lab, mk, close)
        if mk != 'full':
            mask = guided(rgb, mask, max(4, int(0.006 * rgb.shape[1])), 2e-3)
            mask = ndi.grey_dilation(np.clip((mask - 0.15) / 0.7, 0, 1), size=3)
        qb = np.percentile(lab[..., 0][mask > .9], Q)
        for c, t in cols.items():
            if only and c not in only: continue
            if c not in tg:
                f, b = SRC[c]; tg[c] = target_stats(os.path.join(S, 'ours', f + '.jpg'), b)
            out = render(rgb, lab, mask, qb, tg[c], t, room=False)
            im = crop(Image.fromarray((out * 255).round().astype(np.uint8)), cr)
            name = f"{a.outdir}/bsc-solid-{c.lower().replace(' ', '-')}-{FILE[kind]}.jpg"
            if a.nooverlay:
                im.save(name, quality=92, optimize=True, progressive=True)
            else:
                tmp = name + '.raw.jpg'; im.save(tmp, quality=95)
                subprocess.run([sys.executable, os.path.join(HERE, 'overlay.py'), kind, tmp, name], check=True)
                os.remove(tmp)
            print('ok', kind, c, flush=True)
