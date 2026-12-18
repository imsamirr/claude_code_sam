"""Pace and transition check on a rendered cut (review note: "mixes hard cuts and dissolves, leftover frames flash between clips").
    python edit/qa_cuts.py H1 [file]     (default file: out/<CODE>_<hook>_final.mp4, else the preview)
Reports: shot count and lengths from the edit list; picture cuts found in the file that are NOT on an edit-list boundary
(a creator's jump cut left inside a shot); edit-list boundaries with no visible cut; and flash frames (one or two frames
that match neither the shot before nor the shot after)."""
import json, subprocess, sys, statistics
import numpy as np
import engine4 as E, edl4
h = sys.argv[1]; f = sys.argv[2] if len(sys.argv) > 2 else None
if not f:
    f = E.P / "out" / f"{E.CODE}_{h}_final.mp4"
    if not f.exists(): f = E.P / "out" / f"{E.CODE}_{h}_preview.mp4"
audio, words, off, total = E.timeline_audio(h)
shots = E.build([dict(x) for x in edl4.HOOKS[h] + edl4.BODY], words, total)
w, hh = 96, 170
raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", str(f), "-vf", f"fps=30,scale={w}:{hh}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, hh, w, 3)[:, :110].astype(np.float32)        # top 65 % only: captions change every few words
n = len(F); g = F.mean(3)
d = np.abs(np.diff(g, axis=0)).mean((1, 2))
H = np.array([np.concatenate([np.histogram(x[..., c], 16, (0, 256))[0] for c in range(3)]) for x in F]).astype(np.float32)
hd = np.array([1 - np.corrcoef(H[i], H[i + 1])[0, 1] for i in range(n - 1)])
sc = d / (np.median(d) + 1e-3) + 40 * np.nan_to_num(hd)
cuts = [i + 1 for i in range(1, n - 2) if sc[i] > 9 and sc[i] == sc[max(0, i - 3):i + 4].max()]
bounds = [s["f0"] for s in shots[1:]]
near = lambda x, arr, tol=2: any(abs(x - a) <= tol for a in arr)
extra = [c for c in cuts if not near(c, bounds)]; missing = [b for b in bounds if not near(b, cuts)]
# flash frame: frames k..k+m (m<=2) right at a boundary that differ from both the frame 3 before and the frame 3 after
flash = []
for b in bounds:
    for k in range(max(3, b - 3), min(n - 4, b + 4)):
        a0 = np.abs(g[k] - g[k - 2]).mean(); a1 = np.abs(g[k] - g[k + 2]).mean(); ref = np.abs(g[k + 2] - g[k - 2]).mean()
        if a0 > 12 and a1 > 12 and min(a0, a1) > 0.6 * ref and k not in (b - 1, b, b + 1) and k - 2 < b <= k + 2: pass
    pre, post = g[max(0, b - 4)], g[min(n - 1, b + 3)]
    for k in range(b - 2, b + 2):
        if 0 <= k < n:
            dp, dq = np.abs(g[k] - pre).mean(), np.abs(g[k] - post).mean(); base = np.abs(pre - post).mean()
            if base > 14 and dp > 0.6 * base and dq > 0.6 * base: flash.append((round(k / 30, 2), round(float(dp / base), 2), round(float(dq / base), 2)))
dur = [s["n"] / 30 for s in shots]
rep = {"file": str(f).split("/")[-1], "dur_s": round(n / 30, 1), "shots": len(shots), "median_shot_s": round(statistics.median(dur), 2), "min_shot_s": round(min(dur), 2), "max_shot_s": round(max(dur), 2),
       "under_1.5s": sum(x < 1.49 for x in dur), "picture_cuts_found": len(cuts), "cuts_inside_a_shot": [round(c / 30, 2) for c in extra],
       "boundaries_with_no_visible_cut": [round(b / 30, 2) for b in missing], "flash_frames_at_s": flash}
print(json.dumps(rep, indent=1)); json.dump(rep, open(E.P / "build" / f"qa_cuts_{h}.json", "w"), indent=1)
