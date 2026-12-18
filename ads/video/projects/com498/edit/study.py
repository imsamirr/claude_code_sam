"""Study of the original: word-timed transcript, scene cuts, 1 fps sheet frames."""
import json, subprocess, sys
from faster_whisper import WhisperModel
src = "reference/SOURCE.mp4"
subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-ac","1","-ar","16000","build/src.wav"],check=True)
m = WhisperModel("medium.en", device="cpu", compute_type="int8")
import numpy as np, wave
wf=wave.open("build/src.wav"); a=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).astype(np.float32)/32768
segs, _ = m.transcribe(a, word_timestamps=True, language="en")
words=[]; sents=[]
for s in segs:
    sents.append({"t0":round(s.start,2),"t1":round(s.end,2),"text":s.text.strip()})
    for w in s.words: words.append({"w":w.word.strip(),"t0":round(w.start,2),"t1":round(w.end,2)})
json.dump({"segments":sents,"words":words},open("build/src_words.json","w"),indent=0)
for s in sents: print(f'{s["t0"]:7.2f}-{s["t1"]:7.2f} {s["text"]}')
