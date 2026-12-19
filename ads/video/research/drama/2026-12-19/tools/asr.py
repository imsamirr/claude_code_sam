import numpy as np, wave
import sys, json
from faster_whisper import WhisperModel
def load(f):
    w=wave.open(f); return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
m = WhisperModel("medium", device="cpu", compute_type="int8", cpu_threads=3)
for p in sys.argv[1:]:
    segs, info = m.transcribe(load(p + "/a16.wav"), language="en", word_timestamps=True, vad_filter=False, beam_size=5)
    out = []
    for s in segs:
        out.append(dict(start=s.start, end=s.end, text=s.text, words=[dict(s=w.start, e=w.end, w=w.word, p=w.probability) for w in s.words]))
    json.dump(out, open(p + "/asr.json", "w"))
    with open(p + "/asr.txt", "w") as f:
        for s in out: f.write(f"[{s['start']:7.2f}-{s['end']:7.2f}] {s['text'].strip()}\n")
    print("done", p, flush=True)
