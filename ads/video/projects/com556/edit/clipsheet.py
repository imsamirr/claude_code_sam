"""Contact sheet of a folder of clips: N frames per clip, labelled with name + duration + size.
    python clipsheet.py <folder> <out_prefix> [frames_per_clip=4] [rows_per_sheet=10]"""
import subprocess, sys, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
src, out = Path(sys.argv[1]), sys.argv[2]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 4; R = int(sys.argv[4]) if len(sys.argv) > 4 else 10
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)
clips = sorted(p for p in src.iterdir() if p.suffix.lower() in (".mov", ".mp4", ".m4v"))
TW, TH = 150, 266; rows = []
for p in clips:
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:stream_side_data=rotation:format=duration", "-of", "json", str(p)], capture_output=True, text=True).stdout or "{}")
    try: d = float(j["format"]["duration"]); st = j["streams"][0]
    except Exception: continue
    row = Image.new("RGB", (TW * N + 330, TH), (20, 20, 20))
    for k in range(N):
        t = d * (k + 0.5) / N
        b = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", f"{t:.2f}", "-i", str(p), "-frames:v", "1", "-vf", f"scale={TW}:{TH}:force_original_aspect_ratio=decrease,pad={TW}:{TH}:(ow-iw)/2:(oh-ih)/2", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        if b:
            import io; row.paste(Image.open(io.BytesIO(b)), (k * TW, 0))
    dr = ImageDraw.Draw(row); name = p.name
    for i in range(0, len(name), 34): dr.text((TW * N + 8, 10 + 20 * (i // 34)), name[i:i + 34], font=F, fill=(255, 255, 0))
    dr.text((TW * N + 8, 200), f"{d:.1f}s  {st['width']}x{st['height']}", font=F, fill=(255, 255, 255)); rows.append(row)
for s in range(0, len(rows), R):
    sh = Image.new("RGB", (rows[0].width, TH * len(rows[s:s + R])))
    for i, r in enumerate(rows[s:s + R]): sh.paste(r, (0, i * TH))
    sh.save(f"{out}_{s // R + 1}.jpg", quality=80)
print(len(rows), "clips")
