"""Timing of each lip-sync clip against its voice segment: duration, lag of the clip's audio (ms; + = clip audio late) and how much
of the clip is extra.   python lipcheck.py <k>  -> <k>/build/lip/check.json"""
import sys, json, glob, os, subprocess, numpy as np, librosa
k = sys.argv[1]; segs = {s["id"]: s for s in json.load(open(f"{k}/build/plan.json"))["segs"]}; out = {}
def wav(p):
    t = p + ".a.wav"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-vn", "-ac", "1", "-ar", "8000", t], check=True)
    y, _ = librosa.load(t, sr=8000); os.remove(t); return y
for p in sorted(glob.glob(f"{k}/build/lip/s*.mp4")):
    n = os.path.basename(p)[:-4]; sg = segs[n]
    a, _ = librosa.load(f"{k}/build/seg/{n}.wav", sr=8000); b = wav(p)
    ea = librosa.onset.onset_strength(y=a, sr=8000, hop_length=80); eb = librosa.onset.onset_strength(y=b, sr=8000, hop_length=80)
    def c(l):
        x = ea[max(0, -l):]; y = eb[max(0, l):]; m = min(len(x), len(y)); return float(np.dot(x[:m], y[:m]) / (np.linalg.norm(x[:m]) * np.linalg.norm(y[:m]) + 1e-9))
    best = max(range(-300, 301), key=c)
    out[n] = {"seg": round(sg["e"] - sg["s"], 3), "clip": round(len(b) / 8000, 3), "lag_ms": best * 10, "corr": round(c(best), 3)}
    print(k, n, out[n])
json.dump(out, open(f"{k}/build/lip/check.json", "w"), indent=1)
