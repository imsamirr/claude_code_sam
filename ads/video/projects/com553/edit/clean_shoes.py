"""Only Skechers is blurred (user, 2026-12-14). The source's Hoka, Crocs, Nike and Brooks cut-outs carry a burned-in logo blur:
each was restored on Revana (nano-banana-pro, gen/shoes/clean_<n>.png from gen/shoes/src_<n>.jpg = cut-out x4 on white, centred),
registered back onto the original cut-out (SIFT, similarity) and written over its RGB inside the original alpha.
    python edit/clean_shoes.py hoka crocs nike brooks  -> work/shoes/<n>.png (originals kept as work/shoes/<n>_blurred.png)"""
import cv2, numpy as np, json, sys, os, shutil
B=json.load(open("work/shoes/bbox.json")); sift=cv2.SIFT_create(4000); bf=cv2.BFMatcher()
for n in sys.argv[1:]:
    if not os.path.exists(f"work/shoes/{n}_blurred.png"): shutil.copy(f"work/shoes/{n}.png",f"work/shoes/{n}_blurred.png")
    cut=cv2.imread(f"work/shoes/{n}_blurred.png",cv2.IMREAD_UNCHANGED); x,y,w,h=B[n]
    src=cv2.imread(f"gen/shoes/src_{n}.jpg"); cl=cv2.imread(f"gen/shoes/clean_{n}.png"); S=src.shape[0]
    cl=cv2.resize(cl,(S,S),interpolation=cv2.INTER_CUBIC)
    k1,d1=sift.detectAndCompute(cv2.cvtColor(cl,cv2.COLOR_BGR2GRAY),None); k2,d2=sift.detectAndCompute(cv2.cvtColor(src,cv2.COLOR_BGR2GRAY),None)
    g=[a for a,b in bf.knnMatch(d1,d2,k=2) if a.distance<0.75*b.distance]
    M,inl=cv2.estimateAffinePartial2D(np.float32([k1[a.queryIdx].pt for a in g]),np.float32([k2[a.trainIdx].pt for a in g]),ransacReprojThreshold=4)
    print(n,"matches",len(g),"inliers",int(inl.sum()),"scale",round(float(np.hypot(M[0,0],M[1,0])),4),"shift",np.round(M[:,2],1))
    reg=cv2.warpAffine(cl,M,(S,S),flags=cv2.INTER_CUBIC,borderValue=(255,255,255))
    # canvas -> 720 frame: canvas holds crop (x-10..x+w+10, y-10..y+h+10) x4, centred
    ch,cw=(h+20)*4,(w+20)*4; oy,ox=(S-ch)//2,(S-cw)//2
    small=cv2.resize(reg[oy:oy+ch,ox:ox+cw],(w+20,h+20),interpolation=cv2.INTER_AREA)
    out=cut.copy(); a=cut[y-10:y+h+10,x-10:x+w+10,3:4].astype(np.float32)/255
    if n!="hoka":   # the old matte held bits of his tie above the shoe: keep only the restored shoe (drop its white background)
        sm=small.astype(int); bg=((sm.min(axis=2)>238)&((sm.max(axis=2)-sm.min(axis=2))<14)).astype(np.uint8)
        bg=cv2.morphologyEx(bg,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n_,lab,st,_=cv2.connectedComponentsWithStats(bg)
        keep=np.zeros_like(bg)
        for i in range(1,n_):
            if st[i,4]>25: keep[lab==i]=1        # only sizeable white areas (background), not white highlights inside the shoe
        al=cut[y-10:y+h+10,x-10:x+w+10,3].astype(np.float32)/255*(1-cv2.GaussianBlur(keep.astype(np.float32),(3,3),0))
        out[y-10:y+h+10,x-10:x+w+10,3]=(al*255).astype(np.uint8); a=al[...,None]
    out[y-10:y+h+10,x-10:x+w+10,:3]=(small*(a>0)+cut[y-10:y+h+10,x-10:x+w+10,:3]*(a<=0)).astype(np.uint8)
    cv2.imwrite(f"work/shoes/{n}.png",out)
