"""COM572 new VO lines (every word StefanBrain's, sb/r1_answer.md + sb/r2_answer.md): ElevenLabs eleven_v3, voice Eric
(cjVigY5qzO86Huf0OWal = COM483's doctor voice), speed 1.0.  python edit/vo572.py <take> [<take>...] [--n 2]
Out: vo/<take>_<k>.wav (48k mono, trimmed) + vo/<take>_<k>.json (whisper words, wpm, median pitch)."""
import json, os, re, subprocess, sys, difflib
import numpy as np, requests, soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/..")
VOICE = "cjVigY5qzO86Huf0OWal"
LINES = json.load(open("edit/vo_lines.json"))
REP = [("ComfortWear's", "Comfort Wear's"), ("ComfortWear", "Comfort Wear"), ("$140", "a hundred and forty dollars"), ("$120", "a hundred and twenty dollars"),
       ("75-minute", "seventy-five minute"), ("8:00 AM", "eight A.M."), ("20,000", "twenty thousand"), ("24,000-step", "twenty-four thousand step"),
       ("60%", "sixty percent"), ("12 hours", "twelve hours"), ("STOP", "stop"), ("HSA and FSA", "H.S.A. and F.S.A.")]
def say(t):
    for a, b in REP: t = t.replace(a, b)
    return t
def pitch(a, sr):
    import librosa
    f0, v, _ = librosa.pyin(a[: sr * 20], fmin=70, fmax=300, sr=sr, frame_length=2048)
    f0 = f0[~np.isnan(f0)]; return float(np.median(f0)) if len(f0) else 0.0
args = [a for a in sys.argv[1:] if not a.startswith("--")]; N = int(sys.argv[sys.argv.index("--n") + 1]) if "--n" in sys.argv else 2
args = [a for a in args if not a.isdigit()]
from faster_whisper import WhisperModel
wm = WhisperModel("small.en", device="cpu", compute_type="int8")
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
for take in args:
    text = LINES[take]
    for k in range(1, N + 1):
        mp3, wav = f"vo/{take}_{k}.mp3", f"vo/{take}_{k}.wav"
        if not os.path.exists(mp3):
            r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                              json={"text": say(text), "model_id": "eleven_v3", "voice_settings": {"stability": 0.0, "similarity_boost": 0.8, "speed": 1.0}}, timeout=600)
            if r.status_code != 200: raise SystemExit(f"{r.status_code} {r.text[:300]}")
            open(mp3, "wb").write(r.content)
        subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", mp3, "-af", "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,aresample=48000", "-ac", "1", wav])
        a, sr = sf.read(wav); dur = len(a) / sr
        a16 = subprocess.run(["ffmpeg", "-v", "quiet", "-i", wav, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
        a16 = np.frombuffer(a16, np.int16).astype(np.float32) / 32768
        segs, _ = wm.transcribe(a16, word_timestamps=True, language="en")
        ww = [(w.word.strip(), round(w.start, 3), round(w.end, 3)) for s in segs for w in s.words]
        heard = " ".join(w[0] for w in ww)
        sm = difflib.SequenceMatcher(a=[norm(w) for w in say(text).split()], b=[norm(w[0]) for w in ww], autojunk=False)
        words = text.split(); n = len(words)
        info = {"take": take, "k": k, "dur": round(dur, 2), "wpm": round(n / dur * 60), "match": round(sm.ratio(), 3), "pitch": round(pitch(a, sr), 1), "heard": heard, "words": ww}
        json.dump(info, open(f"vo/{take}_{k}.json", "w"))
        print(take, k, info["dur"], "s", info["wpm"], "wpm match", info["match"], "f0", info["pitch"], flush=True)
