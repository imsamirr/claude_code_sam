"""Affine clip(1072x1920) -> base (720x1280 frame at 77 s) for each office clip, from the background (SIFT), at 3 points in the clip.
-> edit/clip2base.json {clip: 2x3}  (median of the 3; drift printed)"""
import cv2, numpy as np, json, subprocess, os
AV=os.environ.get("AVDIR","gen/avatar"); OUTF=os.environ.get("C2B","edit/clip2base.json")
base=cv2.resize(cv2.imread("gen/keys/src_77.jpg"),(720,1280),interpolation=cv2.INTER_AREA)
mb=np.zeros((1280,720),np.uint8); mb[:230,:]=255; mb[:850,:200]=255; mb[:850,520:]=255
sift=cv2.SIFT_create(4000); kb,db=sift.detectAndCompute(cv2.cvtColor(base,cv2.COLOR_BGR2GRAY),mb); bf=cv2.BFMatcher()
SEG=json.load(open(f"{AV}/segments.json")); out={}
for n in [k for k in SEG if k[0]=="F"]:
    dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{AV}/{n}.mp4"],capture_output=True,text=True).stdout)
    Ms=[]
    for t in (0.1,dur/2,dur-0.2):
        im=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",f"{AV}/{n}.mp4","-frames:v","1","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout,np.uint8).reshape(1920,1072,3)
        mc=np.zeros((1920,1072),np.uint8); mc[:380,:]=255; mc[:1250,:260]=255; mc[:1250,800:]=255
        kc,dc=sift.detectAndCompute(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),mc)
        g=[a for a,b in bf.knnMatch(dc,db,k=2) if a.distance<0.7*b.distance]
        M,inl=cv2.estimateAffinePartial2D(np.float32([kc[a.queryIdx].pt for a in g]),np.float32([kb[a.trainIdx].pt for a in g]),ransacReprojThreshold=2)
        Ms.append(M)
    Ms=np.array(Ms); out[n]=np.median(Ms,axis=0).tolist()
    print(n,np.round(out[n],4).tolist(),"drift px",np.round(np.abs(Ms[:,:,2]-Ms[:,:,2].mean(0)).max(),2),"scale",np.round(Ms[:,0,0],4))
json.dump(out,open(OUTF,"w"))
