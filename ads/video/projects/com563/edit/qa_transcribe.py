"""Check 4: transcribe each final VO take with Whisper medium (es) -> build/qa_medium_<take>.txt"""
import os, sys, numpy as np, soundfile as sf, librosa
from faster_whisper import WhisperModel
m = WhisperModel("medium", device="cpu", compute_type="int8")
for t in sys.argv[1:]:
    a, sr = sf.read(f"edit/{os.environ.get("VODIR","vo_es")}/{t}_final.wav"); y = librosa.resample(a.astype(np.float32), orig_sr=sr, target_sr=16000)
    r, _ = m.transcribe(y, language="es", condition_on_previous_text=False)
    open(f"build/qa_medium_{os.environ.get("VODIR","vo_es")}_{t}.txt", "w").write("\n".join(f"{x.start:7.2f} {x.text.strip()}" for x in r)); print(t, "done", flush=True)
