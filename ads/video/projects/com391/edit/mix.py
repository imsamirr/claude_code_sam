"""Audio + SRT + final mux for one hook.   python edit/mix.py H1  -> out/COM391_H1_final.mp4, out/COM391_H1.srt, out/COM391_H1_preview540.mp4"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
h = sys.argv[1]; P = json.load(open(f"build/plan_{h}.json")); SR = 48000; N = int(P["dur"] * SR) + SR // 10
vo = np.zeros(N, np.float32)
for a in P["audio"]:
    x, sr = sf.read(f"build/vo/{a['take']}_t.wav", dtype="float32"); assert sr == SR; i = int(a["at"] * SR); vo[i:i + len(x)] += x[:N - i]
sf.write(f"build/vo_{h}.wav", vo, SR)
# music + effects stem of the original (voice removed with Demucs), original tempo; the ad is longer in Spanish, so the stem's middle is repeated with crossfades
m, sr = sf.read("build/stems/htdemucs/H1/no_vocals.wav", dtype="float32"); 
if sr != SR:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "build/stems/htdemucs/H1/no_vocals.wav", "-ar", str(SR), "build/stems/nv48.wav"], check=True); m, sr = sf.read("build/stems/nv48.wav", dtype="float32")
need = N - len(m); X = SR * 2; out = m
if need > 0:
    a0 = int(100 * SR); seg = m[a0:a0 + need + X]            # repeat need seconds taken from 1:40 onward
    f = np.linspace(0, 1, X, dtype=np.float32)[:, None]
    head = m[:a0 + need + X].copy(); rest = m[a0:].copy()
    head[-X:] = head[-X:] * (1 - f) + rest[:X] * f; out = np.concatenate([head, rest[X:]])
out = out[:N]; fo = int(1.5 * SR); out[-fo:] *= np.linspace(1, 0, fo, dtype=np.float32)[:, None]
sf.write(f"build/music_{h}.wav", out, SR)
os.makedirs("out", exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"build/concat_{h}.txt", "-c", "copy", f"build/video_{h}.mp4"], check=True) if os.path.exists(f"build/concat_{h}.txt") else None
mixf = "[0:a]aformat=channel_layouts=stereo[v];[1:a]volume=1.0[m];[v][m]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11[a]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"build/vo_{h}.wav", "-i", f"build/music_{h}.wav", "-filter_complex", mixf, "-map", "[a]", "-ar", "48000", f"build/mix_{h}.wav"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"build/video_{h}.mp4", "-i", f"build/mix_{h}.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", f"out/COM391_{h}_final.mp4"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"out/COM391_{h}_final.mp4", "-vf", "scale=540:960", "-c:v", "libx264", "-crf", "27", "-preset", "medium", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", f"out/COM391_{h}_preview540.mp4"], check=True)
def ts(t): return "%02d:%02d:%02d,%03d" % (t // 3600, t % 3600 // 60, t % 60, round(t % 1 * 1000) % 1000)
i = 0; L = []
for r in P["rows"]:
    for c in r["chunks"]: i += 1; L.append(f"{i}\n{ts(c['s'])} --> {ts(c['e'])}\n{c['t']}\n")
open(f"out/COM391_{h}.srt", "w").write("\n".join(L)); print("wrote", f"out/COM391_{h}_final.mp4", P["dur"])
