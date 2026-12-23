"""COM538 two-voice podcast VO. One ElevenLabs eleven_v3 call per speaker turn, 3 takes each (stability 0.5, 0.5, 0.0), plain text, no tags.
Pick per turn by Whisper medium exact words, then pace (hooks <= 175 wpm, body <= 190) and pitch range. Pauses capped at 0.45 s.
Turns are joined into one body take with a short turn gap.   python edit/make_vo.py gen | pick | build"""
import json, os, re, sys, subprocess, difflib, concurrent.futures as cf
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__))
from tts import tts, S
VO = "edit/vo3"; TK = f"{VO}/takes"; os.makedirs(TK, exist_ok=True)
SCRIPT = json.load(open("edit/vo_script.json")); VOICE = {"host": "cgSgspJ2msm6clMCkdW9", "doc": "cjVigY5qzO86Huf0OWal"}   # Jessica, Eric
STAB = [0.5, 0.5, 0.0]; MAXGAP = 0.6; TURN_GAP = 0.22
norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("-", " ").replace("%", " percent")).split()
NUM = {"thirty": "30", "twelve": "12", "eight": "8", "two": "2", "hundred": "100", "200": "2 100", "sixty": "60", "hokas": "hokas", "hoka's": "hokas"}
def canon(s):
    out = []
    for w in norm(s.replace("HSA", "h s a").replace("FSA", "f s a").replace("ComfortWear", "comfort wear").replace("Dr.", "doctor")):
        out += NUM.get(w, w).split()
    return [w.rstrip("s") if w in ("sized",) else w for w in out]
def gen():
    jobs = [(r, k) for r in SCRIPT for k in range(3) if not os.path.exists(f"{TK}/{r['id']}_{k}.mp3")]
    def one(j):
        r, k = j
        for a in range(4):
            try: tts(VOICE[r["who"]], STAB[k], r["id"], f"{TK}/{r['id']}_{k}.mp3"); return f"{r['id']}_{k}"
            except SystemExit as e:
                if "429" not in str(e): return f"FAIL {r['id']}_{k} {e}"
                import time; time.sleep(6 * (a + 1))
    with cf.ThreadPoolExecutor(3) as ex:
        for x in ex.map(one, jobs): print(x, flush=True)
def pick():
    sys.argv = sys.argv[:1] + ["--model", "medium.en", "x"]; import vstats; vstats.W = vstats.WhisperModel("medium.en", device="cpu", compute_type="int8")
    res = {}
    for r in SCRIPT:
        best = None
        for k in range(3):
            p = f"{TK}/{r['id']}_{k}.mp3"
            if not os.path.exists(p): continue
            st = vstats.stats(vstats.load(p)); words = difflib.SequenceMatcher(a=canon(st["text"]), b=canon(r["text"])).ratio()
            lim = 175 if r["id"].startswith("H") else 190
            score = (words >= 0.97) * 100 + min(st["rng"], 160) / 4 - max(0, st["wpm"] - lim) * 0.6 - max(0, 150 - st["wpm"]) * 0.4
            st.update(words=round(words, 3), score=round(score, 1), k=k); t = st.pop("text"); print(r["id"], st, "" if words >= 0.97 else "| " + t, flush=True)
            res.setdefault(r["id"], []).append(st)
            if best is None or score > best["score"]: best = st
        res[r["id"] + "_pick"] = best["k"]
    json.dump(res, open(f"{VO}/pick.json", "w"), indent=1)
def align(a16, text):
    from faster_whisper import WhisperModel
    global WM
    try: WM
    except NameError: WM = WhisperModel("small.en", device="cpu", compute_type="int8")
    segs, _ = WM.transcribe(a16, word_timestamps=True, language="en"); ww = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    words = text.split(); times = [None] * len(words); n1 = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
    sm = difflib.SequenceMatcher(a=[n1(w) for w in words], b=[n1(w[0]) for w in ww], autojunk=False)
    for b in sm.get_matching_blocks():
        for i in range(b.size): times[b.a + i] = ww[b.b + i][1:]
    dur = len(a16) / 16000; miss = sum(t is None for t in times)
    for i in range(len(words)):
        if times[i] is None:
            p = next((times[j][1] for j in range(i - 1, -1, -1) if times[j]), 0.0); n = next((times[j][0] for j in range(i + 1, len(words)) if times[j]), dur)
            times[i] = (p, p + max(0.1, (n - p) / 2))
    return [{"w": w, "s": float(s), "e": float(e)} for w, (s, e) in zip(words, times)], miss
def turn(sec, k, tempo=1.0):
    """-> (audio 48k, words) trimmed, pauses capped, optional atempo"""
    mp3 = f"{TK}/{sec}_{k}.mp3"; wav = f"{TK}/{sec}_{k}.wav"
    af = "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse" + (f",atempo={tempo}" if tempo != 1 else "") + ",aresample=48000"
    subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", mp3, "-af", af, "-ac", "1", wav], check=True)
    a, sr = sf.read(wav); a16 = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", wav, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    ws, miss = align(a16, S[sec]); cuts = []
    for x, y in zip(ws, ws[1:]):
        if y["s"] - x["e"] > MAXGAP:
            c0, c1 = x["e"] + 0.5 * MAXGAP, y["s"] - 0.5 * MAXGAP; seg = a[int(c0 * sr):int(c1 * sr)]
            if len(seg) and np.sqrt(np.mean(seg ** 2)) < 0.01: cuts.append((c0, c1))
    keep, t, f = [], 0.0, int(0.02 * sr)
    for c0, c1 in cuts + [(len(a) / sr, len(a) / sr)]:
        p = a[int(t * sr):int(c0 * sr)].copy()
        if len(p) > 2 * f: p[:f] *= np.linspace(0, 1, f); p[-f:] *= np.linspace(1, 0, f)
        keep.append(p); t = c1
    b = np.concatenate(keep); rm = lambda x: x - sum(min(c1, max(x, c0)) - c0 for c0, c1 in cuts)
    for w in ws: w["s"], w["e"] = round(rm(w["s"]), 3), round(rm(w["e"]), 3)
    return b, ws, miss
def build():
    pk = json.load(open(f"{VO}/pick.json")); tempo = json.load(open(f"{VO}/tempo.json")) if os.path.exists(f"{VO}/tempo.json") else {}
    rep = {}
    for h in ("H1", "H2", "H3"):
        a, ws, miss = turn(h, pk[h + "_pick"], tempo.get(h, 1.0)); sf.write(f"{VO}/{h}_final.wav", a, 48000)
        json.dump({"take": h, "dur": round(len(a) / 48000, 3), "sections": {h: ws}}, open(f"{VO}/{h}_final.json", "w"))
        rep[h] = dict(dur=round(len(a) / 48000, 2), wpm=round(60 * len(ws) / (ws[-1]["e"] - ws[0]["s"])), miss=miss)
    parts, secs, t = [], {}, 0.0
    for r in SCRIPT:
        if r["id"].startswith("H"): continue
        a, ws, miss = turn(r["id"], pk[r["id"] + "_pick"], tempo.get(r["id"], 1.0))
        secs[r["id"]] = [{"w": w["w"], "s": round(w["s"] + t, 3), "e": round(w["e"] + t, 3)} for w in ws]
        rep[r["id"]] = dict(dur=round(len(a) / 48000, 2), wpm=round(60 * len(ws) / (ws[-1]["e"] - ws[0]["s"])), miss=miss)
        parts += [a, np.zeros(int(TURN_GAP * 48000))]; t += len(a) / 48000 + TURN_GAP
    body = np.concatenate(parts[:-1]); sf.write(f"{VO}/body_final.wav", body, 48000)
    json.dump({"take": "body", "dur": round(len(body) / 48000, 3), "sections": secs}, open(f"{VO}/body_final.json", "w"))
    for k, v in rep.items(): print(k, v)
    print("body", round(len(body) / 48000, 1), "s")
if __name__ == "__main__": {"gen": gen, "pick": pick, "build": build}[sys.argv[1]]()
