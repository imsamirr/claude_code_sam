"""Voice test (spanish-ads step 3): first two Spanish sentences, eleven_v3 es, stock female voices; pitch, wpm, whisper."""
import os, sys, json, subprocess, requests, numpy as np, wave
sys.path.insert(0,"edit"); from script_es import S, say
V={"River":"SAz9YHcvj6GT2YYXdXww","Matilda":"XrExE9yKIg1WjnnlVkGX","Sarah":"EXAVITQu4vr4xnSDxMaL","Laura":"FGY2WhTYpPnrIDTdsKH5"}
txt=S[4][2]+" "+S[5][2]    # p1a+p1b: the doctor's first lines
tags={"plain":"","mx":"[warm, natural Mexican Spanish accent] "}
from faster_whisper import WhisperModel
wm=WhisperModel("small",device="cpu",compute_type="int8")
def pitch(w):
    import parselmouth
    s=parselmouth.Sound(w); p=s.to_pitch(); f=p.selected_array['frequency']; f=f[f>0]
    return float(np.median(f)), float(np.std(12*np.log2(f/np.median(f))))
rows=[]
for vn,vid in V.items():
  for tn,tg in tags.items():
    out=f"build/vt/{vn}_{tn}.mp3"
    if not os.path.exists(out):
        r=requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}",headers={"xi-api-key":os.environ["ElevenLabKey"]},
          json={"text":tg+say(txt),"model_id":"eleven_v3","language_code":"es","seed":498,"voice_settings":{"stability":0.5,"similarity_boost":0.8}},timeout=300)
        r.raise_for_status(); open(out,"wb").write(r.content)
    w=out[:-4]+".wav"; subprocess.run(["ffmpeg","-v","error","-y","-i",out,"-af","silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse","-ac","1","-ar","16000",w],check=True)
    d=wave.open(w).getnframes()/16000
    a=np.frombuffer(wave.open(w).readframes(10**9),np.int16).astype(np.float32)/32768
    segs,info=wm.transcribe(a,language=None); heard=" ".join(s.text for s in segs)
    p,mv=pitch(w); rows.append((vn,tn,round(d,2),round(len(txt.split())/d*60),round(p),round(mv,2),info.language,round(info.language_probability,3),heard.strip()))
for r in rows: print(r)
json.dump(rows,open("build/vt/results.json","w"),ensure_ascii=False,indent=0)
