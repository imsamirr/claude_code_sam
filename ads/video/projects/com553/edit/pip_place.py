"""Scale/offset of the man's PiP per b-roll shot relative to his base framing (frame at 77 s), from YuNet face boxes (median over every 2nd frame).
-> edit/pip_place.json [[f0,f1,s,tx,ty,n,spread],...]  base coords -> frame coords; per-frame faces in edit/pip_faces.json"""
import cv2, numpy as np, json, subprocess
W,H,FPS=720,1280,30
CUTS=[0.0]+[float(l.split(":")[1]) for l in open("reference/cuts.txt")]+[104.1667]
FR=sorted(set(round(c*FPS) for c in CUTS))
PIPR=[(1207,2138),(2171,2280),(2355,2428),(2464,2667)]
PIP=[(a,b) for a,b in zip(FR,FR[1:]) if any(x<=a<y for x,y in PIPR)]
d=cv2.FaceDetectorYN.create("work/yunet.onnx","",(W,H),0.6)
base=cv2.resize(cv2.imread("gen/keys/src_77.jpg"),(W,H),interpolation=cv2.INTER_AREA); _,bf=d.detect(base); bx,by,bw,bh=bf[0][:4]; bcx,bcy=bx+bw/2,by+bh/2
p=subprocess.Popen(["ffmpeg","-v","error","-i","src/original.mp4","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
faces={}; f=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    if f%2==0 and any(a<=f<e for a,e in PIP):
        _,fs=d.detect(np.frombuffer(b,np.uint8).reshape(H,W,3))
        if fs is not None:
            fs=[x for x in fs if x[1]>480 and 70<x[2]<125 and x[14]>0.75]
            if fs: x=max(fs,key=lambda x:x[1]+x[3]); faces[f]=[float(v) for v in x[:4]]
    f+=1
out=[]
for a,e in PIP:
    F=np.array([faces[k] for k in faces if a<=k<e])
    if not len(F): print(f"{a/FPS:6.2f}-{e/FPS:6.2f} NO FACE"); continue
    s=np.median(F[:,2])/bw; cx=np.median(F[:,0]+F[:,2]/2); cy=np.median(F[:,1]+F[:,3]/2)
    out.append([a,e,round(float(s),3),round(float(cx-s*bcx),1),round(float(cy-s*bcy),1),len(F),round(float(np.std(F[:,2])/bw),3)])
    print(f"{a/FPS:6.2f}-{e/FPS:6.2f}",out[-1][2:])
json.dump(out,open("edit/pip_place.json","w")); json.dump(faces,open("edit/pip_faces.json","w"))
