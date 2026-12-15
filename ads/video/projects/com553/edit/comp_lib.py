"""Shared compositing helpers for COM553 (source 720x1280, output 1080x1920, 30 fps)."""
import cv2, numpy as np, json, subprocess, os
AV=os.environ.get("AVDIR","gen/avatar")  # gen/avatar_bw for the H2 (Southern) presenter
C2BF=os.environ.get("C2B","edit/clip2base.json")
OW,OH=1080,1920; W,H=720,1280; FPS=30
SEG=json.load(open(f"{AV}/segments.json")); C2B=json.load(open(C2BF))
C2B_AVG=np.mean([np.array(v) for v in C2B.values()],axis=0)
def clip_to_out(name,s=1.0,tx=0.0,ty=0.0):
    """affine clip(1072x1920) -> output 1080 coords, via base (720) -> frame (s,tx,ty in 720 coords) -> x1.5"""
    M=np.array(C2B[name]) if name in C2B else C2B_AVG
    A=np.vstack([M,[0,0,1]]); P=np.array([[s,0,tx],[0,s,ty],[0,0,1]]); U=np.diag([1.5,1.5,1])
    return (U@P@A)[:2]
def key_green(im):
    f=im.astype(np.float32); b,g,r=f[...,0],f[...,1],f[...,2]
    d=g-np.maximum(r,b); a=np.clip(1-(d-18)/(70-18),0,1)
    m=(a>0.5).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(m)
    if n>1: k=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); a*=cv2.dilate((lab==k).astype(np.uint8),np.ones((5,5),np.uint8))
    sp=np.maximum(r,b); g2=np.where(g>sp,sp+(g-sp)*0.15,g)
    return np.dstack([b,g2,r]).clip(0,255).astype(np.uint8), cv2.GaussianBlur(a,(3,3),0)
def read_frame(path,t,w,h):
    b=subprocess.run(["ffmpeg","-v","error","-ss",f"{max(0,t):.4f}","-i",path,"-frames:v","1","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(h,w,3)
class Reader:
    def __init__(s,path,w,h): s.path,s.w,s.h,s.p,s.i,s.last=path,w,h,None,-1,None
    def get(s,idx):
        if s.p is None or idx<s.i:
            if s.p: s.p.kill()
            s.p=subprocess.Popen(["ffmpeg","-v","error","-ss",f"{idx/FPS:.4f}","-i",s.path,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE); s.i=idx-1
        while s.i<idx:
            b=s.p.stdout.read(s.w*s.h*3)
            if len(b)<s.w*s.h*3: return s.last
            s.last=np.frombuffer(b,np.uint8).reshape(s.h,s.w,3); s.i+=1
        return s.last
