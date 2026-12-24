"""ElevenLabs eleven_v3 takes, Dr. Brown = stock voice Eric + Mexican accent tag (edit/voicetest.py), one take per sentence.
Every take: Whisper medium word check (numbers, prices, brands), median pitch, length. python edit/make_takes.py <seed> [keys...]
-> gen/vo/<key>_<seed>.mp3, gen/vo/scores.json"""
import os, sys, json, re, difflib, requests, numpy as np, librosa
from faster_whisper import WhisperModel
sys.path.insert(0, os.path.dirname(__file__)); from lines import ORDER, HOOKS, say, text, norm
seed = int(sys.argv[1]); keys = sys.argv[2:] or ORDER + list(HOOKS); os.makedirs("gen/vo", exist_ok=True)
ERIC = "cjVigY5qzO86Huf0OWal"; TAG = "[natural Mexican Spanish accent] "
def tts(txt, out):
    if os.path.exists(out): return
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{ERIC}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                      json={"text": TAG + txt, "model_id": "eleven_v3", "language_code": "es", "seed": seed, "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}, timeout=300)
    if r.status_code != 200: print(out, r.status_code, r.text[:200]); return
    open(out, "wb").write(r.content)
for k in keys: tts(say(k), f"gen/vo/{k}_{seed}.mp3")
wm = WhisperModel("medium", device="cpu", compute_type="int8", cpu_threads=4)
sf_ = "gen/vo/scores.json"; S = json.load(open(sf_)) if os.path.exists(sf_) else {}
D = {"130": "ciento treinta", "180": "ciento ochenta", "165": "ciento sesenta y cinco", "140": "ciento cuarenta", "90": "noventa", "60": "sesenta", "12": "doce", "45": "cuarenta y cinco",
     "20000": "veinte mil", "20.000": "veinte mil", "20,000": "veinte mil", "2": "dos", "40": "cuarenta", "30": "treinta", "5": "cinco", "7": "siete", "10": "diez", "11": "once", "%": " por ciento", "$": ""}
def hnorm(h):
    h = h.lower().replace("%", " por ciento ").replace("hsa", "hache ese a").replace("fsa", "efe ese a")
    out = []
    for w in h.split():
        w2 = re.sub(r"[^a-z0-9áéíóúñü.,$]", "", w); d = w2.strip(".,$")
        if "$" in w2 and d.replace(",", "").replace(".", "").isdigit(): out += (D.get(d, d) + " dólares").split()
        elif d in D: out += D[d].split()
        else: out += [re.sub(r"[^a-z0-9áéíóúñü]", "", w2)]
    return [w for w in out if w]
for k in keys:
    f = f"gen/vo/{k}_{seed}.mp3"
    if not os.path.exists(f) or f in S: continue
    y, sr = librosa.load(f, sr=16000); yt, _ = librosa.effects.trim(y, top_db=38)
    segs, _ = wm.transcribe(y, language="es", word_timestamps=True); W = [[round(w.start, 2), round(w.end, 2), w.word.strip()] for s in segs for w in s.words]
    hyp = " ".join(w[2] for w in W); a = norm(text(k)); b = hnorm(hyp)
    f0, vf, _ = librosa.pyin(yt, fmin=65, fmax=300, sr=sr); v = f0[vf & ~np.isnan(f0)]
    S[f] = dict(key=k, match=round(difflib.SequenceMatcher(a=a, b=b).ratio(), 3), f0=round(float(np.median(v)), 1), dur=round(len(yt) / sr, 2), wpm=round(len(a) / (len(yt) / sr) * 60), hyp=hyp, words=W)
    print(f.split("/")[-1], S[f]["match"], S[f]["f0"], S[f]["dur"], S[f]["wpm"], "" if S[f]["match"] == 1 else "| " + hyp[:150], flush=True)
    json.dump(S, open(sf_, "w"), ensure_ascii=False)
