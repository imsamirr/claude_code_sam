"""Rival shoe cut-outs for the doctor's label (text483.shoe_cut): gen/cut/{on,brooks,nb}.png, transparent, cropped.
on = COM483's own Kie cut-out on chroma green (keyed); brooks/nb = rembg isnet on real product photos (sciatica_v1/edit/gfx)."""
import numpy as np, cv2
from PIL import Image
def crop(im):
    a = np.asarray(im)[..., 3]; ys, xs = np.where(a > 20); return im.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
g = np.asarray(Image.open("gen/cut/C_on_green.png").convert("RGB")).astype(np.float32)
r, gg, b = g[..., 0], g[..., 1], g[..., 2]; d = gg - np.maximum(r, b)
a = 1 - np.clip((d - 18) / 38, 0, 1); a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)), (0, 0), 1.2)
g[..., 1] = np.minimum(gg, np.maximum(r, b) + 6)
crop(Image.fromarray(np.dstack([g, a * 255]).astype(np.uint8), "RGBA")).save("gen/cut/on.png")
from rembg import remove, new_session
s = new_session("isnet-general-use")
for k, f in (("brooks", "brooks_ghost18.png"), ("nb", "clean_nb_00.png")):
    im = Image.open("../sciatica_v1/edit/gfx/" + f).convert("RGB")
    crop(remove(im, session=s)).save(f"gen/cut/{k}.png")
print("ok")
