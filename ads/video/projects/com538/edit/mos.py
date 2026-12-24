"""Voice naturalness check: NISQA (torchmetrics) overall MOS + its 4 dimensions (noisiness, discontinuity, coloration, loudness), 1-5, per file,
in 8 s windows (mean and worst). Compare with the reference ad's speakers and a real creator's take: a TTS take well under them is not delivered.
python edit/mos.py f1[:s:e] f2 ..."""
import sys, subprocess, numpy as np, torch
from torchmetrics.audio import NonIntrusiveSpeechQualityAssessment as N
M = N(16000)
def load(a):
    p, *r = a.split(":"); s = float(r[0]) if r else 0; e = float(r[1]) if len(r) > 1 else None
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", p, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    return torch.from_numpy(x[int(s * 16000): int(e * 16000) if e else None].copy())
def mos(x):
    out = []
    for i in range(0, max(1, len(x) - 16000 * 3), 16000 * 8):
        w = x[i:i + 16000 * 8]
        if len(w) >= 16000 * 3:
            with torch.no_grad(): out.append(M(w).numpy())
    o = np.array(out); return dict(mos=round(float(o[:, 0].mean()), 2), worst=round(float(o[:, 0].min()), 2), dis=round(float(o[:, 2].mean()), 2), col=round(float(o[:, 3].mean()), 2))
if __name__ == "__main__":
    for a in sys.argv[1:]: print(a.split("/")[-1], mos(load(a)), flush=True)
