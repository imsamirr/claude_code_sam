"""Round 2 of the Solid gallery (owner feedback 2026-12-21): closer crops, slightly brighter colours, and a
smoother satin sheen with soft cool highlights so the fabric reads silky and cool.
usage: rebuild.py SCRATCH OUTDIR [--only Sage,White] [--kinds main,closeup,folded,fitted,pillow] [--nooverlay]
SCRATCH holds base/ and gen/ (the same base photos as round 1) and colors_final.json."""
import argparse, json, os, subprocess, sys, numpy as np
from PIL import Image, ImageFilter
from skimage import color
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recolor import fabric_mask, guided, logit, expit

HERE = os.path.dirname(os.path.abspath(__file__))
# base, ref Lab of the base fabric, mask kind, close, dev, contrast, crop (centre x, centre y, kept fraction)
SCENES = {
    'main':    ('base/Image1138.jpg', (42.7, -10.0, -21.9), 'teal', 2, 0.08, 1.0, (0.58, 0.40, 0.78)),
    'closeup': ('base/Image_656.jpg', (34.7, 53.1, 33.9), 'full', 2, 0.0, 1.6, (0.5, 0.5, 0.78)),
    'folded':  ('gen/folded.jpg', (40.5, -13.0, -19.9), 'teal', 8, 0.08, 1.0, (0.5, 0.505, 0.92)),
    'fitted':  ('gen/fitted.jpg', (39.5, -11.8, -17.9), 'teal', 2, 0.08, 1.0, (0.55, 0.52, 0.84)),
    'pillow':  ('gen/pillow.jpg', (38.5, -10.6, -21.5), 'teal', 2, 0.08, 1.0, (0.55, 0.52, 0.84)),
}
FILE = {'main': '1-main', 'closeup': '2-closeup', 'folded': '3-folded', 'fitted': '4-fitted', 'pillow': '5-pillowcase'}

LIFT = {'Merlot': 2.5, 'Burgundy': 1.5}     # deep reds turn tomato or rust when lifted more

def brighter(t, name=''):
    """Lift each colour a little: most for mid and dark shades, none for White; a touch more chroma."""
    L, a, b = t[:3]
    dL = LIFT.get(name, float(np.interp(L, [10, 30, 60, 85, 97], [5, 7, 6, 3, 0])))
    c = 1.06 if L < 95 else 1.0
    return [min(L + dL, 97.5), a * c, b * c]

def recolor2(rgb, lab, mask, ref, tgt, dev, contrast, sheen=1.0, smooth=1.4):
    L = lab[..., 0]
    Ls = ndi.gaussian_filter(L, smooth)
    L = Ls + 0.7 * (L - Ls)                                     # soften crinkle and grain, keep the folds
    Lt, at, bt = tgt
    k = min(1.0, contrast * float(np.interp(Lt, [20, 45, 80], [0.9, 0.7, 0.4])))
    Ln = 100 * expit(logit(Lt / 100) + k * (logit(L / 100) - logit(ref[0] / 100)))
    s = np.where(Ln < Lt, np.clip(Ln / max(Lt, 1), .35, 1), np.clip((100 - Ln) / max(100 - Lt, 1), .5, 1))
    an = at * s + dev * (lab[..., 1] - ref[1]) * s
    bn = bt * s + dev * (lab[..., 2] - ref[2]) * s
    # satin sheen: brighten and slightly desaturate the fold highlights, with a faint cool tint
    m = mask > 0.5
    p50, p97 = (np.percentile(L[m], 50), np.percentile(L[m], 97)) if m.any() else (50, 90)
    h = np.clip((L - p50) / max(p97 - p50, 1), 0, 1) ** 1.6 * sheen
    h = ndi.gaussian_filter(h, 2)
    Ln = Ln + h * (100 - Ln) * 0.32
    an = an * (1 - 0.25 * h) - 0.4 * h
    bn = bn * (1 - 0.25 * h) - 1.8 * h
    out = color.lab2rgb(np.dstack([Ln, an, bn]))
    mm = mask[..., None]
    return np.clip(rgb * (1 - mm) + out * mm, 0, 1)

def crop(im, c, size=2048):
    cx, cy, f = c
    W, H = im.size; s = int(min(W, H) * f)
    x = int(np.clip(cx * W - s / 2, 0, W - s)); y = int(np.clip(cy * H - s / 2, 0, H - s))
    o = im.crop((x, y, x + s, y + s)).resize((size, size), Image.LANCZOS)
    return o.filter(ImageFilter.UnsharpMask(radius=2, percent=35, threshold=2))

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('scratch'); ap.add_argument('outdir')
    ap.add_argument('--only', default=''); ap.add_argument('--kinds', default='main,closeup,folded,fitted,pillow')
    ap.add_argument('--nooverlay', action='store_true'); ap.add_argument('--sheen', type=float, default=1.0)
    a = ap.parse_args()
    cols = json.load(open(os.path.join(a.scratch, 'colors_final.json')))
    only = [x.strip() for x in a.only.split(',') if x.strip()]
    os.makedirs(a.outdir, exist_ok=True)
    for kind in a.kinds.split(','):
        base, ref, mk, close, dev, con, cr = SCENES[kind]
        rgb = np.asarray(Image.open(os.path.join(a.scratch, base)).convert('RGB')).astype(float) / 255
        lab = color.rgb2lab(rgb)
        mask = fabric_mask(lab, mk, close)
        if mk != 'full':
            mask = guided(rgb, mask, max(4, int(0.006 * rgb.shape[1])), 2e-3)
            mask = ndi.grey_dilation(np.clip((mask - 0.15) / 0.7, 0, 1), size=3)
        for c, t in cols.items():
            if only and c not in only: continue
            out = recolor2(rgb, lab, mask, ref, brighter(t, c), dev, con, a.sheen)
            im = crop(Image.fromarray((out * 255).astype(np.uint8)), cr)
            name = f"{a.outdir}/bsc-solid-{c.lower().replace(' ', '-')}-{FILE[kind]}.jpg"
            if kind == 'main' or a.nooverlay:
                im.save(name, quality=90, optimize=True, progressive=True)
            else:
                tmp = name + '.raw.jpg'; im.save(tmp, quality=95)
                subprocess.run([sys.executable, os.path.join(HERE, 'overlay.py'), kind, tmp, name], check=True)
                os.remove(tmp)
            print('ok', kind, c, flush=True)
