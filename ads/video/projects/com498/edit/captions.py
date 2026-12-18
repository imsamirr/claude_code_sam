"""Spanish captions in the original's system: 2 lines max, about 3-8 words, key words in red (numbers, the problem) or blue (doctor, brand, features),
each from its first word to the next caption. Words are the card's (script_es), timed by aligning them to the VO's whisper words.
python edit/captions.py H1|H2 -> build/<H>/captions.json + out/COM498-<H>-ES.srt"""
import json, sys, re, difflib, unicodedata
sys.path.insert(0,"edit"); from script_es import S, H2, say
H=sys.argv[1]; tl=json.load(open(f"build/{H}/timeline.json"))
TXT={r[0]:r[2] for r in S}; TXT.update({r[0]:r[2] for r in H2})
RED={"error","fallar","20,000","dos","tres","uno","aplastada","hincharse","punzante","talón","dolor","60%","30","días","100%","gorda","punzada","aguda","banca","ardor","aplasta","cae","golpe","culpa"}
BLUE={"podóloga","comfortwear","soporte","arco","integrado","tejido","elástico","hsa","fsa","suela","estructura"}
norm=lambda x: re.sub(r"[^a-z0-9]","",unicodedata.normalize("NFD",x.lower()).encode("ascii","ignore").decode())
def timed(sid):
    sw=TXT[sid].split(); vw=[w for w in tl["words"] if w["sid"]==sid]
    sv=[norm(say(w)) for w in sw]; vv=[norm(w["w"]) for w in vw]
    t=[None]*len(sw)
    for a,b,n in difflib.SequenceMatcher(None,sv,vv,autojunk=False).get_matching_blocks():
        for i in range(n): t[a+i]=(vw[b+i]["s"],vw[b+i]["e"])
    p=[x for x in tl["voice"] if x["id"]==sid][0]; t0,t1=p["t"],p["t"]+p["dur"]
    # fill unmatched words by interpolating between neighbours
    for i in range(len(sw)):
        if t[i] is None:
            prv=next((t[j][1] for j in range(i-1,-1,-1) if t[j]),t0); nxt=next((t[j][0] for j in range(i+1,len(sw)) if t[j]),t1)
            k=sum(1 for j in range(i,len(sw)) if t[j] is None and all(t[m] is None for m in range(i,j+1)))
            t[i]=(prv,prv+(nxt-prv)/max(k,1))
    return [{"w":w,"s":a,"e":b} for w,(a,b) in zip(sw,t)]
MAXL=27
FN={"y","a","de","la","el","que","en","los","las","un","una","tu","tus","se","no","ni","por","para","con","del","al","lo","les","te","mi","es","son","sí","o","cuando","como","así","porque","sobre","mientras","pero","más"}
def lines_of(ws):
    if len(" ".join(ws))<=MAXL: return [" ".join(ws)]
    best=None
    for k in range(1,len(ws)):
        l1=" ".join(ws[:k]); l2=" ".join(ws[k:])
        if len(l1)>MAXL or len(l2)>MAXL: continue
        sc=abs(len(l1)-len(l2))+(8 if norm(ws[k-1]) in FN else 0)
        if best is None or sc<best[0]: best=(sc,[l1,l2])
    return best[1] if best else None
def fits(ws): return lines_of(ws) is not None
caps=[]
for p in tl["voice"]:
    ws=timed(p["id"]); i=0
    while i<len(ws):
        best=None
        for j in range(i+1,min(i+9,len(ws))+1):
            seg=[x["w"] for x in ws[i:j]]
            if not fits(seg): break
            last=seg[-1]; n=len(seg); rest=len(ws)-j
            sc=0
            if last[-1] in ",.?:;": sc-=6
            if norm(last) in FN and j<len(ws): sc+=10
            if 0<rest<3: sc+=8
            sc+=abs(n-5)
            if best is None or sc<=best[0]: best=(sc,j)
        j=best[1]; cur=ws[i:j]
        caps.append({"words":[x["w"] for x in cur],"s":cur[0]["s"],"e":cur[-1]["e"],"sid":p["id"]}); i=j
# each caption stays up until the next one starts (or 0.35 s after its last word when a pause follows)
for a,b in zip(caps,caps[1:]): a["t1"]=b["s"]          # no gaps: the original always has a caption up, so a gap would show its English
caps[-1]["t1"]=caps[-1]["e"]+0.35
caps[0]["s"]=0.0 if H=="H1" else caps[0]["s"]
for c in caps:
    c["t0"]=c["s"]; c["lines"]=lines_of(c["words"])
    c["col"]=["r" if norm(w) in {norm(x) for x in RED} or re.match(r"\d",w) else "b" if norm(w) in BLUE else "k" for w in c["words"]]
json.dump(caps,open(f"build/{H}/captions.json","w"),ensure_ascii=False,indent=0)
def ts(t): h=int(t//3600); m=int(t%3600//60); s=t%60; return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s%1)*1000)):03d}".replace(",1000",",999")
with open(f"out/COM498-{H}-ES.srt","w") as f:
    for i,c in enumerate(caps,1): f.write(f"{i}\n{ts(c['t0'])} --> {ts(c['t1'])}\n"+"\n".join(c["lines"])+"\n\n")
print(H,len(caps),"captions; longest line",max(len(l) for c in caps for l in c["lines"]))
for c in caps[:6]: print(round(c["t0"],2),round(c["t1"],2),c["lines"])
