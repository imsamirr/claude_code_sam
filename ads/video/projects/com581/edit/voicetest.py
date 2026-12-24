"""Voice gate (spanish-ads step 3). Original speaker: Dr. Brown in COM494 H3 (ElevenLabs "Eric", English; Demucs vocals stem).
Stock ElevenLabs male voices, eleven_v3, language es, Mexican accent tag, on the first two body sentences. Measures median pitch,
10th percentile, range, spectral centroid, wpm and Whisper medium word match. python edit/voicetest.py -> edit/voicetest/results.json"""
import os, json, re, difflib, requests, numpy as np, librosa
from faster_whisper import WhisperModel
D = os.path.dirname(os.path.abspath(__file__)) + "/voicetest"
DOC = "No vas a salir a trotar. Vas a estar atrapada en filas de dos horas sobre concreto por doce horas seguidas. Probamos los tenis más populares que la gente empaca para ver cuáles aguantan de verdad. Gracias por los zapatos."
M = {"Eric": "cjVigY5qzO86Huf0OWal", "Brian": "nPczCjzI2devNBz1zQrb", "George": "JBFqnCBsd6RMkjVDRZzb", "Chris": "iP95p4xoKVk53GoZ742B", "Roger": "CwhRBWXzGAHq8TQ4Fs17",
     "Will": "bIHbv24MWmeRgasZH58o", "Daniel": "onwK4e9ZLuTAKqWW03F9", "Bill": "pqHfZKP75CvOlQylNhV4", "Liam": "TX3LPaxmHKxFdv7VOQHJ", "Callum": "N2lVS1w4EtoT3dr4eOWO"}
TAG = {"mx": "[natural Mexican Spanish accent] ", "la": "[neutral Latin American Spanish accent] "}
def tts(vid, text, out, seed=581):
    if os.path.exists(out): return True
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                      json={"text": text, "model_id": "eleven_v3", "language_code": "es", "seed": seed, "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}, timeout=300)
    if r.status_code != 200: print(out.split("/")[-1], r.status_code, r.text[:160]); return False
    open(out, "wb").write(r.content); return True
def measure(y, sr):
    f0, vf, _ = librosa.pyin(y, fmin=65, fmax=300, sr=sr); ok = vf & ~np.isnan(f0); f = f0[ok]
    S = np.abs(librosa.stft(y, n_fft=2048, hop_length=512)); cen = librosa.feature.spectral_centroid(S=S, sr=sr)[0]
    n = min(len(cen), len(ok)); cen = cen[:n][ok[:n]]
    return dict(f0_med=round(float(np.median(f)), 1), f0_p10=round(float(np.percentile(f, 10)), 1), range_st=round(float(12 * np.log2(np.percentile(f, 95) / np.percentile(f, 5))), 1), centroid=round(float(np.median(cen))))
if __name__ == "__main__":
    res = {}
    y, sr = librosa.load("build/demucs/htdemucs/ref/vocals.wav", sr=16000, offset=4.0, duration=60)
    res["ORIG_DrBrown"] = measure(y, sr); print("ORIG", res["ORIG_DrBrown"], flush=True)
    wm = WhisperModel("medium", device="cpu", compute_type="int8"); norm = lambda x: re.sub(r"[^a-z0-9áéíóúñü]", "", x.lower())
    for vn, vid in M.items():
        for tn, tag in TAG.items():
            k = f"{vn}_{tn}"; mp3 = f"{D}/{k}.mp3"
            if not tts(vid, tag + DOC, mp3): continue
            y, sr = librosa.load(mp3, sr=16000); y, _ = librosa.effects.trim(y, top_db=40); dur = len(y) / sr
            segs, info = wm.transcribe(y, language="es"); hyp = " ".join(s.text for s in segs)
            a = [norm(w) for w in DOC.split()]; b = [norm(w) for w in hyp.split()]
            res[k] = dict(measure(y, sr), dur=round(dur, 2), wpm=round(len(a) / dur * 60), word_match=round(difflib.SequenceMatcher(a=a, b=b).ratio(), 3), hyp=hyp.strip())
            print(k, {x: v for x, v in res[k].items() if x != "hyp"}, res[k]["hyp"][:60], flush=True)
            json.dump(res, open(f"{D}/results.json", "w"), ensure_ascii=False, indent=1)
