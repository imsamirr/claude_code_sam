"""End card v2: the banner's "4" becomes "6" (StefanBrain: "60% OFF SITEWIDE"), in the banner's own weight and position.
make_ref(): settled reference frame (1080) -> work/banner_ref.png + patch (RGBA over the 4's area) work/banner_patch.png"""
import cv2, numpy as np, subprocess
from PIL import Image, ImageDraw, ImageFont
FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
def frame(t):
    b = subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i","src/original.mp4","-frames:v","1","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
    return cv2.resize(np.frombuffer(b,np.uint8).reshape(1280,720,3),(1080,1920),interpolation=cv2.INTER_LANCZOS4)
def make_ref():
    im = frame(88.0)
    reg = im[620:705, 185:262]; ink = (reg.min(axis=2) > 150)
    cols = ink.sum(0); start = np.flatnonzero(cols)[0]; gap = start + np.flatnonzero(cols[start:] == 0)[0]
    four = ink.copy(); four[:, gap:] = False                     # the "4" only: up to the first empty column
    ys, xs = np.where(four); x0, x1, y0, y1 = xs.min()+185, xs.max()+185, ys.min()+620, ys.max()+620
    zero = im[y0:y1+1, x1+3:x1+50].min(axis=2) > 150; mid = zero[zero.shape[0]//2]; runs = np.diff(np.flatnonzero(np.diff(np.r_[0, mid, 0])))[::2]
    stroke = int(np.median(runs)) if len(runs) else 9
    m = np.zeros(im.shape[:2], np.uint8); m[620:705,185:262][four] = 255; m = cv2.dilate(m, np.ones((5,5),np.uint8))
    clean = cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA)
    W, H = x1 - x0 + 1, y1 - y0 + 1
    big = Image.new("L", (600, 600)); fn = ImageFont.truetype(FONT, 400); d = ImageDraw.Draw(big)
    d.text((50, 50), "6", font=fn, fill=255, stroke_width=0)
    g = np.array(big); yy, xx = np.where(g > 128); g = g[yy.min():yy.max()+1, xx.min():xx.max()+1]
    g = cv2.resize(g, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    # match stroke weight to the banner's "0": dilate until the mid-row run of the 6's left side reaches the measured stroke
    # weight: render the banner's "0" the same way and pick the thickening that best matches the real "0"
    zr = im[y0-4:y1+5, x1+2:x1+2+(x1-x0)+12].min(axis=2) > 150; zc = zr.sum(0); zr = zr[:, :np.flatnonzero(zc)[0] + np.flatnonzero(zc[np.flatnonzero(zc)[0]:] == 0)[0]]; zy, zx = np.where(zr); Z = zr[zy.min():zy.max()+1, zx.min():zx.max()+1]
    def render(ch, w, h, k):
        b = Image.new("L", (600, 600)); ImageDraw.Draw(b).text((50, 50), ch, font=fn, fill=255, stroke_width=k, stroke_fill=255)
        a = np.array(b); yy, xx = np.where(a > 128); a = a[yy.min():yy.max()+1, xx.min():xx.max()+1]
        return cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    sc = [(((render("0", Z.shape[1], Z.shape[0], k) > 0.5) & Z).sum() / ((render("0", Z.shape[1], Z.shape[0], k) > 0.5) | Z).sum(), k) for k in range(0, 16)]
    best = max(sc); k = best[1]; print("weight IoU by stroke", [(round(a, 3), b) for a, b in sc])
    g = render("6", W, H, k)
    out = clean.copy(); r = out[y0:y1+1, x0:x1+1].astype(np.float32); out[y0:y1+1, x0:x1+1] = (r*(1-g[...,None]) + 255*g[...,None]).astype(np.uint8)
    pad = 6; X0, Y0, X1, Y1 = x0-pad, y0-pad, x1+pad+1, y1+pad+1
    patch = np.dstack([out[Y0:Y1, X0:X1], np.full((Y1-Y0, X1-X0), 255, np.uint8)])
    cv2.imwrite("work/banner_ref.png", im); cv2.imwrite("work/banner_patch.png", patch)
    np.save("work/banner_patch_xy.npy", np.array([X0, Y0])); np.save("work/banner_6_alpha.npy", g); np.save("work/banner_6_box.npy", np.array([x0, y0, x1, y1]))
    print("4 box", x0, y0, x1, y1, "stroke", stroke, "dilate", k)
    cv2.imwrite("work/banner6.jpg", np.vstack([im[600:730,150:950], out[600:730,150:950]]))
if __name__ == "__main__": make_ref()
