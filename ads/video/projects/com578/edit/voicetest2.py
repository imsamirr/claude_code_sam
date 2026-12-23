"""Voice gate, revision 2 (Mica, 2026-12-22: "can we make the podiatrist's voice a little deeper in all the variations? right now she
sounds too young"). Stock ElevenLabs female voices that sit lower / older than Laura, eleven_v3, language es, Latin American accent tag;
same two body sentences as voicetest.py. Measures median pitch, pitch range, spectral centroid of voiced frames (a brighter voice reads
younger), wpm and Whisper medium word match, beside COM55's own doctor (vocals stem 3.8-43 s) and v1.3's Laura.
python edit/voicetest2.py -> edit/voicetest/results2.json"""
import os, json, re, difflib, requests, numpy as np, librosa
from faster_whisper import WhisperModel
D = os.path.dirname(os.path.abspath(__file__)) + "/voicetest"
DOC = "Dos de diez. Sin soporte de arco. Te va a doler el talón en una semana. Tres de diez. La amortiguación es tan alta que altera tu equilibrio y sobrecarga directo tus rodillas."
F = {"Laura": "FGY2WhTYpPnrIDTdsKH5", "Jessica": "cgSgspJ2msm6clMCkdW9", "Serena": "pMsXgVXv3BLzUgSXRplE", "Rachel": "21m00Tcm4TlvDq8ikWAM",
     "Charlotte": "XB0fDUnXU5powFXDhCwa", "Lily": "pFZP5JQG7iQjIQuC4Bku", "River": "SAz9YHcvj6GT2YYXdXww", "Glinda": "z9fAnlkpzviPz146aGWa",
     "Grace": "oWAxZDx7w5VEj9dCyTzz", "Dorothy": "ThT5KcBeYPX3keUQqHPh"}
TAG = {"mx": "[warm, natural Mexican Spanish accent] ", "deep": "[mature woman in her fifties, deeper calm voice, natural Mexican Spanish accent] "}
def tts(vid, text, out, seed=578):
    if os.path.exists(out): return True
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                      json={"text": text, "model_id": "eleven_v3", "language_code": "es", "seed": seed, "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}, timeout=300)
    if r.status_code != 200: print(out.split("/")[-1], r.status_code, r.text[:160]); return False
    open(out, "wb").write(r.content); return True
def measure(y, sr):
    f0, vf, _ = librosa.pyin(y, fmin=110, fmax=400, sr=sr); ok = vf & ~np.isnan(f0); f = f0[ok]
    S = np.abs(librosa.stft(y, n_fft=2048, hop_length=512)); cen = librosa.feature.spectral_centroid(S=S, sr=sr)[0]
    n = min(len(cen), len(ok)); cen = cen[:n][ok[:n]]
    return dict(f0_med=round(float(np.median(f)), 1), f0_p10=round(float(np.percentile(f, 10)), 1), range_st=round(float(12 * np.log2(np.percentile(f, 95) / np.percentile(f, 5))), 1), centroid=round(float(np.median(cen))))
if __name__ == "__main__":
    res = {}
    y, sr = librosa.load("build/demucs/htdemucs/com55/vocals.wav", sr=16000, offset=3.8, duration=39.2)
    res["COM55_doctor"] = measure(y, sr); print("COM55_doctor", res["COM55_doctor"], flush=True)
    wm = WhisperModel("medium", device="cpu", compute_type="int8"); norm = lambda x: re.sub(r"[^a-z0-9áéíóúñü]", "", x.lower())
    for vn, vid in F.items():
        for tn, tag in TAG.items():
            k = f"doc_{vn}_{tn}"; mp3 = f"{D}/{k}.mp3"
            if not tts(vid, tag + DOC, mp3): continue
            y, sr = librosa.load(mp3, sr=16000); y, _ = librosa.effects.trim(y, top_db=40); dur = len(y) / sr
            segs, info = wm.transcribe(y, language="es"); hyp = " ".join(s.text for s in segs)
            a = [norm(w) for w in DOC.split()]; b = [norm(w) for w in hyp.split()]
            res[k] = dict(measure(y, sr), dur=round(dur, 2), wpm=round(len(a) / dur * 60), word_match=round(difflib.SequenceMatcher(a=a, b=b).ratio(), 3), hyp=hyp.strip())
            print(k, {x: v for x, v in res[k].items() if x != "hyp"}, res[k]["hyp"][:70], flush=True)
            json.dump(res, open(f"{D}/results2.json", "w"), ensure_ascii=False, indent=1)
