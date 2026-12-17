"""Corner cut-out of Dr. Sara Adams (reference: the podiatrist keyed bottom-left over b-roll in the hook).
python gen/pip.py dH1 [dH2 ...] -> build/pip/<seg>/%05d.png (RGBA, PIP_H tall, 30 fps), matte by rembg (u2net_human_seg), edges softened."""
import subprocess, sys, os, numpy as np, cv2
from PIL import Image, ImageFilter
from rembg import remove, new_session
PIP_H = 940; PIP_W = round(PIP_H * 1080 / 1920)
sess = new_session("u2net_human_seg")
for seg in sys.argv[1:]:
    src = f"gen/doc2/{seg}.mp4" if os.path.exists(f"gen/doc2/{seg}.mp4") else f"gen/doc/{seg}.mp4"; out = f"build/pip/{seg}"; os.makedirs(out, exist_ok=True)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", f"fps=30,scale={PIP_W}:{PIP_H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    n = len(raw) // (PIP_W * PIP_H * 3); prev = None
    for i in range(n):
        f = f"{out}/{i:05d}.png"
        if os.path.exists(f): continue
        im = Image.fromarray(np.frombuffer(raw[i * PIP_W * PIP_H * 3:(i + 1) * PIP_W * PIP_H * 3], np.uint8).reshape(PIP_H, PIP_W, 3))
        m = remove(im, session=sess, only_mask=True).filter(ImageFilter.GaussianBlur(1.2))
        a = np.asarray(m, np.float32)
        # keep the person only: erode, largest component, grow back (drops the chair back behind her head)
        b = cv2.erode((a > 128).astype(np.uint8), np.ones((15, 15), np.uint8)); k, lab, st, _ = cv2.connectedComponentsWithStats(b)
        if k > 1:
            big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); keep = cv2.dilate((lab == big).astype(np.uint8), np.ones((31, 31), np.uint8))
            a = a * cv2.GaussianBlur(keep.astype(np.float32), (9, 9), 0)
        # the beige exam-chair back left of her head: light, unsaturated pixels in that zone are background (hair is dark)
        rgb = np.asarray(im, np.float32); y0, y1, x0, x1 = 230, 420, 30, 165
        z = rgb[y0:y1, x0:x1]; light = (z.mean(2) > 125) & ((z.max(2) - z.min(2)) < 60)
        a[y0:y1, x0:x1] = np.where(light, 0, a[y0:y1, x0:x1])
        if prev is not None: a = 0.6 * a + 0.4 * prev          # temporal smoothing of the matte (less edge flicker)
        prev = a; im.putalpha(Image.fromarray(a.clip(0, 255).astype(np.uint8))); im.save(f)
    print(seg, n, "frames", flush=True)
