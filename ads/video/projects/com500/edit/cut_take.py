"""v2 (Mica's review, 2026-12-17): cut whole sentences out of the recorded body take instead of re-recording, so the
podiatrist's lip-synced segment (dP3) keeps its exact audio.  python edit/cut_take.py
bodyA_final -> bodyA2_final (.wav/.json): P1 keeps "A day of holiday shopping ... tile.", P2 keeps "That soft sneaker ... too small.",
P3 keeps "But there's a way ... aching feet."  Cuts sit in the pause between sentences; 30 ms fades; 0.42 s pause between kept parts."""
import json, numpy as np, soundfile as sf
KEEP = {"P1": ("A", "tile."), "P2": ("That", "small."), "P3": ("But", "feet.")}
j = json.load(open("edit/vo3/bodyA_final.json")); a, sr = sf.read("edit/vo3/bodyA_final.wav")
ws_all = [w for s in j["sections"].values() for w in s]
def bounds(sec):
    ws = j["sections"][sec]; first, last = KEEP[sec]
    i0 = next(i for i, w in enumerate(ws) if w["w"] == first); i1 = next(i for i, w in enumerate(ws) if i >= i0 and w["w"] == last)
    return ws[i0:i1 + 1]
parts, out, t, f = [], {}, 0.0, int(0.03 * sr); PAUSE = 0.42; segmap = {}
for sec in ("P1", "P2", "P3"):
    ws = bounds(sec); k0 = ws_all.index(ws[0]); k1 = ws_all.index(ws[-1])
    s0 = max(0.0, ws[0]["s"] - 0.08) if k0 == 0 else (ws_all[k0 - 1]["e"] + ws[0]["s"]) / 2
    s0 = max(s0, ws[0]["s"] - 0.25)
    e0 = ws[-1]["e"] + 0.12 if k1 + 1 >= len(ws_all) else min(ws[-1]["e"] + 0.25, (ws[-1]["e"] + ws_all[k1 + 1]["s"]) / 2)
    seg = a[int(s0 * sr):int(e0 * sr)].copy(); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    shift = t - s0; segmap[sec] = (round(s0, 3), round(e0, 3), round(shift, 3))
    out[sec] = [{**w, "s": round(w["s"] + shift, 3), "e": round(w["e"] + shift, 3)} for w in ws]
    parts += [seg, np.zeros(int(PAUSE * sr))]; t += len(seg) / sr + PAUSE
b = np.concatenate(parts[:-1]); sf.write("edit/vo3/bodyA2_final.wav", b, sr)
json.dump({"take": "bodyA2", "dur": round(len(b) / sr, 3), "sections": out, "from": "bodyA_final", "segmap": segmap}, open("edit/vo3/bodyA2_final.json", "w"))
print("bodyA2", round(len(b) / sr, 2), "s", segmap)
