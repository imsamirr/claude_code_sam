import sys, json, subprocess, os
from PIL import Image, ImageDraw
p=sys.argv[1]; v=p+'/ad.mp4'; c=json.load(open(p+'/cuts.json'))
od=p+'/sheets'; os.makedirs(od,exist_ok=True)
W,H=150,267; cols=8; per=40
starts=[0]+c['cuts']; L=c['lens']; ty={round(t,3):x for t,x,_,_ in c['types']}
def grab(t,f):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.3f}','-i',v,'-frames:v','1','-vf',f'scale={W}:{H}',f],check=True)
def sheet(items,name):
    for s in range(0,len(items),per):
        ch=items[s:s+per]; rows=(len(ch)+cols-1)//cols
        im=Image.new('RGB',(cols*(W+4),rows*(H+16)),'black'); d=ImageDraw.Draw(im)
        for q,(t,lab) in enumerate(ch):
            x=(q%cols)*(W+4); y=(q//cols)*(H+16); f=od+'/tmp.jpg'; grab(t,f)
            im.paste(Image.open(f),(x,y+16)); d.text((x+2,y+2),lab,fill='yellow')
        im.save(f'{od}/{name}_{s//per+1:02d}.jpg',quality=82)
items=[]
for i,(t,l) in enumerate(zip(starts,L)):
    m=int(t//60); tt=ty.get(round(t,3),'')
    items.append((t+min(0.2,l/2),f'#{i+1} {m}:{t-60*m:04.1f} {l:.1f}s {"" if tt in ("hard","") else tt}'))
sheet(items,'cuts')
T=starts[-1]+L[-1]
sheet([(t,f'{int(t//60)}:{t%60:04.1f}') for t in [x*2.0 for x in range(int(T/2)+1)]],'every2s')
os.remove(od+'/tmp.jpg'); print(sorted(os.listdir(od)))
