"""python edit/strips.py <out_prefix> files... : one row of 8 frames per clip (index labels), 12 rows per sheet; prints index map with durations."""
import subprocess, sys, os
from PIL import Image, ImageDraw
out, files = sys.argv[1], sys.argv[2:]; TW = 110; TH = 196
def dur(p): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p],capture_output=True,text=True).stdout or 0)
rows = []
for i, f in enumerate(files):
    d = dur(f); fr = []
    for k in range(8):
        t = d * (k + 0.5) / 8; tmp = "/tmp/claude-0/s/261819292280/scratchpad/_s.jpg"; os.path.exists(tmp) and os.remove(tmp)
        subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{t:.2f}","-i",f,"-frames:v","1","-vf",f"scale={TW}:{TH}:force_original_aspect_ratio=decrease:force_divisible_by=2,pad={TW}:{TH}:(ow-iw)/2:(oh-ih)/2",tmp])
        fr.append(Image.open(tmp).convert("RGB") if os.path.exists(tmp) else Image.new("RGB",(TW,TH)))
    r = Image.new("RGB", (30 + 8 * TW, fr[0].height), (0, 0, 0)); d2 = ImageDraw.Draw(r); d2.text((4, 10), str(i), fill=(255, 255, 0))
    for k, im in enumerate(fr): r.paste(im, (30 + k * TW, 0))
    rows.append(r); print(i, f"{d:.1f}s", os.path.basename(f))
for s in range(0, len(rows), 12):
    g = rows[s:s + 12]; sh = Image.new("RGB", (g[0].width, sum(x.height for x in g)))
    y = 0
    for x in g: sh.paste(x, (0, y)); y += x.height
    sh.save(f"{out}_{s // 12}.jpg", quality=80)
