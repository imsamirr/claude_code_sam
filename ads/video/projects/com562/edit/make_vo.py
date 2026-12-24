"""Chosen clone takes -> vo/<line>.wav: trim, cap pauses, speed to target wpm, level to the doctor's take. python edit/make_vo.py"""
import json, subprocess, numpy as np, soundfile as sf, os, warnings; warnings.filterwarnings("ignore")
from faster_whisper import WhisperModel
PICK = {"S":"S_2","H":"H_2","N":"N_1","B":"B_2","V":"V_2","G":"G_2","A":"A_2","T":"T_1","K":"K_1","P":"P_1","O":"O_2","R":"R_3","L":"L_2"}
TARGET = {k: 200 for k in PICK}; TARGET.update(S=215, H=215, N=215, B=210, V=210, P=170, O=180, R=185, L=160)
L = json.load(open("edit/vo_lines.json")); os.makedirs("vo", exist_ok=True)
W = WhisperModel("small.en", device="cpu", compute_type="int8")
ref, sr0 = sf.read("build/demucs/htdemucs/com55/vocals.wav"); ref = ref.mean(1) if ref.ndim > 1 else ref
ref_rms = np.sqrt((ref[int(3.8*sr0):int(43*sr0)] ** 2).mean())
def pcm(p, sr=44100):
    return np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-i",p,"-f","s16le","-ac","1","-ar",str(sr),"-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
out = {}
for k, take in PICK.items():
    a = pcm(f"gen/vo/{take}.mp3"); sr = 44100
    segs, _ = W.transcribe(pcm(f"gen/vo/{take}.mp3", 16000), word_timestamps=True)
    ws = [w for s in segs for w in s.words]
    pieces = []; pad = 0.06; PREV_KEEP = 0.0
    for i, w in enumerate(ws):
        s = max(0, w.start - (pad if i == 0 else 0)); e = w.end
        nxt = ws[i+1].start if i + 1 < len(ws) else e + pad
        gap = nxt - e
        keep = min(gap, 0.22 if w.word.strip()[-1:] in ",." else 0.08)   # cap pauses
        # v4 (Mica: the VO may be saying "jamming"): whisper's word start sits after a soft onset ("cr"), so cutting at it clipped
        # "cramming" to "jamming". After a punctuation pause, 0.07 s of the pause is taken from just BEFORE the next word instead
        # of just after this one: same total length (the lip-sync stays valid), the onset survives.
        pre = 0.07 if (i > 0 and PREV_KEEP >= 0.2 and (s - ws[i-1].end) >= PREV_KEEP + 0.0) else 0.0
        if pre: pieces[-1] = pieces[-1][:len(pieces[-1]) - int(pre*sr)]; s = s - pre
        PREV_KEEP = keep
        pieces.append(a[int(s*sr): int((e + keep)*sr)])
    y = np.concatenate(pieces)
    nwords = len(L[k].split()); dur = len(y) / sr
    f = min(1.32, max(1.0, (60 * nwords / TARGET[k]) and dur / (60 * nwords / TARGET[k])))
    tmp = f"build/_{k}.wav"; sf.write(tmp, y, sr)
    subprocess.run(["ffmpeg","-v","error","-y","-i",tmp,"-af",f"atempo={f:.3f}","-ar","48000",f"vo/{k}.wav"], check=True)
    z, _ = sf.read(f"vo/{k}.wav"); z = z * (ref_rms / np.sqrt((z**2).mean())); sf.write(f"vo/{k}.wav", np.clip(z, -0.99, 0.99), 48000)
    out[k] = dict(take=take, tempo=round(f, 3), dur=round(len(z)/48000, 2), wpm=round(60*nwords/(len(z)/48000)))
    print(k, out[k], flush=True)
json.dump(out, open("vo/vo_report.json", "w"), indent=1)
