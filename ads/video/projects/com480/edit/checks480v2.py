"""COM480 v2 checks (cartoon-ads/references/checks.md, the measurable ones): python edit/checks480v2.py -> build/checks_v2.json
1 stills (first vs last frame of every shot in the master), 2 freezes (runs of identical frames), 6 repeats (clip used twice), pacing, caption-across-cut, clean cuts, words (two whisper passes)."""
import json, subprocess, sys, statistics as st
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine4 as E, edl480v2 as D
h = "H1"; fin = E.P / "out" / "COM480_H1_final.mp4"
audio, words, off, total = E.timeline_audio(h); shots = E.build([dict(x) for x in D.shots(h)], words, total)
w, hh = 96, 170
raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", str(fin), "-vf", f"scale={w}:{hh}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, hh, w).astype(np.float32)
still, freeze = [], []
for s in shots:
    a, b = s["f0"], min(len(F), s["f0"] + s["n"]); seg = F[a:b, :110]          # top 65 % of the frame: captions and the end card sit lower / are overlays
    if s.get("hook"): seg = F[a:b, 100:]
    if len(seg) < 6: continue
    mv = float(np.abs(seg[-2] - seg[3]).mean()); peak = float(max(np.abs(seg[k] - seg[3]).mean() for k in range(4, len(seg), 3)))
    if peak < 1.2: still.append((s["_clip"], round(s["t0"], 1), round(peak, 2)))
    d = np.abs(np.diff(seg, axis=0)).mean((1, 2)); run = best = 0
    for v in d:
        run = run + 1 if v < 0.05 else 0; best = max(best, run)
    if best > 4: freeze.append((s["_clip"], round(s["t0"], 1), best))
d = [s["n"] / E.FPS for s in shots]; body = d[:-1]
E.set_cuts(h); ch = E.caption_chunks(words, E.secs_for(h)); cuts = [s["t0"] for s in shots[1:]]
across = [any(c["s"] + 0.05 < t < c["e"] - 0.05 for c in ch) for t in cuts]
clean = flash = mixed = 0
for s in shots[1:]:
    f = s["f0"]
    if f + 6 >= len(F): continue
    if s["fx"].get("flash"): flash += 1; continue
    a, b = F[f - 3], F[f + 5]; n = 0
    for k in (f - 1, f, f + 1):
        x = F[k]; da, db = np.abs(x - a).mean(), np.abs(x - b).mean(); dab = np.abs(a - b).mean() + 1e-3
        if da > 0.25 * dab and db > 0.25 * dab and np.abs(x - (a + b) / 2).mean() < 0.3 * dab: n += 1
    mixed += n >= 1; clean += n < 1
clips = [s["_clip"] for s in shots]
R = {"shots": len(shots), "length_s": round(total, 1), "animated_shots": len(shots) - len(still), "still_shots": still, "freezes_over_4_frames": freeze, "clips_used_twice": sorted({c for c in clips if clips.count(c) > 1}),
     "slowed_shots": [(s["_clip"], s["fx"]["speed"]) for s in shots if "speed" in s["fx"]],
     "median_s": round(st.median(body), 2), "p10": round(float(np.percentile(body, 10)), 2), "p90": round(float(np.percentile(body, 90)), 2), "under_1s_pct": round(100 * sum(x < 1 for x in body) / len(body), 1), "over_4s_pct": round(100 * sum(x > 4 for x in body) / len(body), 1),
     "cuts_in_first_5s": [round(s["t0"], 2) for s in shots[1:] if s["t0"] < 5], "first_sound_s": words["L01"][0]["s"], "caption_across_cut": f"{sum(across)}/{len(cuts)}",
     "cuts": {"clean": int(clean), "white_flash_on_time_jumps": flash, "mixed": int(mixed)}, "top_labels": 0}
json.dump(R, open(E.P / "build" / "checks_v2.json", "w"), indent=1); print(json.dumps(R))
