"""Audition eleven_v3 stock female voices with a Southern-accent delivery tag on one passage of the (unchanged) script.
    python edit/vo_bw2/audition.py  -> edit/vo_bw2/aud/<name>.mp3 + audition.json (wpm, pitch, whisper word match)"""
import os, json, re, difflib, requests, numpy as np, librosa
from faster_whisper import WhisperModel
K=os.environ["ElevenLabKey"]; D="edit/vo_bw2/aud"; os.makedirs(D,exist_ok=True)
V={"grace":"oWAxZDx7w5VEj9dCyTzz","sarah":"EXAVITQu4vr4xnSDxMaL","laura":"FGY2WhTYpPnrIDTdsKH5","matilda":"XrExE9yKIg1WjnnlVkGX",
   "jessica":"cgSgspJ2msm6clMCkdW9","alice":"Xb7hH8MSUJpSbSDYk0k2","lily":"pFZP5JQG7iQjIQuC4Bku"}
TAG="[warm, natural Southern accent] "
TXT=("That's why we built ComfortWear. We didn't design shoes for marathon runners. We designed them for nurses on 12-hour shifts, "
     "where sitting down isn't an option. They have a wide toe box, which means your feet aren't squeezed into a narrow prison by hour six.")
wm=WhisperModel("medium",device="cpu",compute_type="int8"); out={}
for n,vid in V.items():
    p=f"{D}/{n}.mp3"
    if not os.path.exists(p):
        r=requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}",headers={"xi-api-key":K},
            json={"text":TAG+TXT,"model_id":"eleven_v3","voice_settings":{"stability":0.5}},timeout=180)
        if r.status_code!=200: print(n,r.status_code,r.text[:200]); continue
        open(p,"wb").write(r.content)
    a,sr=librosa.load(p,sr=16000)
    ws=[w for s in wm.transcribe(a,language="en",word_timestamps=True)[0] for w in s.words]
    sp=ws[-1].end-ws[0].start; got=" ".join(w.word.strip() for w in ws)
    norm=lambda s:[re.sub(r"[^a-z0-9]","",x.lower()) for x in s.split() if re.sub(r"[^a-z0-9]","",x.lower())]
    match=difflib.SequenceMatcher(None,norm(TXT),norm(got)).ratio()
    f0,_,_=librosa.pyin(a,fmin=70,fmax=400,sr=sr); f0=f0[~np.isnan(f0)]
    st=12*np.log2(np.percentile(f0,95)/np.percentile(f0,5))
    out[n]={"wpm":round(len(ws)/sp*60),"f0_med":round(float(np.median(f0))),"range_st":round(float(st),1),"match":round(match,3),"heard":got}
    print(n,out[n]["wpm"],"wpm",out[n]["f0_med"],"Hz",out[n]["range_st"],"st","match",out[n]["match"],flush=True)
json.dump(out,open("edit/vo_bw2/audition.json","w"),indent=1)
