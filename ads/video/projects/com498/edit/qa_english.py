"""Check 3: OCR every 5th frame of a master for leftover English (words of the original's captions/graphics that are not Spanish)."""
import sys, json, re, cv2, easyocr
src=json.load(open("build/src_words.json"))["words"]
EN={re.sub(r"[^a-z]","",w["w"].lower()) for w in src}|{"foot","pain","through","trip","foam","flattens","arch","drops","free","gifts","black","friday"}
ES={"a","de","la","el","en","y","que","es","no","tu","se","un","una","los","las","con","por","para","mas","te","sus","o","lo","al","me","mi","dos","ya","si","sin","hoy","off","dpm","hsa","fsa","disney","comfortwear","ortho","wear","bien","hasta","pie","pies","fin","tres","uno","dia","del","son","solo","tan","antes","an","as"}
BAD=EN-ES
r=easyocr.Reader(["en"],gpu=False,verbose=False)
c=cv2.VideoCapture(sys.argv[1]); fps=c.get(cv2.CAP_PROP_FPS); i=0; hits=[]
while True:
    ok,f=c.read()
    if not ok: break
    if i%5==0:
        sm=cv2.resize(f,(540,960))
        for _,t,p in r.readtext(sm):
            ws=[re.sub(r"[^a-z]","",w.lower()) for w in t.split()]
            bad=[w for w in ws if w in BAD and len(w)>2]
            if bad and p>0.4: hits.append((round(i/fps,2),t,round(p,2)))
    i+=1
print(sys.argv[1],"frames",i,"English hits",len(hits))
for h in hits[:40]: print(h)
