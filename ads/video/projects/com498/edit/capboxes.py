"""English caption labels in SOURCE.mp4, every frame: white rounded boxes with dark text (and the navy hook headline).
-> build/capboxes.json {frame: [[x0,y0,x1,y1,kind],...]}  kind w = white caption label, n = navy headline"""
import cv2, numpy as np, json
cap=cv2.VideoCapture("reference/SOURCE.mp4"); out={}; i=0
while True:
    ok,f=cap.read()
    if not ok: break
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
    wm=(f.min(axis=2)>238).astype(np.uint8)
    wc=cv2.morphologyEx(wm,cv2.MORPH_CLOSE,np.ones((9,15),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(wc); bx=[]
    for k in range(1,n):
        x,y,w,h,a=st[k]
        if not (60<w<700 and 28<h<130 and a>0.80*w*h): continue
        sub=g[y:y+h,x:x+w]; dark=(sub<90).mean()
        if not (0.04<dark<0.45): continue
        bx.append([int(x),int(y),int(x+w),int(y+h),"w"])
    # navy headline: dark-blue label in the top quarter
    b,gg,r=[f[:330,:,c].astype(int) for c in range(3)]
    nm=((b>70)&(b-r>35)&(b-gg>15)&(r<90)).astype(np.uint8)
    nm=cv2.morphologyEx(nm,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(nm)
    for k in range(1,n):
        x,y,w,h,a=st[k]
        if w>300 and 50<h<200 and a>0.7*w*h: bx.append([int(x),int(y),int(x+w),int(y+h),"n"])
    if bx: out[i]=bx
    i+=1
json.dump(out,open("build/capboxes.json","w")); print(i,"frames;",len(out),"with labels")
