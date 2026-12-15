"""v2 (2026-12-15, user: "sounds very much like AI"): output paths as args, tempo held to 0.95-1.12 so the read keeps its own pace;
a phrase longer than its slot borrows time from the pauses around it instead of being squeezed (never overlaps its neighbours).
    python edit/vo_bw2/fit_take2.py <take.wav> <out.wav> <fit.json>
Original note: Fit the one-take Southern voice (Grace) onto the original's timing, phrase by phrase, so every cut, shoe pop and caption still lands
on its word. Reference timing = edit/vo/vo_final.wav (the v1/v2 voice: original timing + the 30-day line). Phrases = runs of words
between pauses > 0.22 s in the reference; each take phrase is time-stretched (rubberband, formants kept) to the reference phrase length.
    python edit/vo_bw/fit_take.py edit/vo_bw/grace_take_b.mp3 -> edit/vo_bw/vo_bw.wav, edit/vo_bw/fit.json"""
import sys, re, json, difflib, subprocess, numpy as np, soundfile as sf, librosa
from faster_whisper import WhisperModel
SR=44100; take,OUTW,OUTJ=sys.argv[1:4]; LO,HI=0.95,1.12
wm=WhisperModel("medium",device="cpu",compute_type="int8")
def words(p):
    a,_=librosa.load(p,sr=16000)
    return [(re.sub(r"[^a-z0-9]","",w.word.lower()),w.start,w.end) for s in wm.transcribe(a,language="en",word_timestamps=True)[0] for w in s.words]
NUM={"one":"1","two":"2","three":"3","four":"4","five":"5","six":"6","seven":"7","eight":"8","nine":"9","ten":"10","twelve":"12"}
def canon(ws):   # same token for both readings: number words -> digits, "comfort"+"wear" -> "comfortwear"
    ws=[(NUM.get(w,w),a,b) for w,a,b in ws if w]; out=[]
    for w in ws:
        if out and out[-1][0]=="comfort" and w[0]=="wear": out[-1]=("comfortwear",out[-1][1],w[2])
        else: out.append(w)
    return out
R=canon(words("edit/vo/vo_final.wav")); T=canon(words(take))
sm=difflib.SequenceMatcher(None,[w[0] for w in R],[w[0] for w in T],autojunk=False)
pairs={}
for a,b,n in sm.get_matching_blocks():
    for k in range(n): pairs[a+k]=b+k
print("ref words",len(R),"take words",len(T),"matched",len(pairs))
# phrases in the reference
ph=[[0]]
for i in range(1,len(R)):
    gt=(T[pairs[i]][1]-T[pairs[i-1]][2]) if (i in pairs and i-1 in pairs) else 0
    if R[i][1]-R[i-1][2]>0.12 or gt>0.28: ph.append([i])
    else: ph[-1].append(i)
# anchor each phrase on its first and last matched words (offsets carried over from the reference); phrases with none are merged forward
merged=[]; cur=[]
for p in ph:
    cur+=p
    if any(i in pairs for i in cur): merged.append(cur); cur=[]
if cur: merged[-1]+=cur
ref,_=librosa.load("edit/vo/vo_final.wav",sr=SR); tk,_=librosa.load(take,sr=SR)
env=np.convolve(np.abs(tk),np.ones(441)/441,"same")
def quiet(a,b):   # the quietest moment in the take between times a and b
    i0,i1=int(a*SR),int(b*SR)
    return (i0+int(np.argmin(env[i0:i1])))/SR if i1>i0+10 else (a+b)/2
mm=[[i for i in p if i in pairs] for p in merged]
cuts=[0.0]+[quiet(T[pairs[mm[k][-1]]][2],T[pairs[mm[k+1][0]]][1]) for k in range(len(merged)-1)]+[len(tk)/SR]
def trim(a,b):   # speech inside [a,b]: drop leading/trailing silence
    i0,i1=int(a*SR),int(b*SR); e=env[i0:i1]; th=max(0.004,0.025*e.max()); idx=np.where(e>th)[0]
    return (i0+idx[0])/SR-0.03,(i0+idx[-1])/SR+0.07
def span(k):
    p=merged[k]; r0,r1=R[p[0]][1],R[p[-1]][2]; t0,t1=trim(cuts[k],cuts[k+1])
    m=mm[k]; a_=pairs[m[0]]; b_=pairs[m[-1]]   # word-bounded edges (no breaths/pauses inside), unless the take has extra words just outside them
    prv=pairs[mm[k-1][-1]] if k>0 else -1; nxt=pairs[mm[k+1][0]] if k+1<len(mm) else len(T)
    if m[0]==p[0] and a_==prv+1: t0=max(t0,T[a_][1]-0.12)
    if m[-1]==p[-1] and b_==nxt-1: t1=min(t1,T[b_][2]+0.25)
    return r0,r1,t0,t1
out=np.zeros(len(ref)+SR*2,np.float32); log=[]; SP=[span(k) for k in range(len(merged))]; prev_end=0.0
for k,p in enumerate(merged):
    r0,r1,t0,t1=SP[k]; seg=tk[max(0,int(t0*SR)):int(t1*SR)]
    f=max(LO,min(HI,(t1-t0)/(r1-r0)))
    L=(t1-t0)/f; over=L-(r1-r0); start=r0
    if over>0:
        nxt=SP[k+1][0] if k+1<len(SP) else len(ref)/SR
        lo=max(prev_end+0.08,r0-0.45); start=max(lo,r0-over/2); end=start+L
        if end>nxt-0.08: start=max(lo,nxt-0.08-L); end=start+L
        if end>nxt-0.08: f=min(1.25,(t1-t0)/max(0.3,nxt-0.08-lo)); start=lo   # last resort: a little more tempo
    sf.write("work/_seg.wav",seg,SR)
    subprocess.run(["ffmpeg","-v","error","-y","-i","work/_seg.wav","-af",f"rubberband=tempo={f:.4f}:formant=preserved","-ar",str(SR),"work/_seg2.wav"],check=True)
    s2=sf.read("work/_seg2.wav")[0].astype(np.float32); a=max(0,int((start-0.03)*SR))
    fd=int(0.01*SR); s2[:fd]*=np.linspace(0,1,fd); s2[-fd:]*=np.linspace(1,0,fd)
    out[a:a+len(s2)]+=s2[:len(out)-a]; prev_end=a/SR+len(s2)/SR
    log.append({"ref":[round(r0,2),round(r1,2)],"placed":[round(a/SR,2),round(prev_end,2)],"take":[round(t0,2),round(t1,2)],"tempo":round(f,3),"words":" ".join(R[i][0] for i in p)})
out=out[:len(ref)]
sf.write(OUTW,out,SR); json.dump(log,open(OUTJ,"w"),indent=1)
fs=[l["tempo"] for l in log]; print("phrases",len(log),"tempo min/median/max",round(min(fs),2),round(float(np.median(fs)),2),round(max(fs),2))
for l in log:
    if l["tempo"]>1.3 or l["tempo"]<0.8: print("  extreme",l)
