"""COM616 voice: ElevenLabs eleven_v3, voice Chris (audition.json), plain text, no tags, no time-stretch, no pause cutting.
    python edit/make_vo.py gen        -> 3 candidate takes per piece (H1 H2 H3 body) in edit/vo3/cand/, measured (cand.json)
    python edit/make_vo.py pick       -> best candidate per piece -> edit/vo3/<take>_final.wav/.json (+ process.json for voice_gate.py)
The body is ONE take (P1-P5). Words in vo_script.json are StefanBrain's; say() only spells numbers out for the voice."""
import json, os, re, sys, difflib, subprocess, requests, numpy as np, warnings
warnings.filterwarnings("ignore")
VOICE = "iP95p4xoKVk53GoZ742B"; V = "edit/vo3"; C = f"{V}/cand"; os.makedirs(C, exist_ok=True)
SCRIPT = {r["id"]: r["text"] for r in json.load(open("edit/vo_script.json"))}
TAKES = {"H1": ["H1"], "H2": ["H2"], "H3": ["H3"], "body": ["P1", "P2", "P3", "P4", "P5"], "bodyA": ["P1", "P2", "P3"], "bodyB": ["P4", "P5"]}
REP = [("20,000", "twenty thousand"), ("500,000", "five hundred thousand"), ("$165", "a hundred and sixty-five dollars"), ("$130", "a hundred and thirty dollars"),
       ("$70", "seventy dollars"), ("$60", "sixty dollars"), ("40%", "forty percent"), ("12-hour", "twelve-hour"), ("30 days", "thirty days")]
def say(t):
    for a, b in REP: t = t.replace(a, b)
    return t
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
def pcm(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", f, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
NUM = {"0": "zero", "1": "one", "2": "two", "3": "three", "4": "four", "5": "five", "6": "six", "7": "seven", "8": "eight", "9": "nine", "10": "ten", "12": "twelve", "30": "thirty", "2pm": "two"}
def toks(w):
    """comparison tokens of one written word: digits kept as Whisper writes them, hyphenated words split, small numbers as words"""
    out = []
    for p in re.split(r"[-\u2010-\u2015 ]", w):
        n = norm(p)
        if n: out.append(NUM.get(n, n))
    return out
def align(wm, wav, secs):
    a = pcm(wav); dur = len(a) / 16000
    segs, _ = wm.transcribe(a, word_timestamps=True, language="en"); ww = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    words = [(sec, w) for sec in secs for w in SCRIPT[sec].split()]
    A = [(i, t) for i, (_, w) in enumerate(words) for t in toks(w)]; B = [(k, t) for k, w in enumerate(ww) for t in toks(w[0])]
    sm = difflib.SequenceMatcher(a=[t for _, t in A], b=[t for _, t in B], autojunk=False); st = {}; hit = 0
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            i = A[blk.a + k][0]; s, e = ww[B[blk.b + k][0]][1:]; hit += 1
            st[i] = (min(st[i][0], s), max(st[i][1], e)) if i in st else (s, e)
    miss = [words[i][1] for i in range(len(words)) if i not in st]
    extra = [B[j][1] for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag in ("insert", "replace") for j in range(j1, j2)]
    for i in range(len(words)):
        if i not in st:
            p = next((st[j][1] for j in range(i - 1, -1, -1) if j in st), 0.0); n = next((st[j][0] for j in range(i + 1, len(words)) if j in st), dur)
            st[i] = (p, p + max(0.1, (n - p) / 2))
    out = {s: [] for s in secs}
    for i, (sec, w) in enumerate(words): out[sec].append({"w": w, "s": round(st[i][0], 3), "e": round(st[i][1], 3)})
    return {"dur": round(dur, 3), "sections": out, "miss": miss, "extra": extra, "spoken_match": round(hit / len(A), 3), "heard": " ".join(w[0] for w in ww)}
def measure(wav, j):
    import librosa
    y = pcm(wav); res = {}
    for sec, ws in j["sections"].items():
        seg = y[int(max(0, ws[0]["s"] - 0.05) * 16000):int((ws[-1]["e"] + 0.1) * 16000)]
        f0, v, _ = librosa.pyin(seg, fmin=65, fmax=420, sr=16000, frame_length=1024); f0 = f0[v]
        gaps = [b["s"] - x["e"] for x, b in zip(ws, ws[1:]) if b["s"] - x["e"] > 0.12]
        res[sec] = dict(range_st=round(float(12 * np.log2(np.percentile(f0, 90) / np.percentile(f0, 10))), 1), wpm=round(60 * len(ws) / (ws[-1]["e"] - ws[0]["s"])),
                        npause=len(gaps), pause_std=round(float(np.std(gaps)), 3) if len(gaps) > 1 else 0.0, maxgap=round(max(gaps), 2) if gaps else 0)
    return res
if sys.argv[1] == "gen":
    from faster_whisper import WhisperModel
    wm = WhisperModel("medium.en", device="cpu", compute_type="int8"); cj = f"{C}/cand.json"; cand = json.load(open(cj)) if os.path.exists(cj) else {}
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    for take, secs in TAKES.items():
        if os.environ.get("ONLY") and take not in os.environ["ONLY"].split(","): continue
        for k in range(int(os.environ.get("K0", 0)), N):
            n = f"{take}_{k}"; mp3, wav = f"{C}/{n}.mp3", f"{C}/{n}.wav"
            if not os.path.exists(mp3):
                r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                                  json={"text": "\n\n".join(say(SCRIPT[s]) for s in secs), "model_id": "eleven_v3", "voice_settings": {"stability": 0.3, "similarity_boost": 0.8, **({"speed": float(os.environ["VO_SPEED"])} if os.environ.get("VO_SPEED") else {})}}, timeout=900)
                if r.status_code != 200: print(n, r.status_code, r.text[:200]); continue
                open(mp3, "wb").write(r.content)
            subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", mp3, "-af", "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,aresample=48000", "-ac", "1", wav])
            j = align(wm, wav, secs); json.dump(j, open(f"{C}/{n}.json", "w")); m = measure(wav, j)
            cand[n] = {"dur": j["dur"], "miss": j["miss"], "spoken_match": j["spoken_match"], "m": m}; json.dump(cand, open(cj, "w"), indent=1)
            print(n, j["dur"], j["spoken_match"], j["miss"], m, flush=True)
elif sys.argv[1] == "pick":
    import shutil
    picks = dict(a.split("=") for a in sys.argv[2:])
    from faster_whisper import WhisperModel
    wm = WhisperModel("large-v3", device="cpu", compute_type="int8")     # word check on the audio as delivered, large model (house_style Voice)
    for take, k in picks.items():
        shutil.copy(f"{C}/{take}_{k}.wav", f"{V}/{take}_final.wav"); j = align(wm, f"{V}/{take}_final.wav", TAKES[take]); json.dump(j, open(f"{V}/{take}_final.json", "w"))
        print(take, k, j["dur"], "match", j["spoken_match"], "miss", j["miss"], "extra", j["extra"], flush=True)
    json.dump({"atempo": {t: 1.0 for t in picks}, "pauses_cut": False, "picks": picks, "voice": "Chris " + VOICE, "model": "eleven_v3", "stability": 0.3}, open(f"{V}/process.json", "w"), indent=1)
    print("picked", picks)
if sys.argv[1] == "check":      # large-v3 word check of candidates: python edit/make_vo.py check body_0 H3_1 ...
    from faster_whisper import WhisperModel
    wm = WhisperModel("large-v3", device="cpu", compute_type="int8")
    for n in sys.argv[2:]:
        j = align(wm, f"{C}/{n}.wav", TAKES[n.rsplit("_", 1)[0]]); json.dump(j, open(f"{C}/{n}_lv3.json", "w"))
        print(n, j["dur"], "match", j["spoken_match"], "miss", j["miss"], "extra", j["extra"], flush=True)
