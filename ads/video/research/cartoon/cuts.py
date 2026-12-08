"""Cut times for a video, using the same detector as ads/video/scripts/pacing.py.
    python cuts.py <video.mp4>  -> JSON {file, cuts:[s...], soft:[s...]} on stdout"""
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "scripts"))
import numpy as np
import pacing

def cut_times(path, fps=30):
    F = pacing.frames(path); n = len(F)
    g = F.mean(3); d = np.abs(np.diff(g, axis=0)).mean((1, 2))
    H = np.array([pacing.hist(f) for f in F])
    hd = np.array([1 - np.corrcoef(H[i], H[i + 1])[0, 1] for i in range(n - 1)])
    score = d / (np.median(d) + 1e-3) + 40 * hd
    cuts = []
    for i in range(2, n - 3):
        if score[i] > 9 and score[i] == score[max(0, i - 4):i + 5].max() and (not cuts or i - cuts[-1] > 6): cuts.append(i)
    soft, i = [], 0
    while i < n - 14:
        if not any(abs(i - c) < 10 for c in cuts):
            for L in (6, 9, 12):
                if 1 - np.corrcoef(H[i], H[i + L])[0, 1] > 0.35 and score[i:i + L].max() < 9 and d[i:i + L].min() > 1.5 * np.median(d):
                    soft.append(i + L // 2); i += L; break
        i += 1
    return {"file": os.path.basename(path), "dur": round(n / fps, 2),
            "cuts": [round(c / fps, 2) for c in cuts], "soft": [round(c / fps, 2) for c in soft]}

if __name__ == "__main__":
    for p in sys.argv[1:]: print(json.dumps(cut_times(p)))
