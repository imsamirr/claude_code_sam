"""v2 (Mica's note "one example per rival shoe"): StefanBrain's trimmed body (edit/sb/f2_answer.md), cut from the recorded takes.
Kept sentences are joined into contiguous ranges; each range keeps its own audio untouched, ranges are joined with a 0.32 s gap
(20 ms fades). Writes vo3/bodyA2_final.* and vo3/bodyB2_final.* and gen/avatar/segments_v2.json (presenter clips re-placed)."""
import json, re, numpy as np, soundfile as sf
KEEP = {  # section: sentence indexes kept (0-based, per section)
 "P1": [0], "P2": [1], "P3": [0], "P4": [], "P5": [1], "P6": [0], "P7": [0],
 "P8": [0], "P9": [0], "P10": [0, 1, 2], "P11": [0, 1], "P12": [0], "P13": [2, 3], "P14": [0], "P15": [0, 1, 2, 3]}
GAP = 0.30
MAXP = 0.30                                                  # pause cap inside kept lines (presenter spans untouched)
def sentences(ws):
    out, cur = [], []
    for i, w in enumerate(ws):
        cur.append(i)
        if re.search(r"[.?!]$", w["w"]): out.append(cur); cur = []
    if cur: out.append(cur)
    return out
segs = json.load(open("gen/avatar/segments.json")); new_segs = {}
for take, new in (("bodyA", "bodyA2"), ("bodyB", "bodyB2")):
    j = json.load(open(f"vo3/{take}_final.json")); a, sr = sf.read(f"vo3/{take}_final.wav")
    words = [(sec, w) for sec, ws in j["sections"].items() for w in ws]
    keepw = set()
    for sec, ws in j["sections"].items():
        for k, s in enumerate(sentences(ws)):
            if k in KEEP[sec]: keepw.update((sec, i) for i in s)
    flat = [(sec, i, w) for sec, ws in j["sections"].items() for i, w in enumerate(ws)]
    ranges, cur = [], None                                   # contiguous runs of kept words
    for n, (sec, i, w) in enumerate(flat):
        if (sec, i) in keepw:
            if cur is None: cur = [n, n]
            else: cur[1] = n
        elif cur is not None: ranges.append(cur); cur = None
    if cur is not None: ranges.append(cur)
    docs = [(m["ss"] - 0.1, m["ss"] + m["dur"] + 0.1) for m in segs.values() if m["take"] == take]
    pieces = []                                              # (s0, s1, gap_after): split ranges at long pauses outside presenter spans
    for r0, r1 in ranges:
        s0 = max(0.0, flat[r0][2]["s"] - 0.06)
        for n in range(r0, r1):
            e, nx = flat[n][2]["e"], flat[n + 1][2]["s"]
            if nx - e > MAXP and not any(d0 <= e and nx <= d1 for d0, d1 in docs):
                pieces.append((s0, e + 0.10, MAXP - 0.16)); s0 = nx - 0.06
        nxt = flat[r1 + 1][2]["s"] if r1 + 1 < len(flat) else len(a) / sr
        s1 = min(flat[r1][2]["e"] + 0.18, nxt - 0.02) if r1 + 1 < len(flat) else len(a) / sr
        pieces.append((s0, s1, GAP))
    parts, t, mapping, out = [], 0.0, [], {}
    for s0, s1, g in pieces:
        seg = a[int(s0 * sr):int(s1 * sr)].copy(); f = int(0.02 * sr); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        mapping.append((s0, s1, t)); parts += [seg, np.zeros(int(g * sr))]; t += (s1 - s0) + g
    for sec, i, w in flat:
        if (sec, i) not in keepw: continue
        s0, s1, t0 = next(p for p in mapping if p[0] - 0.07 <= w["s"] <= p[1])
        out.setdefault(sec, []).append({"w": w["w"], "s": round(w["s"] - s0 + t0, 3), "e": round(min(w["e"], s1) - s0 + t0, 3)})
    b = np.concatenate(parts[:-1]); sf.write(f"vo3/{new}_final.wav", b, sr)
    json.dump({"take": new, "dur": round(len(b) / sr, 3), "sections": out, "from": take, "ranges": mapping}, open(f"vo3/{new}_final.json", "w"))
    print(new, f"{len(b) / sr:.1f}s", [(round(x, 2), round(y, 2)) for x, y, _ in mapping])
    for k, m in segs.items():                                # presenter clip whose start lies inside a kept range: same clip, new take time
        if m["take"] != take: continue
        r = next(((s0, s1, t0) for s0, s1, t0 in mapping if s0 - 0.25 <= m["ss"] + 0.1 < s1), None)
        if r: new_segs[k] = dict(m, take=new, ss=round(m["ss"] - r[0] + r[2], 3), usable=round(r[1] - m["ss"], 2))
        else: print("presenter span dropped:", k)
for k, m in segs.items():
    if m["take"] not in ("bodyA", "bodyB"): new_segs[k] = m
json.dump(new_segs, open("gen/avatar/segments_v2.json", "w"), indent=1)
print({k: (v["take"], v["ss"], v.get("usable")) for k, v in new_segs.items()})
