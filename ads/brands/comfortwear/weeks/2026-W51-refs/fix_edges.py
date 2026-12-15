# Replace generate.py's mirrored 34px side strips with a soft extension of the real image edge.
import sys
from PIL import Image, ImageFilter
import numpy as np
src, dst = sys.argv[1], sys.argv[2]
a = np.asarray(Image.open(src).convert("RGB")).astype(np.float32)
h, w, _ = a.shape
P = 38  # mirror strip (34) + seam blur
left = a[:, P:P+14].mean(axis=1, keepdims=True)
right = a[:, w-P-14:w-P].mean(axis=1, keepdims=True)
out = a.copy()
out[:, :P] = left
out[:, w-P:] = right
img = Image.fromarray(out.clip(0,255).astype(np.uint8))
# soften strips vertically and add fine grain so they don't look flat
bl = np.asarray(img.filter(ImageFilter.GaussianBlur(3))).astype(np.float32)
rng = np.random.default_rng(0)
noise = rng.normal(0, 2.0, (h, P, 1))
out[:, :P] = bl[:, :P] + noise
out[:, w-P:] = bl[:, w-P:] + noise
# feather the join over 6px
for i in range(6):
    t = (i+1)/7
    out[:, P+i] = out[:, P+i]*t + bl[:, P+i]*(1-t)
    out[:, w-P-1-i] = out[:, w-P-1-i]*t + bl[:, w-P-1-i]*(1-t)
Image.fromarray(out.clip(0,255).astype(np.uint8)).save(dst)
