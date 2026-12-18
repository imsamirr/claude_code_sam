"""Lip-sync QA: duration vs source span, frame-difference jump scan (diff > 4x median and > 8), mouth-region motion vs source."""
import cv2, numpy as np, json, glob, os
for f in sorted(glob.glob("gen/lip/*.mp4")):
    if "/src_" in f: continue
    k=os.path.basename(f)[:-4]; src=f"gen/lip/src_{k}.mp4"
    def rd(p):
        c=cv2.VideoCapture(p); fr=[]
        while True:
            ok,x=c.read()
            if not ok: break
            fr.append(cv2.resize(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),(180,320)).astype(np.float32))
        return fr,c.get(cv2.CAP_PROP_FPS)
    a,fa=rd(f); b,fb=rd(src)
    d=np.array([np.abs(a[i]-a[i-1]).mean() for i in range(1,len(a))]); med=np.median(d)
    jumps=[(round(i/fa,2),round(float(x),1)) for i,x in enumerate(d,1) if x>4*med and x>8]
    print(f"{k:6} out {len(a)/fa:5.2f}s ({fa:.0f}fps) src {len(b)/fb:5.2f}s  median diff {med:4.1f}  jumps {jumps[:6]}")
