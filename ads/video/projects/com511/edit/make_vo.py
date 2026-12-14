"""Chosen clone takes -> vo/<line>.wav: trim, cap pauses, speed to target wpm, level to the doctor's take. python edit/make_vo.py"""
import json, subprocess, numpy as np, soundfile as sf, os, warnings; warnings.filterwarnings("ignore")
from faster_whisper import WhisperModel
PICK = {"H1": "H1_3", "H2": "H2_2", "H3": "H3_1", "R1": "R1_3", "R2": "R2_8", "R3": "R3_2", "R4": "R4_5", "R5": "R5_1"}
TARGET = {"H1": 175, "H2": 178, "H3": 178, "R1": 200, "R2": 200, "R3": 195, "R4": 175, "R5": 185}
L = json.load(open("edit/vo_lines.json")); os.makedirs("vo", exist_ok=True)
W = WhisperModel("small.en", device="cpu", compute_type="int8")
ref, sr0 = sf.read("build/sep/htdemucs/com55_audio/vocals.wav"); ref = ref.mean(1) if ref.ndim > 1 else ref
ref_rms = np.sqrt((ref[int(3.8*sr0):int(43*sr0)] ** 2).mean())
def pcm(p, sr=44100):
    return np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-i",p,"-f","s16le","-ac","1","-ar",str(sr),"-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
out = {}
for k, take in PICK.items():
    a = pcm(f"gen/vo/{take}.mp3"); sr = 44100
    segs, _ = W.transcribe(pcm(f"gen/vo/{take}.mp3", 16000), word_timestamps=True)
    ws = [w for s in segs for w in s.words]
    pieces = []; pad = 0.06
    for i, w in enumerate(ws):
        s = max(0, w.start - (pad if i == 0 else 0)); e = w.end
        nxt = ws[i+1].start if i + 1 < len(ws) else e + pad
        gap = nxt - e
        keep = min(gap, 0.22 if w.word.strip()[-1:] in ",." else 0.08)   # cap pauses
        pieces.append(a[int(s*sr): int((e + keep)*sr)])
    y = np.concatenate(pieces)
    nwords = len(L[k].split()); dur = len(y) / sr
    f = min(1.25, max(1.0, (60 * nwords / TARGET[k]) and dur / (60 * nwords / TARGET[k])))
    tmp = f"build/_{k}.wav"; sf.write(tmp, y, sr)
    subprocess.run(["ffmpeg","-v","error","-y","-i",tmp,"-af",f"atempo={f:.3f}","-ar","48000",f"vo/{k}.wav"], check=True)
    z, _ = sf.read(f"vo/{k}.wav"); z = z * (ref_rms / np.sqrt((z**2).mean())); sf.write(f"vo/{k}.wav", np.clip(z, -0.99, 0.99), 48000)
    out[k] = dict(take=take, tempo=round(f, 3), dur=round(len(z)/48000, 2), wpm=round(60*nwords/(len(z)/48000)))
    print(k, out[k], flush=True)
json.dump(out, open("vo/vo_report.json", "w"), indent=1)
