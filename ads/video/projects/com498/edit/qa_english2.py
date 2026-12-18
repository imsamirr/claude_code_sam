"""Check 3 (targeted): every 5th frame of a master, OCR each place the original had English text on the matching source frame
(caption labels, headline, animation labels, FREE GIFTS pill; scaled to 1080) plus a 40 px margin; flag English words of the original."""
import sys, json, re, cv2, numpy as np, pytesseract
sys.path.insert(0,"edit"); import warp
H=sys.argv[1]; tl=warp.load(H); fm=warp.frame_map(tl)
boxes={int(k):v for k,v in json.load(open("build/capboxes.json")).items()}
src=json.load(open("build/src_words.json"))["words"]
EN={re.sub(r"[^a-z]","",w["w"].lower()) for w in src}|{"foot","pain","through","trip","foam","flattens","arch","drops","free","gifts","friday","black"}
ES={"a","de","la","el","en","y","que","es","no","tu","se","un","una","los","las","con","por","para","mas","te","o","lo","al","dos","ya","si","sin","hoy","off","dpm","hsa","fsa","disney","comfortwear","bien","hasta","pie","pies","fin","tres","uno","dia","del","son","tan","antes","me","mi","sus","solo"}
BAD={w for w in EN-ES if len(w)>2}
c=cv2.VideoCapture(f"out/COM498-{H}-ES.mp4"); hits=[]; n=0; done=0
EXTRA=[(176,866,538,937),(60,175,700,260)]
while True:
    ok,f=c.read()
    if not ok: break
    if n%5==0 and fm[n] is not None:
        k=fm[n]; rects=[b[:4] for b in boxes.get(k,[])]
        if 115.9<k/30<120.4: rects.append(EXTRA[0])
        if 78.9<k/30<81.2: rects.append(EXTRA[1])
        for x0,y0,x1,y1 in rects:
            X0,Y0,X1,Y1=[int(v*1.5) for v in (x0,y0,x1,y1)]
            crop=f[max(Y0-40,0):Y1+40,max(X0-40,0):X1+40]
            g=cv2.cvtColor(crop,cv2.COLOR_BGR2GRAY)
            for img in (g,255-g):
                t=pytesseract.image_to_string(img,config="--psm 6")
                bad=[w for w in (re.sub(r"[^a-z]","",x.lower()) for x in t.split()) if w in BAD]
                if bad: hits.append((round(n/30,2)," ".join(t.split())[:60],bad)); break
        done+=1
        if done%100==0: print("checked",done,"frames, hits",len(hits),flush=True)
    n+=1
print(H,"frames checked",done,"English hits",len(hits))
for h in hits: print(h)
