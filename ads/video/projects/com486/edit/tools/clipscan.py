"""Clip scan sheet (gate 6): N frames per clip in one row, label on the left.  python edit/tools/clipscan.py out.jpg [--n 8] V_a V_b ..."""
import sys, subprocess, json
from PIL import Image, ImageDraw
a = sys.argv[1:]; out = a.pop(0); n = 8
if a[0] == "--n": n = int(a[1]); a = a[2:]
W, H = 150, 266; S = Image.new("RGB", (W * n + 120, H * len(a)), "white"); d = ImageDraw.Draw(S)
for r, cid in enumerate(a):
    f = f"gen/{cid}.mp4"; dur = float(subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
    d.text((4, r * H + 4), cid[2:], fill="black"); d.text((4, r * H + 20), f"{dur:.1f}s", fill="black")
    for i in range(n):
        t = 0.1 + (dur - 0.3) * i / (n - 1)
        p = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", f"{t:.2f}", "-i", f, "-frames:v", "1", "-vf", f"scale={W}:{H}", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        import io; S.paste(Image.open(io.BytesIO(p)), (120 + i * W, r * H)); d.text((122 + i * W, r * H + 2), f"{t:.1f}", fill="yellow")
S.save(out, quality=80); print(out, S.size)
