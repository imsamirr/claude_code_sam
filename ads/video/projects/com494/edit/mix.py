"""Audio + SRT + mux for one hook: python edit/mix.py H1 -> out/COM494_H1_final.mp4, out/COM494_H1.srt, out/COM494_H1_preview540.mp4
Voice = the ElevenLabs takes at the plan's offsets; bed = the original ad's own music (Demucs no_vocals stem of COM320_HO1), same level relation as the original."""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
h = sys.argv[1]; P = json.load(open(f"build/plan_{h}.json")); SR = 48000; N = int(P["dur"] * SR)
vo = np.zeros(N, np.float32)
for a in P["audio"]:
    x, sr = sf.read(f"build/vo/{a['take']}_t.wav", dtype="float32"); assert sr == SR; i = int(a["at"] * SR); vo[i:i + len(x)] += x[:N - i]
rms = lambda x: float(np.sqrt(np.mean(x[np.abs(x) > 0.01] ** 2)))
for stem in ("vocals", "no_vocals"):
    if not os.path.exists(f"build/stems/{stem}48.wav"): subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"build/stems/htdemucs/H1/{stem}.wav", "-ar", str(SR), f"build/stems/{stem}48.wav"], check=True)
ov, _ = sf.read("build/stems/vocals48.wav", dtype="float32"); m, _ = sf.read("build/stems/no_vocals48.wav", dtype="float32")
vo *= rms(ov.mean(1)) / rms(vo)                       # our voice at the original voice's level, so the bed sits where the original editor put it
m = m[int(20.3 * SR):]                                # the original's bed from its body start (no hook stings under our new hook)
if len(m) < N: m = np.concatenate([m, m[-(N - len(m)) - SR:-SR]])
m = m[:N].copy(); fi, fo = int(0.3 * SR), int(2.0 * SR); m[:fi] *= np.linspace(0, 1, fi, dtype=np.float32)[:, None]; m[-fo:] *= np.linspace(1, 0, fo, dtype=np.float32)[:, None]
sf.write(f"build/vo_{h}.wav", vo, SR); sf.write(f"build/music_{h}.wav", m, SR); os.makedirs("out", exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"build/vo_{h}.wav", "-i", f"build/music_{h}.wav", "-filter_complex", "[0:a]aformat=channel_layouts=stereo[v];[v][1:a]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11[a]", "-map", "[a]", "-ar", "48000", f"build/mix_{h}.wav"], check=True)
open(f"build/concat_{h}.txt", "w").write(f"file 'video_{h}_hook.mp4'\nfile 'video_body.mp4'\n")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"build/concat_{h}.txt", "-c", "copy", f"build/video_{h}.mp4"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"build/video_{h}.mp4", "-i", f"build/mix_{h}.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", f"out/COM494_{h}_final.mp4"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"out/COM494_{h}_final.mp4", "-vf", "scale=540:960", "-c:v", "libx264", "-crf", "27", "-preset", "medium", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", f"out/COM494_{h}_preview540.mp4"], check=True)
ts = lambda t: "%02d:%02d:%02d,%03d" % (t // 3600, t % 3600 // 60, t % 60, round(t % 1 * 1000) % 1000); L = []; i = 0
for s in P["shots"]:
    ws = s["words"]
    if "super" in s["opts"]:                           # the SRT carries the spoken words, also where a super is on screen
        if ws: i += 1; L.append(f"{i}\n{ts(s['t0'])} --> {ts(s['t1'])}\n{' '.join(w['w'] for w in ws)}\n")
        continue
    for c in s["caps"]: i += 1; L.append(f"{i}\n{ts(c['s'])} --> {ts(c['e'])}\n{c['t']}\n")
open(f"out/COM494_{h}.srt", "w").write("\n".join(L)); print("wrote", f"out/COM494_{h}_final.mp4", P["dur"])
