"""One cut-out per shoe from a base-framing frame of the original: dark, neutral pixels, largest component, holes filled.
-> work/shoes/<name>.png (BGRA, base 720x1280 coords, full frame) + bbox"""
import cv2, numpy as np, json, subprocess
SH={"hoka":1.0,"crocs":10.0,"skechers":17.0,"nike":24.0,"brooks":30.5,"cw":35.0}
info={}; tiles=[]
for n,t in SH.items():
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i","src/original.mp4","-frames:v","1",f"work/shoes/{n}_frame.png"])
    f=cv2.imread(f"work/shoes/{n}_frame.png"); hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
    v=hsv[...,2].astype(int); s=hsv[...,1].astype(int); b,g,r=[f[...,i].astype(int) for i in range(3)]
    dark=(v<120)&((b-r)<25)        # neutral dark (navy tie/trousers have b>>r)
    roi=np.zeros_like(dark); roi[600:900,40:680]=True; dark&=roi
    m=dark.astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    nn,lab,st,_=cv2.connectedComponentsWithStats(m); k=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); m=((lab==k)*255).astype(np.uint8)
    ff=m.copy(); h,w=m.shape; mm=np.zeros((h+2,w+2),np.uint8); cv2.floodFill(ff,mm,(0,0),255); m=m|cv2.bitwise_not(ff)   # fill holes
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
    nn,lab,st,_=cv2.connectedComponentsWithStats(m); k=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); m=((lab==k)*255).astype(np.uint8)
    x,y,ww,hh,_=st[k]; info[n]=[int(x),int(y),int(ww),int(hh)]
    rgba=np.dstack([f,m]); cv2.imwrite(f"work/shoes/{n}.png",rgba)
    g0=np.zeros_like(f); g0[:]=(0,200,0); a=(cv2.GaussianBlur(m,(3,3),0)/255.)[...,None]; vis=(f*a+g0*(1-a)).astype(np.uint8)
    tiles.append(vis[560:940,20:700])
json.dump(info,open("work/shoes/bbox.json","w")); print(info)
cv2.imwrite("work/shoes/cutouts.jpg",cv2.resize(np.vstack([np.hstack(tiles[:3]),np.hstack(tiles[3:])]),(1020,380)))
