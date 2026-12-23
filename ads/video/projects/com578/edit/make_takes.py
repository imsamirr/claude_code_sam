"""ElevenLabs eleven_v3 takes: doctor = Charlotte + Mexican tag since revision 2 (Mica: "a little deeper ... sounds too young"; edit/voicetest2.py; v1-v1.3 used Laura), one take per line with previous/next text; male names = George and Brian.
Every take transcribed with Whisper medium. python edit/make_takes.py [seed] -> gen/vo/<key>_<seed>.mp3 + gen/vo/check.json"""
import os, sys, json, re, difflib, requests
from faster_whisper import WhisperModel
sys.path.insert(0, os.path.dirname(__file__)); from lines import DOC, MALE, ORDER, say
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 578; os.makedirs("gen/vo", exist_ok=True)
LAURA = "XB0fDUnXU5powFXDhCwa"   # Charlotte (name kept for the old call sites)
MV = {"Brian": "nPczCjzI2devNBz1zQrb"}
TAG = "[warm, natural Mexican Spanish accent] "
def tts(vid, text, out, prev=None, nxt=None):
    if os.path.exists(out): return
    body = {"text": text, "model_id": "eleven_v3", "language_code": "es", "seed": seed, "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}", headers={"xi-api-key": os.environ["ElevenLabKey"]}, json=body, timeout=300)
    if r.status_code != 200: print(out, r.status_code, r.text[:200]); return
    open(out, "wb").write(r.content)
jobs = []
for i, k in enumerate(ORDER): jobs.append((f"gen/vo/{k}_{seed}.mp3", LAURA, TAG + say(k), DOC[k]))
for k in MALE:
    for vn, vid in MV.items(): jobs.append((f"gen/vo/{k}_{vn}_{seed}.mp3", vid, say(k), MALE[k]))
for out, vid, txt, _ in jobs: tts(vid, txt, out)
wm = WhisperModel("medium", device="cpu", compute_type="int8")
norm = lambda x: re.sub(r"[^a-z0-9áéíóúñü]", "", x.lower())
cf = "gen/vo/check.json"; chk = json.load(open(cf)) if os.path.exists(cf) else {}
for out, _, txt, disp in jobs:
    if not os.path.exists(out) or out in chk: continue
    import librosa; y, _ = librosa.load(out, sr=16000); segs, _ = wm.transcribe(y, language="es"); hyp = " ".join(s.text for s in segs).strip()
    a = [norm(w) for w in disp.split()]; b = [norm(w) for w in hyp.split()]
    chk[out] = {"hyp": hyp, "match": round(difflib.SequenceMatcher(a=a, b=b).ratio(), 3)}
    print(out, chk[out]["match"], hyp, flush=True); json.dump(chk, open(cf, "w"), ensure_ascii=False, indent=1)
