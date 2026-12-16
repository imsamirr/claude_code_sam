"""5-frame strips of every lib clip (label = name, duration, size), tiled 2 per row into sheets of 8 clips."""
import subprocess, os, glob, sys
from PIL import Image, ImageDraw, ImageFont
fs = sorted(glob.glob(sys.argv[1] if len(sys.argv) > 1 else "lib/*")); F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
def dur(p): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p],capture_output=True,text=True).stdout or 0)
strips = []
for p in fs:
    o = f"build/strips/{os.path.basename(p)}.jpg"; d = dur(p)
    if not os.path.exists(o):
        subprocess.run(["ffmpeg","-v","error","-y","-i",p,"-vf",f"fps=5/{max(d,0.5):.2f},scale=120:213,tile=5x1","-frames:v","1",o])
    im = Image.open(o) if os.path.exists(o) else Image.new("RGB",(600,213))
    c = Image.new("RGB",(600,235),"black"); c.paste(im,(0,22)); ImageDraw.Draw(c).text((3,3),f"{os.path.basename(p)[:58]} {d:.1f}s",font=F,fill="yellow"); strips.append(c)
for i in range(0, len(strips), 8):
    sh = Image.new("RGB",(1200,235*4)); 
    for k, c in enumerate(strips[i:i+8]): sh.paste(c,((k%2)*600,(k//2)*235))
    sh.save(f"build/strips/sheet_{i//8:02d}.jpg", quality=80)
print(len(strips))
