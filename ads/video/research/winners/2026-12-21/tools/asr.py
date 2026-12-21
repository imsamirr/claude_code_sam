import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=2)
for v in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg","-v","quiet","-i",f"media/{v}.mp4","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32)/32768
    segs, _ = m.transcribe(a, word_timestamps=True)
    words = [{"w": w.word.strip(), "s": round(w.start,2), "e": round(w.end,2)} for s in segs for w in s.words]
    json.dump(words, open(f"out/{v}.words.json","w"))
    print(v, len(words), flush=True)
