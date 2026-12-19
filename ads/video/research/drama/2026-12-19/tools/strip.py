# frames around times: strip.py adN out.jpg t1 t2 ...  (16 frames from t-0.27s, every frame)
import sys, subprocess, os
from PIL import Image, ImageDraw
p=sys.argv[1]; out=sys.argv[2]; ts=[float(x) for x in sys.argv[3:]]
W,H=96,170; N=14
im=Image.new('RGB',(N*(W+2),len(ts)*(H+14)),'black'); d=ImageDraw.Draw(im)
for r,t in enumerate(ts):
    tmp=p+'/strip_tmp'; os.makedirs(tmp,exist_ok=True)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{max(0,t-0.25):.3f}','-i',p+'/ad.mp4','-frames:v',str(N),'-vf',f'scale={W}:{H}',tmp+'/f%02d.jpg'],check=True)
    d.text((2,r*(H+14)+1),f'{t:.2f}s, frames from {max(0,t-0.25):.2f}',fill='yellow')
    for k in range(N):
        f=f'{tmp}/f{k+1:02d}.jpg'
        if os.path.exists(f): im.paste(Image.open(f),(k*(W+2),r*(H+14)+14))
im.save(out,quality=85)
