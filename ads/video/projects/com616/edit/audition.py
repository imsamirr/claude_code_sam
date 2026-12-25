"""Voice audition (not delivered audio): 4 ElevenLabs eleven_v3 male voices on one test passage, measured like voice_gate.py.
    python edit/audition.py"""
import os, json, subprocess, requests, numpy as np, librosa, warnings
warnings.filterwarnings("ignore")
VOICES = {"Bill": "pqHfZKP75CVOlQylNhV4", "Brian": "nPczCjzI2devNBz1zQrb", "Chris": "iP95p4xoKVk53GoZ742B", "Eric": "cjVigY5qzO86Huf0OWal", "Roger": "CwhRBWXzGAHq8TQ4Fs17"}
TEXT = open("edit/audition.txt").read().strip()
from faster_whisper import WhisperModel
wm = WhisperModel("small.en", device="cpu", compute_type="int8"); res = {}
for n, v in VOICES.items():
    mp3 = f"edit/audition/{n}.mp3"
    if not os.path.exists(mp3):
        r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{v}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                          json={"text": TEXT, "model_id": "eleven_v3", "voice_settings": {"stability": 0.3, "similarity_boost": 0.8}}, timeout=600)
        if r.status_code != 200: print(n, r.status_code, r.text[:200]); continue
        open(mp3, "wb").write(r.content)
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", mp3, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    segs, _ = wm.transcribe(y, word_timestamps=True, language="en"); ws = [w for s in segs for w in s.words]
    f0, vv, _ = librosa.pyin(y, fmin=65, fmax=420, sr=16000, frame_length=1024); f0 = f0[vv]
    gaps = [b.start - a.end for a, b in zip(ws, ws[1:]) if b.start - a.end > 0.12]
    res[n] = dict(f0=round(float(np.median(f0))), range_st=round(float(12 * np.log2(np.percentile(f0, 90) / np.percentile(f0, 10))), 1),
                  wpm=round(60 * len(ws) / (ws[-1].end - ws[0].start)), npause=len(gaps), pause_std=round(float(np.std(gaps)), 3), words=len(ws), want=len(TEXT.split()))
    print(n, res[n], flush=True)
json.dump(res, open("edit/audition/audition.json", "w"), indent=1)
