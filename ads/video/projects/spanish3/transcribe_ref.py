"""Word-timed transcript of each English original (faster-whisper small.en) -> <k>/build/words.json + transcript.txt"""
import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4)
for k in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{k}/reference/ORIGINAL_EN.mp4", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    segs, _ = m.transcribe(np.frombuffer(raw, np.float32), word_timestamps=True, vad_filter=False, beam_size=5)
    segs = list(segs)
    words = [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)} for s in segs for w in s.words]
    json.dump(words, open(f"{k}/build/words.json", "w"))
    open(f"{k}/build/transcript.txt", "w").write("\n".join(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text.strip()}" for s in segs))
    print(k, len(words), "words", flush=True)
