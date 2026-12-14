import sys; sys.path.insert(0,"edit")
from comp_lib import *
from rembg import remove, new_session
from PIL import Image
PP=json.load(open("edit/pip_place.json")); ses=new_session("isnet-general-use"); bm=cv2.imread("work/base_man_mask.png",0)
d=cv2.FaceDetectorYN.create("work/yunet.onnx","",(1072,1920),0.6)
FIT=json.load(open("edit/pip_fit.json")); tiles=[]
GR=lambda f:"g82" if f<1253 else "g51" if f<1651 else "g74" if f<2058 else "g80"
for t in [38.0,44.5,57.0,70.5]:
    f=round(t*FPS); sh=[p for p in PP if p[0]<=f<p[1]][0]; s,tx,ty=sh[2:5]
    clip=[n for n,v in SEG.items() if n.startswith("P") and v[0]<=t<v[1]][0]; a0=SEG[clip][2]
    orig=read_frame("src/original.mp4",t,720,1280); O=cv2.resize(orig,(OW,OH),interpolation=cv2.INTER_LANCZOS4)
    reg=cv2.warpAffine(bm,np.float32([[s,0,tx],[0,s,ty]]),(720,1280)); ys,xs=np.where(reg>0)
    x0,y0,x1,y1=max(0,xs.min()-40),max(0,ys.min()-40),min(720,xs.max()+40),1280
    crop=orig[y0:y1,x0:x1]; mm=np.array(remove(Image.fromarray(cv2.cvtColor(crop,cv2.COLOR_BGR2RGB)),session=ses,only_mask=True,post_process_mask=True))
    man=np.zeros((1280,720),np.uint8); man[y0:y1,x0:x1]=mm; man=(man>128)&(cv2.dilate(reg,np.ones((31,31),np.uint8))>0)
    man=cv2.resize(man.astype(np.uint8),(OW,OH))>0
    cf=read_frame(f"gen/avatar/{clip}.mp4",t-a0,1072,1920); fg,al=key_green(cf)
    _,fc=d.detect(cf); fx,fy,fw,fh=fc[0][:4]; c=np.array([fx+fw/2,fy+fh/2,1])
    A=clip_to_out(clip,s,tx,ty); cc=A@c
    K,dx,dy=FIT[GR(f)]; S=np.array([[K,0,cc[0]*(1-K)+dx],[0,K,cc[1]*(1-K)+dy],[0,0,1]]); A2=(S@np.vstack([A,[0,0,1]]))[:2]
    alw=cv2.warpAffine(al,A2,(OW,OH)); fgw=cv2.warpAffine(fg,A2,(OW,OH))
    comp=(fgw*alw[...,None]+O*(1-alw[...,None])).astype(np.uint8); res=man&(alw<0.5)
    v=comp.copy(); v[res]=(v[res]*0.4+np.array([0,0,255])*0.6).astype(np.uint8)
    tiles.append(v[700:1920,0:760])
cv2.imwrite("work/pip_fit.jpg",cv2.resize(np.hstack(tiles),None,fx=0.4,fy=0.4))
