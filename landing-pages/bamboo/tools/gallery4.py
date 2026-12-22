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

def fur(lab):
    """Surely fur, skin or wood: warm and lit. The dog's dark contact shadow on the sheet is not (it must recolour)."""
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    return (b > 12) & (a > 1) & (L > 38)

def pet_mask(rgb, lab, m):
    """Dog photo: grow the sheet mask up to the fur, hand and wood (a hard mask stopped short and left a dark teal
    fringe), never onto them."""
    fg = ndi.binary_opening(fur(lab), iterations=1)
    grown = ndi.binary_dilation(m > .5, iterations=14) & ~fg
    return np.maximum(ndi.gaussian_filter(grown.astype(float), 0.7) * ~fg, m * ~fg)

def unmix_edges(rgb, lab, mask, out):
    """Where fur or skin meets the sheet, each pixel is part fur, part teal sheet. Estimate how much is sheet by
    projecting it on the line between the nearest pure sheet colour and the nearest pure fur colour, then swap only
    that share of the old sheet colour for the new one. Fur strands keep their own detail."""
    fg = ndi.binary_opening(fur(lab), iterations=1)
    core = (mask > .9) & ~ndi.binary_dilation(fg, iterations=3)
    band = ndi.binary_dilation(fg, iterations=7) & ndi.binary_dilation(core, iterations=7) & ~core
    _, (sy, sx) = ndi.distance_transform_edt(~core, return_indices=True)
    _, (fy, fx) = ndi.distance_transform_edt(~fg, return_indices=True)
    sm = lambda x: np.stack([ndi.uniform_filter(x[..., i], 7) for i in range(3)], -1)
    s_old, s_new, f = sm(rgb)[sy, sx], sm(out)[sy, sx], sm(rgb)[fy, fx]
    v = f - s_old
    alpha = np.clip(((rgb - s_old) * v).sum(-1) / np.maximum((v * v).sum(-1), 1e-4), 0, 1)
    alpha = ndi.gaussian_filter(alpha, 0.8)[..., None]
    res = out.copy()
    res[band] = np.clip(rgb + (1 - alpha) * (s_new - s_old), 0, 1)[band]
    return res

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
        if kind == 'pet':
            mask = pet_mask(rgb, lab, mask)
        qb = np.percentile(lab[..., 0][mask > .9], Q)
        for c, t in cols.items():
            if only and c not in only: continue
            if c not in tg:
                f, b = SRC[c]; tg[c] = target_stats(os.path.join(S, 'ours', f + '.jpg'), b)
            out = render(rgb, lab, mask, qb, tg[c], t, room=False)
            if kind == 'pet':
                out = unmix_edges(rgb, lab, mask, out)
            im = crop(Image.fromarray((out * 255).round().astype(np.uint8)), cr)
            name = f"{a.outdir}/bsc-solid-{c.lower().replace(' ', '-')}-{FILE[kind]}.jpg"
            if a.nooverlay:
                im.save(name, quality=92, optimize=True, progressive=True)
            else:
                tmp = name + '.raw.jpg'; im.save(tmp, quality=95)
                subprocess.run([sys.executable, os.path.join(HERE, 'overlay.py'), kind, tmp, name], check=True)
                os.remove(tmp)
            print('ok', kind, c, flush=True)
