"""Clean shoe cut-outs (nano-banana isolations on green, keyed) aligned to the original frame (SIFT similarity), and which shoe shows on
each frame 0-1206 (masked difference at the aligned place). -> work/shoes/<n>.png (BGRA 720x1280 layer), edit/shoe_track.json {f: name|null}"""
import cv2, numpy as np, json, subprocess, sys
sys.path.insert(0,"edit"); from comp_lib import key_green
W,H=720,1280
REF={"hoka":1.5,"crocs":9.0,"skechers":18.5,"nike":26,"brooks":34,"cw":39}
sift=cv2.SIFT_create(4000); bf=cv2.BFMatcher(); L={}
for n,t in REF.items():
    if n=="brooks":
        c=cv2.imread("work/shoes/brooks.png",cv2.IMREAD_UNCHANGED); L[n]=(c[...,:3].astype(np.float32),c[...,3]/255.); print(n,"local isnet cut-out"); continue
    iso=cv2.imread(f"gen/keys/shoe_{n}.png"); fr=cv2.imread(f"work/shoes/f_{t}.png" if n!="nike" else "work/shoes/f_26.png")
    fg,al=key_green(iso); al[al<0.15]=0
    roi=np.zeros((H,W),np.uint8); roi[540:900,40:680]=255
    s0=640/iso.shape[1]; fr32=fr.astype(np.float32); best=None
    for ds in np.arange(0.9,1.101,0.01):
        s=s0*ds; small=cv2.resize(al,None,fx=s,fy=s); hh,ww=small.shape
        for dx in range(-30,31,3):
            for dy in range(-30,31,3):
                M=np.float32([[s,0,40+dx+(640-ww)/2*0],[0,s,540+dy]])
                aa=cv2.warpAffine(al,M,(W,H)); mm=aa>0.9
                if mm.sum()<500: continue
                rr=cv2.warpAffine(fg,M,(W,H)).astype(np.float32)
                e=float(np.abs(fr32[mm]-rr[mm]).mean())
                if best is None or e<best[0]: best=(e,M)
    M=best[1]; g=[0]; inl=np.array([best[0]])
    rgb=cv2.warpAffine(fg,M,(W,H),flags=cv2.INTER_AREA).astype(np.float32); a=cv2.warpAffine(al,M,(W,H),flags=cv2.INTER_LINEAR)
    cv2.imwrite(f"work/shoes/{n}.png",np.dstack([rgb,(a*255).astype(np.uint8)])); L[n]=(rgb,a)
    print(n,len(g),int(inl.sum()),round(float(np.hypot(M[0,0],M[1,0])),3))
p=subprocess.Popen(["ffmpeg","-v","error","-i","src/original.mp4","-frames:v","1207","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
out={}
for f in range(1207):
    im=np.frombuffer(p.stdout.read(W*H*3),np.uint8).reshape(H,W,3).astype(np.float32); e={}
    for n,(rgb,a) in L.items():
        m=a>0.9; e[n]=float(np.abs(im[m]-rgb[m]).mean())
    b=min(e,key=e.get); out[f]=[b,round(e[b],1)]
json.dump(out,open("edit/shoe_track.json","w"))
prev=None
for f in range(1207):
    if out[f][0]!=prev: print(f,round(f/30,2),out[f])
    prev=out[f][0]
print("max err",max(v[1] for v in out.values()))
