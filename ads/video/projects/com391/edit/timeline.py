"""Audio post + time map.  Tighten VO pauses, global atempo, lay the takes end to end, and map every output second to a second of the English original.
    python edit/timeline.py  -> build/vo/<take>_t.wav, build/timeline.json"""
import json, os, re, subprocess, sys
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__)); from rows import ROWS, TAKES
TEMPO = 1.06; CAP_IN, CAP_END = 0.28, 0.48; TAKE_GAP = 0.30
SR = 48000
def tighten(take):
    j = json.load(open(f"build/vo/{take}.json")); a, sr = sf.read(f"build/vo/{take}.wav"); assert sr == SR
    words = [(k, w) for k in TAKES[take] for w in j["rows"][k]]; cuts = []
    for i in range(len(words) - 1):
        e, s = words[i][1]["e"], words[i + 1][1]["s"]; cap = CAP_END if re.search(r"[.?!]$", words[i][1]["w"]) else CAP_IN
        if s - e > cap + 0.04:
            # cut the quietest window of the gap, never closer than 60 ms to a word
            rm = s - e - cap; lo, hi = e + 0.06, s - 0.06
            if hi - lo < rm: continue
            c0 = (lo + hi - rm) / 2; cuts.append((c0, c0 + rm))
    out = []; pos = 0; shift = []
    for c0, c1 in cuts:
        seg = a[pos:int(c0 * SR)].copy(); f = int(0.012 * SR)
        if len(seg) > f: seg[-f:] *= np.linspace(1, 0, f)
        out.append(seg); pos = int(c1 * SR); shift.append((c1, c1 - c0))
    tail = a[pos:].copy(); out.append(tail); b = np.concatenate(out)
    sf.write(f"build/vo/{take}_tight.wav", b, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"build/vo/{take}_tight.wav", "-af", f"atempo={TEMPO}", f"build/vo/{take}_t.wav"], check=True)
    def mp(t): return (t - sum(d for c, d in shift if t >= c - 1e-6)) / TEMPO
    rows = {k: [{"w": w["w"], "s": round(mp(w["s"]), 3), "e": round(mp(w["e"]), 3)} for w in j["rows"][k]] for k in TAKES[take]}
    return {"dur": sf.info(f"build/vo/{take}_t.wav").duration, "rows": rows, "removed": round(sum(d for _, d in shift), 2)}
if __name__ == "__main__":
    T = {t: tighten(t) for t in TAKES}
    json.dump(T, open("build/vo_t.json", "w"), ensure_ascii=False)
    for t, v in T.items(): print(t, f"{v['dur']:.2f}s removed {v['removed']}s", round(sum(len(r) for r in v['rows'].values()) / v['dur'] * 60), "wpm")
    print("body total", round(sum(v["dur"] for t, v in T.items() if t not in ("H1", "H2", "H3")), 1))
