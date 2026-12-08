"""Per-shot motion numbers for a video: how many shots are stills, slow zooms on a still, or freeze at the end.
    python motion.py <video.mp4> [...]  -> one JSON line per file
For each shot (cuts from cuts.py): mean abs difference between a frame 0.2 s after its start and 0.2 s before its end
(whole frame, 0-255 grey, 96 px wide), the same after aligning scale (a zoom on a still scores low once the centre crop is
rescaled), and the longest run of identical frames. 'still' = diff < 2.0; 'zoomstill' = diff >= 2 but zoom-aligned diff < 2.0."""
import json, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "scripts"))
import pacing, cuts as C
import cv2

def zoom_aligned(a, b):
    best = 1e9
    h, w = a.shape
    for s in np.linspace(0.90, 1.10, 21):
        M = cv2.getRotationMatrix2D((w / 2, h / 2), 0, s)
        best = min(best, float(np.abs(cv2.warpAffine(a, M, (w, h), borderMode=cv2.BORDER_REFLECT)[8:-8, 8:-8] - b[8:-8, 8:-8]).mean()))
    return best

def run(path, fps=30):
    F = pacing.frames(path).mean(3).astype(np.float32); n = len(F)
    c = C.cut_times(path)
    edges = [0] + [int(round(t * fps)) for t in c["cuts"]] + [n]
    rows = []
    for a, b in zip(edges, edges[1:]):
        if b - a < 12: continue
        f0, f1 = F[min(a + 6, b - 1)], F[max(b - 7, a)]
        d = float(np.abs(f0 - f1).mean()); z = zoom_aligned(f0, f1)
        dd = np.abs(np.diff(F[a + 1:b - 1], axis=0)).mean((1, 2)); run_, m = 0, 0
        for x in dd:
            run_ = run_ + 1 if x < 0.15 else 0; m = max(m, run_)
        rows.append((round(a / fps, 2), round((b - a) / fps, 2), round(d, 2), round(z, 2), m))
    L = [r[1] for r in rows]; tot = sum(L)
    still = [r for r in rows if r[2] < 2.0]; zs = [r for r in rows if r[2] >= 2.0 and r[3] < 2.0]
    fr = [r for r in rows if r[4] > 6 and r[2] >= 2.0]
    return {"file": os.path.basename(path), "dur": c["dur"], "shots": len(c["cuts"]) + 1, "median": round(float(np.median(np.diff([0] + c["cuts"] + [c["dur"]]))), 2),
            "over4s": int(sum(x > 4 for x in np.diff([0] + c["cuts"] + [c["dur"]]))), "soft": len(c["soft"]),
            "still_shots": len(still), "still_sec": round(sum(r[1] for r in still), 1), "zoomstill_shots": len(zs), "zoomstill_sec": round(sum(r[1] for r in zs), 1),
            "freeze_shots": len(fr), "still_pct_time": round(100 * (sum(r[1] for r in still) + sum(r[1] for r in zs)) / tot, 1),
            "stills_at": [(r[0], r[1]) for r in still][:40], "zoomstills_at": [(r[0], r[1]) for r in zs][:40], "freezes_at": [(r[0], r[1], r[4]) for r in fr][:20]}
if __name__ == "__main__":
    for p in sys.argv[1:]: print(json.dumps(run(p)), flush=True)
