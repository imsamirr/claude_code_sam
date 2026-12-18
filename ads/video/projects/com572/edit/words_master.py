"""Word timings of a COM483 master's voice stem: python edit/words_master.py m1 -> build/words_m1.json"""
import json, subprocess, sys, numpy as np
from faster_whisper import WhisperModel
k = sys.argv[1]; f = f"build/demucs/htdemucs/{k}/vocals.wav"
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", f, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
wm = WhisperModel("small.en", device="cpu", compute_type="int8")
segs, _ = wm.transcribe(a, word_timestamps=True, language="en")
ww = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words]
json.dump(ww, open(f"build/words_{k}.json", "w")); print(k, len(ww), "words")
