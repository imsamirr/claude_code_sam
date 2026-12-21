"""Step 3 (spanish-ads): test candidate voices on the first two Spanish sentences of an ad and measure them.
    python voicetest.py <k> <voice_id:name> [...]   -> <k>/build/voicetest/<name>.mp3 + voicetest.json
Measures (I cannot listen): whisper-small transcription vs the script (word match %), whisper Spanish language probability,
words per minute at speed 1.0, median pitch (F0) and pitch spread vs the original English voice stem, and loudness."""
import json, os, re, sys, difflib, subprocess, unicodedata
import numpy as np, requests, librosa
from faster_whisper import WhisperModel
k = sys.argv[1]; es = json.load(open(f"{k}/build/es.json"))["lines"]
sents = json.load(open(f"{k}/build/sentences.json"))
TAG = os.environ.get("VO_TAG", "")
text = " ".join(es[s["id"]] for s in sents[:2])
say = text.replace("1,200", "Mil doscientas").replace("a las 5", "a las cinco").replace("500,000", "quinientas mil")
norm = lambda x: re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFD", x.lower()).encode("ascii", "ignore").decode()).split()
def f0(path, t0=None, t1=None):
    y, sr = librosa.load(path, sr=16000, mono=True, offset=t0 or 0, duration=(t1 - t0) if t1 else None)
    f, v, _ = librosa.pyin(y, fmin=60, fmax=400, sr=sr)
    f = f[v & ~np.isnan(f)]
    return round(float(np.median(f)), 1), round(float(np.std(12 * np.log2(f / np.median(f)))), 2)
os.makedirs(f"{k}/build/voicetest", exist_ok=True)
ref = f0(f"{k}/build/stems/vocals.wav" if os.path.exists(f"{k}/build/stems/vocals.wav") else f"{k}/build/stems/orig.wav", sents[0]["s"], sents[1]["e"])
wm = WhisperModel("small", device="cpu", compute_type="int8")
res = {"text": text, "original_f0_median_hz_and_spread_semitones": ref, "voices": {}}
for arg in sys.argv[2:]:
    vid, name = arg.split(":"); mp3 = f"{k}/build/voicetest/{name}.mp3"
    if not os.path.exists(mp3):
        r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                          json={"text": (TAG + " " if TAG else "") + say, "model_id": "eleven_v3", "language_code": "es", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "speed": 1.0}}, timeout=300)
        if r.status_code != 200: res["voices"][name] = {"error": f"{r.status_code} {r.text[:200]}"}; print(name, r.status_code, r.text[:200]); continue
        open(mp3, "wb").write(r.content)
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", mp3, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, np.float32)
    segs, info = wm.transcribe(a, language=None, word_timestamps=True)
    segs = list(segs); heard = " ".join(s.text.strip() for s in segs)
    ws = [w for s in segs for w in s.words]; dur = (ws[-1].end - ws[0].start) if ws else len(a) / 16000
    match = difflib.SequenceMatcher(None, norm(text), norm(heard)).ratio()
    pitch = f0(mp3)
    res["voices"][name] = {"id": vid, "lang": info.language, "lang_prob": round(info.language_probability, 3), "word_match": round(match, 3),
                           "wpm": round(len(norm(text)) / dur * 60), "f0": pitch, "heard": heard}
    print(name, res["voices"][name], flush=True)
json.dump(res, open(f"{k}/build/voicetest/voicetest.json", "w"), ensure_ascii=False, indent=1)
