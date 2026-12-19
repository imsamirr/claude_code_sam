"""Round 1: body take A read the Hoka price as "ciento cinco"; replace "alrededor de $165." (47.78-49.40 s, after the doctor's
lip-synced words) with the same phrase from a re-read (seed 31, transcribed "165 dólares"), same tempo. Shifts later word times."""
import json, shutil, subprocess, numpy as np, soundfile as sf
V = "edit/vo_v2"; src = f"{V}/pron/p5_ciento_sesenta_y_cinco_31.mp3"
for e in ("wav", "json"): shutil.copy(f"{V}/bodyA_final.{e}", f"{V}/bodyA_final_preprice.{e}")
subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-ss", "2.77", "-i", src, "-af", "areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,atempo=1.06", "-ar", "48000", "-ac", "1", f"{V}/pron/p5_price.wav"], check=True)
a, sr = sf.read(f"{V}/bodyA_final.wav"); f, _ = sf.read(f"{V}/pron/p5_price.wav"); d = int(0.01 * sr); f[:d] *= np.linspace(0, 1, d); f[-d:] *= np.linspace(1, 0, d)
p, q = 47.78, 49.40; new = np.concatenate([a[:int(p * sr)], f, np.zeros(int(0.05 * sr)), a[int(q * sr):]]); delta = (len(new) - len(a)) / sr
sf.write(f"{V}/bodyA_final.wav", new, sr)
j = json.load(open(f"{V}/bodyA_final.json")); L = j["sections"]["P5"]; span = len(f) / sr
for i, (s, e) in zip((4, 5, 6), ((0.0, 0.55), (0.55, 0.85), (0.9, span))): L[i]["s"] = round(p + s, 3); L[i]["e"] = round(p + e, 3)
after = False
for sec in ("P5", "P6", "P7", "P8"):
    for i, w in enumerate(j["sections"][sec]):
        if sec == "P5" and i <= 6: continue
        w["s"] = round(w["s"] + delta, 3); w["e"] = round(w["e"] + delta, 3)
j["dur"] = round(len(new) / sr, 3); j.setdefault("fix", []).append(f"P5 price re-read (seed 31), delta {delta:+.2f}s"); json.dump(j, open(f"{V}/bodyA_final.json", "w"), ensure_ascii=False)
print("delta", round(delta, 2), "span", round(span, 2))
