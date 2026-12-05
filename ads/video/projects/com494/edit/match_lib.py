"""Find the caption-free library original of each shot of the reference (COM320_HO1): scene cuts, then thumbnail correlation against lib_tt/ clips.
    python edit/match_lib.py -> build/ref/H1_cuts.json, build/ref/match.json"""
import json, os, subprocess, numpy as np
W, H = 36, 64
def frames(path, fps):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps={fps},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
R = frames("reference/COM320_H1_EN.mp4", 30)
d = np.abs(R[1:] - R[:-1]).mean((1, 2)); cuts = [int(i + 1) for i in np.where(d > 14)[0]]
cuts = [c for i, c in enumerate(cuts) if i == 0 or c - cuts[i - 1] > 4]
json.dump(cuts, open("build/ref/H1_cuts.json", "w")); print(len(cuts), "cuts")
mask = np.ones((H, W), bool); mask[int(H * .60):int(H * .84)] = False; mask[int(H * .03):int(H * .32)] = False
def nz(a):
    a = a[..., mask]; a = a - a.mean(-1, keepdims=True); return a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-6)
meta = json.load(open("build/libth/meta.json")); lib = []; owner = []
for i, m in meta.items():
    try: f = frames(f"lib_tt/{m['f']}", 5)
    except Exception: continue
    lib.append(f); owner += [(int(i), k / 5) for k in range(len(f))]
L = nz(np.concatenate(lib)); print(len(L), "lib frames")
out = []; b = [0] + cuts + [len(R)]
for s0, s1 in zip(b[:-1], b[1:]):
    best = (0, None)
    for f in (s0 + 2, (s0 + s1) // 2, s1 - 3):
        if not (s0 <= f < s1): continue
        c = L @ nz(R[f][None])[0]; k = int(c.argmax())
        if c[k] > best[0]: best = (float(c[k]), (f, owner[k]))
    out.append({"s0": round(s0 / 30, 3), "s1": round(s1 / 30, 3), "score": round(best[0], 3), "ref_f": best[1][0] if best[1] else None, "lib": best[1][1][0] if best[1] else None, "lib_t": best[1][1][1] if best[1] else None})
json.dump(out, open("build/ref/match.json", "w"), indent=0)
for o in out: print(o["s0"], o["s1"], o["score"], o["lib"], o["lib_t"])
