"""Spanish VO (ElevenLabs eleven_v3, language_code es), one continuous take per section, whisper-aligned to script words.
    python edit/make_vo_es.py [take ...]   -> build/vo/<take>.wav (48k mono) + .json {rows: {row: [{w,s,e}]}, dur}"""
import json, os, re, sys, difflib, subprocess, unicodedata
import numpy as np, requests
sys.path.insert(0, os.path.dirname(__file__)); from rows import ROWS, HOOKS, TAKES
VOICE = os.environ.get("VO_VOICE", "CwhRBWXzGAHq8TQ4Fs17")   # Roger (male, like the original's presenter); cleanest Spanish of 4 tested (build/voicetest)
SPEED = float(os.environ.get("VO_SPEED", "1.2"))             # English original runs 174 wpm; Spanish at 1.0 came out at 125 wpm
TEXT = {r[0]: r[2] for r in ROWS}; TEXT.update(HOOKS)
NUM = {"$130": "ciento treinta dólares", "$180": "ciento ochenta dólares", "$165": "ciento sesenta y cinco dólares", "$140": "ciento cuarenta dólares", "$90": "noventa dólares", "$60": "sesenta dólares",
       "40 %": "cuarenta por ciento", "45 minutos": "cuarenta y cinco minutos", "22.000": "veintidós mil", "30 días": "treinta días", "ComfortWear": "Comfort Wear", "Skechers": "Sketchers", "Hoka": "Joka"}
def say(t):
    for a, b in NUM.items(): t = t.replace(a, b)
    return t
norm = lambda x: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", x.lower()).encode("ascii", "ignore").decode())
os.makedirs("build/vo", exist_ok=True)
from faster_whisper import WhisperModel
wm = WhisperModel("small", device="cpu", compute_type="int8")
for take in sys.argv[1:] or list(TAKES):
    rows = TAKES[take]; mp3, wav = f"build/vo/{take}.mp3", f"build/vo/{take}.wav"
    if not os.path.exists(mp3):
        r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                          json={"text": "\n\n".join(say(TEXT[k]) for k in rows), "model_id": "eleven_v3", "language_code": "es", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "speed": SPEED}}, timeout=600)
        if r.status_code != 200: raise SystemExit(f"{r.status_code} {r.text[:300]}")
        open(mp3, "wb").write(r.content)
    subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", mp3, "-af", "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,aresample=48000", "-ac", "1", wav])
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", wav, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, np.float32); dur = len(a) / 16000
    segs, _ = wm.transcribe(a, word_timestamps=True, language="es")
    ww = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    spoken = [(k, w) for k in rows for w in say(TEXT[k]).split()]; times = [None] * len(spoken)
    sm = difflib.SequenceMatcher(a=[norm(w) for _, w in spoken], b=[norm(w[0]) for w in ww], autojunk=False)
    for b in sm.get_matching_blocks():
        for i in range(b.size): times[b.a + i] = ww[b.b + i][1:]
    miss = sum(t is None for t in times)
    # unmatched runs (numbers come back as digits): spread evenly between the neighbours
    i = 0
    while i < len(times):
        if times[i] is None:
            j = i
            while j < len(times) and times[j] is None: j += 1
            p = times[i - 1][1] if i else 0.0; n = times[j][0] if j < len(times) else dur
            for q in range(i, j): times[q] = (p + (n - p) * (q - i) / (j - i), p + (n - p) * (q - i + 1) / (j - i))
            i = j
        else: i += 1
    out = {k: [] for k in rows}
    for (k, w), (s, e) in zip(spoken, times): out[k].append({"w": w, "s": round(s, 3), "e": round(e, 3)})
    gaps = [(spoken[i][1], round(times[i + 1][0] - times[i][1], 2)) for i in range(len(spoken) - 1) if times[i + 1][0] - times[i][1] > 0.55 and not re.search(r"[.,?!:;]$", spoken[i][1])]
    heard = " ".join(w[0] for w in ww)
    json.dump({"take": take, "dur": round(dur, 3), "rows": out, "unaligned": miss, "midsentence_gaps": gaps, "heard": heard}, open(f"build/vo/{take}.json", "w"), ensure_ascii=False)
    print(take, f"{dur:.1f}s", round(len(spoken) / dur * 60), "wpm unaligned", miss, "gaps", gaps, flush=True)
