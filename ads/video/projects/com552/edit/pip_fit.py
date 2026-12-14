"""Man's silhouette in the base frame (isnet on src_71, holes filled) and the baby's extra scale k / shift (dx,dy) in base coords
that covers it, from the green keyframe registered like the office clips. -> work/base_man_mask.png, edit/pip_fit.json"""
import cv2, numpy as np, json
from rembg import remove, new_session
from PIL import Image
import sys; sys.path.insert(0,"edit"); from comp_lib import key_green
base=cv2.resize(cv2.imread("gen/keys/src_71.jpg"),(720,1280),interpolation=cv2.INTER_AREA)
m=np.array(remove(Image.fromarray(cv2.cvtColor(base,cv2.COLOR_BGR2RGB)),session=new_session("isnet-general-use"),only_mask=True))>128
m=m.astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(m); k=1+np.argmax(st[1:,4]); m=(lab==k).astype(np.uint8)*255
ff=m.copy(); h,w=m.shape; mm=np.zeros((h+2,w+2),np.uint8); cv2.floodFill(ff,mm,(0,0),255); m=m|cv2.bitwise_not(ff)
# full silhouette (hands included)
cv2.imwrite("work/base_man_mask.png",m)
C2B=json.load(open("edit/clip2base.json")); A=np.array(C2B["F6"])
g=cv2.imread("gen/keys/K_green2.png"); g=cv2.resize(g,(1072,1920),interpolation=cv2.INTER_AREA)
_,al=key_green(g); B=cv2.warpAffine(al,A,(720,1280))
d=cv2.FaceDetectorYN.create("work/yunet.onnx","",(720,1280),0.6)
_,fb=d.detect(cv2.warpAffine(g,A,(720,1280))); fb=max(fb,key=lambda x:x[2]); bcx,bcy=fb[0]+fb[2]/2,fb[1]+fb[3]/2
_,fm=d.detect(base); fm=max(fm,key=lambda x:x[2])
man=m>0; best=None
for k in np.arange(1.0,1.23,0.02):
    for dx in range(-40,41,4):
        for dy in range(-80,81,4):
            M=np.float32([[k,0,bcx*(1-k)+dx],[0,k,bcy*(1-k)+dy]]); bb=cv2.warpAffine(B,M,(720,1280))>0.5
            res=int((man&~bb).sum()); sc=res+3000*(k-1)
            if best is None or sc<best[0]: best=(sc,round(float(k),2),dx,dy,res)
print("man px",int(man.sum()),"best k,dx,dy",best[1:4],"uncovered",best[4])
json.dump({"k":best[1],"dx":best[2],"dy":best[3],"baby_face":[float(bcx),float(bcy)],"man_face":[float(v) for v in fm[:4]]},open("edit/pip_fit.json","w"))
M=np.float32([[best[1],0,bcx*(1-best[1])+best[2]],[0,best[1],bcy*(1-best[1])+best[3]]]); bb=cv2.warpAffine(B,M,(720,1280))
v=base.copy(); v[man&(bb<0.5)]=(0,0,255); v=(v*0.6+cv2.cvtColor((bb*255).astype(np.uint8),cv2.COLOR_GRAY2BGR)*0.4).astype(np.uint8); cv2.imwrite("work/pip_fit.jpg",cv2.resize(v,(360,640)))
