"""COM563 v2 (round 1) Spanish VO: Mica's shortened body (edit/es_script_v2.json). Hokas spelled \"Hóhkas\" (HOH-kah), Comfortwear one word.
From v1:: ElevenLabs eleven_v3, language es, voice Eric (the same stock voice as COM483's English doctor) with a
"[Mexican Spanish accent]" tag (Latin American, never Spain; edit/voice.md). Same takes as COM483: body A = P1-P5, B = P6-P8,
C = P9-P10, one take per hook. Pauses capped, then a light tempo lift (TEMPO) toward the original's pace.
    python edit/make_vo_es.py [take ...]      (run from the project folder)
Out: edit/vo_es/<take>_final.wav (48k mono) + <take>_final.json {"sections": {sec: [{w,s,e}]}, "dur"} (word times from Whisper)."""
import json, os, re, difflib, subprocess, sys
import numpy as np, requests, soundfile as sf
from faster_whisper import WhisperModel
E = os.path.dirname(os.path.abspath(__file__)); O = f"{E}/vo_v2"; os.makedirs(O, exist_ok=True)
VOICE = os.environ.get("VO_VOICE", "cjVigY5qzO86Huf0OWal")      # Eric
TAG = "[Mexican Spanish accent] "
TEMPO = float(os.environ.get("VO_TEMPO", "1.06")); MAXGAP = 0.6
REP = [("$150", "ciento cincuenta dólares"), ("$165", "ciento sesenta y cinco dólares"), ("$80", "ochenta dólares"),
       ("60 a 90", "sesenta a noventa"), ("8:00 AM", "ocho de la mañana"), ("24,000", "veinticuatro mil"), ("20,000", "veinte mil"), ("60%", "sesenta por ciento"),
       ("30 días", "treinta días"), ("HSA y FSA", "H.S.A. y F.S.A."), ("8:00 AM", "ocho de la mañana"), ("Hokas", "Hóhkas")]
S = json.load(open(f"{E}/es_script_v2.json"))
TAKES = {"bodyA": ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8"], "bodyB": ["P9", "P10", "P11", "P12", "P13"], "bodyC": ["P14", "P15"], "H1": ["H1"], "H2": ["H2"], "H3": ["H3"]}
norm = lambda x: re.sub(r"[^a-z0-9áéíóúñü]", "", x.lower())
def say(t):
    for a, b in REP: t = t.replace(a, b)
    return t
def spoken(w):                    # the script word as the transcript will spell it (numbers spoken as words)
    return [norm(x) for x in say(w).split()] or [norm(w)]
wm = None
def tts(text, out):
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                      json={"text": TAG + text, "model_id": "eleven_v3", "language_code": "es", "seed": int(os.environ.get("VO_SEED", "11")),
                            "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}, timeout=900)
    if r.status_code != 200: raise SystemExit(f"{r.status_code} {r.text[:300]}")
    open(out, "wb").write(r.content)
def align(wav, secs):
    global wm
    wm = wm or WhisperModel("small", device="cpu", compute_type="int8")
    a, sr = sf.read(wav); a16 = subprocess.run(["ffmpeg", "-v", "quiet", "-i", wav, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
    y = np.frombuffer(a16, np.int16).astype(np.float32) / 32768; dur = len(y) / 16000
    segs, _ = wm.transcribe(y, word_timestamps=True, language="es", initial_prompt="Comfortwear, Hokas, Skechers, Crocs, On Clouds, Disney, podólogo.")
    ww = [(norm(w.word), w.start, w.end) for s in segs for w in s.words]; ww = [w for w in ww if w[0]]
    words = [(sec, w) for sec in secs for w in S[sec].split()]
    toks, owner = [], []                                   # expand each script word into its spoken tokens
    for i, (_, w) in enumerate(words):
        for t in spoken(w): toks.append(t); owner.append(i)
    sm = difflib.SequenceMatcher(a=toks, b=[w[0] for w in ww], autojunk=False); tt = [None] * len(toks)
    for b in sm.get_matching_blocks():
        for i in range(b.size): tt[b.a + i] = ww[b.b + i][1:]
    times = [None] * len(words)
    for k, t in enumerate(tt):
        if t is None: continue
        i = owner[k]; times[i] = (min(times[i][0], t[0]), max(times[i][1], t[1])) if times[i] else t
    miss = sum(t is None for t in times)
    for i in range(len(words)):
        if times[i] is None:
            p = next((times[j][1] for j in range(i - 1, -1, -1) if times[j]), 0.0)
            n = next((times[j][0] for j in range(i + 1, len(words)) if times[j]), dur)
            times[i] = (p, p + max(0.1, (n - p) / 2))
    out = {s: [] for s in secs}
    for (sec, w), (s, e) in zip(words, times): out[sec].append({"w": w, "s": round(s, 3), "e": round(e, 3)})
    return out, dur, miss, " ".join(w[0] for w in ww)
def tighten(raw, secs, dst):
    """cap silences between words at MAXGAP (cut true silence only, 20 ms fades), then atempo; re-align on the result"""
    out, dur, miss, _ = align(raw, secs); a, sr = sf.read(raw)
    ws = [w for s in secs for w in out[s]]; keep, last = [], 0
    for i in range(len(ws) - 1):
        g0, g1 = ws[i]["e"] + 0.05, ws[i + 1]["s"] - 0.05
        if g1 - g0 > MAXGAP: keep.append((last, g0 + MAXGAP / 2)); last = g1 - MAXGAP / 2
    keep.append((last, len(a) / sr)); f = int(0.02 * sr); parts = []
    for s, e in keep:
        seg = a[int(s * sr):int(e * sr)].copy()
        if len(seg) > 2 * f: seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        parts.append(seg)
    tmp = dst.replace(".wav", "_cut.wav"); sf.write(tmp, np.concatenate(parts), sr)
    subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", tmp, "-af", f"atempo={TEMPO}", "-ar", "48000", "-ac", "1", dst], check=True)
    return align(dst, secs)
for take in sys.argv[1:] or list(TAKES):
    secs = TAKES[take]; mp3, raw, fin = f"{O}/{take}.mp3", f"{O}/{take}_raw.wav", f"{O}/{take}_final.wav"
    if not os.path.exists(mp3): tts("\n\n".join(say(S[s]) for s in secs), mp3)
    subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", mp3, "-af", "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,aresample=48000", "-ac", "1", raw], check=True)
    out, dur, miss, hyp = tighten(raw, secs, fin)
    nw = sum(len(S[s].split()) for s in secs)
    json.dump({"take": take, "dur": round(dur, 3), "sections": out, "unaligned": miss, "tempo": TEMPO, "transcript": hyp}, open(f"{O}/{take}_final.json", "w"), ensure_ascii=False)
    print(take, f"{dur:.1f}s", round(nw / dur * 60), "wpm", "unaligned", miss, flush=True)
