"""Check every animated clip at 4 points before editing (Veo drifts late in a clip): python edit/clipsheet.py [ids...] -> build/clip_sheet_N.jpg (one row per clip)"""
import subprocess, sys, io
from pathlib import Path
from PIL import Image, ImageDraw
from scenes469 import CLIPS
P = Path(__file__).resolve().parent.parent; ids = sys.argv[1:] or [c[0] for c in CLIPS if c[1] != "s"]
T = {"v": (0.4, 2.4, 4.6, 7.4), "w": (0.3, 1.8, 3.2, 4.7)}; kind = {c[0]: c[1] for c in CLIPS}
rows = []
for i in ids:
    f = P / "gen2" / f"V_{i}.mp4"
    if not f.exists(): continue
    row = Image.new("RGB", (4 * 200, 356))
    for k, t in enumerate(T[kind[i]]):
        b = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", str(t), "-i", str(f), "-frames:v", "1", "-vf", "scale=200:356", "-f", "image2pipe", "-c:v", "mjpeg", "-"], capture_output=True).stdout
        if b: row.paste(Image.open(io.BytesIO(b)), (k * 200, 0))
    d = ImageDraw.Draw(row); d.rectangle((0, 0, 60, 18), fill="black"); d.text((3, 3), i, fill="yellow"); rows.append(row)
per = 10
for k in range(0, len(rows), per):
    g = rows[k:k + per]; S = Image.new("RGB", (1600, 356 * ((len(g) + 1) // 2)))
    for j, r in enumerate(g): S.paste(r, ((j % 2) * 800, (j // 2) * 356))
    S.save(P / "build" / f"clip_sheet_{k // per}.jpg", quality=82); print(f"build/clip_sheet_{k // per}.jpg", len(g))
