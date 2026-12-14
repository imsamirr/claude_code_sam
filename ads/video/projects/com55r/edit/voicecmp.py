import sys, numpy as np, librosa, warnings; warnings.filterwarnings("ignore")
def feat(p, s=None, e=None):
    y, sr = librosa.load(p, sr=16000, offset=s or 0, duration=(e - s) if e else None)
    f0, v, _ = librosa.pyin(y, fmin=70, fmax=400, sr=sr); f0 = f0[v]
    m = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=20); 
    words = None
    return np.median(f0), np.percentile(f0, 90) - np.percentile(f0, 10), m[1:].mean(1), len(y) / sr
ref = feat(sys.argv[1], 3.8, 43.4)
print(f"REF  f0 {ref[0]:.0f}Hz range {ref[1]:.0f}")
for p in sys.argv[2:]:
    f = feat(p); d = np.linalg.norm(f[2] - ref[2])
    print(f"{p.split('/')[-1]:14s} f0 {f[0]:.0f}Hz range {f[1]:.0f}  mfcc-dist {d:.1f}  dur {f[3]:.2f}s")
