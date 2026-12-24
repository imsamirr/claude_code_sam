"""Sound for one version: the original's music stem (Demucs no_vocals, same level; lengthened by replaying a middle stretch with a
1.5 s crossfade, never slowed, so the end-card music lands on our end card) + the Spanish takes at the original voice's level;
two-pass loudnorm to -15 LUFS; muxed with the picture. python edit/mix.py H1 H2 H3 -> out/COM579_<V>.mp4"""
import sys, json, subprocess, re, numpy as np, soundfile as sf
SR = 48000; J = 70.0; XF = 1.5
m, sr0 = sf.read("build/demucs/htdemucs/com472/no_vocals.wav")
import librosa
m = librosa.resample(m.T, orig_sr=sr0, target_sr=SR).T
for v in sys.argv[1:]:
    pl = json.load(open(f"build/plan_{v}.json")); total = pl["total"]; card = pl["hook_len"] + pl["body"][-1]["t0"]; X = card - 120.167
    n = int(total * SR); bed = np.zeros((n, 2)); j = int(J * SR); x = int(XF * SR)
    a = m[:j + x].copy(); b = m[int((J - X) * SR):].copy()
    f = np.linspace(0, 1, x)[:, None]; a[j:] *= np.cos(f * np.pi / 2); b[:x] *= np.sin(f * np.pi / 2)
    bed[:len(a)] += a[:n]; L = min(n - j, len(b)); bed[j:j + L] += b[:L]
    fo = int(0.8 * SR); bed[-fo:] *= np.linspace(1, 0, fo)[:, None]
    vox = np.zeros(n)
    for k, t in pl["voice"]:
        y, _ = sf.read(f"build/vo/{k}.wav"); r = np.sqrt((y ** 2).mean()); y = y * (10 ** (-19.5 / 20) / r); s = int(t * SR); y = y[:n - s]; vox[s:s + len(y)] += y
    mix = bed + vox[:, None]; pk = np.abs(mix).max(); mix = mix / max(1, pk / 0.97)
    sf.write(f"build/mix_{v}.wav", mix, SR); sf.write(f"build/vox_{v}.wav", vox, SR)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"build/mix_{v}.wav", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    q = json.loads(re.findall(r"\{[^{}]+\}", r)[-1])
    af = f"loudnorm=I=-15:TP=-1.5:LRA=11:measured_I={q['input_i']}:measured_TP={q['input_tp']}:measured_LRA={q['input_lra']}:measured_thresh={q['input_thresh']}:offset={q['target_offset']}:linear=true"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"out/COM579_{v}_video.mp4", "-i", f"build/mix_{v}.wav", "-c:v", "copy", "-af", af, "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", f"out/COM579_{v}.mp4"], check=True)
    print(v, "total", round(total, 2), "card at", round(card, 2), "music replay", round(X, 2), "s; in", q["input_i"], "LUFS", flush=True)
