"""Per-frame zoom/offset of every full-frame avatar shot relative to the base framing (frame 61.5 s), from the office background.
-> edit/framing.json {frame: [s, tx, ty]}  (base coords -> frame coords: x' = s*x + tx)"""
import cv2, numpy as np, subprocess, json
W,H=720,1280; FPS=30
SPANS=[(0.0,40.2333),(71.2667,72.3667),(76.0,78.5),(80.9333,82.1333),(88.9,97.6)]
base=cv2.resize(cv2.imread("gen/keys/src_71.jpg"),(W,H),interpolation=cv2.INTER_AREA)
m=np.zeros((H,W),np.uint8); m[:240,:]=255; m[:600,:110]=255; m[:550,600:]=255
sift=cv2.SIFT_create(3000); kb,db=sift.detectAndCompute(cv2.cvtColor(base,cv2.COLOR_BGR2GRAY),m)
bf=cv2.BFMatcher(); out={}
p=subprocess.Popen(["ffmpeg","-v","error","-i","src/original.mp4","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE); f=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    t=f/FPS
    if any(a<=t<e for a,e in SPANS):
        im=np.frombuffer(b,np.uint8).reshape(H,W,3)
        k,d=sift.detectAndCompute(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),None)
        mt=bf.knnMatch(db,d,k=2); g=[a for a,c in mt if a.distance<0.7*c.distance]
        P1=np.float32([kb[a.queryIdx].pt for a in g]); P2=np.float32([k[a.trainIdx].pt for a in g])
        M=None
        if len(g)>=8: M,inl=cv2.estimateAffinePartial2D(P1,P2,ransacReprojThreshold=3)
        if M is None: print("few matches at",round(t,2),len(g)); out[f]=out.get(f-1,[1,0,0,0])[:3]+[0]
        else: out[f]=[float(M[0,0]),float(M[0,2]),float(M[1,2]),int(inl.sum())]
    f+=1
json.dump(out,open("edit/framing.json","w"))
fr=sorted(out); prev=None
for x in fr:
    s=round(out[x][0],3)
    if prev is None or abs(s-prev)>0.004: print(f"{x/FPS:6.2f} s={s} tx={out[x][1]:.1f} ty={out[x][2]:.1f} inl={out[x][3]}")
    prev=s
