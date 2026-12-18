"""Numeric profile of a music signal, used to match a generated bed to the task's reference video when stem separation is
not available (user rule 2026-12-01: music "Very SIMILAR to the reference video").
The reference's music is read from its stereo side channel (L-R cancels the centred voice) and from the music-only tail.
    python edit/music_profile.py <file> [--side] [--from s] [--to s]"""
import subprocess, sys, json
import numpy as np
SR = 22050
NOTES = "C C# D D# E F F# G G# A A# B".split()
MAJ = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]); MIN = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
def load(f, side=False, a=None, b=None):
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)
    s = (x[:, 0] - x[:, 1]) / 2 if side else x.mean(1)
    return s[int((a or 0) * SR):int(b * SR) if b else None]
def profile(s):
    hop, n = 512, 4096
    fr = np.lib.stride_tricks.sliding_window_view(s, n)[::hop] * np.hanning(n); S = np.abs(np.fft.rfft(fr, axis=1)); f = np.fft.rfftfreq(n, 1 / SR)
    flux = np.maximum(0, np.diff(np.log1p(20 * S), axis=0)).sum(1); fl = flux - flux.mean(); ac = np.correlate(fl, fl, "full")[len(fl) - 1:]; fps = SR / hop
    lo, hi = int(fps * 60 / 200), int(fps * 60 / 55); top = [round(60 * fps / (lo + j), 1) for j in np.argsort(ac[lo:hi])[-3:][::-1]]
    P = (S ** 2).mean(0); tot = P.sum(); band = lambda a, b: round(float(10 * np.log10(P[(f >= a) & (f < b)].sum() / tot + 1e-12)), 1)
    chroma = np.zeros(12)
    for k in np.flatnonzero((f > 60) & (f < 4000)): chroma[int(round(12 * np.log2(f[k] / 261.63))) % 12] += P[k]
    chroma /= chroma.sum(); keys = sorted([(float(np.corrcoef(np.roll(pr, i), chroma)[0, 1]), NOTES[i] + m) for i in range(12) for pr, m in ((MAJ, " major"), (MIN, " minor"))], reverse=True)[:3]
    pk = flux > np.percentile(flux, 90)
    return {"seconds": round(len(s) / SR, 1), "tempo_candidates_bpm": top, "onsets_per_s": round(float(((pk[1:] & ~pk[:-1]).sum()) / (len(s) / SR)), 2),
            "centroid_hz": round(float((P * f).sum() / tot)), "bands_db": {"<120": band(0, 120), "120-500": band(120, 500), "500-2k": band(500, 2000), "2k-6k": band(2000, 6000), ">6k": band(6000, 12000)},
            "key_guess": [(k, round(c, 2)) for c, k in keys]}
if __name__ == "__main__":
    a = sys.argv[1:]; g = lambda k: float(a[a.index(k) + 1]) if k in a else None
    print(json.dumps(profile(load(a[0], "--side" in a, g("--from"), g("--to"))), indent=1))
