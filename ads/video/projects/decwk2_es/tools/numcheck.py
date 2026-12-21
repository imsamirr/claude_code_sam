"""Whisper medium on every take that holds a number; prints script vs heard. python numcheck.py <k>"""
import json, re, sys, subprocess
import numpy as np
from faster_whisper import WhisperModel
k = sys.argv[1]; es = json.load(open(f"{k}/build/es.json"))["lines"]
m = WhisperModel("medium", device="cpu", compute_type="int8", cpu_threads=4); out = {}
for sid, t in es.items():
    if not re.search(r"\d", t): continue
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", f"{k}/build/vo/{sid}.wav", "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, np.float32)
    segs, _ = m.transcribe(a, language="es", beam_size=5)
    h = " ".join(s.text.strip() for s in segs); out[sid] = {"script": t, "heard": h}
    print(sid, "|", t, "|", h, flush=True)
json.dump(out, open(f"{k}/build/numcheck.json", "w"), ensure_ascii=False, indent=0)
