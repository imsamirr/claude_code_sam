"""DISNEY4 timeline: the source's own voice track, with the two stale offer phrases cut out (StefanBrain's fix: "It's 60% off, and you can use your HSA or FSA.").
    python edit/timeline.py -> build/audio.wav (44.1k mono), build/words.json (word times on the new timeline)
src2out(t) / out2src(t) map source time <-> new time."""
import json, os, subprocess, numpy as np, soundfile as sf
CUTS = [(113.42, 114.76), (116.04, 117.86)]     # "For Black Friday only," and ", plus free gifts with your order,"
SRC_END = 136.45; TAIL = 2.2                    # end-card hold after the last word
HOOK = os.environ.get("HOOK", "")              # "" = the source's own hook; H1/H2/H3 = a new opening sentence (edit/hooks.json, build/hooks/<H>.wav)
HSRC = 7.667                                   # the source's opening sentence ends here; everything after it is unchanged
HGAP = 0.28                                    # pause between the new hook line and "Ask anyone about a week at the parks"
HD = (round((json.load(open(f"build/hooks/{HOOK}.json"))["dur"] + HGAP) * 30) / 30) if HOOK else HSRC      # on the 30 fps grid
SHIFT = HD - HSRC
def _base(t):
    o = t
    for a, b in CUTS:
        if t >= b: o -= (b - a)
        elif t > a: o -= (t - a)
    return o
def src2out(t):
    """source seconds -> new timeline. Inside the hook the source's two hook scenes are stretched to the new line's length."""
    return t * HD / HSRC if t < HSRC else _base(t) + SHIFT
def out2src(t):
    if t < HD: return t * HSRC / HD
    t -= SHIFT
    for a, b in CUTS:
        if t >= _base(a): t += (b - a)
    return t
OUT_END = src2out(SRC_END) + TAIL
AUDIO = f"build/audio_{HOOK}.wav" if HOOK else "build/audio.wav"; WORDS_F = f"build/words_{HOOK}.json" if HOOK else "build/words.json"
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
    W = json.load(open("build/src_words.json")); N = []
    if HOOK:                                       # new hook line + pause, then the source track from the end of its opening sentence
        hv, hsr = sf.read(f"build/hooks/{HOOK}.wav"); assert hsr == sr
        body = out[int(HSRC * sr):].copy(); fi = int(0.04 * sr); body[:fi] *= np.linspace(0, 1, fi)
        out = np.concatenate([hv, np.zeros(int(round(HD * sr)) - len(hv)), body])
        N = [dict(w) for w in json.load(open(f"build/hooks/{HOOK}.json"))["words"]]
    sf.write(AUDIO, out, sr)
    for w in W:
        if any(a - 0.05 <= w["s"] < b for a, b in CUTS) or (HOOK and w["s"] < HSRC - 0.05): continue
        N.append({"w": w["w"], "s": round(src2out(w["s"]), 3), "e": round(src2out(w["e"]), 3)})
    json.dump(N, open(WORDS_F, "w")); print(HOOK or "source hook", "audio", round(len(out) / sr, 2), "end", round(OUT_END, 2), "|", " ".join(w["w"] for w in N[:34]))
