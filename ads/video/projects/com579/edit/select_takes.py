"""Pick one take per line: shortest first, Whisper medium on each candidate until the words match (numbers and brand spellings
normalised), pitch within 1.5 semitones of the voice's body median. python edit/select_takes.py -> gen/vo/picked.json"""
import os, sys, json, re, glob, difflib, numpy as np, librosa
sys.path.insert(0, os.path.dirname(__file__)); from lines import TXT, ORDER, say
from faster_whisper import WhisperModel
wm = WhisperModel("medium", device="cpu", compute_type="int8")
cf = "gen/vo/check.json"; chk = json.load(open(cf)) if os.path.exists(cf) else {}
NUM = [("500.000", "quinientas mil"), ("500,000", "quinientas mil"), ("500 mil", "quinientas mil"), ("250", "doscientas cincuenta"), ("200", "doscientas"), ("990", "nueve noventa"), ("9.90", "nueve noventa"), ("9-90", "nueve noventa"),
       ("$150", "ciento cincuenta dólares"), ("150", "ciento cincuenta"), ("40%", "cuarenta por ciento"), ("40 %", "cuarenta por ciento"), ("$60", "sesenta dólares"), ("60", "sesenta"), ("30", "treinta"),
       ("hora 1", "hora uno"), ("hora 4", "hora cuatro"), ("hora 8", "hora ocho"), ("5", "cinco"), ("4", "cuatro"), ("3", "tres"), ("2", "dos")]
ALIAS = [(r"\b[hj]o[hr]?[ck]as\b", "hóhkas"), (r"\b[hj]o[hr]?[ck]a\b", "hóhka"), (r"\bh?[oó]r?t[oh]?o?f[ie]+[td]\b", "orthofeet"), (r"\bhinchan\b", "inchan"), (r"\bcomfort ?wear\b", "comfortwear"), (r"\bbruks\b", "brooks"), (r"\bbrux\b", "brooks")]
def norm(t):
    t = t.lower()
    for a, b in NUM: t = t.replace(a, b)
    for a, b in ALIAS: t = re.sub(a, b, t)
    return [re.sub(r"[^a-z0-9áéíóúñü]", "", w) for w in t.split() if re.sub(r"[^a-z0-9áéíóúñü]", "", w)]
def info(f):
    if f in chk and "words" in chk[f]: return chk[f]
    y, sr = librosa.load(f, sr=16000); yt, idx = librosa.effects.trim(y, top_db=40)
    segs, _ = wm.transcribe(y, language="es", word_timestamps=True); segs = list(segs); hyp = " ".join(s.text for s in segs).strip()
    f0, vf, _ = librosa.pyin(yt, fmin=110, fmax=400, sr=sr); f0 = f0[vf & ~np.isnan(f0)]
    chk[f] = {"hyp": hyp, "dur": round(len(yt) / sr, 2), "t0": round(idx[0] / sr, 3), "t1": round(idx[1] / sr, 3), "f0": round(float(np.median(f0)), 1) if len(f0) else 0,
              "words": [[round(w.start, 2), round(w.end, 2), w.word.strip()] for s in segs for w in s.words]}
    json.dump(chk, open(cf, "w"), ensure_ascii=False, indent=0); return chk[f]
def dur(f):
    y, sr = librosa.load(f, sr=16000); yt, _ = librosa.effects.trim(y, top_db=40); return len(yt) / sr
BODY = 168.0   # Charlotte's median over the first checked takes (Hz)
keys = sys.argv[1:] or ORDER; pf = "gen/vo/picked.json"; picked = json.load(open(pf)) if os.path.exists(pf) else {}
for k in keys:
    cands = sorted(glob.glob(f"gen/vo/{k}_*.mp3"), key=dur); want = norm(say(k)); ok = None; log = []
    for f in cands:
        c = info(f); got = norm(c["hyp"]); st = 12 * np.log2(c["f0"] / BODY) if c["f0"] else 9
        same = got == want
        log.append((os.path.basename(f), c["dur"], c["f0"], round(st, 1), same, "" if same else c["hyp"]))
        if same and abs(st) <= 1.6: ok = f; break
    if ok is None:  # fall back: exact words with the smallest pitch offset
        ex = [l for l in log if l[4]]
        if ex: ok = "gen/vo/" + min(ex, key=lambda l: abs(l[3]))[0]
    picked[k] = ok; json.dump(picked, open(pf, "w"), indent=1)
    print(k, "->", ok, "|", log[-1][:4] if ok else "NO EXACT TAKE", flush=True)
    for l in log:
        if not l[4]: print("     x", l[0], l[1], l[5], flush=True)
