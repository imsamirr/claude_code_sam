"""Per PiP shot: the doctor's PiP face (YuNet) and silhouette bbox (isnet on a crop around his face), 3 frames per shot.
-> edit/pip_place.json [[f0,f1,fx,fy,fw,x0,y0,x1,y1]]  (720x1280 coords, medians)"""
import cv2, numpy as np, json, subprocess
from rembg import remove, new_session
from PIL import Image
W,H,FPS=720,1280,30
CUTS=[40.2333,41.5667,43.0667,44.8,46.6667,48.5,51.9,54.3,56.3,59.4,61.3333,62.2333,62.6333,63.0667,64.1,66.4,67.7,71.2667,72.3667,76.0,78.5,79.7,80.9333,82.1333,84.3]
FULL={(71.2667,72.3667),(76.0,78.5),(80.9333,82.1333)}
SH=[(round(a*FPS),round(b*FPS)) for a,b in zip(CUTS,CUTS[1:]) if (a,b) not in FULL]
d=cv2.FaceDetectorYN.create("work/yunet.onnx","",(W,H),0.5); ses=new_session("isnet-general-use")
def frame(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",f"{f/FPS:.4f}","-i","src/original.mp4","-frames:v","1","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout,np.uint8).reshape(H,W,3)
def man(im,fc):
    fx,fy,fw,fh=fc; cx=fx+fw/2; x0,x1=int(max(0,cx-3.2*fw)),int(min(W,cx+3.2*fw)); y0=int(max(0,fy-0.8*fh))
    m=np.array(remove(Image.fromarray(cv2.cvtColor(im[y0:,x0:x1],cv2.COLOR_BGR2RGB)),session=ses,only_mask=True))>128
    n,lab,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8)); k=lab[int(fy+fh/2)-y0,int(cx)-x0]
    if k==0: return None
    ys,xs=np.where(lab==k); return [x0+xs.min(),y0+ys.min(),x0+xs.max()+1,y0+ys.max()+1]
out=[]
for a,b in SH:
    F=[];B=[]
    for f in (a+3,(a+b)//2,b-3):
        im=frame(f); _,fs=d.detect(im)
        fs=[x for x in (fs if fs is not None else []) if x[1]>550 and 50<x[2]<200 and x[-1]>0.6]
        if not fs: continue
        fc=max(fs,key=lambda x:x[2])[:4]; F.append(fc); bb=man(im,fc)
        if bb: B.append(bb)
    if not F: print("NO FACE",a/FPS); continue
    F=np.median(np.array(F),0); B=np.median(np.array(B),0) if B else [0]*4
    out.append([a,b]+[round(float(v),1) for v in F[:3]]+[int(v) for v in B]); print(f"{a/FPS:6.2f}-{b/FPS:6.2f}",out[-1][2:],flush=True)
json.dump(out,open("edit/pip_place.json","w"))
