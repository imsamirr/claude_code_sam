"""Scale/offset of the man's PiP per b-roll shot relative to his base full-frame framing, from YuNet face boxes (median over every 3rd frame).
-> edit/pip_place.json [[f0,f1,s,tx,ty,n,spread],...]  base coords -> frame coords; plus per-frame faces in edit/pip_faces.json"""
import cv2, numpy as np, json, subprocess
W,H,FPS=720,1280,30
CUTS=[0,6.0667,8.2,12.7333,15.2333,36.8333,39.9,41.7667,44.1,46.2333,48.2667,50.8333,52.1667,53.8333,55.0333,56.1667,58.5,60.9667,62.5667,65.3667,65.9,68.6,69.8333,72.6333,74.3667,75.7,76.8667,86.0333,92.2]
FR=[round(c*FPS) for c in CUTS]
PIP=[(a,b) for a,b in zip(FR,FR[1:]) if 1105<=a<1651 or 1685<=a<1829 or 1877<=a<2306]
d=cv2.FaceDetectorYN.create("work/yunet.onnx","",(W,H),0.6)
base=cv2.resize(cv2.imread("gen/keys/src_61.jpg"),(W,H),interpolation=cv2.INTER_AREA); _,bf=d.detect(base); bx,by,bw,bh=bf[0][:4]; bcx,bcy=bx+bw/2,by+bh/2
p=subprocess.Popen(["ffmpeg","-v","error","-i","src/original.mp4","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
faces={}; f=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    if f%2==0 and any(a<=f<e for a,e in PIP):
        _,fs=d.detect(np.frombuffer(b,np.uint8).reshape(H,W,3))
        if fs is not None:
            fs=[x for x in fs if x[1]>480 and x[0]<420]          # the PiP sits in the lower left
            if fs: x=max(fs,key=lambda x:x[1]+x[3]); faces[f]=[float(v) for v in x[:4]]
    f+=1
out=[]
for a,e in PIP:
    F=np.array([faces[k] for k in faces if a<=k<e])
    if not len(F): print("no face", a/FPS); continue
    s=np.median(F[:,2])/bw; cx=np.median(F[:,0]+F[:,2]/2); cy=np.median(F[:,1]+F[:,3]/2)
    out.append([a,e,round(float(s),3),round(float(cx-s*bcx),1),round(float(cy-s*bcy),1),len(F),round(float(np.std(F[:,2])/bw),3)])
    print(f"{a/FPS:6.2f}-{e/FPS:6.2f}",out[-1][2:])
json.dump(out,open("edit/pip_place.json","w")); json.dump(faces,open("edit/pip_faces.json","w"))
