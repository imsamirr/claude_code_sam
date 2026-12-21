"""Step 4 (spanish-ads): place each Spanish sentence in its original span and mix with the original music+effects stem.
    python mix.py <k>  -> <k>/build/timeline.json, <k>/build/mix.wav (48 kHz stereo)
Each sentence starts where the English one started (or 0.12 s after the previous Spanish one ends). A sentence longer than the
room before the next one is sped up (atempo) to at most MAXT; anything left over pushes the next sentence later (logged as drift).
The voice is set to the loudness of the original voice stem; the music+effects stem is used as it is."""
import json, subprocess, sys, os
import numpy as np, soundfile as sf, pyloudnorm as pyln
k = sys.argv[1]; MAXT = 1.15; SR = 48000; GAP = 0.12
sents = json.load(open(f"{k}/build/sentences.json")); vo = json.load(open(f"{k}/build/vo/vo.json"))
dur_video = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{k}/reference/ORIGINAL_EN.mp4"], capture_output=True, text=True).stdout)
FIT = {r["id"]: r for r in json.load(open(f"{k}/build/fit.json"))}
TL = []
for s in sents:
    r = FIT[s["id"]]; d = vo[s["id"]]["dur"] / r["tempo"]
    TL.append({"id": s["id"], "en_s": s["s"], "en_e": s["e"], "start": r["start"], "dur": round(d, 3), "tempo": r["tempo"], "late": round(r["start"] - s["s"], 3), "overrun": max(0, r["lag"])})
json.dump(TL, open(f"{k}/build/timeline.json", "w"), indent=0)
n = int(dur_video * SR) + SR; voice = np.zeros(n, np.float32)
for r in TL:
    af = f"atempo={r['tempo']}," if r["tempo"] > 1.0 else ""
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", f"{k}/build/vo/{r['id']}.wav", "-af", f"{af}aresample={SR}", "-f", "f32le", "-ac", "1", "-"], capture_output=True).stdout, np.float32)
    i0 = int(r["start"] * SR); voice[i0:i0 + len(a)] += a[:n - i0]
mus, sr = sf.read(f"{k}/build/stems/no_vocals.wav", dtype="float32")
ref, _ = sf.read(f"{k}/build/stems/vocals.wav", dtype="float32")
if sr != SR:
    import librosa
    mus = librosa.resample(mus.T, orig_sr=sr, target_sr=SR).T; ref = librosa.resample(ref.T, orig_sr=sr, target_sr=SR).T
meter = pyln.Meter(SR)
gain_db = meter.integrated_loudness(ref.mean(1) if ref.ndim > 1 else ref) - meter.integrated_loudness(voice[:len(ref)])
voice *= 10 ** (gain_db / 20)
sf.write(f"{k}/build/vo_only.wav", voice[:int(dur_video * SR)], SR)
m = np.zeros((n, 2), np.float32); m[:len(mus)] += mus[:n]; m += voice[:, None]
m = m[:int(dur_video * SR)]
peak = np.abs(m).max()
if peak > 0.98: m *= 0.98 / peak
sf.write(f"{k}/build/mix.wav", m, SR)
late = max(r["late"] for r in TL); sped = [r for r in TL if r["tempo"] > 1.0]
print(k, f"voice gain {gain_db:+.1f} dB; sped {len(sped)} sentences (max {max([r['tempo'] for r in TL]):.2f}); max late {late:.2f}s; overruns",
      [(r["id"], r["overrun"]) for r in TL if r["overrun"] > 0])
