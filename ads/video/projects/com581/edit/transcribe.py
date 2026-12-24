"""Word-timed transcript with faster-whisper medium. python edit/transcribe.py <wav16k> <lang> <out.json>"""
import sys, json, wave, numpy as np
from faster_whisper import WhisperModel
w = wave.open(sys.argv[1]); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
m = WhisperModel(sys.argv[4] if len(sys.argv) > 4 else "medium", device="cpu", compute_type="int8", cpu_threads=4)
segs, _ = m.transcribe(a, language=sys.argv[2], word_timestamps=True)
W = [[round(x.start, 2), round(x.end, 2), x.word.strip()] for s in segs for x in s.words]
json.dump(W, open(sys.argv[3], "w"), ensure_ascii=False); print(len(W))
