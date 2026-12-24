"""ElevenLabs eleven_v3 takes, Charlotte + Mexican accent tag (edit/voicetest.py), one take per line and seed.
python edit/make_takes.py <seed> [keys...] -> gen/vo/<key>_<seed>.mp3 ; python edit/make_takes.py check -> gen/vo/check.json (Whisper medium + pitch)"""
import os, sys, json, re, difflib, requests
sys.path.insert(0, os.path.dirname(__file__)); from lines import TXT, ORDER, say
VOICE = "XB0fDUnXU5powFXDhCwa"; TAG = "[warm, natural Mexican Spanish accent] "
FAST = "[natural Mexican Spanish accent] [speaking fast, upbeat] "   # seeds >= 600: the brisker read (the original speaker runs ~190 wpm)
def tts(text, out, seed):
    if os.path.exists(out): return
    for a in range(3):
        r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                          json={"text": text, "model_id": "eleven_v3", "language_code": "es", "seed": seed, "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}, timeout=300)
        if r.status_code == 200: open(out, "wb").write(r.content); return
        print(out, r.status_code, r.text[:200], flush=True)
if sys.argv[1] != "check":
    seed = int(sys.argv[1]); keys = sys.argv[2:] or ORDER
    for k in keys: tts((FAST if seed >= 600 else TAG) + say(k), f"gen/vo/{k}_{seed}.mp3", seed)
    print("done", seed, len(keys))
else:
    import glob, librosa, numpy as np
    from faster_whisper import WhisperModel
    wm = WhisperModel("medium", device="cpu", compute_type="int8"); norm = lambda x: re.sub(r"[^a-z0-9áéíóúñü]", "", x.lower())
    cf = "gen/vo/check.json"; chk = json.load(open(cf)) if os.path.exists(cf) else {}
    for f in sorted(glob.glob("gen/vo/*_*.mp3")):
        if f in chk: continue
        k = os.path.basename(f).split("_")[0]; y, sr = librosa.load(f, sr=16000); yt, idx = librosa.effects.trim(y, top_db=40)
        segs, _ = wm.transcribe(y, language="es", word_timestamps=True); segs = list(segs); hyp = " ".join(s.text for s in segs).strip()
        words = [[round(w.start, 2), round(w.end, 2), w.word.strip()] for s in segs for w in s.words]
        a = [norm(w) for w in say(k).split()]; b = [norm(w) for w in hyp.split()]
        f0, vf, _ = librosa.pyin(yt, fmin=110, fmax=400, sr=sr); f0 = f0[vf & ~np.isnan(f0)]
        chk[f] = {"key": k, "hyp": hyp, "match": round(difflib.SequenceMatcher(a=a, b=b).ratio(), 3), "dur": round(len(yt) / sr, 2), "t0": round(idx[0] / sr, 3), "t1": round(idx[1] / sr, 3),
                  "f0": round(float(np.median(f0)), 1) if len(f0) else 0, "words": words}
        print(f, chk[f]["match"], chk[f]["dur"], chk[f]["f0"], hyp, flush=True); json.dump(chk, open(cf, "w"), ensure_ascii=False, indent=0)
