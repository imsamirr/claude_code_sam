"""Voice test (spanish-ads step 3): stock ElevenLabs male voices, eleven_v3, language es, on the first two Spanish sentences,
with and without an accent tag. Measures median pitch, pitch range (semitones), wpm and Whisper word match. -> edit/voicetest/results.json"""
import os, json, re, subprocess, difflib, requests, numpy as np, librosa
from faster_whisper import WhisperModel
D = os.path.dirname(os.path.abspath(__file__)) + "/voicetest"
TXT = "Si eres una mujer de talla grande y estás empacando Hokas, Skechers o Crocs para tu viaje a Disney, detente. Como podólogo, esos son exactamente los zapatos que veo arruinar vacaciones soñadas al segundo día."
V = {"Eric": "cjVigY5qzO86Huf0OWal", "Roger": "CwhRBWXzGAHq8TQ4Fs17", "Chris": "iP95p4xoKVk53GoZ742B", "George": "JBFqnCBsd6RMkjVDRZzb", "Brian": "nPczCjzI2devNBz1zQrb"}
TAG = {"plain": "", "mx": "[Mexican Spanish accent] "}
wm = WhisperModel("small", device="cpu", compute_type="int8"); norm = lambda x: re.sub(r"[^a-záéíóúñü]", "", x.lower())
res = {}
for vn, vid in V.items():
    for tn, tag in TAG.items():
        k = f"{vn}_{tn}"; mp3 = f"{D}/{k}.mp3"
        if not os.path.exists(mp3):
            r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                              json={"text": tag + TXT, "model_id": "eleven_v3", "language_code": "es", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}, timeout=300)
            if r.status_code != 200: print(k, r.status_code, r.text[:200]); continue
            open(mp3, "wb").write(r.content)
        y, sr = librosa.load(mp3, sr=16000); y, _ = librosa.effects.trim(y, top_db=40); dur = len(y) / sr
        f0, vf, _ = librosa.pyin(y, fmin=70, fmax=300, sr=sr); f0 = f0[vf & ~np.isnan(f0)]
        segs, info = wm.transcribe(y, language="es"); hyp = " ".join(s.text for s in segs)
        a = [norm(w) for w in TXT.split()]; b = [norm(w) for w in hyp.split()]
        m = difflib.SequenceMatcher(a=a, b=b).ratio()
        res[k] = {"dur": round(dur, 2), "wpm": round(len(a) / dur * 60), "f0_med": round(float(np.median(f0)), 1),
                  "range_st": round(float(12 * np.log2(np.percentile(f0, 95) / np.percentile(f0, 5))), 1), "word_match": round(m, 3), "hyp": hyp.strip()}
        print(k, {x: res[k][x] for x in ("dur", "wpm", "f0_med", "range_st", "word_match")}, flush=True)
json.dump(res, open(f"{D}/results.json", "w"), ensure_ascii=False, indent=1)
