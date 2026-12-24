"""Voice gate (spanish-ads step 3): stock ElevenLabs female voices, eleven_v3, language es, Mexican accent tag, on the first two
sentences; median pitch, p10, range, spectral centroid, wpm and Whisper-medium word match beside COM472's own speaker (vocals stem).
python edit/voicetest.py tts | measure -> gen/voicetest/results.json"""
import os, sys, json, re, difflib, requests, numpy as np
D = "gen/voicetest"
DOC = "Si eres una mujer de talla grande, esto es para ti. Probamos tenis reales en cuerpos reales, no en corredoras."
F = {"Laura": "FGY2WhTYpPnrIDTdsKH5", "Jessica": "cgSgspJ2msm6clMCkdW9", "Serena": "pMsXgVXv3BLzUgSXRplE", "Rachel": "21m00Tcm4TlvDq8ikWAM",
     "Charlotte": "XB0fDUnXU5powFXDhCwa", "Lily": "pFZP5JQG7iQjIQuC4Bku", "River": "SAz9YHcvj6GT2YYXdXww", "Glinda": "z9fAnlkpzviPz146aGWa",
     "Grace": "oWAxZDx7w5VEj9dCyTzz", "Dorothy": "ThT5KcBeYPX3keUQqHPh", "Sarah": "EXAVITQu4vr4xnSDxMaL", "Matilda": "XrExE9yKIg1WjnnlVkGX", "Alice": "Xb7hH8MSUJpSbSDYk0k2"}
TAG = "[warm, natural Mexican Spanish accent] "
def tts(vid, text, out, seed=579):
    if os.path.exists(out): return True
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                      json={"text": text, "model_id": "eleven_v3", "language_code": "es", "seed": seed, "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}, timeout=300)
    if r.status_code != 200: print(out.split("/")[-1], r.status_code, r.text[:160]); return False
    open(out, "wb").write(r.content); return True
def measure(y, sr):
    import librosa
    f0, vf, _ = librosa.pyin(y, fmin=110, fmax=400, sr=sr); ok = vf & ~np.isnan(f0); f = f0[ok]
    S = np.abs(librosa.stft(y, n_fft=2048, hop_length=512)); cen = librosa.feature.spectral_centroid(S=S, sr=sr)[0]
    n = min(len(cen), len(ok)); cen = cen[:n][ok[:n]]
    return dict(f0_med=round(float(np.median(f)), 1), f0_p10=round(float(np.percentile(f, 10)), 1), range_st=round(float(12 * np.log2(np.percentile(f, 95) / np.percentile(f, 5))), 1), centroid=round(float(np.median(cen))))
if sys.argv[1] == "tts":
    for vn, vid in F.items(): print(vn, tts(vid, TAG + DOC, f"{D}/{vn}.mp3"))
else:
    import librosa
    from faster_whisper import WhisperModel
    res = {}
    for nm, off, dur in (("orig_all", 0, 122), ("orig_hook", 0, 5.4), ("orig_body", 5.4, 60)):
        y, sr = librosa.load("build/demucs/htdemucs/com472/vocals.wav", sr=16000, offset=off, duration=dur); res[nm] = measure(y, sr); print(nm, res[nm], flush=True)
    wm = WhisperModel("medium", device="cpu", compute_type="int8"); norm = lambda x: re.sub(r"[^a-z0-9áéíóúñü]", "", x.lower())
    for vn in F:
        mp3 = f"{D}/{vn}.mp3"
        if not os.path.exists(mp3): continue
        y, sr = librosa.load(mp3, sr=16000); y, _ = librosa.effects.trim(y, top_db=40); dur = len(y) / sr
        segs, info = wm.transcribe(y, language="es"); hyp = " ".join(s.text for s in segs)
        a = [norm(w) for w in DOC.split()]; b = [norm(w) for w in hyp.split()]
        res[vn] = dict(measure(y, sr), dur=round(dur, 2), wpm=round(len(a) / dur * 60), word_match=round(difflib.SequenceMatcher(a=a, b=b).ratio(), 3), hyp=hyp.strip())
        print(vn, {x: v for x, v in res[vn].items() if x != "hyp"}, res[vn]["hyp"][:80], flush=True)
    json.dump(res, open(f"{D}/results.json", "w"), ensure_ascii=False, indent=1)
