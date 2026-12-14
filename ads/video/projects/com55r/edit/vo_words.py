import json, subprocess, numpy as np, warnings; warnings.filterwarnings("ignore")
from faster_whisper import WhisperModel
W = WhisperModel("small.en", device="cpu", compute_type="int8"); L = json.load(open("edit/vo_lines.json")); out = {}
for k, t in L.items():
    a = np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-i",f"vo/{k}.wav","-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    segs, _ = W.transcribe(a, word_timestamps=True, initial_prompt=t)
    ws = [[w.word.strip(), round(w.start, 3), round(w.end, 3)] for s in segs for w in s.words]
    out[k] = dict(dur=round(len(a)/16000, 3), words=ws); print(k, out[k]["dur"], " ".join(f"{w}@{s:.2f}" for w, s, e in ws))
json.dump(out, open("vo/words.json", "w"), indent=1)
