"""Picked takes -> vo/<key>.wav (48 kHz mono): silence trimmed, inner pauses capped, tempo, levelled to COM55's doctor.
python edit/make_vo.py  -> vo/vo_report.json"""
import json, subprocess, numpy as np, soundfile as sf, librosa, os
PICK = {k: f"{k}_578" for k in ["HB","HC","S","H","N","B","V","C1","P7b","P7c","P7d","P7e","P7f","P8a","P8b","P8c","P8d"]}
PICK.update(O="O_579", P7a="P7a_580", mS="mS_Brian_578", mH="mH_Brian_581", mN="mN_Brian_578", mB="mB_Brian_578", mV="mV_Brian_578", mO="mO_Brian_579")
import sys; sys.path.insert(0, "edit"); from lines import say
RAW = {"HB":5.20,"HC":6.84,"S":4.93,"H":6.73,"N":7.52,"B":5.97,"V":5.86,"C1":4.05,"P7b":6.74,"P7c":7.37,"P7d":3.80,"P7e":1.69,"P7f":5.27,"P8a":2.90,"P8b":7.85,"P8c":4.93,"P8d":1.99,"O":6.41,"P7a":3.55}   # untimed durations (1.10 x the first pass)
TEMPO = {k: round(min(1.22, max(1.08, RAW[k] / (60 * len(say(k).split()) / 195))), 3) for k in RAW}   # toward 195 wpm, natural range only
TEMPO.update({k: 1.0 for k in PICK if k.startswith("m")})
SR = 48000; os.makedirs("vo", exist_ok=True)
ref, sr0 = sf.read("build/demucs/htdemucs/com55/vocals.wav"); ref = ref.mean(1) if ref.ndim > 1 else ref
rms_doc = np.sqrt((ref[int(3.8*sr0):int(43*sr0)] ** 2).mean()); rms_male = np.sqrt((ref[int(2.56*sr0):int(3.5*sr0)] ** 2).mean())
rep = {}
for k, t in PICK.items():
    y, _ = librosa.load(f"gen/vo/{t}.mp3", sr=SR)
    iv = librosa.effects.split(y, top_db=38, frame_length=1024, hop_length=256)
    pieces = []
    for i, (a, b) in enumerate(iv):
        pieces.append(y[a:b])
        if i + 1 < len(iv): pieces.append(np.zeros(min(iv[i+1][0] - b, int(0.22 * SR))))
    z = np.concatenate([np.zeros(int(0.04*SR))] + pieces + [np.zeros(int(0.04*SR))]).astype(np.float32)
    sf.write("build/_t.wav", z, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "build/_t.wav", "-af", f"atempo={TEMPO[k]}", f"vo/{k}.wav"] if TEMPO[k] != 1.0 else ["cp", "build/_t.wav", f"vo/{k}.wav"], check=True)
    w, _ = sf.read(f"vo/{k}.wav"); w = w.mean(1) if w.ndim > 1 else w
    act = w[np.abs(w) > 0.01]; tgt = rms_male if k.startswith("m") else rms_doc
    w = w * (tgt / np.sqrt((act ** 2).mean())) * (1.0 if k.startswith("m") else 0.9); sf.write(f"vo/{k}.wav", np.clip(w, -0.99, 0.99), SR)
    rep[k] = dict(take=t, tempo=TEMPO[k], dur=round(len(w) / SR, 2)); print(k, rep[k], flush=True)
json.dump(rep, open("vo/vo_report.json", "w"), indent=1)
