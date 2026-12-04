"""COM478 v2, line 17 ("Soft foam inside thick walking shoes goes flat beneath your weight"): the user asked to "show that the cushion of the shoe just goes completely flat".
Veo could not hold the shoe on the ground between a thick first frame and a flat last frame (the sole became a floating slab), so this shot is animated here from the approved keyframe:
the midsole band is squashed to 16 % of its height while the foot and upper sink onto it, with a small damped settle.   python edit/foam_squash.py  -> gen2/V_foam3.mp4 (8 s)"""
import numpy as np, cv2, subprocess, math
from pathlib import Path
from PIL import Image
G = Path(__file__).resolve().parent.parent / "gen2"
im = np.asarray(Image.open(G / "K_foamA.png").convert("RGB")).astype(np.float32); H, W, _ = im.shape
bg = np.median(im[:, :25], axis=1); dist = np.abs(im - bg[:, None, :]).sum(2)
slab = int(H * 0.692); y0, y1 = int(H * 0.622), int(H * 0.716)        # stone slab top; midsole band top and bottom
mask = (dist > 40).astype(np.uint8); mask[y1:] = 0
mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
plate = im.copy(); bgimg = np.broadcast_to(bg[:, None, :], im.shape)   # clean plate without the shoe
plate[:slab][mask[:slab] > 0] = bgimg[:slab][mask[:slab] > 0]
low = np.zeros((H, W), np.uint8); low[slab:y1] = mask[slab:y1]
plate = cv2.inpaint(plate.astype(np.uint8), cv2.dilate(low, np.ones((7, 7), np.uint8)), 5, cv2.INPAINT_TELEA).astype(np.float32)
upper, um, sole, sm, hs = im[:y0], mask[:y0], im[y0:y1], mask[y0:y1], y1 - y0
cols = np.where(sm.any(0))[0]; cx = (cols.min() + cols.max()) / 2
ease = lambda x: x * x * (3 - 2 * x)
FPS, DUR = 30, 8.0
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=720:1280:flags=lanczos",
                      "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", str(G / "V_foam3.mp4")], stdin=subprocess.PIPE)
for n in range(int(FPS * DUR)):
    t = n / FPS; a = ease(min(1, max(0, (t - 0.4) / 4.2)))
    k = 1 - 0.84 * a
    if t > 4.6: k += 0.035 * math.exp(-(t - 4.6) * 2.2) * math.cos((t - 4.6) * 9)
    k -= 0.012 * (0.5 + 0.5 * math.sin(t * 5.0))                         # the foot keeps pressing, so no frame is held
    k = min(1.0, max(0.12, k)); h = max(4, int(round(hs * k))); dy = hs - h
    fr = plate.copy(); bul = 1 + 0.10 * (1 - k)                          # squashed foam spreads sideways a little
    w2 = int(W * bul); s2 = cv2.resize(sole, (w2, h), interpolation=cv2.INTER_AREA); m2 = cv2.resize(sm, (w2, h), interpolation=cv2.INTER_NEAREST)
    xs = int(round(cx * bul - cx)); s2, m2 = s2[:, xs:xs + W], m2[:, xs:xs + W]
    reg = fr[y1 - h:y1, :s2.shape[1]]; reg[m2 > 0] = s2[m2 > 0]
    reg2 = fr[dy:dy + y0]; reg2[um > 0] = upper[um > 0]
    p.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print("wrote V_foam3.mp4")
