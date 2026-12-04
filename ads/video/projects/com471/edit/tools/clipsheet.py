"""Watch sheet for generated clips: 5 frames per clip (0.4, 2, 3.7, 5.4, 7.2 s), two clips per row. python edit/tools/clipsheet.py out.jpg id1 id2 ..."""
import sys, subprocess, os
from pathlib import Path
from PIL import Image, ImageDraw
P = Path(__file__).resolve().parents[2]; out, ids = sys.argv[1], sys.argv[2:]; W, H = 150, 267; T = (0.4, 2.0, 3.7, 5.4, 7.2)
S = Image.new("RGB", (W * 10 + 10, (H + 16) * ((len(ids) + 1) // 2)), "white"); d = ImageDraw.Draw(S)
for k, i in enumerate(ids):
    f = P / "gen3" / f"V_{i}.mp4"
    for j, t in enumerate(T):
        if not f.exists(): continue
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(f), "-frames:v", "1", "-vf", f"scale={W}:{H}", "/tmp/_cs.png"])
        if os.path.exists("/tmp/_cs.png"): S.paste(Image.open("/tmp/_cs.png"), ((k % 2) * (W * 5 + 10) + j * W, (k // 2) * (H + 16) + 16)); os.remove("/tmp/_cs.png")
    d.text(((k % 2) * (W * 5 + 10) + 4, (k // 2) * (H + 16) + 2), i, fill="black")
S.save(out, quality=85)
