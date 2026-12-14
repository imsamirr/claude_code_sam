"""ElevenLabs speech-to-speech test: first 16 s of the original voice stem -> stock voices; pitch + whisper check."""
import os, sys, requests, librosa, numpy as np
V = dict(brian="nPczCjzI2devNBz1zQrb", adam="pNInz6obpgDQGcFmaJgB", chris="iP95p4xoKVk53GoZ742B", eric="cjVigY5qzO86Huf0OWal", liam="TX3LIUKkmFJYJ5vX25dt", will="bIHbv24MWmeRgasZH58o")
def pitch(p):
    y, sr = librosa.load(p, sr=16000); f0, v, _ = librosa.pyin(y, fmin=70, fmax=500, sr=sr); f = f0[v]
    return round(float(np.median(f))), round(float(np.percentile(f, 10))), round(float(np.percentile(f, 90)))
print("orig", pitch("edit/voicetest/orig16.wav"))
for n in sys.argv[1:]:
    r = requests.post(f"https://api.elevenlabs.io/v1/speech-to-speech/{V[n]}?output_format=mp3_44100_192", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                      files={"audio": open("edit/voicetest/orig16.wav", "rb")}, data={"model_id": "eleven_english_sts_v2", "remove_background_noise": "true",
                      "voice_settings": '{"stability":0.5,"similarity_boost":0.8,"style":0.3}'}, timeout=300)
    if r.status_code != 200: print(n, r.status_code, r.text[:200]); continue
    open(f"edit/voicetest/{n}.mp3", "wb").write(r.content); print(n, pitch(f"edit/voicetest/{n}.mp3"))
