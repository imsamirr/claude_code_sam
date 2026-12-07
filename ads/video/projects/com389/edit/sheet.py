"""QA contact sheets of a cut, one frame per shot (mid-shot) labelled with time: python edit/sheet.py out/COM389_H1_preview.mp4 H1 [per_sheet=32]"""
import json, subprocess, sys, io
from PIL import Image, ImageDraw, ImageFont
vid, hook = sys.argv[1], sys.argv[2]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 32
shots = json.load(open(f"build/{hook}_shots.json")); F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
TW, TH, C = 250, 444, 8; tiles = []
for s in shots:
    t = s["t"] + min(s["d"] * 0.6, s["d"] - 0.1)
    b = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", f"{t:.2f}", "-i", vid, "-frames:v", "1", "-vf", f"scale={TW}:{TH}", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    im = Image.open(io.BytesIO(b)).convert("RGB"); d = ImageDraw.Draw(im); d.rectangle((0, 0, 118, 20), fill=(0, 0, 0)); d.text((3, 1), f"{s['t']:.1f} {s['d']:.1f}s", font=F, fill=(255, 255, 0)); tiles.append(im)
for k in range(0, len(tiles), N):
    g = tiles[k:k + N]; sh = Image.new("RGB", (TW * C, TH * ((len(g) + C - 1) // C)))
    for i, im in enumerate(g): sh.paste(im, (i % C * TW, i // C * TH))
    sh.save(f"build/qa_{hook}_{k // N + 1}.jpg", quality=82)
print(len(tiles))
