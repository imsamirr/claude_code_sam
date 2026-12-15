"""Full Grace eleven_v3 read of the unchanged script (edit/vo_bw/script.txt), two sections (problem / solution + offer), N tries each,
scored by whisper word match and pace. -> edit/vo_bw2/takes/<sec>_<i>.mp3, takes.json"""
import os, re, json, difflib, requests, librosa
from faster_whisper import WhisperModel
K=os.environ["ElevenLabKey"]; VID="oWAxZDx7w5VEj9dCyTzz"; D="edit/vo_bw2/takes"; os.makedirs(D,exist_ok=True)
TAG="[warm, natural Southern accent] "
S=open("edit/vo_bw/script.txt").read().strip(); cut=S.index("That's why we built")
SEC={"A":S[:cut].strip(),"B":S[cut:].strip()}
norm=lambda s:[re.sub(r"[^a-z0-9]","",x.lower()) for x in s.replace("-"," ").split() if re.sub(r"[^a-z0-9]","",x.lower())]
wm=WhisperModel("medium",device="cpu",compute_type="int8"); res={}
for k,txt in SEC.items():
    for i in range(2):
        p=f"{D}/{k}_{i}.mp3"
        if not os.path.exists(p):
            r=requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VID}",headers={"xi-api-key":K},
                json={"text":TAG+txt,"model_id":"eleven_v3","voice_settings":{"stability":0.5}},timeout=300); r.raise_for_status(); open(p,"wb").write(r.content)
        a,_=librosa.load(p,sr=16000); ws=[w for s in wm.transcribe(a,language="en",word_timestamps=True)[0] for w in s.words]
        got=" ".join(w.word for w in ws); m=difflib.SequenceMatcher(None,norm(txt),norm(got)).ratio()
        res[f"{k}_{i}"]={"dur":round(len(a)/16000,1),"wpm":round(len(ws)/(ws[-1].end-ws[0].start)*60),"match":round(m,3),"heard":got}
        print(k,i,res[f"{k}_{i}"]["dur"],"s",res[f"{k}_{i}"]["wpm"],"wpm match",res[f"{k}_{i}"]["match"],flush=True)
json.dump(res,open("edit/vo_bw2/takes.json","w"),indent=1)
