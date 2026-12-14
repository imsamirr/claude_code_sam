"""Per frame of 0-40.23 s: which shoe is up, its scale s (1 = cut-out size) and centre (720x1280 screen coords; the shoe layer
does not follow the punch-ins). Error of the shoe pixels at full size at each cut-out's own position picks the shoe; frames that
fit no shoe at full size are searched for scale (pop-in) about the same centre (small position search). -> edit/shoe_track.json"""
import cv2, numpy as np, json, subprocess
W,H,FPS,N=720,1280,30,1207
BB=json.load(open("work/shoes/bbox.json")); C={n:cv2.imread(f"work/shoes/{n}.png",cv2.IMREAD_UNCHANGED) for n in BB}
T={n:(C[n][y:y+h,x:x+w,:3].astype(np.float32),C[n][y:y+h,x:x+w,3]) for n,(x,y,w,h) in BB.items()}
CEN={n:(x+w/2,y+h/2) for n,(x,y,w,h) in BB.items()}
def err(im,n,s,cx,cy):
    t,m=T[n]
    if s!=1: t=cv2.resize(t,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); m=cv2.resize(m,(t.shape[1],t.shape[0]))
    m=m>128
    if m.sum()<30: return 999
    x0,y0=int(round(cx-t.shape[1]/2)),int(round(cy-t.shape[0]/2))
    if x0<0 or y0<0 or x0+t.shape[1]>W or y0+t.shape[0]>H: return 999
    return float(np.abs(im[y0:y0+t.shape[0],x0:x0+t.shape[1]].astype(np.float32)-t)[m].mean())
p=subprocess.Popen(["ffmpeg","-v","error","-i","src/original.mp4","-frames:v",str(N),"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
out={}
for f in range(N):
    im=np.frombuffer(p.stdout.read(W*H*3),np.uint8).reshape(H,W,3)
    e={n:err(im,n,1,*CEN[n]) for n in BB}; n=min(e,key=e.get)
    if e[n]<12: out[f]=[n,1.0,*CEN[n],round(e[n],1)]; continue
    best=(999,None,0,0,0)
    for n in BB:
        cx0,cy0=CEN[n]
        for s in np.arange(0.1,1.06,0.05):
            v=err(im,n,s,cx0,cy0)
            if v<best[0]: best=(v,n,s,cx0,cy0)
    v,n,s,cx,cy=best
    if n:
        for s2 in np.arange(s-0.05,s+0.051,0.01):
            for dx in range(-8,9,2):
                for dy in range(-8,9,2):
                    w=err(im,n,s2,cx+dx,cy+dy)
                    if w<best[0]: best=(w,n,s2,cx+dx,cy+dy)
    v,n,s,cx,cy=best
    out[f]=[n,round(float(s),3),float(cx),float(cy),round(v,1)] if v<25 else [n,0,0,0,round(v,1)]
json.dump(out,open("edit/shoe_track.json","w"))
pk=None
for f in range(N):
    n,s,x,y,e=out[f]; k=(n,round(s,1))
    if k!=pk: print(f,f"{f/FPS:.2f}",n,s,round(x),round(y),e)
    pk=k
