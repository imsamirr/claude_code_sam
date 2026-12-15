"""Shared compositing helpers for DOCSWAP1 (output 1080x1920)."""
import cv2, numpy as np, json, subprocess
OW,OH=1080,1920; FPS=30
import os
AVDIR=os.environ.get("AVDIR","gen/avatar")
SEG=json.load(open(f"{AVDIR}/segments.json")); C2B=json.load(open("edit/clip2base.json"))
GREEN_M=np.array([[0.6702,0,1.5],[0,0.6702,-2.85]])
def clip_to_out(name, s=1.0, tx=0.0, ty=0.0):
    """affine clip(1072x1920) -> output 1080 coords, after base->frame transform (s,tx,ty in 720 coords)"""
    M=np.array(C2B.get(name, GREEN_M.tolist())) if name.startswith("F") else GREEN_M
    A=np.vstack([M,[0,0,1]]); P=np.array([[s,0,tx],[0,s,ty],[0,0,1]]); U=np.diag([1.5,1.5,1])
    return (U@P@A)[:2]
def key_green(im):
    f=im.astype(np.float32); b,g,r=f[...,0],f[...,1],f[...,2]
    d=g-np.maximum(r,b)
    a=np.clip(1-(d-18)/(70-18),0,1)
    m=(a>0.5).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(m)
    if n>1: k=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); keep=cv2.dilate((lab==k).astype(np.uint8),np.ones((5,5),np.uint8)); a*=keep
    sp=np.maximum(r,b); g2=np.where(g>sp,sp+(g-sp)*0.15,g)          # despill
    out=np.dstack([b,g2,r]).clip(0,255).astype(np.uint8)
    a=cv2.GaussianBlur(a,(3,3),0)
    return out,a
def read_frame(path,t,w,h):
    b=subprocess.run(["ffmpeg","-v","error","-ss",f"{max(0,t):.4f}","-i",path,"-frames:v","1","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(h,w,3)
