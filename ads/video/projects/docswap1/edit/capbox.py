"""Measure each caption line's white box around its OCR text box, on every OCR sample frame. -> edit/capbox.json {frame: [[x0,y0,x1,y1],...]}"""
import cv2, numpy as np, json, subprocess
W,H=720,1280; O=json.load(open("reference/ocr.json"))
def lines(f):
    L=[b for b in O.get(str(f),[]) if b[5]>0.6 and b[1]>860 and len(b[4])>1]   # caption band (shoe logos sit higher)
    return L
def edge(im,x0,y0,x1,y1):
    g=im.min(axis=2).astype(int); ok=lambda a:((a>=246)|(a<=150)).mean()
    band=g[y0+4:y1-4]; L=x0
    while L>max(0,x0-260) and ok(band[:,L-1])>0.85: L-=1
    R=x1
    while R<min(W,x1+260) and ok(band[:,R])>0.85: R+=1
    cols=g[:,x0+3:x1-3]; T=y0
    while T>y0-40 and ok(cols[T-1])>0.9: T-=1
    B=y1
    while B<y1+40 and ok(cols[B])>0.9: B+=1
    return [L,T,R,B]
p=subprocess.Popen(["ffmpeg","-v","error","-i","src/original.mp4","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
out={}; f=0; pads=[]
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    if f%3==0 and lines(f):
        im=np.frombuffer(b,np.uint8).reshape(H,W,3); rs=[]
        for x0,y0,x1,y1,t,s in lines(f):
            x0,y0,x1,y1=map(int,(x0,y0,x1,y1)); r=edge(im,x0,y0,x1,y1); rs.append(r+[x0,y0,x1,y1]); pads.append([x0-r[0],y0-r[1],r[2]-x1,r[3]-y1,y1-y0])
        out[f]=rs
    f+=1
json.dump(out,open("edit/capbox2.json","w"))
P=np.array(pads); print("n",len(P)); 
for i,n in enumerate(["padL","padT","padR","padB","texth"]): print(n, np.percentile(P[:,i],[5,25,50,75,95]))
