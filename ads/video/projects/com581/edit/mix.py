"""Audio. voice(hook) = the takes on the plan's timeline (48 kHz mono). python edit/mix.py voice  -> build/voice_body.wav, build/voice_H*.wav
python edit/mix.py final H1|H2|H3 -> build/audio_<H>.wav : voice + COM494 H3's own music stem (Demucs no_vocals) at its original level,
lengthened by repeating a middle stretch with crossfades (never slowed), its own ending under the end card; -15 LUFS like the original."""
import sys, json, subprocess, numpy as np, soundfile as sf
SR = 48000; FPS = 30
def voice_body():
    P = json.load(open("build/plan.json")); B = P["body"]; y = np.zeros(int(B["n"] / FPS * SR) + SR, np.float32)
    for k, at in B["audio"]:
        a, _ = sf.read(f"vo/{k}.wav", dtype="float32"); i = int(at * SR); y[i:i + len(a)] += a
    return y[:int(B["n"] / FPS * SR)]
def voice_hook(h):
    P = json.load(open("build/plan.json")); n = int(P[h]["n"] / FPS * SR); y = np.zeros(n + SR, np.float32); a, _ = sf.read(f"vo/{h}.wav", dtype="float32"); y[:len(a)] += a; return y[:n]
def xfade_loop(m, total, a, b, xf=1.5):
    """extend stereo music m to `total` samples by repeating m[a:b] with crossfades; the ending of m stays the ending"""
    X = int(xf * SR); out = m[:b].copy(); tail = m[b:]
    while len(out) + len(tail) < total:
        rep = m[a:b]; w = np.linspace(0, 1, X)[:, None]
        out = np.concatenate([out[:-X], out[-X:] * (1 - w) + m[a - X:a] * w, rep]) if a >= X else np.concatenate([out, rep])
    need = total - len(tail)
    out = out[:need] if len(out) >= need else np.concatenate([out, np.zeros((need - len(out), 2), np.float32)])
    w = np.linspace(0, 1, X)[:, None]; pre = m[b - X:b]                      # crossfade into the original ending
    out[-X:] = out[-X:] * (1 - w) + pre * w
    return np.concatenate([out, tail])
if __name__ == "__main__":
    if sys.argv[1] == "voice":
        sf.write("build/voice_body.wav", voice_body(), SR)
        for h in ("H1", "H2", "H3"): sf.write(f"build/voice_{h}.wav", voice_hook(h), SR)
        print("voice tracks written")
    else:
        h = sys.argv[2]; v = np.concatenate([voice_hook(h), voice_body()]); total = len(v)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "build/demucs/htdemucs/ref/no_vocals.wav", "-ar", str(SR), "-ac", "2", "build/music48.wav"], check=True)
        m, _ = sf.read("build/music48.wav", dtype="float32")
        mm = xfade_loop(m, total, int(40 * SR), int(150 * SR))
        mix = mm[:total] + v[:, None] * 1.08          # voice at the original vocals stem level (-16.2 dB active RMS)
        sf.write(f"build/_mix_{h}.wav", mix, SR)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"build/_mix_{h}.wav", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", str(SR), f"build/audio_{h}.wav"], check=True)
        print(h, round(total / SR, 2), "s")
