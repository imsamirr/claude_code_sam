"""v2 audio + SRT + mux.   python edit/mix2.py H1 -> out/COM391_H1_final.mp4, out/COM391_H1.srt
Voice: each Spanish sentence placed at the start of its original span (row tempo from plan2). Music and effects: the original's stem (voice removed with Demucs)
at its original level, slowed only under the sentences whose picture is slowed, so it stays in step with the picture. Voice level matched to the original voice."""
import json, os, subprocess, sys, re
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__)); from plan2 import END_SRC
h = sys.argv[1]; P = json.load(open(f"build/plan2_{h}.json")); SR = 48000; N = int(P["dur"] * SR) + 2; RAW = 1.06; LEAD = 0.05
def run(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
if not os.path.exists("build/stems/nv48.wav"): run("-i", "build/stems/htdemucs/H1/no_vocals.wav", "-ar", str(SR), "build/stems/nv48.wav")
if not os.path.exists("build/stems/vox48.wav"): run("-i", "build/stems/htdemucs/H1/vocals.wav", "-ar", str(SR), "-ac", "1", "build/stems/vox48.wav")
stem, _ = sf.read("build/stems/nv48.wav", dtype="float32"); vox, _ = sf.read("build/stems/vox48.wav", dtype="float32")
def tempo(x, f):
    if abs(f - 1) < 1e-3: return x
    sf.write("build/_t_in.wav", x, SR); fl = []; g = f
    while g < 0.5: fl.append("atempo=0.5"); g /= 0.5
    fl.append(f"atempo={g:.6f}"); run("-i", "build/_t_in.wav", "-af", ",".join(fl), "build/_t_out.wav"); return sf.read("build/_t_out.wav", dtype="float32")[0]
vo = np.zeros(N, np.float32); mu = np.zeros((N, 2), np.float32)
for r in P["rows"]:
    x, _ = sf.read(f"build/vo/{r['take']}_tight.wav", dtype="float32"); seg = x[int(r["a0"] * RAW * SR):int(r["a1"] * RAW * SR)].copy()
    fd = int(0.008 * SR); seg[:fd] *= np.linspace(0, 1, fd); seg[-fd:] *= np.linspace(1, 0, fd); seg = tempo(seg, r["tempo"])
    i = int((r["o0"] + LEAD) * SR); vo[i:i + len(seg)] += seg[:N - i]
    o0, o1 = int(r["o0"] * SR), int(r["o1"] * SR)
    if r["src0"] is None: m = stem[int(3.0 * SR):int(3.0 * SR) + (o1 - o0)]                  # new opening: the bed carries on under it
    else: m = tempo(stem[int(r["src0"] * SR):int(r["src1"] * SR)], 1 / r["k"])
    m = m[:o1 - o0]; mu[o0:o0 + len(m)] += m
e0 = int(P["end_card"] * SR); m = stem[int(END_SRC[0] * SR):]; mu[e0:e0 + len(m)] += m[:N - e0]
# voice level = the original voice's level (RMS over speech)
def speech_rms(x): 
    fr = x[:len(x) // 4800 * 4800].reshape(-1, 4800); e = np.sqrt((fr ** 2).mean(1)); return float(np.sqrt((e[e > e.max() * 0.1] ** 2).mean()))
g = speech_rms(vox) / speech_rms(vo) * 1.07      # x1.07 brings the Spanish voice to the original voice stem's LUFS (-20.1 vs -19.5 without it)
mix = mu + (vo * g)[:, None]
pk = np.abs(mix).max()
if pk > 0.89: mix *= 0.89 / pk
sf.write(f"build/v2_mix_{h}.wav", mix, SR); sf.write(f"build/v2_vo_{h}.wav", vo * g, SR)
open(f"build/v2_concat_{h}.txt", "w").write(f"file 'v2_{h}.mp4'\nfile 'v2_body.mp4'\n")
run("-f", "concat", "-safe", "0", "-i", f"build/v2_concat_{h}.txt", "-c", "copy", f"build/v2_video_{h}.mp4")
os.makedirs("out", exist_ok=True)
run("-i", f"build/v2_video_{h}.mp4", "-i", f"build/v2_mix_{h}.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", f"out/COM391_{h}_final.mp4")
# SRT: one cue per caption element, at the time it is on screen
E = {e["id"]: e for e in json.load(open("build/elements.json"))}; cues = []
def ts(t): return "%02d:%02d:%02d,%03d" % (t // 3600, t % 3600 // 60, t % 60, round(t % 1 * 1000) % 1000)
for r in P["rows"]:
    if "els" in r:
        for x in r["els"]:
            e = E[x["id"]]; s = r["o0"] + (e["F0"] / 30 - r["src0"]) * r["k"]; t = r["o0"] + (e["F1"] / 30 - r["src0"]) * r["k"]
            if cues and cues[-1][2] == x["es"] and abs(cues[-1][1] - s) < 0.05: cues[-1][1] = t
            else: cues.append([s, t, x["es"]])
    else:
        sys.path.insert(0, "edit"); from build2 import hook_chunks
        for c in hook_chunks(r["words"]): cues.append([max(0, c["s"]), c["e"], c["t"]])
open(f"out/COM391_{h}.srt", "w").write("\n".join(f"{i + 1}\n{ts(s)} --> {ts(t)}\n{x}\n" for i, (s, t, x) in enumerate(cues)))
print("wrote", f"out/COM391_{h}_final.mp4", round(P["dur"], 2), "voice gain", round(g, 2))
