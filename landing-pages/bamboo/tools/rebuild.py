"""Round 2 of the Solid gallery (owner feedback 2026-12-21): closer crops, slightly brighter colours, and a
smoother satin sheen with soft cool highlights so the fabric reads silky and cool.
usage: rebuild.py SCRATCH OUTDIR [--only Sage,White] [--kinds main,closeup,folded,fitted,pillow] [--nooverlay]
Round 3 (same day, after 'no satin look; see Ecoy and Cozy Earth'): satin sheen off, highlights flattened to a soft
low lustre, fine grain, airier room; new generated matte close-up base (gen/closeup.jpg).
SCRATCH holds base/ and gen/ and colors_final.json."""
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
    'closeup': ('gen/closeup.jpg', (35.2, -13.5, -16.4), 'full', 2, 0.0, 1.7, (0.5, 0.5, 0.96)),
    'folded':  ('gen/folded.jpg', (40.5, -13.0, -19.9), 'teal', 8, 0.08, 1.0, (0.5, 0.505, 0.92)),
    'fitted':  ('gen/fitted.jpg', (39.5, -11.8, -17.9), 'teal', 2, 0.08, 1.0, (0.55, 0.52, 0.84)),
    'pillow':  ('gen/pillow.jpg', (38.5, -10.6, -21.5), 'teal', 2, 0.08, 1.0, (0.55, 0.52, 0.84)),
    'fitted2': ('gen/fitted2.jpg', None, 'teal', 2, 0.08, 1.0, (0.5, 0.5, 1.0)),     # round 6: underside corner, text on the left
    'pet':     ('gen/pet.jpg', None, 'teal', 2, 0.08, 1.0, (0.5, 0.5, 1.0)),         # round 6: dog on the bed
}
FILE = {'main': '1-main', 'closeup': '2-closeup', 'folded': '3-folded', 'fitted': '4-fitted', 'pillow': '5-pillowcase',
        'fitted2': '4-fitted', 'pet': '6-pet', 'included': '3-folded'}

LIFT = {'Merlot': 2.5, 'Burgundy': 1.5}     # deep reds turn tomato or rust when lifted more

def brighter(t, name=''):
    """Lift each colour a little: most for mid and dark shades, none for White; a touch more chroma."""
    L, a, b = t[:3]
    dL = LIFT.get(name, float(np.interp(L, [10, 30, 60, 85, 97], [5, 7, 6, 3, 0])))
    c = 1.06 if L < 95 else 1.0
    return [min(L + dL, 97.5), a * c, b * c]

def recolor2(rgb, lab, mask, ref, tgt, dev, contrast, sheen=0.0, smooth=1.4, matte=1.0, grain=0.7, seed=7):
    """Round 3: a soft matte lustre, not satin. The glossy ridges of the base photo are flattened (bright
    detail compressed more than shadow detail, so folds keep their shape but stop looking wet), and a very
    fine grain gives the brushed, peach-skin surface of bamboo viscose sateen."""
    L = lab[..., 0]
    Ls = ndi.gaussian_filter(L, smooth)
    L = Ls + 0.7 * (L - Ls)                                     # soften crinkle and grain, keep the folds
    if matte:
        sig = max(6.0, 0.012 * L.shape[1])
        Lb = ndi.gaussian_filter(L, sig)
        d = L - Lb
        d = np.where(d > 0, d * (1 - 0.5 * matte), d * (1 - 0.15 * matte))   # flatten highlights
        L = Lb + d
    Lt, at, bt = tgt
    k = min(1.0, contrast * float(np.interp(Lt, [20, 45, 80], [0.9, 0.7, 0.4])))
    Ln = 100 * expit(logit(Lt / 100) + k * (logit(L / 100) - logit(ref[0] / 100)))
    s = np.where(Ln < Lt, np.clip(Ln / max(Lt, 1), .35, 1), np.clip((100 - Ln) / max(100 - Lt, 1), .5, 1))
    an = at * s + dev * (lab[..., 1] - ref[1]) * s
    bn = bt * s + dev * (lab[..., 2] - ref[2]) * s
    if sheen:                                                   # round-2 satin sheen, off by default now
        m = mask > 0.5
        p50, p97 = (np.percentile(L[m], 50), np.percentile(L[m], 97)) if m.any() else (50, 90)
        h = ndi.gaussian_filter(np.clip((L - p50) / max(p97 - p50, 1), 0, 1) ** 1.6 * sheen, 2)
        Ln = Ln + h * (100 - Ln) * 0.32
        an = an * (1 - 0.25 * h) - 0.4 * h
        bn = bn * (1 - 0.25 * h) - 1.8 * h
    if grain:
        g = ndi.gaussian_filter(np.random.default_rng(seed).standard_normal(L.shape), 0.7)
        g = g / (g.std() + 1e-6)
        Ln = Ln + grain * g * np.interp(Ln, [5, 50, 97], [0.6, 1.0, 0.5])
    out = color.lab2rgb(np.dstack([np.clip(Ln, 0, 100), an, bn]))
    mm = mask[..., None]
    return np.clip(rgb * (1 - mm) + out * mm, 0, 1)

def headboard_gap(im, Lt):
    """Main photo only: the slot of dark headboard between the back pillows reads as a black hole on pale
    sheets, so lift it a little for light colours (pale bedding bounces light into it)."""
    if Lt < 50: return im
    lab = color.rgb2lab(im)
    w = np.zeros(lab.shape[:2]); w[95:330, 985:1105] = 1
    w = ndi.gaussian_filter(w, 4) * np.clip((42 - lab[..., 0]) / 22, 0, 1)
    lab[..., 0] += w * (Lt - 50) * 0.45
    return np.clip(color.lab2rgb(lab), 0, 1)

def airy(im, mask, lift=3.0, cool=1.2):
    """Brighten the room a touch and cool its whites slightly (fabric left as recoloured)."""
    lab = color.rgb2lab(im)
    w = 1 - mask
    lab[..., 0] = np.minimum(lab[..., 0] + lift * w * (1 - lab[..., 0] / 110), 100)
    lab[..., 2] = lab[..., 2] - cool * w * np.clip(lab[..., 0] / 100, 0, 1)
    return np.clip(color.lab2rgb(lab), 0, 1)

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
    ap.add_argument('--nooverlay', action='store_true'); ap.add_argument('--sheen', type=float, default=0.0)
    ap.add_argument('--matte', type=float, default=0.7); ap.add_argument('--grain', type=float, default=0.35)
    ap.add_argument('--airy', type=float, default=1.0)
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
            out = recolor2(rgb, lab, mask, ref, brighter(t, c), dev, con, a.sheen, matte=a.matte, grain=a.grain)
            if kind == 'main':
                out = headboard_gap(out, brighter(t, c)[0])
            if a.airy and mk != 'full':
                out = airy(out, mask, 3.0 * a.airy, 1.2 * a.airy)
            im = crop(Image.fromarray((out * 255).astype(np.uint8)), cr)
            name = f"{a.outdir}/bsc-solid-{c.lower().replace(' ', '-')}-{FILE[kind]}.jpg"
            if kind == 'main' or a.nooverlay:
                im.save(name, quality=90, optimize=True, progressive=True)
            else:
                tmp = name + '.raw.jpg'; im.save(tmp, quality=95)
                subprocess.run([sys.executable, os.path.join(HERE, 'overlay.py'), kind, tmp, name], check=True)
                os.remove(tmp)
            print('ok', kind, c, flush=True)
