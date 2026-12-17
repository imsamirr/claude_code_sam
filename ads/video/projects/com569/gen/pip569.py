"""Corner cut-out of Dr. Rodriguez (base ad layout: keyed bottom-left over b-roll).
python gen/pip569.py dH1 dH2 dC1 dC2 -> build/pip/<seg>/%05d.png (RGBA, PIP_H tall, 30 fps).
Green keyframe clips (dH1, dH2): chroma key. Clinic clips holding our shoe (dC1, dC2): rembg isnet-general-use (keeps the held shoes), desk strip removed."""
import subprocess, sys, os, numpy as np, cv2
from PIL import Image, ImageFilter
PIP_H = 960; PIP_W = round(PIP_H * 1072 / 1920)
sess = None
def key_green(rgb):
    r, g, b = [rgb[..., i].astype(np.float32) for i in range(3)]
    d = g - np.maximum(r, b)                                  # greenness
    a = np.clip(1 - (d - 25) / 45, 0, 1) * 255                # soft edge
    sp = np.clip(g - np.maximum(r, b), 0, None) * (a / 255 < 0.98)   # despill on the edge
    rgb = rgb.astype(np.float32); rgb[..., 1] -= sp * 0.9
    return rgb.clip(0, 255).astype(np.uint8), a
for seg in sys.argv[1:]:
    src = f"gen/avatar/{seg}.mp4"; out = f"build/pip/{seg}"; os.makedirs(out, exist_ok=True)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", f"fps=30,scale={PIP_W}:{PIP_H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    n = len(raw) // (PIP_W * PIP_H * 3); prev = None
    for i in range(n):
        f = f"{out}/{i:05d}.png"
        if os.path.exists(f): continue
        rgb = np.frombuffer(raw[i * PIP_W * PIP_H * 3:(i + 1) * PIP_W * PIP_H * 3], np.uint8).reshape(PIP_H, PIP_W, 3)
        if seg.startswith("dH"):
            rgb, a = key_green(rgb); a[int(PIP_H * 0.93):] = 0          # stray desk sliver at the very bottom
        else:
            global_sess = None
            if sess is None:
                from rembg import remove, new_session; sess = new_session("isnet-general-use")
            from rembg import remove
            a = np.asarray(remove(Image.fromarray(rgb), session=sess, only_mask=True), np.float32)
            b = cv2.erode((a > 128).astype(np.uint8), np.ones((9, 9), np.uint8)); k, lab, st, _ = cv2.connectedComponentsWithStats(b)
            if k > 1:
                big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); keep = cv2.dilate((lab == big).astype(np.uint8), np.ones((21, 21), np.uint8))
                a = a * cv2.GaussianBlur(keep.astype(np.float32), (9, 9), 0)
            a[int(PIP_H * 0.935):] = 0                                   # the white desk edge
            if prev is not None: a = 0.6 * a + 0.4 * prev
            prev = a
        a = cv2.GaussianBlur(a.astype(np.float32), (3, 3), 0)
        im = Image.fromarray(rgb); im.putalpha(Image.fromarray(a.clip(0, 255).astype(np.uint8))); im.save(f)
    print(seg, n, "frames", flush=True)
