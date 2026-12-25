"""Word-level transcript of a video: python edit/transcribe.py <in.mp4> <out.json> [model]"""
import json, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
src, out = sys.argv[1], sys.argv[2]
model = sys.argv[3] if len(sys.argv) > 3 else "medium.en"
m = WhisperModel(model, device="cpu", compute_type="int8", cpu_threads=4)
pcm = subprocess.run(["ffmpeg", "-v", "quiet", "-i", src, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
segs, info = m.transcribe(np.frombuffer(pcm, np.int16).astype(np.float32) / 32768.0, word_timestamps=True, vad_filter=False, condition_on_previous_text=False)
words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in (s.words or [])]
json.dump(words, open(out, "w"), indent=0)
print(len(words), "words")
