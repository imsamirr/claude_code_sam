"""Match the clone takes' long-term spectrum to the doctor's real recording (smoothed, clamped +-8 dB). vo/<k>.wav -> vo/<k>_eq.wav"""
import json, numpy as np, soundfile as sf, scipy.signal as sg
ref, sr = sf.read("build/sep/htdemucs/com55_audio/vocals.wav"); ref = ref.mean(1) if ref.ndim > 1 else ref
ref = sg.resample_poly(ref[int(3.8*sr):int(43*sr)], 48000, sr); sr = 48000
f, Pr = sg.welch(ref, sr, nperseg=4096)
def smooth(P):
    out = np.empty_like(P)
    for i, fc in enumerate(f):
        m = (f >= fc / 2**(1/6)) & (f <= fc * 2**(1/6)); out[i] = P[m].mean() if m.any() else P[i]
    return out
Sr = smooth(Pr)
for k in json.load(open("edit/vo_lines.json")):
    y, s2 = sf.read(f"vo/{k}.wav"); _, Py = sg.welch(y, sr, nperseg=4096)
    g = np.sqrt(Sr / np.maximum(smooth(Py), 1e-20)); g /= np.sqrt((g**2 * smooth(Py)).sum() / smooth(Py).sum())
    g = np.clip(g, 10**(-8/20), 10**(8/20)); g[f < 70] = g[f >= 70][0]
    Y = np.fft.rfft(y, n=len(y)); fy = np.fft.rfftfreq(len(y), 1/sr); z = np.fft.irfft(Y * np.interp(fy, f, g), n=len(y))
    z *= np.sqrt((y**2).mean() / (z**2).mean()); sf.write(f"vo/{k}_eq.wav", np.clip(z, -0.99, 0.99), sr); print(k, "ok")
