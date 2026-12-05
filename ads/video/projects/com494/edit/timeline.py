"""Tighten pauses in each VO take (cut only inside silences, 12 ms fades), small tempo lift, rewrite word times.
    python edit/timeline.py -> build/vo/<take>_t.wav + build/vo_t.json {take: {dur, sections: {sec: [{w,s,e}]}}}"""
import json, re, subprocess, sys, os
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__)); from make_vo import TAKES
TEMPO = 1.05; CAP_END, CAP_COMMA, CAP_IN = 0.40, 0.24, 0.16; SR = 48000
def tighten(take):
    global TEMPO, CAP_END, CAP_COMMA, CAP_IN
    TEMPO, CAP_END, CAP_COMMA, CAP_IN = (1.0, 0.55, 0.30, 0.22) if take.startswith('H') else (1.05, 0.40, 0.24, 0.16)   # hooks: read speed untouched, only dead air over 0.55 s trimmed
    j = json.load(open(f"build/vo/{take}.json")); a, sr = sf.read(f"build/vo/{take}.wav"); assert sr == SR
    ws = [w for s in TAKES[take] for w in j["sections"][s]]; cuts = []
    for i in range(len(ws) - 1):
        e, s = ws[i]["e"], ws[i + 1]["s"]; cap = CAP_END if re.search(r"[.?!:]$", ws[i]["w"]) else CAP_COMMA if re.search(r"[,;]$", ws[i]["w"]) else CAP_IN
        if s - e > cap + 0.05:
            # only cut where the audio really is quiet (whisper word ends run early): find the quiet window inside the gap
            seg = np.abs(a[int(e * SR):int(s * SR)]); n = int(0.02 * SR); env = np.array([seg[k:k + n].max() for k in range(0, max(1, len(seg) - n), n)])
            q = np.where(env < 0.02)[0]
            if len(q) < 3: continue
            q0, q1 = e + q[0] * 0.02 + 0.05, e + (q[-1] + 1) * 0.02 - 0.05; rm = min(s - e - cap, q1 - q0)
            if rm > 0.04: c0 = (q0 + q1 - rm) / 2; cuts.append((c0, c0 + rm))
    out = []; pos = 0; shift = []; f = int(0.012 * SR)
    for c0, c1 in cuts:
        seg = a[pos:int(c0 * SR)].copy(); seg[-f:] *= np.linspace(1, 0, f); out.append(seg); pos = int(c1 * SR); shift.append((c1, c1 - c0))
        a[pos:pos + f] *= np.linspace(0, 1, f)
    out.append(a[pos:]); b = np.concatenate(out); sf.write(f"build/vo/{take}_tight.wav", b, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"build/vo/{take}_tight.wav", "-af", f"atempo={TEMPO}", f"build/vo/{take}_t.wav"], check=True)
    mp = lambda t: (t - sum(d for c, d in shift if t >= c - 1e-6)) / TEMPO
    secs = {s: [{"w": w["w"], "s": round(mp(w["s"]), 3), "e": round(mp(w["e"]), 3)} for w in j["sections"][s]] for s in TAKES[take]}
    return {"dur": round(sf.info(f"build/vo/{take}_t.wav").duration, 3), "sections": secs, "removed": round(sum(d for _, d in shift), 2)}
if __name__ == "__main__":
    T = {t: tighten(t) for t in TAKES}; json.dump(T, open("build/vo_t.json", "w"))
    for t, v in T.items(): print(t, v["dur"], "s, removed", v["removed"], "->", round(sum(len(x) for x in v["sections"].values()) / v["dur"] * 60), "wpm")
