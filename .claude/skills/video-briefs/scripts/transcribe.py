"""Free local transcription of a reference video (no Atria credits).
Usage: python3 -I transcribe.py <video.mp4|audio.wav> <out.txt> [model=small.en]
Needs ffmpeg and faster-whisper (pip install faster-whisper). PyAV file opening is broken in
cloud sessions, so audio goes through ffmpeg -> 16 kHz mono WAV -> wave + numpy.
"""
import sys, os, subprocess, tempfile, wave, numpy as np
from faster_whisper import WhisperModel
src, out = sys.argv[1], sys.argv[2]
model = sys.argv[3] if len(sys.argv) > 3 else "small.en"
wav = src
if not src.endswith(".wav"):
    wav = os.path.join(tempfile.mkdtemp(), "a.wav")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-ac", "1", "-ar", "16000", wav], check=True)
w = wave.open(wav)
a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
m = WhisperModel(model, device="cpu", compute_type="int8", cpu_threads=4)
segs, _ = m.transcribe(a, language="en", vad_filter=True, beam_size=1)
with open(out, "w") as f:
    for s in segs:
        f.write(f"[{int(s.start)//60}:{int(s.start)%60:02d}] {s.text.strip()}\n")
print("wrote", out)
