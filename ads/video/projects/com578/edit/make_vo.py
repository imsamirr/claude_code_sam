"""Picked takes -> vo/<key>.wav (48 kHz mono): silence trimmed, inner pauses capped, tempo, levelled to COM55's doctor.
python edit/make_vo.py  -> vo/vo_report.json"""
import json, subprocess, numpy as np, soundfile as sf, librosa, os
# revision 2 (Charlotte; picked in edit/score_takes.py by exact words, then pitch within 1.5 st of her body median 170 Hz)
PICK = dict(HB="HB_591", HC="HC_590", S="S_591", H="H_590", N="N_592", B="B_590", V="V_590", O="O_590", C1="C1_590", P7a="P7a_591", P7b="P7b_590",
            P7c="P7c_590", P7d="P7d_591", P7e="P7e_591", P7f="P7f_592", P8a="P8a_590", P8b="P8b_593", P8c="P8c_591", P8d="P8d_592",
            mS="mS_Brian_593", mH="mH_Brian_593", mN="mN_Brian_592", mB="mB_Brian_591", mV="mV_Brian_590", mO="mO_Brian_590")
import sys; sys.path.insert(0, "edit"); from lines import say
SC = json.load(open("gen/vo/scores.json")); RAW = {k: SC[f"gen/vo/{t}.mp3"]["dur"] for k, t in PICK.items() if not k.startswith("m")}
TMIN, TMAX = 1.0, 1.10   # revision 2: a calmer read (less hurried = less young) that keeps the user's 92-95 s
TEMPO = {k: round(min(TMAX, max(TMIN, RAW[k] / (60 * len(say(k).split()) / 195))), 3) for k in RAW}   # toward 195 wpm, natural range only
TEMPO.update({k: 1.0 for k in PICK if k.startswith("m")}); TEMPO["HC"] = min(TEMPO["HC"], 1.10)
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
