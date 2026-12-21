"""Audio per ad -> <k>/build/mix.wav.  VID1: the original soundtrack untouched (Sarah takes the original narrator's voice).
VID2: the male STS voice set to the original voice stem's level, over the original music stem (Demucs), then loudness-matched
to the original ad (integrated LUFS measured with ffmpeg loudnorm).   python mix.py <k>"""
import sys, json, subprocess, numpy as np, librosa, soundfile as sf
k = sys.argv[1]; SR = 44100
def lufs(p):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "loudnorm=print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(json.loads(r[r.rindex("{"):])["input_i"])
orig = f"{k}/reference/ORIGINAL_EN.mp4"
if k == "vid1":
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", orig, "-vn", "-ac", "2", "-ar", str(SR), f"{k}/build/mix.wav"], check=True)
else:
    v0, _ = librosa.load(f"{k}/build/stems/vocals.wav", sr=SR, mono=True); vm, _ = librosa.load(f"{k}/build/male_vo.mp3", sr=SR, mono=True)
    mus, _ = librosa.load(f"{k}/build/stems/no_vocals.wav", sr=SR, mono=False)
    rms = lambda x: np.sqrt(np.mean(x[np.abs(x) > 1e-3] ** 2))
    vm = vm * (rms(v0) / rms(vm)); n = mus.shape[1]; vm = np.pad(vm, (0, max(0, n - len(vm))))[:n]
    mix = mus + vm[None, :]; sf.write(f"{k}/build/mix_raw.wav", mix.T, SR)
    target = lufs(orig); got = lufs(f"{k}/build/mix_raw.wav")
    for a in range(3):          # gain then a brick-wall limiter (peaks of the summed stems), re-measured until within 0.3 LU
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{k}/build/mix_raw.wav", "-af", f"volume={target - got:.2f}dB,alimiter=limit=0.93:attack=2:release=50:level=false",
                        f"{k}/build/mix.wav"], check=True)
        m = lufs(f"{k}/build/mix.wav")
        if abs(m - target) < 0.3: break
        got -= (target - m)
    print("target LUFS", target)
print(k, "mix ok", round(lufs(f"{k}/build/mix.wav"), 2), "LUFS")
