"""Before/after frame pairs at given times of a render, to judge by eye whether a flagged change is a real cut or just motion.
    python edit/straysheet.py video out.jpg t1 t2 ..."""
import subprocess, sys
from PIL import Image, ImageDraw, ImageFont
v, out, ts = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3:]]
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14); tw, th, cols = 150, 267, 12
sheet = Image.new("RGB", (cols * tw, ((len(ts) * 2 + cols - 1) // cols) * (th + 16)), "white"); d = ImageDraw.Draw(sheet)
for j, t in enumerate(ts):
    for k, dt in enumerate((-0.1, 0.07)):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t + dt:.3f}", "-i", v, "-frames:v", "1", "-vf", f"scale={tw}:{th}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        i = j * 2 + k; x, y = (i % cols) * tw, (i // cols) * (th + 16); sheet.paste(Image.frombytes("RGB", (tw, th), raw), (x, y + 16)); d.text((x + 2, y), f"{t:.2f}{'<' if k == 0 else '>'}", font=f, fill="black")
sheet.save(out, quality=80)
