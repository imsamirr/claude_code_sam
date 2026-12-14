"""Affine clip(1072x1920) -> base frame (src_71, 720x1280) per full-frame avatar clip, from the chart wall (SIFT, partial affine). -> edit/clip2base.json"""
import cv2, numpy as np, json, os, sys
sys.path.insert(0,"edit")
base=cv2.resize(cv2.imread("gen/keys/src_71.jpg"),(720,1280),interpolation=cv2.INTER_AREA)
mb=np.zeros((1280,720),np.uint8); mb[:240,:]=255; mb[:600,:110]=255; mb[:550,600:]=255
sift=cv2.SIFT_create(4000); kb,db=sift.detectAndCompute(cv2.cvtColor(base,cv2.COLOR_BGR2GRAY),mb); bf=cv2.BFMatcher()
out=json.load(open("edit/clip2base.json")) if os.path.exists("edit/clip2base.json") else {}
for n in sorted(os.listdir("gen/avatar")):
    if not (n.startswith("F") and n.endswith(".mp4")): continue
    cap=cv2.VideoCapture(f"gen/avatar/{n}"); ok,fr=cap.read()
    mc=np.zeros(fr.shape[:2],np.uint8); mc[:360,:]=255; mc[:900,:165]=255; mc[:820,895:]=255
    k,d=sift.detectAndCompute(cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY),mc)
    g=[a for a,c in bf.knnMatch(d,db,k=2) if a.distance<0.7*c.distance]
    P1=np.float32([k[a.queryIdx].pt for a in g]); P2=np.float32([kb[a.trainIdx].pt for a in g])
    M,inl=cv2.estimateAffinePartial2D(P1,P2,ransacReprojThreshold=2)
    out[n[:-4]]=M.tolist(); print(n,len(g),int(inl.sum()),np.round(M,4).tolist())
json.dump(out,open("edit/clip2base.json","w"))
