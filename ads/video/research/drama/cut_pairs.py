import subprocess,sys,re,json,os
from PIL import Image,ImageDraw
name=sys.argv[1]; D='drama'; v=f'{D}/v/{name}.mp4'
fps=eval(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=r_frame_rate','-of','csv=p=0',v]).decode().strip().strip(','))
out=subprocess.run(['ffmpeg','-i',v,'-vf',"select='gte(scene,0)',metadata=print:file=-",'-an','-f','null','-'],capture_output=True,text=True).stdout
ts=[float(x) for x in re.findall(r'pts_time:([\d.]+)',out)]; sc=[float(x) for x in re.findall(r'scene_score=([\d.]+)',out)]
n=min(len(ts),len(sc))
cuts=[];i=1
while i<n:
    if sc[i]>0.22:
        # dissolve test: neighbours also elevated
        nb=[sc[j] for j in range(max(0,i-4),min(n,i+5)) if j!=i]
        soft=sum(1 for x in nb if x>0.06)
        cuts.append((ts[i],sc[i],soft)); i+=4
    else: i+=1
# gradual transitions missed by threshold: runs of >=5 frames with 0.04<score<0.22
runs=[];j=0
while j<n:
    k=j
    while k<n and 0.05<sc[k]<0.22: k+=1
    if k-j>=6: runs.append((ts[j],ts[k-1]))
    j=max(k,j+1)
lens=[b[0]-a[0] for a,b in zip(cuts,cuts[1:])]
lens.sort()
info=dict(name=name,fps=fps,frames=n,cuts=len(cuts),median=lens[len(lens)//2] if lens else 0,
 under1=sum(1 for x in lens if x<1)/max(1,len(lens)),over5=sum(1 for x in lens if x>5)/max(1,len(lens)),
 hard=sum(1 for c in cuts if c[2]<=1),soft=sum(1 for c in cuts if c[2]>1),gradual_runs=len(runs),runs=[(round(a,2),round(b,2)) for a,b in runs[:40]])
json.dump(dict(info=info,cuts=cuts),open(f'{D}/{name}_cuts.json','w'))
print(info)
# pair sheets
os.makedirs(f'{D}/pairs/{name}',exist_ok=True)
W,H=198,352; per=30; cols=6
for s in range(0,len(cuts),per):
    chunk=cuts[s:s+per]; rows=(len(chunk)+cols-1)//cols
    sheet=Image.new('RGB',(cols*(2*W+14),rows*(H+22)),'black'); d=ImageDraw.Draw(sheet)
    for q,(t,score,soft) in enumerate(chunk):
        x=(q%cols)*(2*W+14); y=(q//cols)*(H+22)
        for h,tt in enumerate((t-1.0/fps-0.001,t+0.001)):
            f=f'{D}/pairs/{name}/tmp.jpg'
            subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{max(0,tt):.3f}','-i',v,'-frames:v','1','-vf',f'scale={W}:{H}',f],check=True)
            sheet.paste(Image.open(f),(x+h*(W+2),y+20))
        m=int(t//60); d.text((x+2,y+4),f'#{s+q+1} {m}:{t-60*m:05.2f}  {"SOFT" if soft>1 else ""}',fill='yellow')
    sheet.save(f'{D}/pairs/{name}/pairs_{s//per+1:02d}.jpg',quality=80)
print(os.listdir(f'{D}/pairs/{name}'))
