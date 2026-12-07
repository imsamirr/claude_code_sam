"""DISNEY4 timeline: the source's own voice track, with the two stale offer phrases cut out (StefanBrain's fix: "It's 60% off, and you can use your HSA or FSA.").
    python edit/timeline.py -> build/audio.wav (44.1k mono), build/words.json (word times on the new timeline)
src2out(t) / out2src(t) map source time <-> new time."""
import json, subprocess, numpy as np, soundfile as sf
CUTS = [(113.42, 114.76), (116.04, 117.86)]     # "For Black Friday only," and ", plus free gifts with your order,"
SRC_END = 136.45; TAIL = 2.2                    # end-card hold after the last word
def src2out(t):
    o = t
    for a, b in CUTS:
        if t >= b: o -= (b - a)
        elif t > a: o -= (t - a)
    return o
def out2src(t):
    for a, b in CUTS:
        if t >= src2out(a): t += (b - a)
    return t
OUT_END = src2out(SRC_END) + TAIL
if __name__ == "__main__":
    a, sr = sf.read("build/src.wav"); m = a.mean(1)[:int(SRC_END * sr)]
    X = int(0.03 * sr); parts = []; pos = 0
    for c0, c1 in CUTS + [(SRC_END, SRC_END)]:
        seg = m[int(pos * sr):int(c0 * sr)].copy()
        if parts:                                 # 30 ms crossfade over each cut
            prev = parts[-1]; r = np.linspace(0, 1, X)
            seg[:X] = seg[:X] * r + prev[-X:] * (1 - r); parts[-1] = prev[:-X]
        parts.append(seg); pos = c1
    out = np.concatenate(parts); f = int(0.35 * sr); out[-f:] *= np.linspace(1, 0, f)
    out = np.concatenate([out, np.zeros(int(TAIL * sr))])
    sf.write("build/audio.wav", out, sr)
    W = json.load(open("build/src_words.json")); N = []
    for w in W:
        if any(a - 0.05 <= w["s"] < b for a, b in CUTS): continue
        N.append({"w": w["w"], "s": round(src2out(w["s"]), 3), "e": round(src2out(w["e"]), 3)})
    json.dump(N, open("build/words.json", "w")); print(len(out) / sr, OUT_END, " ".join(w["w"] for w in N if 108 < w["s"] < 120))
