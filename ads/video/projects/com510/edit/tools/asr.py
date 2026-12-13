"""Word-level transcript of clips: python asr.py a.mp4 [b.mp4 ...] -> prints text with word timings."""
import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4)
for f in sys.argv[1:]:
    pcm = subprocess.run(["ffmpeg","-v","quiet","-i",f,"-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32)/32768
    segs, _ = m.transcribe(a, word_timestamps=True, language="en")
    ws = [w for s in segs for w in s.words]
    print(f, "|", " ".join(w.word.strip() for w in ws), "|", f"{ws[0].start:.2f}-{ws[-1].end:.2f}" if ws else "-")
