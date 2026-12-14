"""Post-pass: re-copy the original's caption boxes (edit/capbox2.json, edges scanned to the real box edge) onto the rendered master."""
import cv2, numpy as np, json, subprocess, sys
W,H,OW,OH=720,1280,1080,1920; CAP=json.load(open("edit/capbox2.json"))
import os
V2=os.environ.get("V2")=="1"; CONCAT=os.environ.get("CONCAT","out/concat.txt"); OUTV=os.environ.get("OUTV","out/video_cap.mp4")
if V2:
    V2R=json.load(open("edit/v2_ranges.json")); V2D=cv2.resize(cv2.imread("work/v2_digits.png"),None,fx=1.5,fy=1.5,interpolation=cv2.INTER_LANCZOS4); DX,DY=[int(round(v*1.5)) for v in json.load(open("work/v2_digits_xy.json"))]
def mask(f,orig):
    a=f-f%3; best=None; bm=None
    for k in (a,a+3):
        if str(k) not in CAP: continue
        m=np.zeros((H,W),np.uint8)
        for L,T,R,B,x0,y0,x1,y1 in CAP[str(k)]:
            T=y0-min(max(y0-T,2),12); B=y1+min(max(B-y1,2),12); L=min(L,x0-2); R=max(R,x1+2)
            box=orig[T:B,L:R].min(axis=2)
            if ((box>=240)|(box<150)).mean()<0.85: continue
            cv2.rectangle(m,(L,T),(R-1,B-1),1,-1)
        if not m.any(): continue
        g=orig.min(axis=2)[m>0]; sc=(g>=240).mean()+(g<150).mean()
        if best is None or sc>best: best,bm=sc,m
    if bm is None: return None
    return cv2.dilate(cv2.resize(bm,(OW,OH),interpolation=cv2.INTER_NEAREST),np.ones((3,3),np.uint8))>0
po=subprocess.Popen(["ffmpeg","-v","error","-i","src/original.mp4","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
pr=subprocess.Popen(["ffmpeg","-v","error","-f","concat","-safe","0","-i",CONCAT,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{OW}x{OH}","-r","30","-i","-","-c:v","libx264","-preset","medium","-crf","14","-pix_fmt","yuv420p",OUTV],stdin=subprocess.PIPE)
f=0
while True:
    a=po.stdout.read(W*H*3); b=pr.stdout.read(OW*OH*3)
    if len(b)<OW*OH*3: break
    r=np.frombuffer(b,np.uint8).reshape(OH,OW,3).copy()
    if len(a)==W*H*3:
        o=np.frombuffer(a,np.uint8).reshape(H,W,3); m=mask(f,o)
        skip=V2 and V2R["cap2"][0]<=f<V2R["cap2"][1]
        if m is not None and not skip: r[m]=cv2.resize(o,(OW,OH),interpolation=cv2.INTER_LANCZOS4)[m]
        if V2 and V2R["digits"][0]<=f<V2R["digits"][1]: r[DY:DY+V2D.shape[0],DX:DX+V2D.shape[1]]=V2D
    enc.stdin.write(r.tobytes()); f+=1
enc.stdin.close(); enc.wait(); print("frames",f)
