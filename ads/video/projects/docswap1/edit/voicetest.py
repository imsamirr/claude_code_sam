"""Test female stock voices on the opening lines (eleven_v3, es). python voicetest.py name:id[:tag] ..."""
import json, os, re, sys, difflib, subprocess, unicodedata, numpy as np, requests, librosa
from faster_whisper import WhisperModel
TEXT = "Los Hoka. Tres de diez. Tienen demasiado cojín. Para la hora cuatro, ya sientes que tu pie no puede sostenerte. Los Crocs Classics. Siete punto ocho de diez. Baratos, sí, pero cero soporte de arco."
norm = lambda x: re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFD", x.lower()).encode("ascii", "ignore").decode()).split()
def f0(p):
    y, sr = librosa.load(p, sr=16000); f, v, _ = librosa.pyin(y, fmin=60, fmax=450, sr=sr); f = f[v & ~np.isnan(f)]
    return round(float(np.median(f)), 1), round(float(np.std(12 * np.log2(f / np.median(f)))), 2)
wm = WhisperModel("small", device="cpu", compute_type="int8"); res = json.load(open("res.json")) if os.path.exists("res.json") else {}
for a in sys.argv[1:]:
    name, vid, *tag = a.split(":"); txt = (f"[{tag[0]}] " if tag else "") + TEXT; mp3 = f"{name}.mp3"
    if not os.path.exists(mp3):
        r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
            json={"text": txt, "model_id": "eleven_v3", "language_code": "es", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "speed": float(os.environ.get("SPD","1.0"))}}, timeout=300)
        if r.status_code != 200: print(name, r.status_code, r.text[:200]); continue
        open(mp3, "wb").write(r.content)
    au = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", mp3, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, np.float32)
    segs, info = wm.transcribe(au, language=None, word_timestamps=True); segs = list(segs); heard = " ".join(s.text.strip() for s in segs)
    ws = [w for s in segs for w in s.words]; dur = ws[-1].end - ws[0].start
    res[name] = {"id": vid, "tag": tag, "lang": info.language, "p": round(info.language_probability, 3), "match": round(difflib.SequenceMatcher(None, norm(TEXT), norm(heard)).ratio(), 3),
                 "wpm": round(len(norm(TEXT)) / dur * 60), "f0": f0(mp3), "heard": heard}
    print(name, {k: v for k, v in res[name].items() if k != "id"}, flush=True)
json.dump(res, open("res.json", "w"), ensure_ascii=False, indent=1)
