"""Timeline (spanish-ads step 4): Spanish sentences at tempo 1.12 (rubberband), each placed in the English span it replaces;
a span is stretched only when its Spanish does not fit (factor = new / original), never shortened.
python edit/timeline.py H1|H2 -> build/<H>/timeline.json (segments, voice placements, word times) + build/<H>/vo.wav"""
import json, os, sys, subprocess, wave, numpy as np
sys.path.insert(0,"edit"); from script_es import S, H2
H=sys.argv[1]; TEMPO=1.12; GAP=0.14; SECTION_GAP=0.30; SR=48000
os.makedirs(f"build/{H}",exist_ok=True)
VO=json.load(open("build/vo/vo.json"))
def tw(sid):
    o=f"build/vo/t_{sid}.wav"; src=f"build/vo/{sid}.wav"
    if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(src):
        subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-af",f"rubberband=tempo={TEMPO}:pitchq=quality","-ac","1","-ar",str(SR),o],check=True)
    w=wave.open(o); return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
def words(sid, t):
    return [{"w":x["w"],"s":round(t+x["s"]/TEMPO,3),"e":round(t+x["e"]/TEMPO,3),"sid":sid} for x in VO[sid]["words"]]
rows=[list(r) for r in S]
# the last two lines share the closing fireworks shot
rows=[r for r in rows if r[0]!="p7e"]; rows[-1]=["p7d+e"]+rows[-1][1:]
segs=[]; place=[]; W=[]; T=0.0; prev_sec=None
if H=="H2":
    # new opener: Hook 2 voice over the AI clips (no English span), then the body from the doctor's first line
    T=0.15
    for i,(sid,sec,_) in enumerate(H2[:2]):
        a=tw(sid); place.append({"id":sid,"t":round(T,3),"dur":len(a)/SR}); W+=words(sid,T); T+=len(a)/SR+GAP
    T+=0.25; segs.append({"kind":"h2hook","T0":0.0,"T1":round(T,3)})
    rows=[r for r in rows if not r[0].startswith("h1")]
    for r in rows:
        if r[0]=="p1a": r[0]="p1a2"
        if r[0]=="p1b": r[0]="p1b2"
GROUPS=[["h1a","h1b","h1c","h1d"],["p1a","p1b"],["p1a2","p1b2"],["p1c","p1d","p1e"],["p2a","p2b","p2c"],["p2d","p2e"],["p2f","p2g"],["p3a"],["p3b","p3c","p3d"],
        ["p4a","p4b","p4c"],["p4d","p4e"],["p5a","p5b"],["p6a"],["p6b","p6c"],["p7a","p7b","p7c","p7d+e"]]
byid={r[0]:r for r in rows}
for g in GROUPS:
    g=[x for x in g if x in byid]
    if not g: continue
    a=byid[g[0]][3]; b=byid[g[-1]][4]; sec=byid[g[0]][1]
    ids=[]
    for x in g: ids+= ["p7d","p7e"] if x=="p7d+e" else [x]
    aud=[tw(i) for i in ids]; lead=(SECTION_GAP if sec!=prev_sec and prev_sec else GAP)
    need=sum(len(x)/SR for x in aud)+GAP*(len(aud)-1)+lead+(0.9 if "p7e" in ids else 0)
    L=max(b-a,need); f=L/(b-a)
    # inside the group each sentence starts at its English start mapped through the group's warp, never before the previous one ends
    t=T+lead
    for i,x in zip(ids,aud):
        a_i=byid[i][3] if i in byid else None
        place.append({"id":i,"t":round(t,3),"dur":len(x)/SR}); W+=words(i,t); t+=len(x)/SR+GAP
    if t>T+L: L=t-T; f=L/(b-a)
    segs.append({"kind":"src","a":a,"b":b,"T0":round(T,3),"T1":round(T+L,3),"f":round(f,4),"ids":ids})
    T+=L; prev_sec=sec
tot=T; out=np.zeros(int(tot*SR)+SR,np.float32)
for p in place:
    a=tw(p["id"]); i=int(p["t"]*SR); out[i:i+len(a)]+=a
out=out[:int(tot*SR)]
w=wave.open(f"build/{H}/vo.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes()); w.close()
json.dump({"H":H,"tempo":TEMPO,"dur":round(tot,3),"segments":segs,"voice":place,"words":W},open(f"build/{H}/timeline.json","w"),ensure_ascii=False,indent=0)
st=[s for s in segs if s["kind"]=="src" and s["f"]>1.001]
print(H,"length",round(tot,2),"s; stretched spans",len(st),"max f",max(s["f"] for s in st) if st else 1)
for s in st: print(f'  {s["a"]:6.2f}-{s["b"]:6.2f} x{s["f"]:.3f} {"+".join(s["ids"])}')
