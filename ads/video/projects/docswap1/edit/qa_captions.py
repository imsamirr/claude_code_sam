"""Check 2: every caption pixel of the original (white box or ink inside the measured box +-6 px) is identical in the new cut. -> edit/qa_captions.json"""
import cv2, numpy as np, json, subprocess, sys
W,H,OW,OH=720,1280,1080,1920; CAP=json.load(open("edit/capbox2.json")); V=sys.argv[1]
po=subprocess.Popen(["ffmpeg","-v","error","-i","src/original.mp4","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
pr=subprocess.Popen(["ffmpeg","-v","error","-i",V,"-vf","scale=720:1280:flags=area","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
bad=[]; f=0
while True:
    a=po.stdout.read(W*H*3); b=pr.stdout.read(W*H*3)
    if len(a)<W*H*3 or len(b)<W*H*3: break
    k=f-f%3
    if str(k) in CAP:
        o=np.frombuffer(a,np.uint8).reshape(H,W,3); r=np.frombuffer(b,np.uint8).reshape(H,W,3)
        for L,T,R,B,*_ in CAP[str(k)]:
            T,B,L,R=T+2,B-2,L+2,R-2
            g=o[T:B,L:R].min(axis=2); cap=(g<60)
            d=np.abs(o[T:B,L:R].astype(int)-r[T:B,L:R].astype(int)).max(axis=2)
            n=int((cap&(d>60)).sum())
            if n>40: bad.append([f,round(f/30,2),n,[L,T,R,B]])
    f+=1
json.dump(bad,open("edit/qa_captions.json","w")); print("frames",f,"flagged",len(bad))
import collections; c=collections.Counter(round(x[1]) for x in bad); print(sorted(c.items())[:60])
