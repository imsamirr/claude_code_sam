"""Contact sheet of source clips: one tile every STEP seconds, labelled 'clip-letter time'.  python clipsheet.py out.jpg step file1 file2 ..."""
import subprocess, sys
from PIL import Image, ImageDraw, ImageFont
out, step, files = sys.argv[1], float(sys.argv[2]), sys.argv[3:]
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 13); tw, th, cols = 120, 213, 16
tiles = []
for k, p in enumerate(files):
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", f"fps=1/{step},scale={tw}:{th}:force_original_aspect_ratio=increase,crop={tw}:{th}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    for i in range(len(raw) // (tw * th * 3)):
        tiles.append((f"{chr(65 + k)} {i * step + step / 2:.0f}", Image.frombytes("RGB", (tw, th), raw[i * tw * th * 3:(i + 1) * tw * th * 3])))
    print(chr(65 + k), p.split("/")[-1], f"{d:.0f}s")
rows = (len(tiles) + cols - 1) // cols; sheet = Image.new("RGB", (cols * tw, rows * (th + 15)), "white"); dr = ImageDraw.Draw(sheet)
for j, (lab, im) in enumerate(tiles):
    x, y = (j % cols) * tw, (j // cols) * (th + 15); sheet.paste(im, (x, y + 15)); dr.text((x + 2, y), lab, font=f, fill="black")
sheet.save(out, quality=78); print(out, sheet.size, len(tiles))
