"""Voice gate (house_style.md Voice): target = the on-camera actor's own take (debra_pf, 0-108 s). Per take: pitch range (p90-p10 of f0),
wpm, pause std (gaps > 0.12 s between words), Whisper medium word check. Pass: range >= 80 % of target's, wpm within +-10 % (hooks <= 180), pause std > 0.15."""
import os, json, re, subprocess, difflib, sys, numpy as np, librosa, warnings; warnings.filterwarnings("ignore")
from faster_whisper import WhisperModel
W = WhisperModel(sys.argv[1] if len(sys.argv) > 1 else "medium.en", device="cpu", compute_type="int8")
def load(p, s=0, e=None):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", p, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    return a[int(s * 16000): int(e * 16000) if e else None]
def stats(y):
    f0, v, _ = librosa.pyin(y, fmin=70, fmax=400, sr=16000, frame_length=1024); f0 = f0[v]
    segs, _ = W.transcribe(y, word_timestamps=True, language="en"); ws = [w for s in segs for w in s.words]
    gaps = [b.start - a.end for a, b in zip(ws, ws[1:]) if b.start - a.end > 0.12]
    return dict(f0=round(float(np.median(f0)), 1), rng=round(float(np.percentile(f0, 90) - np.percentile(f0, 10)), 1), wpm=round(60 * len(ws) / (ws[-1].end - ws[0].start)),
                pause_std=round(float(np.std(gaps)) if len(gaps) > 1 else 0.0, 3), text=" ".join(w.word.strip() for w in ws))
T = stats(load("gen/actors/debra_pf.mov", 0, 108)); print("TARGET Debra own take", {k: v for k, v in T.items() if k != "text"})
S = {r["id"]: r["text"] for r in json.load(open("edit/vo_script.json"))}
norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("-", " ").replace("$", "").replace("%", " percent")).split()
out = {"target": {k: v for k, v in T.items() if k != "text"}}
for take, secs in {"H1": ["H1"], "H2": ["H2"], "H3": ["H3"], "bodyA": [f"P{i}" for i in range(1, 6)], "bodyB": [f"P{i}" for i in range(6, 11)]}.items():
    st = stats(load(f"{os.environ.get('VDIR', 'edit/vo3')}/{take}_final.wav")); ref = " ".join(S[s] for s in secs)
    st["words"] = round(difflib.SequenceMatcher(a=norm(st.pop("text")), b=norm(ref)).ratio(), 3)
    lim = 180 if take.startswith("H") else None
    st["pass"] = bool(st["rng"] >= 0.8 * T["rng"] and (st["wpm"] <= lim if lim else abs(st["wpm"] - T["wpm"]) <= 0.1 * T["wpm"]) and st["pause_std"] > 0.15 and st["words"] >= 0.95)
    out[take] = st; print(take, st, flush=True)
json.dump(out, open(f"{os.environ.get('VDIR', 'edit/vo3')}/voice_gate.json", "w"), indent=1)
