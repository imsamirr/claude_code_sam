"""Voice test (spanish-ads step 3). Female stock ElevenLabs voices for the doctor (first two Spanish body sentences) and male voices
for the brand names, eleven_v3, language es, with and without a Latin American accent tag. Measures pitch, range, wpm, Whisper medium match.
python edit/voicetest.py -> edit/voicetest/results.json"""
import os, json, re, difflib, requests, numpy as np, librosa
from faster_whisper import WhisperModel
D = os.path.dirname(os.path.abspath(__file__)) + "/voicetest"
DOC = "Dos de diez. Sin soporte de arco. Te va a doler el talón en una semana. Tres de diez. La amortiguación es tan alta que altera tu equilibrio y sobrecarga directo tus rodillas."
MALE = "Skechers GoWalk. Hóhka Bondi. New Balance. Brooks. Vionic. OrthoFeet."
F = {"Laura": "FGY2WhTYpPnrIDTdsKH5", "Sarah": "EXAVITQu4vr4xnSDxMaL", "Matilda": "XrExE9yKIg1WjnnlVkGX", "Jessica": "cgSgspJ2msm6clMCkdW9", "Alice": "Xb7hH8MSUJpSbSDYk0k2"}
M = {"Eric": "cjVigY5qzO86Huf0OWal", "Chris": "iP95p4xoKVk53GoZ742B", "George": "JBFqnCBsd6RMkjVDRZzb"}
TAG = {"plain": "", "mx": "[warm, natural Mexican Spanish accent] "}
def tts(vid, text, out, seed=578):
    if os.path.exists(out): return
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                      json={"text": text, "model_id": "eleven_v3", "language_code": "es", "seed": seed, "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}, timeout=300)
    r.raise_for_status(); open(out, "wb").write(r.content)
if __name__ == "__main__":
    wm = WhisperModel("medium", device="cpu", compute_type="int8"); norm = lambda x: re.sub(r"[^a-z0-9áéíóúñü]", "", x.lower())
    res = {}
    for group, voices, txt, lo, hi in (("doc", F, DOC, 120, 400), ("male", M, MALE, 70, 260)):
        for vn, vid in voices.items():
            for tn, tag in TAG.items():
                k = f"{group}_{vn}_{tn}"; mp3 = f"{D}/{k}.mp3"
                try: tts(vid, tag + txt, mp3)
                except Exception as e: print(k, e); continue
                y, sr = librosa.load(mp3, sr=16000); y, _ = librosa.effects.trim(y, top_db=40); dur = len(y) / sr
                f0, vf, _ = librosa.pyin(y, fmin=lo, fmax=hi, sr=sr); f0 = f0[vf & ~np.isnan(f0)]
                segs, info = wm.transcribe(y, language="es"); hyp = " ".join(s.text for s in segs)
                a = [norm(w) for w in txt.split()]; b = [norm(w) for w in hyp.split()]
                res[k] = {"dur": round(dur, 2), "wpm": round(len(a) / dur * 60), "f0_med": round(float(np.median(f0)), 1),
                          "range_st": round(float(12 * np.log2(np.percentile(f0, 95) / np.percentile(f0, 5))), 1),
                          "word_match": round(difflib.SequenceMatcher(a=a, b=b).ratio(), 3), "hyp": hyp.strip()}
                print(k, {x: res[k][x] for x in ("dur", "wpm", "f0_med", "range_st", "word_match")}, res[k]["hyp"][:90], flush=True)
    json.dump(res, open(f"{D}/results.json", "w"), ensure_ascii=False, indent=1)
