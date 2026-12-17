"""rows.py <outprefix> <files...>: one row of 6 frames per clip (evenly spaced, label = name + duration), 8 clips per sheet"""
import subprocess, sys, os
from PIL import Image, ImageDraw
out, files = sys.argv[1], sys.argv[2:]
def dur(p): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p],capture_output=True,text=True).stdout or 0)
rows=[]
for f in files:
    d=dur(f); ims=[]
    for k in range(6):
        t=d*(k+0.5)/6
        r=subprocess.run(["ffmpeg","-v","error","-ss",f"{t:.2f}","-i",f,"-frames:v","1","-vf","scale=-2:200","-f","image2pipe","-vcodec","png","-"],capture_output=True).stdout
        import io
        try: ims.append(Image.open(io.BytesIO(r)).convert("RGB"))
        except Exception: ims.append(Image.new("RGB",(112,200)))
    w=sum(i.width for i in ims); row=Image.new("RGB",(max(w,700),222),(30,30,30)); x=0
    for i in ims: row.paste(i,(x,22)); x+=i.width
    ImageDraw.Draw(row).text((4,4),f"{os.path.basename(f)[:70]}  {d:.1f}s",fill=(255,255,0)); rows.append(row)
for s in range(0,len(rows),8):
    g=rows[s:s+8]; W=max(r.width for r in g); im=Image.new("RGB",(W,222*len(g)))
    for i,r in enumerate(g): im.paste(r,(0,222*i))
    im.save(f"{out}_{s//8}.jpg",quality=80)
