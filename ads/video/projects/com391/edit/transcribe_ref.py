"""Word-timed transcript of the English originals (faster-whisper small.en; audio piped through ffmpeg)."""
import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4)
for h in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"reference/COM320_{h}_EN.mp4", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.float32)
    segs, _ = m.transcribe(a, word_timestamps=True, vad_filter=False, beam_size=5)
    words = [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)} for s in segs for w in s.words]
    json.dump(words, open(f"build/ref/{h}_words.json", "w"))
    print(h, len(words), "words", flush=True)
