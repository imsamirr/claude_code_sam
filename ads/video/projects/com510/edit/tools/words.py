"""Word timings for every VO line: ASR word times mapped onto the SCRIPT's words (StefanBrain spelling) -> edit/words.json"""
import json, re, subprocess, difflib, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4)
L = json.load(open("edit/lines.json")); out = {}
def n(w): return re.sub(r"[^a-z0-9]", "", w.lower())
for l in L:
    src = f"gen/vo/{l['id']}.wav" if l["id"] != "H1" else "gen/test/B_omni.mp4"
    pcm = subprocess.run(["ffmpeg","-v","quiet","-i",src,"-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32)/32768
    asr = [w for s in m.transcribe(a, language="en", word_timestamps=True)[0] for w in s.words]
    script = l["text"].split()
    sm = difflib.SequenceMatcher(a=[n(w) for w in script], b=[n(w.word) for w in asr], autojunk=False)
    times = [None]*len(script)
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2-i1): times[i1+k] = (asr[j1+k].start, asr[j1+k].end)
        elif j2 > j1:  # replace: spread the asr span over the script words
            t0, t1 = asr[j1].start, asr[j2-1].end
            for k in range(i2-i1): times[i1+k] = (t0+(t1-t0)*k/(i2-i1), t0+(t1-t0)*(k+1)/(i2-i1))
    # fill gaps by interpolation
    for i in range(len(times)):
        if times[i] is None:
            p = times[i-1][1] if i and times[i-1] else 0.0
            nx = next((t[0] for t in times[i+1:] if t), p+0.3)
            times[i] = (p, max(p+0.05, nx))
    out[l["id"]] = [{"w": w, "s": round(t[0],3), "e": round(t[1],3)} for w,t in zip(script,times)]
    out[l["id"]+"_end"] = round(asr[-1].end,3) if asr else l["vo_dur"]
json.dump(out, open("edit/words.json","w"), indent=0)
print("ok", len(L))
