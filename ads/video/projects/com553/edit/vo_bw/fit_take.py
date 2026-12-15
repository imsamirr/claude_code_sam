"""Fit the one-take Southern voice (Grace) onto the original's timing, phrase by phrase, so every cut, shoe pop and caption still lands
on its word. Reference timing = edit/vo/vo_final.wav (the v1/v2 voice: original timing + the 30-day line). Phrases = runs of words
between pauses > 0.22 s in the reference; each take phrase is time-stretched (rubberband, formants kept) to the reference phrase length.
    python edit/vo_bw/fit_take.py edit/vo_bw/grace_take_b.mp3 -> edit/vo_bw/vo_bw.wav, edit/vo_bw/fit.json"""
import sys, re, json, difflib, subprocess, numpy as np, soundfile as sf, librosa
from faster_whisper import WhisperModel
SR=44100; take=sys.argv[1]
wm=WhisperModel("medium",device="cpu",compute_type="int8")
def words(p):
    a,_=librosa.load(p,sr=16000)
    return [(re.sub(r"[^a-z0-9]","",w.word.lower()),w.start,w.end) for s in wm.transcribe(a,language="en",word_timestamps=True)[0] for w in s.words]
R=[w for w in words("edit/vo/vo_final.wav") if w[0]]; T=[w for w in words(take) if w[0]]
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
    return r0,r1,t0,t1
out=np.zeros(len(ref)+SR*2,np.float32); log=[]
for k,p in enumerate(merged):
    r0,r1,t0,t1=span(k)
    pad=0.0; seg=tk[max(0,int(t0*SR)):int(t1*SR)]
    tgt=(r1-r0)+2*pad; f=(t1-t0+2*pad)/tgt          # tempo factor (>1 = speed up)
    f=max(0.92,min(1.28,f))                          # never drag speech; a short phrase keeps its pace and ends early
    sf.write("work/_seg.wav",seg,SR)
    subprocess.run(["ffmpeg","-v","error","-y","-i","work/_seg.wav","-af",f"rubberband=tempo={f:.4f}:formant=preserved","-ar",str(SR),"work/_seg2.wav"],check=True)
    s2=sf.read("work/_seg2.wav")[0].astype(np.float32); a=max(0,int((r0-0.03)*SR))
    fd=int(0.01*SR); s2[:fd]*=np.linspace(0,1,fd); s2[-fd:]*=np.linspace(1,0,fd)
    out[a:a+len(s2)]+=s2[:len(out)-a]
    log.append({"ref":[round(r0,2),round(r1,2)],"take":[round(t0,2),round(t1,2)],"tempo":round(f,3),"words":" ".join(R[i][0] for i in p)})
out=out[:len(ref)]
sf.write("edit/vo_bw/vo_bw.wav",out,SR); json.dump(log,open("edit/vo_bw/fit.json","w"),indent=1)
fs=[l["tempo"] for l in log]; print("phrases",len(log),"tempo min/median/max",round(min(fs),2),round(float(np.median(fs)),2),round(max(fs),2))
for l in log:
    if l["tempo"]>1.3 or l["tempo"]<0.8: print("  extreme",l)
