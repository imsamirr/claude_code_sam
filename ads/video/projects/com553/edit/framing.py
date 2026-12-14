"""Per-frame zoom/offset of the office shots relative to the base framing (frame at 77.0 s), from the office background.
Run over the whole ad: frames with many inliers are full-frame office shots; the rest are b-roll/PiP/end card.
-> edit/framing.json {frame: [s, tx, ty, inliers]}  (base coords -> frame coords: x' = s*x + tx)"""
import cv2, numpy as np, subprocess, json
W,H=720,1280; FPS=30
base=cv2.resize(cv2.imread("gen/keys/src_77.jpg"),(W,H),interpolation=cv2.INTER_AREA)
m=np.zeros((H,W),np.uint8); m[:230,:]=255; m[:850,:200]=255; m[:850,520:]=255
sift=cv2.SIFT_create(3000); kb,db=sift.detectAndCompute(cv2.cvtColor(base,cv2.COLOR_BGR2GRAY),m)
bf=cv2.BFMatcher(); out={}
p=subprocess.Popen(["ffmpeg","-v","error","-i","src/original.mp4","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE); f=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    im=np.frombuffer(b,np.uint8).reshape(H,W,3)
    k,d=sift.detectAndCompute(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),None)
    M=None; n=0
    if d is not None and len(k)>10:
        mt=bf.knnMatch(db,d,k=2); g=[a for a,c in (x for x in mt if len(x)==2) if a.distance<0.7*c.distance]
        if len(g)>=8:
            P1=np.float32([kb[a.queryIdx].pt for a in g]); P2=np.float32([k[a.trainIdx].pt for a in g])
            M,inl=cv2.estimateAffinePartial2D(P1,P2,ransacReprojThreshold=3); n=int(inl.sum()) if M is not None else 0
    out[f]=[float(M[0,0]),float(M[0,2]),float(M[1,2]),n] if M is not None else [0,0,0,0]
    f+=1
json.dump(out,open("edit/framing.json","w"))
