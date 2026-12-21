"""Recolour the fabric in one base photo to each Solid colour, so every colour's image is the same photo.
usage: recolor.py BASE.jpg COLORS.json OUTDIR --ref L,a,b [--mask full|teal] [--size 2048] [--only A,B]"""
import argparse, json, os, numpy as np
from PIL import Image, ImageFilter
from skimage import color

def logit(p): p = np.clip(p, 1e-3, 1-1e-3); return np.log(p/(1-p))
def expit(x): return 1/(1+np.exp(-x))

def box(x, r):
    from scipy import ndimage as ndi
    return ndi.uniform_filter(x, size=2*r+1, mode='reflect')

def guided(I, p, r, eps):
    """He et al. guided filter on a colour guide I (h,w,3) for mask p: edges of p follow edges in I."""
    mI = np.dstack([box(I[...,i], r) for i in range(3)]); mp = box(p, r)
    cov = np.dstack([box(I[...,i]*p, r) for i in range(3)]) - mI*mp[...,None]
    var = np.empty(I.shape[:2]+(3,3))
    for i in range(3):
        for j in range(3):
            var[...,i,j] = box(I[...,i]*I[...,j], r) - mI[...,i]*mI[...,j]
    var += eps*np.eye(3)
    A = np.linalg.solve(var, cov[...,None])[...,0]
    b = mp - (A*mI).sum(-1)
    mA = np.dstack([box(A[...,i], r) for i in range(3)]); mb = box(b, r)
    return np.clip((mA*I).sum(-1) + mb, 0, 1)

def fabric_mask(lab, kind, close=2):
    if kind == 'full':
        return np.ones(lab.shape[:2])
    from scipy import ndimage as ndi
    L, a, b = lab[...,0], lab[...,1], lab[...,2]
    C = np.hypot(a, b)
    core = (b < -8) & (a < 2) & (C > 12)
    core = ndi.binary_opening(core, iterations=2)
    lbl, n = ndi.label(core)
    big = lbl == (np.argmax(np.bincount(lbl.ravel())[1:]) + 1)     # the bed
    # deep shadow folds: dark, not warm, inside the bed's column span and below its top
    h, w = L.shape
    ys, xs = np.nonzero(big)
    region = np.zeros_like(big); region[ys.min():, np.percentile(xs,1).astype(int):] = True
    dark = (L < 30) & (a < 4) & (b < 2) & region & (np.arange(h)[:,None] > h*0.45)
    rows = np.arange(h)[:,None] > ys.min() + 0.25*(h-ys.min()); colz = np.arange(w)[None,:] > 0.04*w
    soft = (((b < -4) & (a < 3) & (C > 6)) | ((L < 32) & (a < 4) & (b < 2))) & (L < 70) & rows & colz
    cand = big | dark | soft
    lbl, n = ndi.label(ndi.binary_closing(cand, iterations=close))
    keep = np.unique(lbl[big]); keep = keep[keep > 0]
    m = ndi.binary_fill_holes(ndi.binary_closing(np.isin(lbl, keep), iterations=close))
    near = ndi.binary_dilation(m, iterations=int(0.012*w))      # teal fringe right next to the fabric
    m = m | (near & (b < -2) & (a < 3) & (L < 75))
    return m.astype(float)

def recolor(rgb, mask, ref, tgt, dev=0.08, contrast=1.0):
    lab = color.rgb2lab(rgb)
    L = lab[...,0]
    Lt, at, bt = tgt[:3]
    shift = logit(Lt/100) - logit(ref[0]/100)
    k = min(1.0, contrast*float(np.interp(Lt, [20, 45, 80], [0.9, 0.7, 0.4])))          # light shades: softer shadows
    Ln = 100*expit(logit(Lt/100) + k*(logit(L/100) - logit(ref[0]/100)))
    s = np.where(Ln < Lt, np.clip(Ln/max(Lt,1), .35, 1), np.clip((100-Ln)/max(100-Lt,1), .5, 1))
    # keep a little of the base's own chroma variation (sheen tint) relative to its mean
    an = at*s + dev*(lab[...,1]-ref[1])*s
    bn = bt*s + dev*(lab[...,2]-ref[2])*s
    out = color.lab2rgb(np.dstack([Ln, an, bn]))
    m = mask[...,None]
    return np.clip(rgb*(1-m) + out*m, 0, 1)

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('base'); ap.add_argument('colors'); ap.add_argument('outdir')
    ap.add_argument('--ref', required=True); ap.add_argument('--mask', default='teal')
    ap.add_argument('--size', type=int, default=2048); ap.add_argument('--only', default='')
    ap.add_argument('--prefix', default='main'); ap.add_argument('--work', type=int, default=0)
    ap.add_argument('--maskfile', default='')
    ap.add_argument('--close', type=int, default=2); ap.add_argument('--dev', type=float, default=0.08); ap.add_argument('--contrast', type=float, default=1.0)
    a = ap.parse_args()
    ref = [float(x) for x in a.ref.split(',')]
    cols = json.load(open(a.colors))
    im = Image.open(a.base).convert('RGB')
    if a.work: im = im.resize((a.work, a.work), Image.LANCZOS)
    rgb = np.asarray(im).astype(float)/255
    lab = color.rgb2lab(rgb)
    mask = fabric_mask(lab, a.mask, a.close)
    if a.mask != 'full':
        r = max(4, int(0.006*rgb.shape[1]))
        mask = guided(rgb, mask, r, 2e-3)
        mask = np.clip((mask-0.15)/0.7, 0, 1)
        from scipy import ndimage as ndi
        mask = ndi.grey_dilation(mask, size=3)          # take in the 1px teal fringe at edges
    if a.maskfile:
        mask = np.asarray(Image.open(a.maskfile).convert('L').resize(im.size)).astype(float)/255
    os.makedirs(a.outdir, exist_ok=True)
    Image.fromarray((mask*255).astype(np.uint8)).save(f'{a.outdir}/_mask.png')
    only = [x.strip() for x in a.only.split(',') if x.strip()]
    for c, t in cols.items():
        if only and c not in only: continue
        out = recolor(rgb, mask, ref, t, a.dev, a.contrast)
        o = Image.fromarray((out*255).astype(np.uint8)).resize((a.size, a.size), Image.LANCZOS)
        o.save(f"{a.outdir}/{a.prefix}-{c.lower().replace(' ','-')}.jpg", quality=90, optimize=True, progressive=True)
        print('ok', c)
