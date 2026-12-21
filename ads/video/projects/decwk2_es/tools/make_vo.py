"""Step 3-4 (spanish-ads): Spanish voiceover, one ElevenLabs eleven_v3 take per sentence (language_code es), trimmed and word-aligned.
    VO_VOICE=<id> VO_SPEED=1.0 python make_vo.py <k> [sentence ids...]
-> <k>/build/vo/<id>.wav (48 kHz mono) + <k>/build/vo/vo.json {id: {dur, words:[{w,s,e}], heard}}
Spoken forms: numbers and brand names are spelled for the voice (SAY); captions keep the written form."""
import json, os, re, sys, difflib, subprocess, unicodedata
import numpy as np, requests
k = sys.argv[1]; only = set(sys.argv[2:])
VOICE = os.environ["VO_VOICE"]; SPEED = float(os.environ.get("VO_SPEED", "1.0")); SEED = int(os.environ.get("VO_SEED", "454"))
es = json.load(open(f"{k}/build/es.json"))["lines"]; sents = json.load(open(f"{k}/build/sentences.json"))
SAY = [(r"\b1,200\b", "mil doscientas"), (r"\$140\b", "ciento cuarenta dólares"), (r"\b500,000\b", "quinientas mil"),
       (r"\b3\.8\b", "tres punto ocho"), (r"\b4\.6\b", "cuatro punto seis"), (r"\b5\.9\b", "cinco punto nueve"), (r"\b6\.7\b", "seis punto siete"), (r"\b9\.1\b", "nueve punto uno"),
       (r"\b100\s?%", "cien por ciento"), (r"\b60\s?%", "sesenta por ciento"), (r"\b30\b", "treinta"), (r"\b10\b", "diez"), (r"\b8\b", "ocho"),
       (r"\b5\b", "cinco"), (r"\b4\b", "cuatro"), (r"\b3\b", "tres"), (r"\b2\b", "dos"), (r"ComfortWear", "Comfort Wear")]
TAG = os.environ.get("VO_TAG", "")
def say(t):
    for a, b in SAY: t = re.sub(a, b, t)
    return t
norm = lambda x: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", x.lower()).encode("ascii", "ignore").decode())
os.makedirs(f"{k}/build/vo", exist_ok=True)
from faster_whisper import WhisperModel
wm = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4)
J = json.load(open(f"{k}/build/vo/vo.json")) if os.path.exists(f"{k}/build/vo/vo.json") else {}
for i, s in enumerate(sents):
    sid = s["id"]
    if only and sid not in only: continue
    mp3, wav = f"{k}/build/vo/{sid}.mp3", f"{k}/build/vo/{sid}.wav"
    if only or not os.path.exists(mp3):
        body = {"text": (TAG + " " if TAG else "") + say(es[sid]), "model_id": "eleven_v3", "language_code": "es", "seed": SEED,
                "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "speed": SPEED}}
        for a in range(3):
            r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}", headers={"xi-api-key": os.environ["ElevenLabKey"]}, json=body, timeout=300)
            if r.status_code == 200: break
        if r.status_code != 200: raise SystemExit(f"{sid} {r.status_code} {r.text[:300]}")
        open(mp3, "wb").write(r.content)
    subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", mp3, "-af", "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,aresample=48000", "-ac", "1", wav])
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", wav, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, np.float32); dur = len(a) / 16000
    segs, _ = wm.transcribe(a, word_timestamps=True, language="es")
    ww = [(w.word.strip(), w.start, w.end) for sg in segs for w in sg.words]
    script = es[sid].split(); spoken = say(es[sid]).split()
    # time the WRITTEN words (what the captions show): align spoken form to whisper, then map written words by relative position
    times = [None] * len(spoken)
    sm = difflib.SequenceMatcher(a=[norm(w) for w in spoken], b=[norm(w[0]) for w in ww], autojunk=False)
    for b in sm.get_matching_blocks():
        for j in range(b.size): times[b.a + j] = ww[b.b + j][1:]
    j = 0
    while j < len(times):
        if times[j] is None:
            q = j
            while q < len(times) and times[q] is None: q += 1
            p0 = times[j - 1][1] if j else 0.0; n0 = times[q][0] if q < len(times) else dur
            for z in range(j, q): times[z] = (p0 + (n0 - p0) * (z - j) / (q - j), p0 + (n0 - p0) * (z - j + 1) / (q - j))
            j = q
        else: j += 1
    cs = np.cumsum([0] + [len(w) for w in spoken]) / max(1, sum(len(w) for w in spoken))
    def at(r):  # time at relative character position r of the spoken line
        z = min(len(spoken) - 1, int(np.searchsorted(cs, r, side="right") - 1)); s0, e0 = times[z]
        return s0 + (e0 - s0) * (r - cs[z]) / max(1e-6, cs[z + 1] - cs[z])
    cw = np.cumsum([0] + [len(w) for w in script]) / max(1, sum(len(w) for w in script))
    words = [{"w": w, "s": round(at(cw[z]), 3), "e": round(at(min(cw[z + 1], 0.9999)), 3)} for z, w in enumerate(script)]
    heard = " ".join(w[0] for w in ww)
    match = difflib.SequenceMatcher(None, [norm(w) for w in spoken], [norm(w[0]) for w in ww], autojunk=False).ratio()
    J[sid] = {"dur": round(dur, 3), "words": words, "heard": heard, "match": round(match, 3), "span": round(s["e"] - s["s"], 2), "wpm": round(len(script) / dur * 60)}
    print(sid, f"{dur:.2f}s span {s['e'] - s['s']:.2f}s", J[sid]["wpm"], "wpm match", J[sid]["match"], flush=True)
    json.dump(J, open(f"{k}/build/vo/vo.json", "w"), ensure_ascii=False, indent=0)
