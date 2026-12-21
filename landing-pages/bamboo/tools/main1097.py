"""Main gallery image for every Solid colour, from one real photo (owner's pick, 2026-12-21: Burnt Orange
Image_1097, bouclé headboard, four pillows, rumpled flat sheet).

Rounds 1-3 recoloured with a fixed lightness curve plus a matte/grain filter, and the owner found them dull and
low quality. This version takes the look of each colour from that colour's own product photo instead:
  * lightness: the base fabric's lightness is mapped quantile-to-quantile onto the lightness of the target
    colour's real sheet (so whites, blacks and mid tones keep the contrast and sheen they really have);
  * colour: a and b come from the target photo too, as a function of lightness (shadows and highlights of a real
    sheet shift in hue and chroma, and that is what makes a recolour look photographic);
  * no blur, no grain, no matte. The orange light the sheets throw on the white bouclé is neutralised.
usage: main1097.py SCRATCH OUTDIR [--only Sage,White] [--size 2048]
SCRATCH holds base/Image_1097.jpg, ours/<Colour><n>.jpg (each colour's own photos) and colors_final.json."""
import argparse, json, os, sys, numpy as np
from PIL import Image, ImageFilter
from skimage import color
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recolor import guided, logit, expit
from colors import SRC          # colour -> (own photo, box of lit sheet surface), same samples as colors_final.json

BASE = 'base/Image_1097.jpg'
BASE_BOX = (0.12, 0.58, 0.98, 0.98)   # the rumpled flat sheet, x0 y0 x1 y1
Q = np.linspace(1, 99, 99)
# canonical lit shade of every colour: tools/colors_main.json (measured from the approved 2026-12-21 mains);
# all five gallery images of a colour are pinned to it
REF_LIT = 47.0                         # lit-sheet lightness of the Burnt Orange base (colors_final.json)

def fabric_mask(rgb, lab):
    a, b = lab[..., 1], lab[..., 2]
    C = np.hypot(a, b); h = np.degrees(np.arctan2(b, a))
    m = (C > 16) & (h > 12) & (h < 82)
    m &= ~((lab[..., 0] > 52) & (C < 0.55 * lab[..., 0] - 6))    # bouclé lit by orange bounce: light, low chroma
    L = lab[..., 0]; hp = L - ndi.gaussian_filter(L, 1.5)
    tex = np.sqrt(ndi.gaussian_filter(hp ** 2, 5))              # bouclé is knobbly (~2-3), the sateen smooth (<1.2)
    m &= ~((tex > 1.7) & (C < 30))                              # shadowed bouclé between the back pillows
    H, W = m.shape
    m[: int(0.36 * H), : int(0.115 * W)] = False             # candle and books on the bedside shelf
    m = ndi.binary_opening(m, iterations=2)
    lbl, n = ndi.label(m)
    if n > 1:
        sizes = ndi.sum(m, lbl, range(1, n + 1))
        m = np.isin(lbl, 1 + np.flatnonzero(sizes > 0.002 * m.size))
    m = ndi.binary_closing(m, iterations=3)
    m = ndi.binary_fill_holes(m)
    m = ndi.binary_opening(m, iterations=3)
    soft = guided(rgb, m.astype(float), max(4, int(0.005 * W)), 1e-3)
    return np.clip((soft - 0.2) / 0.6, 0, 1)

def target_stats(path, box):
    im = np.asarray(Image.open(path).convert('RGB')).astype(float) / 255
    h, w = im.shape[:2]; x0, y0, x1, y1 = box
    lab = color.rgb2lab(im[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]).reshape(-1, 3)
    qL = np.percentile(lab[:, 0], Q)
    # a, b as a function of lightness: medians in 12 lightness bands, smoothed
    edges = np.percentile(lab[:, 0], np.linspace(2, 98, 13))
    mid, A, B = [], [], []
    for lo, hi in zip(edges[:-1], edges[1:]):
        s = lab[(lab[:, 0] >= lo) & (lab[:, 0] <= hi)]
        if len(s) > 20:
            mid.append(np.median(s[:, 0])); A.append(np.median(s[:, 1])); B.append(np.median(s[:, 2]))
    A = ndi.uniform_filter1d(np.array(A), 3, mode='nearest'); B = ndi.uniform_filter1d(np.array(B), 3, mode='nearest')
    return qL, np.array(mid), A, B

def lmap(L, qb, qt):
    """Monotone quantile map base->target, in logit space, extended linearly past the 1st and 99th percentile."""
    xb, xt = logit(qb / 100), logit(qt / 100)
    xb = np.maximum.accumulate(xb + np.arange(len(xb)) * 1e-6); x = logit(L / 100)
    y = np.interp(x, xb, xt)
    lo_s = (xt[5] - xt[0]) / max(xb[5] - xb[0], 1e-3); hi_s = (xt[-1] - xt[-6]) / max(xb[-1] - xb[-6], 1e-3)
    y = np.where(x < xb[0], xt[0] + (x - xb[0]) * np.clip(lo_s, 0.3, 1.5), y)
    y = np.where(x > xb[-1], xt[-1] + (x - xb[-1]) * np.clip(hi_s, 0.3, 1.5), y)
    return 100 * expit(y)

def selfguided(L, r, eps):
    """Edge-preserving smoothing of a single channel (guided filter with itself as guide)."""
    m = ndi.uniform_filter(L, 2 * r + 1); v = ndi.uniform_filter(L * L, 2 * r + 1) - m * m
    a = v / (v + eps); b = m - a * m
    return ndi.uniform_filter(a, 2 * r + 1) * L + ndi.uniform_filter(b, 2 * r + 1)

GAIN_MAX = 1.25        # the base photo is a compressed JPEG: stretching its shading further shows the blocks

def gain_limited(qb, qt):
    """The quantile curve with its slope capped (and floored), re-anchored at the base's median lightness."""
    g = np.linspace(0, 100, 1001); f = lmap(g, qb, qt)
    d = np.clip(np.gradient(f, g), 0.25, GAIN_MAX)
    F = np.concatenate([[0], np.cumsum((d[1:] + d[:-1]) / 2 * np.diff(g))])
    i = np.searchsorted(g, qb[49]); F = F - F[i] + f[i]
    return g, F

def render(rgb, lab, mask, qb, tgt, lit_target, room=True):
    qt, mid, A, B = tgt
    L0 = lab[..., 0]
    Ls = selfguided(L0, 3, 6.0)                                       # JPEG blocks and speckle out, folds kept
    L = Ls + 0.3 * (L0 - Ls)
    g, F = gain_limited(qb, qt)
    Ln0 = np.interp(L, g, F)
    Lt, at, bt = lit_target[:3]
    m5 = mask > .5
    lit = m5 & (Ln0 > np.percentile(Ln0[m5], 50)) & (Ln0 < np.percentile(Ln0[m5], 90))
    shoulder = lambda x: np.where(x > 90, 90 + (x - 90) * 0.55, x)   # pale pillows keep their shading
    off = 0.0
    for _ in range(4):                                                # pin the lit shade after the shoulder
        off += Lt - np.median(shoulder(Ln0 + off)[lit])
    Ln = Ln0 + off
    an = np.interp(Ln, mid, A); bn = np.interp(Ln, mid, B)
    an, bn = an + (at - np.median(an[lit])), bn + (bt - np.median(bn[lit]))
    Ln = shoulder(Ln)
    out = color.lab2rgb(np.dstack([np.clip(Ln, 0, 100), an, bn]))
    # the room around the fabric: take out the orange light the sheets threw on it (bouclé, mattress side, and
    # the pillow edges where the mask is soft), and let the shadow under the pillows follow the new colour's depth
    if not room:                                                      # other gallery photos: room untouched
        mm = mask[..., None]
        return np.clip(rgb * (1 - mm) + out * mm, 0, 1)
    H, W = mask.shape
    lb = lab.copy()
    near = ndi.gaussian_filter(ndi.binary_dilation(mask > .5, iterations=int(0.04 * W)).astype(float), 8)
    C = np.hypot(lb[..., 1], lb[..., 2])
    far = ndi.gaussian_filter(ndi.binary_dilation(mask > .5, iterations=int(0.09 * W)).astype(float), 12)
    Lb0 = lb[..., 0]; hp = Lb0 - ndi.gaussian_filter(Lb0, 1.5)
    knobbly = np.clip((np.sqrt(ndi.gaussian_filter(hp ** 2, 5)) - 1.3) / 0.6, 0, 1)   # bouclé, not wood
    reach = np.maximum(near, far * knobbly)
    k = np.clip(reach * np.clip((C - 3) / 6, 0, 1) + (mask > 0.02), 0, 1)
    lb[..., 1] -= k * (lb[..., 1] - 1.0); lb[..., 2] -= k * (lb[..., 2] - 4.0)
    # shadows next to the fabric (the gap between the back pillows) take the bounce of the new colour: lighter
    # sheets light them up, darker sheets deepen them; lit surfaces are left as they are (no glow)
    shade = np.clip((62 - lb[..., 0]) / 30, 0, 1)
    lb[..., 0] += near * shade * (Lt - REF_LIT) * 0.4
    bg = color.lab2rgb(lb)
    mm = mask[..., None]
    return np.clip(bg * (1 - mm) + out * mm, 0, 1)

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('scratch'); ap.add_argument('outdir')
    ap.add_argument('--only', default=''); ap.add_argument('--size', type=int, default=2048)
    a = ap.parse_args()
    S = a.scratch
    cols = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'colors_main.json')))   # canonical shades
    only = [x.strip() for x in a.only.split(',') if x.strip()]
    rgb = np.asarray(Image.open(os.path.join(S, BASE)).convert('RGB')).astype(float) / 255
    lab = color.rgb2lab(rgb)
    mask = fabric_mask(rgb, lab)
    H, W = mask.shape; x0, y0, x1, y1 = BASE_BOX
    box = lab[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W), 0][mask[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)] > .9]
    qb = np.percentile(box, Q)
    os.makedirs(a.outdir, exist_ok=True)
    Image.fromarray((mask * 255).astype(np.uint8)).save(os.path.join(a.outdir, '_mask.png'))
    for c, t in cols.items():
        if only and c not in only: continue
        f, b = SRC[c]
        tgt = target_stats(os.path.join(S, 'ours', f + '.jpg'), b)
        out = render(rgb, lab, mask, qb, tgt, t)
        im = Image.fromarray((out * 255).round().astype(np.uint8))
        if a.size != im.size[0]:
            im = im.resize((a.size, a.size), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.6, percent=40, threshold=2))
        im.save(f"{a.outdir}/bsc-solid-{c.lower().replace(' ', '-')}-1-main.jpg", quality=92, optimize=True, progressive=True)
        print('ok', c, flush=True)
