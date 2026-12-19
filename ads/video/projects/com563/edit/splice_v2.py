"""Round 1: put v1's own audio back under the two doctor sentences whose words did not change, so v1's lip-synced clips
(gen/doc/D_P3.mp4, D_P10.mp4) match it: P3 "Primero, los On Clouds, alrededor de $150." and P15 "Toca el enlace abajo y aprovecha tu 60% de descuento."
Writes the spliced take over vo_v2/<take>_final.* (originals kept as *_v0) and gen/doc2/reuse.json (clip offsets for doctor_lines).
python edit/splice_v2.py"""
import json, shutil, numpy as np, soundfile as sf
V1, V2 = "edit/vo_es", "edit/vo_v2"; v1lines = json.load(open("gen/doc/doctor_lines.json")); reuse = {}
JOBS = [("D_P3", "bodyA", "P3", (0, 6), "bodyA", "P3", (0, 6)),                 # (clip, v1 take, v1 sec, v1 words, v2 take, v2 sec, v2 words)
        ("D_P10", "bodyC", "P10", (-10, -1), "bodyC", "P15", (-10, -1))]
CUT = {"D_P3": (33.10, 37.05, 17.20, 21.05), "D_P10": (33.85, 37.30, 26.44, 30.55)}   # sentence bounds (v1 in, v1 out, v2 in, v2 out) from Whisper medium word times
for clip, t1, s1, (a1, b1), t2, s2, (a2, b2) in JOBS:
    j1 = json.load(open(f"{V1}/{t1}_final.json")); w1 = j1["sections"][s1]; A1, sr = sf.read(f"{V1}/{t1}_final.wav")
    for e in ("wav", "json"): shutil.copy(f"{V2}/{t2}_final.{e}", f"{V2}/{t2}_final_v0.{e}")
    j2 = json.load(open(f"{V2}/{t2}_final.json")); w2 = j2["sections"][s2]; A2, sr2 = sf.read(f"{V2}/{t2}_final.wav"); assert sr == sr2
    ia1, ib1 = a1 % len(w1), b1 % len(w1); ia2, ib2 = a2 % len(w2), b2 % len(w2)
    assert [w["w"].lower().strip(".,") for w in w1[ia1:ib1 + 1]] == [w["w"].lower().strip(".,") for w in w2[ia2:ib2 + 1]], (clip, w1[ia1:ib1+1], w2[ia2:ib2+1])
    p1, q1, p2, q2 = CUT[clip]
    seg = A1[int(p1 * sr):int(q1 * sr)].copy(); f = int(0.01 * sr); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    new = np.concatenate([A2[:int(p2 * sr)], seg, A2[int(q2 * sr):]]); delta = (len(new) - len(A2)) / sr
    sf.write(f"{V2}/{t2}_final.wav", new, sr)
    for k, w in enumerate(w2[ia2:ib2 + 1]): src = w1[ia1 + k]; w["s"] = round(min(q2 + delta, max(p2, src["s"] - p1 + p2)), 3); w["e"] = round(min(q2 + delta, src["e"] - p1 + p2), 3)
    after = False
    for sec, L in j2["sections"].items():
        for i, w in enumerate(L):
            if after: w["s"] = round(w["s"] + delta, 3); w["e"] = round(w["e"] + delta, 3)
            if sec == s2 and i == ib2: after = True
    j2["dur"] = round(len(new) / sr, 3); j2.setdefault("fix", []).append(f"{s2}: v1 audio for {clip}, delta {delta:+.2f}s")
    json.dump(j2, open(f"{V2}/{t2}_final.json", "w"), ensure_ascii=False)
    reuse[clip] = {"take": t2, "s0": round(p2 - (p1 - v1lines[clip]["s0"]), 3)}   # clip time 0 = v1 s0
    print(clip, "delta", round(delta, 2), "s0", reuse[clip])
json.dump(reuse, open("gen/doc2/reuse.json", "w"), indent=1)
