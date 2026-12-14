"""STS test: original voice stem (first 15 s) -> stock female voices; measure pitch and words.
   python edit/voicetest/sts_test.py name:voice_id ..."""
import json, os, sys, subprocess, numpy as np, requests, librosa
from faster_whisper import WhisperModel
D = "edit/voicetest"; res = json.load(open(f"{D}/res.json")) if os.path.exists(f"{D}/res.json") else {}
def f0(p):
    y, sr = librosa.load(p, sr=16000); f, v, _ = librosa.pyin(y, fmin=60, fmax=450, sr=sr); f = f[v & ~np.isnan(f)]
    return round(float(np.median(f)), 1)
wm = WhisperModel("small", device="cpu", compute_type="int8")
for a in sys.argv[1:]:
    name, vid = a.split(":"); out = f"{D}/{name}.mp3"
    if not os.path.exists(out):
        r = requests.post(f"https://api.elevenlabs.io/v1/speech-to-speech/{vid}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
            files={"audio": open(f"{D}/orig15.wav", "rb")}, data={"model_id": "eleven_english_sts_v2", "remove_background_noise": "false",
            "voice_settings": json.dumps({"stability": 0.5, "similarity_boost": 0.85, "style": 0.0, "use_speaker_boost": True})}, timeout=300)
        if r.status_code != 200: print(name, r.status_code, r.text[:300]); continue
        open(out, "wb").write(r.content)
    au = np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-i",out,"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.float32)
    segs, _ = wm.transcribe(au, language="en"); heard = " ".join(s.text.strip() for s in segs)
    res[name] = {"id": vid, "f0": f0(out), "heard": heard}; print(name, res[name], flush=True)
if "orig" not in res: res["orig"] = {"f0": f0(f"{D}/orig15.wav")}; print("orig", res["orig"])
json.dump(res, open(f"{D}/res.json", "w"), indent=1)
