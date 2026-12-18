"""Spanish VO: ElevenLabs eleven_v3, voice Laura + Mexican-accent tag (edit/voice.md), one take per sentence, silence trimmed,
whisper word times. python edit/make_vo.py [ids]  -> build/vo/<id>.wav (48k mono), build/vo/vo.json"""
import os, sys, json, subprocess, requests, numpy as np, wave, re, unicodedata, difflib
sys.path.insert(0,"edit"); from script_es import S, H2, say
VOICE="FGY2WhTYpPnrIDTdsKH5"; TAG="[warm, natural Mexican Spanish accent] "
rows={r[0]:r[2] for r in S}; rows.update({r[0]:r[2] for r in H2})
only=set(sys.argv[1:]); os.makedirs("build/vo",exist_ok=True)
J=json.load(open("build/vo/vo.json")) if os.path.exists("build/vo/vo.json") else {}
from faster_whisper import WhisperModel
wm=WhisperModel("small",device="cpu",compute_type="int8")
norm=lambda x: re.sub(r"[^a-z0-9 ]","",unicodedata.normalize("NFD",x.lower()).encode("ascii","ignore").decode())
for sid,txt in rows.items():
    if only and sid not in only: continue
    mp3,w=f"build/vo/{sid}.mp3",f"build/vo/{sid}.wav"
    if only or not os.path.exists(mp3):
        r=requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}",headers={"xi-api-key":os.environ["ElevenLabKey"]},
          json={"text":TAG+say(txt),"model_id":"eleven_v3","language_code":"es","seed":int(os.environ.get("SEED","498")),"voice_settings":{"stability":0.5,"similarity_boost":0.8}},timeout=300)
        r.raise_for_status(); open(mp3,"wb").write(r.content)
    tr="silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
    subprocess.run(["ffmpeg","-v","error","-y","-i",mp3,"-af",tr,"-ac","1","-ar","48000",w],check=True)
    wf=wave.open(w); a=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).astype(np.float32)/32768; d=len(a)/48000
    a16=a[::3]
    segs,_=wm.transcribe(a16,language="es",word_timestamps=True)
    ws=[{"w":x.word.strip(),"s":round(x.start,2),"e":round(x.end,2)} for s in segs for x in s.words]
    heard=" ".join(x["w"] for x in ws); m=difflib.SequenceMatcher(None,norm(say(txt)).split(),norm(heard).split()).ratio()
    J[sid]={"dur":round(d,3),"words":ws,"heard":heard,"match":round(m,3),"wpm":round(len(txt.split())/d*60)}
    print(sid,round(d,2),"s",J[sid]["wpm"],"wpm match",round(m,2),flush=True)
    json.dump(J,open("build/vo/vo.json","w"),ensure_ascii=False,indent=0)
