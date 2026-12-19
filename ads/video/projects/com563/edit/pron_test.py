"""Pronunciation test (round 1): spellings for Hokas (want HOH-kah: a voiceless h/j onset, not a voiced 'y') and Comfortwear (one word).
Onset voicing: fraction of voiced frames (pyin) in the first 70 ms of the word; /x/ or /h/ ~0, /y/ ~1. -> edit/vo_v2/pron/results.json"""
import os, json, requests, numpy as np, librosa
from faster_whisper import WhisperModel
D = "edit/vo_v2/pron"; V = "cjVigY5qzO86Huf0OWal"; m = WhisperModel("medium", device="cpu", compute_type="int8"); res = {}
T = {"hoka": "Luego probamos los {}, alrededor de ciento sesenta y cinco dólares.", "cw": "Luego probamos {}, y la diferencia fue total."}
C = {"hoka": ["Hokas", "Jokas", "Jóhkas", "Jou-kas", "Hóukas"], "cw": ["Comfortwear", "Cómfortwear", "Comfortuer", "Comfort-wear"]}
for k, vs in C.items():
    for v in vs:
        f = f"{D}/{k}_{v}.mp3"
        if not os.path.exists(f):
            r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{V}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                json={"text": "[Mexican Spanish accent] " + T[k].format(v), "model_id": "eleven_v3", "language_code": "es", "seed": 31, "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}, timeout=300)
            r.raise_for_status(); open(f, "wb").write(r.content)
        y, sr = librosa.load(f, sr=16000)
        segs, _ = m.transcribe(y, language="es", word_timestamps=True); ws = [w for s in segs for w in s.words]
        txt = " ".join(w.word.strip() for w in ws); out = {"text": txt}
        if k == "hoka":
            w = ws[3] if len(ws) > 3 else None
            if w:
                seg = y[int(w.start * sr): int((w.start + 0.07) * sr) + 1024]
                f0, vf, _ = librosa.pyin(seg, fmin=70, fmax=300, sr=sr, frame_length=512, hop_length=80)
                out.update(word=w.word, voiced_onset=round(float(np.mean(vf[:6])), 2))
        else:
            out["gaps"] = [round(b.start - a.end, 2) for a, b in zip(ws, ws[1:])][1:4]
        res[f"{k}:{v}"] = out; print(k, v, out, flush=True)
json.dump(res, open(f"{D}/results.json", "w"), ensure_ascii=False, indent=1)
