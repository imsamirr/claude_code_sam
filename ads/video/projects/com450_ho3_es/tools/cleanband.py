"""Clean plate of the caption band for outline captions (text drawn straight on the footage, no label): the English letters are
replaced with REAL picture, not a blur.  python cleanband.py <k>  ->  <k>/build/clean_band.npy (N, Y1-Y0, 720, 3) + clean_band.json
For every frame that shows an English outline caption:
  1. letter mask (white fill next to its dark outline, plus the outline), dilated;
  2. temporal fill: the same pixels are taken from nearby frames that show a different caption or none (the presenter layer is
     continuous across cuts, the b-roll only inside a shot), moved by optical flow, and accepted only where the moved frame agrees
     with this frame around the letters (so nothing is copied across a cut);
  3. what is left gets a spatial fill (Telea) with the fine texture of the neighbouring picture copied in, so it is not a smooth blob;
  4. the low frequencies follow this frame (lighting), the detail comes from the source.
render.py pastes the band in place of its own per-caption inpaint."""
import json, sys, subprocess, os
import numpy as np, cv2
from multiprocessing import Pool
k = sys.argv[1]; BAND = sys.argv[2]; W, H = 720, 1280
CFG = {b[0]: dict(y0=b[1], y1=b[2], f0=b[3], f1=b[4]) for b in json.load(open(f"{k}/build/capbands.json"))}[BAND]
CAPB = {int(f): [b for b in v if b[1] >= CFG["y0"] + 4 and b[3] <= CFG["y1"] - 4] for f, v in json.load(open(f"{k}/build/capboxes.json")).items()}
CAPB = {f: v for f, v in CAPB.items() if v}
Y0, Y1, F0, F1 = CFG["y0"], CFG["y1"], CFG["f0"], CFG["f1"]; BH = Y1 - Y0; N = F1 - F0
D = f"{k}/build/cb_{BAND}"; os.makedirs(D, exist_ok=True)
def mm(name, shape, mode): return np.lib.format.open_memmap(f"{D}/{name}.npy", mode=mode, dtype=np.uint8, shape=shape) if mode == "w+" else np.load(f"{D}/{name}.npy", mmap_mode=mode)
def letter_mask(band, boxes):
    """white letter fill next to its dark outline, the outline and its soft shadow; only inside the caption boxes (so a white
    coat edge elsewhere in the band is never touched)"""
    m = np.zeros(band.shape[:2], np.uint8); area = np.zeros(band.shape[:2], np.uint8)
    for x0, y0, x1, y1 in boxes: area[max(0, int(y0) - Y0 - 18):max(0, int(y1) - Y0 + 20), max(0, int(x0) - 18):int(x1) + 18] = 1
    r, g, b_ = band[..., 0].astype(int), band[..., 1].astype(int), band[..., 2].astype(int)
    yellow = (r > 170) & (g > 150) & (b_ < 140) & (r - b_ > 60)
    white = ((band.min(2) > 175) | yellow).astype(np.uint8); dark = (band.max(2) < 90).astype(np.uint8)
    w = white & cv2.dilate(dark, np.ones((9, 9), np.uint8))
    w = w | (cv2.dilate(w, np.ones((9, 9), np.uint8)) & (band.max(2) < 125).astype(np.uint8))
    return cv2.dilate(w, np.ones((5, 5), np.uint8), iterations=2) & area
def prep():
    B = mm("B", (N, BH, W, 3), "w+"); M = mm("M", (N, BH, W), "w+"); T = mm("T", (N, BH, W, 3), "w+")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f"{k}/reference/ORIGINAL_EN.mp4", "-vf", f"select='between(n\\,{F0}\\,{F1 - 1})',scale={W}:{H},crop={W}:{BH}:0:{Y0}", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    el_of = np.full(N, -1, np.int32); sig = {}
    for i in range(N):
        bx = CAPB.get(i + F0)
        if bx:
            key = tuple(sorted(tuple(int(v) // 12 for v in b) for b in bx)); el_of[i] = sig.setdefault(key, len(sig))
    for i in range(N):
        b = np.frombuffer(p.stdout.read(W * BH * 3), np.uint8).reshape(BH, W, 3); B[i] = b
        if el_of[i] >= 0:
            f = i + F0; boxes = CAPB[f]
            m = letter_mask(b, boxes); M[i] = m; T[i] = cv2.inpaint(np.ascontiguousarray(b), m, 4, cv2.INPAINT_TELEA)
        else: M[i] = 0; T[i] = b
    B.flush(); M.flush(); T.flush(); np.save(f"{D}/el_of.npy", el_of)
SH = [(0, -18), (0, 18), (-18, 0), (18, 0), (0, -30), (0, 30), (-30, 0), (30, 0), (0, -44), (0, 44), (-44, 0), (44, 0)]
def work(rng):
    B = mm("B", None, "r"); M = mm("M", None, "r"); T = mm("T", None, "r"); el_of = np.load(f"{D}/el_of.npy"); O = np.load(f"{D}/O.npy", mmap_mode="r+")
    stats = []
    cuts_ = np.flatnonzero(np.diff(el_of) != 0) + 1; bounds = [0] + list(cuts_) + [N]
    segs = list(zip(bounds, bounds[1:])); seg_of = np.zeros(N, np.int32)
    for q, (a, b) in enumerate(segs): seg_of[a:b] = q
    for i in range(*rng):
        if el_of[i] < 0: O[i] = B[i]; continue
        cur = B[i].astype(np.float32); m = M[i] > 0; tel = T[i].astype(np.float32); g0 = cv2.cvtColor(T[i], cv2.COLOR_RGB2GRAY)
        # candidate source frames: nearest frames of other captions / no caption, before and after
        si = int(seg_of[i]); cands = [segs[q][1] - 1 for q in range(si - 1, max(-1, si - 9), -1)] + [segs[q][0] for q in range(si + 1, min(len(segs), si + 9))]
        cands = sorted(set(cands), key=lambda j: abs(j - i))[:14]
        out = tel.copy(); todo = m.copy(); valid_cur = (~m).astype(np.float32)
        xx, yy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(BH, dtype=np.float32))
        for j in cands:
            if not todo.any(): break
            g1 = cv2.cvtColor(T[j], cv2.COLOR_RGB2GRAY)
            fl = cv2.calcOpticalFlowFarneback(g0, g1, None, 0.5, 3, 21, 3, 5, 1.1, 0)
            # three guesses of where this pixel is in the other frame: same place (a presenter layer that barely moves),
            # local flow, and heavily smoothed flow (camera motion); each is accepted only where it agrees around the letters
            for flow in (None, cv2.GaussianBlur(fl, (0, 0), 3), cv2.GaussianBlur(fl, (0, 0), 12)):
                if not todo.any(): break
                if flow is None: src = B[j].astype(np.float32); sm = M[j] > 0
                else:
                    mx, my = xx + flow[..., 0], yy + flow[..., 1]
                    src = cv2.remap(B[j], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
                    sm = cv2.remap(M[j], mx, my, cv2.INTER_NEAREST, borderMode=cv2.BORDER_CONSTANT, borderValue=1) > 0
                both = valid_cur * (~sm)
                d = np.abs(cur - src).mean(2) * both
                agree = cv2.GaussianBlur(d, (0, 0), 10) / np.maximum(cv2.GaussianBlur(both, (0, 0), 10), 1e-3)
                sup = cv2.GaussianBlur(both, (0, 0), 10)
                ok = todo & (~sm) & (agree < 12.0) & (sup > 0.06)
                if ok.any():
                    lo = cv2.GaussianBlur(tel - src, (0, 0), 5)          # lighting follows this frame
                    out[ok] = np.clip(src + lo, 0, 255)[ok]; todo &= ~ok
        nt = int(todo.sum())
        if nt:
            # spatial rest: Telea colour + fine texture copied from neighbouring unmasked picture
            hp = np.clip(cur - cv2.GaussianBlur(cur, (0, 0), 1.5), -10, 10); rest = todo.copy()   # fine grain only, never edges
            for dx, dy in SH:
                if not rest.any(): break
                Mt = np.float32([[1, 0, dx], [0, 1, dy]])
                hs = cv2.warpAffine(hp, Mt, (W, BH), borderMode=cv2.BORDER_REFLECT); ms = cv2.warpAffine(M[i], Mt, (W, BH), flags=cv2.INTER_NEAREST, borderValue=1) > 0
                okk = rest & ~ms
                out[okk] = np.clip(tel + hs, 0, 255)[okk]; rest &= ~okk
        # soften the seam by 1 px
        edge = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) - cv2.erode(m.astype(np.uint8), np.ones((3, 3), np.uint8))
        res = np.where(m[..., None], out, cur); sm_ = cv2.GaussianBlur(res, (3, 3), 0); res = np.where(edge[..., None] > 0, sm_, res)
        O[i] = np.clip(res, 0, 255).astype(np.uint8); stats.append((int(m.sum()), nt))
    return stats
if __name__ == "__main__":
    prep()
    O = np.lib.format.open_memmap(f"{D}/O.npy", mode="w+", dtype=np.uint8, shape=(N, BH, W, 3)); del O
    step = 60; rngs = [(a, min(N, a + step)) for a in range(0, N, step)]
    with Pool(4) as p: S = [s for r in p.map(work, rngs) for s in r]
    os.replace(f"{D}/O.npy", f"{k}/build/clean_band_{BAND}.npy")
    tot = sum(s[0] for s in S); sp = sum(s[1] for s in S)
    json.dump({"y0": Y0, "y1": Y1, "f0": F0, "f1": F1, "frames_with_captions": len(S), "letter_pixels": tot, "filled_from_other_frames_pct": round(100 * (1 - sp / max(tot, 1)), 1)}, open(f"{k}/build/clean_band_{BAND}.json", "w"))
    os.replace(f"{D}/M.npy", f"{k}/build/clean_mask_{BAND}.npy")
    for n in ("B", "T"): os.remove(f"{D}/{n}.npy")
    print(k, BAND, json.load(open(f"{k}/build/clean_band_{BAND}.json")))
