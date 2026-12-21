"""Doctor still -> chroma-green still for the lip-sync (dispatcher: '1K-2K portrait on chroma green').
nano-banana could not swap Sarah's wall for green (two tries kept the equipment), so the person is matted here:
isnet for head and hair, u2net_human_seg for the body below 45 % of the height, edge colours decontaminated (interior colours
pushed outward) so no wall halo rides into the key.   python greenify.py <in> <out_prefix>  -> <out>_final.png, <out>_1080.jpg"""
import sys, numpy as np, cv2
from rembg import remove, new_session
from PIL import Image
src, pre = sys.argv[1], sys.argv[2]
pil = Image.open(src).convert("RGB")
a1 = np.array(remove(pil, session=new_session("isnet-general-use"), only_mask=True)).astype(np.float32) / 255
a2 = np.array(remove(pil, session=new_session("u2net_human_seg"), only_mask=True)).astype(np.float32) / 255
wgt = np.clip((np.linspace(0, 1, a1.shape[0])[:, None] - 0.45) / 0.1, 0, 1)
a = a1 * (1 - wgt) + a2 * wgt
im = cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR).astype(np.float32)
core = cv2.erode((a > 0.97).astype(np.float32), np.ones((9, 9), np.uint8))
acc = np.zeros_like(im); w = np.zeros(a.shape, np.float32)
for k in [9, 25, 61, 121]:
    acc += cv2.GaussianBlur(im * core[..., None], (k, k), 0); w += cv2.GaussianBlur(core, (k, k), 0)
fg = np.where(core[..., None] > 0, im, acc / np.maximum(w, 1e-4)[..., None])
aa = cv2.GaussianBlur(np.clip((a - 0.25) / 0.7, 0, 1), (3, 3), 0)[..., None]
out = fg * aa + np.array([64, 177, 0], np.float32) * (1 - aa)
cv2.imwrite(f"{pre}_final.png", out.astype(np.uint8))
cv2.imwrite(f"{pre}_1080.jpg", cv2.resize(out, (1080, 1920), interpolation=cv2.INTER_AREA).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])
