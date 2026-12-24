"""Brand-word gate (v2 rule, cartoon-ads gate 7): every take that says a brand word is transcribed by two models around that word; a take passes only if both write the word acceptably.
    python edit/brandword.py -> build/brandword.json   (takes in vo1..vo3; parts H3 and A hold "Hokas")"""
import json, subprocess, re, numpy as np
from pathlib import Path
from faster_whisper import WhisperModel
P = Path(__file__).resolve().parent.parent; OK = re.compile(r"\bho[kc]a'?s\b", re.I); res = {}
ms = {m: WhisperModel(m, device="cpu", compute_type="int8", cpu_threads=4) for m in ("small.en", "medium.en")}
for part in ("H3", "A"):
    for i in (1, 2, 3):
        j = json.load(open(P / f"vo{i}/{part}.json")); w = next(x for x in j["words"] if x["w"].lower().startswith("hokas")); a, b = max(0, w["s"] - 3.0), w["e"] + 2.0
        pcm = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", f"{a:.2f}", "-t", f"{b - a:.2f}", "-i", str(P / f"vo{i}/{part}.wav"), "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
        au = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768; heard = {m: " ".join(s.text.strip() for s in wm.transcribe(au, language="en")[0]) for m, wm in ms.items()}
        res[f"{part}{i}"] = {"heard": heard, "pass": all(OK.search(t) for t in heard.values())}; print(part, i, res[f"{part}{i}"]["pass"], heard, flush=True)
json.dump(res, open(P / "build" / "brandword.json", "w"), indent=1)
