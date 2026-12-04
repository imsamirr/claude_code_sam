"""contact sheet of clips at 0.5/2.5/4.5/7 s: python build/vsheet.py out.jpg V_a V_b ..."""
import sys, subprocess, os
from PIL import Image, ImageDraw
out, ids = sys.argv[1], sys.argv[2:]; W, H = 216, 384; T = (0.5, 2.5, 4.5, 7.0)
S = Image.new("RGB", (W * 4 * 2, (H + 20) * ((len(ids) + 1) // 2)), "white"); d = ImageDraw.Draw(S)
for k, i in enumerate(ids):
    for j, t in enumerate(T):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", f"gen2/{i}.mp4", "-frames:v", "1", "-vf", f"scale={W}:{H}", "/tmp/_f.png"])
        x, y = (k % 2) * W * 4 + j * W, (k // 2) * (H + 20)
        if os.path.exists("/tmp/_f.png"): S.paste(Image.open("/tmp/_f.png"), (x, y + 20)); os.remove("/tmp/_f.png")
    d.text(((k % 2) * W * 4 + 4, (k // 2) * (H + 20) + 4), i, fill="black")
S.save(out, quality=88); print(out)
