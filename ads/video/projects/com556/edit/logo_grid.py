"""Frames of one shot at output framing (no captions) every STEP s, with a 100 px grid and the current blurk boxes drawn.
    python edit/logo_grid.py H1 "<anchor>" [step] [y0 y1]"""
import sys, subprocess, numpy as np
sys.path.insert(0, "edit"); anchor = sys.argv[2]; step = float(sys.argv[3]) if len(sys.argv) > 3 else 0.33
y0, y1 = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (500, 1500)
hook = sys.argv[1]; sys.argv = ["x", "plan", hook]
import build as B
from PIL import Image, ImageDraw, ImageFont
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
audio, words, total = B.timeline(hook); s = next(x for x in B.shots_for(hook, words, total) if x["anchor"] == anchor)
o = dict(s["o"]); o.pop("blurk", None); o.pop("flash", None); s2 = dict(s, o=o); f = B.render_shot(s2, preview=True)
d = s["n"] / 30; ts = list(np.arange(0, d, step)); tiles = []
for t in ts:
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", f"{t:.3f}", "-i", str(f), "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    import io; im = Image.open(io.BytesIO(raw)).convert("RGB"); dr = ImageDraw.Draw(im)
    for tr in s["o"].get("blurk", []):
        ks = [k for k in tr]
        if not ks: continue
        j = max(0, min(len(ks) - 2, next((i for i in range(len(ks) - 1) if ks[i + 1][0] >= t), len(ks) - 2))); k0, k1 = ks[j], ks[min(j + 1, len(ks) - 1)]
        u = 0 if k1[0] == k0[0] else min(1, max(0, (t - k0[0]) / (k1[0] - k0[0]))); cx, cy, bw, bh = [k0[i] + (k1[i] - k0[i]) * u for i in range(1, 5)]
        dr.ellipse((cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2), outline=(0, 255, 255), width=4)
    for y in range(0, 1920, 100): dr.line([(0, y), (1080, y)], fill=(255, 0, 0) if y % 500 else (0, 255, 0), width=1); dr.text((4, y + 2), str(y), fill=(255, 255, 0), font=F)
    for x in range(0, 1080, 100): dr.line([(x, 0), (x, 1920)], fill=(255, 0, 0) if x % 500 else (0, 255, 0), width=1); dr.text((x + 2, y0 + 4), str(x), fill=(255, 255, 0), font=F)
    dr.text((900, y0 + 30), f"t={t:.2f}", fill=(0, 255, 255), font=F); tiles.append(im.crop((0, y0, 1080, y1)))
cols = 3; W = Image.new("RGB", (1080 * cols, (y1 - y0) * ((len(tiles) + cols - 1) // cols)))
for i, t in enumerate(tiles): W.paste(t, ((i % cols) * 1080, (i // cols) * (y1 - y0)))
W.resize((W.width // 2, W.height // 2)).save(f"build/lg_{anchor.split('|')[1].replace(' ', '_').replace('$', '')}.jpg"); print(len(tiles), "tiles", round(d, 2), "s")
