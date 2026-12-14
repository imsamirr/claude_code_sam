"""One cut-out per shoe from a full-size frame of the original: isnet matte of a crop, tie removed (thin strips above/below the
shoe in the tie's columns), holes filled. -> work/shoes/<name>.png (BGRA, 720x1280 full frame) + work/shoes/bbox.json"""
import cv2, numpy as np, json
from rembg import remove, new_session
from PIL import Image
ses=new_session("isnet-general-use"); SH={"hoka":3.0,"crocs":10.0,"skechers":18.0,"nike":23.0,"brooks":34.0,"cw":39.0}
Y0,Y1,X0,X1=560,840,40,680; info={}; tiles=[]
for n in SH:
    f=cv2.imread(f"work/shoes/{n}_frame.png"); c=f[Y0:Y1,X0:X1]
    m=np.array(remove(Image.fromarray(cv2.cvtColor(c,cv2.COLOR_BGR2RGB)),session=ses,only_mask=True,post_process_mask=True)).astype(np.float32)/255
    b=(m>0.5); cnt=b.sum(1); rows=np.where(cnt>70)[0]; r0,r1=rows.min(),rows.max()
    tie=np.zeros_like(b); tie[:,290:430]=True; out=np.ones_like(b); out[r0:r1+1]=False
    b&=~(tie&out); m[~b]=0
    # fill holes (white upper on white coat)
    bb=b.astype(np.uint8)*255; ff=bb.copy(); h,w=bb.shape; mm=np.zeros((h+2,w+2),np.uint8); cv2.floodFill(ff,mm,(0,0),255); holes=cv2.bitwise_not(ff)>0
    m[holes]=1.0
    sol=(m>0.25).astype(np.uint8)*255; ff=sol.copy(); mm=np.zeros((h+2,w+2),np.uint8); cv2.floodFill(ff,mm,(0,0),255); sol=sol|cv2.bitwise_not(ff)
    sol=cv2.morphologyEx(sol,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); m=np.maximum(cv2.GaussianBlur(cv2.erode(sol,np.ones((3,3),np.uint8)).astype(np.float32)/255,(3,3),0), m*(sol>0))
    nn,lab,st,_=cv2.connectedComponentsWithStats((m>0.5).astype(np.uint8)); k=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); m*=cv2.dilate((lab==k).astype(np.uint8),np.ones((5,5),np.uint8))
    full=np.zeros((1280,720),np.float32); full[Y0:Y1,X0:X1]=m
    x,y,ww,hh=cv2.boundingRect((full>0.5).astype(np.uint8)); info[n]=[x,y,ww,hh]
    cv2.imwrite(f"work/shoes/{n}.png",np.dstack([f,(full*255).astype(np.uint8)]))
    g=np.zeros_like(c); g[:]=(0,200,0); tiles.append((c*m[...,None]+g*(1-m[...,None])).astype(np.uint8))
json.dump(info,open("work/shoes/bbox.json","w")); print(info)
cv2.imwrite("work/shoes/cutouts.jpg",cv2.resize(np.vstack([np.hstack(tiles[:3]),np.hstack(tiles[3:])]),(1200,350)))
