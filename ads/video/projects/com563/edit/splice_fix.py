"""Replace P4 words 0-6 ("Luego, probamos los Hokas. Alrededor de $165.") in body take A with a re-recorded take
(the first read said "ciento cinco"): same voice/tag, seed 31, same tempo x1.12. Word times after the splice shift by the length change.
Keeps the old take as bodyA_final_v0.*.   python edit/splice_fix.py"""
import json, shutil, subprocess, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
D = "edit/vo_es"; src = f"{D}/fix/P4_31.mp3"
for e in ("wav", "json"): shutil.copy(f"{D}/bodyA_final.{e}", f"{D}/bodyA_final_v0.{e}")
subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", src, "-af", "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,atempo=1.12", "-ar", "48000", "-ac", "1", f"{D}/fix/P4_fix.wav"], check=True)
a, sr = sf.read(f"{D}/bodyA_final_v0.wav"); j = json.load(open(f"{D}/bodyA_final_v0.json")); ws = j["sections"]["P4"]
f, _ = sf.read(f"{D}/fix/P4_fix.wav")
t0 = ws[0]["s"] - 0.03; t1 = ws[6]["e"] + 0.03                                # cut points in the silence around the line
i0, i1 = int(t0 * sr), int(t1 * sr); fd = int(0.01 * sr)
f[:fd] *= np.linspace(0, 1, fd); f[-fd:] *= np.linspace(1, 0, fd)
pad = np.zeros(int(0.03 * sr))
new = np.concatenate([a[:i0], pad, f, pad, a[i1:]]); delta = (len(new) - len(a)) / sr
sf.write(f"{D}/bodyA_final.wav", new, sr)
m = WhisperModel("small", device="cpu", compute_type="int8")
import librosa; y = librosa.resample(f.astype(np.float32), orig_sr=sr, target_sr=16000)
fw = [w for s in m.transcribe(y, language="es", word_timestamps=True)[0] for w in s.words]
base = t0 + 0.03; span = len(f) / sr
if len(fw) >= 2:                                                                # map the 7 script words onto whisper words proportionally
    for k, w in enumerate(ws[:7]):
        q = fw[min(len(fw) - 1, round(k * (len(fw) - 1) / 6))]; w["s"] = round(base + q.start, 3); w["e"] = round(base + q.end, 3)
ws[6]["e"] = round(base + span, 3)
for sec, L in j["sections"].items():
    for w in (L[7:] if sec == "P4" else L if sec == "P5" else []): w["s"] = round(w["s"] + delta, 3); w["e"] = round(w["e"] + delta, 3)
j["dur"] = round(len(new) / sr, 3); j["fix"] = f"P4 words 0-6 re-recorded (seed 31), delta {delta:+.2f}s"
json.dump(j, open(f"{D}/bodyA_final.json", "w"), ensure_ascii=False)
print("delta", round(delta, 2), "s; new words", [(w["w"], w["s"]) for w in ws[:8]], [x.word for x in fw])
