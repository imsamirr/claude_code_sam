"""OCR the caption band of every STEP-th frame -> reference/ocr.json {frame: [[x0,y0,x1,y1,text,score]]} (full-frame coords)."""
import sys, json, subprocess, numpy as np
from rapidocr_onnxruntime import RapidOCR
W,H=720,1280; Y0,Y1=520,1180; STEP=int(sys.argv[1]) if len(sys.argv)>1 else 3
ocr=RapidOCR(); p=subprocess.Popen(["ffmpeg","-v","error","-i","src/original.mp4","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
out={}; f=0
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    if f%STEP==0:
        im=np.frombuffer(b,np.uint8).reshape(H,W,3)[Y0:Y1]
        res,_=ocr(im)
        out[f]=[[min(q[0] for q in bx),min(q[1] for q in bx)+Y0,max(q[0] for q in bx),max(q[1] for q in bx)+Y0,t,round(float(s),2)] for bx,t,s in (res or [])]
    f+=1
json.dump(out,open("reference/ocr.json","w"),ensure_ascii=False); print("frames",f)
