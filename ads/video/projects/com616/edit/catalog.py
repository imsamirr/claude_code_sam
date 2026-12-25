"""Labelled thumbnail grid of clips: python edit/catalog.py <out.jpg> <frac of duration 0-1> <files...>  (also marks clips that match the parent ad: build/parent_match.json)"""
import sys, subprocess, os, json
from PIL import Image, ImageDraw, ImageFont
out, frac, files = sys.argv[1], float(sys.argv[2]), sys.argv[3:]
pm = json.load(open("build/parent_match.json")) if os.path.exists("build/parent_match.json") else {}
TW, TH, COLS = 216, 384, 10; f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)
rows = (len(files) + COLS - 1) // COLS; sheet = Image.new("RGB", (COLS * TW, rows * (TH + 40)), (20, 20, 20)); d = ImageDraw.Draw(sheet)
for i, p in enumerate(files):
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout or 0)
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{dur * frac:.2f}", "-i", p, "-frames:v", "1", "-vf", f"scale={TW}:{TH}:force_original_aspect_ratio=increase,crop={TW}:{TH}", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
    x, y = (i % COLS) * TW, (i // COLS) * (TH + 40)
    try:
        import io; sheet.paste(Image.open(io.BytesIO(r.stdout)).convert("RGB"), (x, y))
    except Exception: pass
    n = os.path.basename(p); m = pm.get(n)
    d.text((x + 3, y + TH + 2), n[:24], font=f, fill=(255, 255, 255)); d.text((x + 3, y + TH + 20), f"{dur:.0f}s" + (f" PARENT {m:.2f}" if m and m > 0.9 else ""), font=f, fill=(255, 90, 90) if m and m > 0.9 else (160, 255, 160))
sheet.save(out, quality=85); print(out, len(files))
