"""Per frame of 0-36.83 s: which shoe, its scale s (1 = cut-out size) and centre in base coords. -> edit/shoe_track.json
A pop-in frame is measured from its dark blob; a frame at full size is matched to the cut-out by masked template matching."""
import cv2, numpy as np, json, subprocess
W,H,FPS=720,1280,30
FR=json.load(open("edit/framing.json")); BB=json.load(open("work/shoes/bbox.json"))
IV=[("hoka",0,182),("crocs",182,382),("skechers",382,573),("nike",573,846),("brooks",846,978),("cw",978,1105)]
cut={n:cv2.imread(f"work/shoes/{n}.png",cv2.IMREAD_UNCHANGED) for n in BB}
def blob(im):
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); v=hsv[...,2].astype(int); b=im[...,0].astype(int); r=im[...,2].astype(int)
    d=((v<120)&((b-r)<25)).astype(np.uint8); d[:,:200]=0 if False else d[:,:200]; d[:600]=0; d[900:]=0; d[:,:40]=0; d[:,680:]=0
    d=cv2.morphologyEx(d*255,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(d)
    if n<2: return None
    k=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); return st[k]
p=subprocess.Popen(["ffmpeg","-v","error","-i","src/original.mp4","-frames:v","1105","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
out={}
for f in range(1105):
    im=np.frombuffer(p.stdout.read(W*H*3),np.uint8).reshape(H,W,3)
    s,tx,ty=FR[str(f)][:3]; M=np.float32([[s,0,tx],[0,s,ty]])
    base=im   # the shoe layer sits in screen space (it does not follow the punch-ins)
    name=[n for n,a,b in IV if a<=f<b][0]; x,y,w,h=BB[name]; cx,cy=x+w/2,y+h/2
    st=blob(base)
    if st is None or st[4]<40 or abs(st[0]+st[2]/2-360)>70: out[f]=[name,0,cx,cy]; continue
    bx,by,bw,bh,ba=st; sc=bw/w
    if sc>0.93:   # full size: refine position by masked template matching around the cut-out position
        c=cut[name]; tpl=c[y:y+h,x:x+w,:3]; mk=c[y:y+h,x:x+w,3]
        X0,Y0=max(0,x-20),max(0,y-20); reg=base[Y0:y+h+20,X0:x+w+20]
        r=cv2.matchTemplate(reg,tpl,cv2.TM_SQDIFF,mask=cv2.merge([mk]*3)); _,_,mn,_=cv2.minMaxLoc(r)
        out[f]=[name,1.0,X0+mn[0]+w/2,Y0+mn[1]+h/2]
    else: out[f]=[name,round(sc,4),bx+bw/2,by+bh/2]
json.dump(out,open("edit/shoe_track.json","w"))
prev=None
for f in range(1105):
    n,s,x,y=out[f]; k=(n,round(s,2),round(x),round(y))
    if k!=prev: print(f, f"{f/FPS:.2f}", k)
    prev=k
