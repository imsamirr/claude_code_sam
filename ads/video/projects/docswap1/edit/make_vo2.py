"""v2 offer lines: ElevenLabs TTS (Matilda), then speech-to-speech into Matilda (same chain as the rest of the take). Several takes; measured."""
import os, json, subprocess, requests, numpy as np
from faster_whisper import WhisperModel
V="XrExE9yKIg1WjnnlVkGX"; K=os.environ["ElevenLabKey"]
LINES={"L1":"Además, te damos treinta días para probarlos.","L2":"La mayoría de las marcas no los aceptan usados."}
wm=WhisperModel("small",device="cpu",compute_type="int8"); res={}
def dur_trim(src,dst):
    subprocess.run(["ffmpeg","-v","quiet","-y","-i",src,"-af","silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse","-ac","1","-ar","44100",dst],check=True)
    return float(subprocess.run(["ffprobe","-v","quiet","-show_entries","format=duration","-of","csv=p=0",dst],capture_output=True,text=True).stdout)
for n,txt in LINES.items():
    for model,spd in [("eleven_multilingual_v2",1.1),("eleven_multilingual_v2",1.2),("eleven_v3",1.0)]:
        for seed in [1,2]:
            tag=f"{n}_{model[-2:]}_{spd}_{seed}"; mp3=f"{tag}.mp3"
            if not os.path.exists(mp3):
                body={"text":txt,"model_id":model,"seed":seed,"voice_settings":{"stability":0.5,"similarity_boost":0.8,"speed":spd}}
                if model=="eleven_v3": body["language_code"]="es"
                r=requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{V}",headers={"xi-api-key":K},json=body,timeout=300)
                if r.status_code!=200: print(tag,r.status_code,r.text[:150]); continue
                open(mp3,"wb").write(r.content)
            d=dur_trim(mp3,f"{tag}.wav")
            a=np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-i",f"{tag}.wav","-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.float32)
            heard=" ".join(s.text.strip() for s in wm.transcribe(a,language="es")[0])
            res[tag]={"dur":round(d,2),"heard":heard}; print(tag,res[tag],flush=True)
json.dump(res,open("takes.json","w"),ensure_ascii=False,indent=1)
