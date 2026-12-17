"""python edit/transcribe.py in.wav out.json  (faster-whisper word timings)"""
import sys, json
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8")
import subprocess, numpy as np
aud = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout, np.float32)
segs, _ = m.transcribe(aud, word_timestamps=True, vad_filter=False, beam_size=5)
out = []
for s in segs:
    out.append({"s": round(s.start, 2), "e": round(s.end, 2), "t": s.text.strip(),
                "w": [[w.word.strip(), round(w.start, 2), round(w.end, 2)] for w in s.words]})
json.dump(out, open(sys.argv[2], "w"), indent=0)
for s in out: print(s["s"], s["e"], s["t"])
