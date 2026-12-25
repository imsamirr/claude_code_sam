"""Brand-word gate (cartoon-ads gate 7): every take of the body parts is transcribed by two models; a take passes only if both write every brand / medical word right.
    python edit/brandword.py -> build/brandword.json   (takes in vo1..voN; part A: ComfortWear x3; part B: ComfortWear x3, podiatrist-recommended, HSA/FSA)"""
import json, subprocess, re, sys, numpy as np
from pathlib import Path
from faster_whisper import WhisperModel
P = Path(__file__).resolve().parent.parent; res = {}
NEED = {"A": {"comfortwear": 3}, "B": {"comfortwear": 3, "podiatrist": 1, "hsafsa": 1}}
RX = {"comfortwear": re.compile(r"\bcomfort[\s-]?wear(?:'s|s)?\b", re.I), "podiatrist": re.compile(r"\bpodiatrist[\s-]recommended\b", re.I), "hsafsa": re.compile(r"\bh\.?\s?s\.?\s?a\.?[\s,/-]*(?:and\s)?f\.?\s?s\.?\s?a\b", re.I)}
ms = {m: WhisperModel(m, device="cpu", compute_type="int8", cpu_threads=4) for m in ("small.en", "medium.en")}
for part in ("A", "B"):
    for d in sorted(P.glob("vo[0-9]*")):
        f = d / f"{part}.wav"
        if not f.exists(): continue
        pcm = subprocess.run(["ffmpeg", "-v", "quiet", "-i", str(f), "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
        au = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768; heard = {m: " ".join(s.text.strip() for s in wm.transcribe(au, language="en")[0]) for m, wm in ms.items()}
        cnt = {m: {k: len(RX[k].findall(t)) for k in NEED[part]} for m, t in heard.items()}
        ok = all(cnt[m][k] >= n for m in cnt for k, n in NEED[part].items())
        res[f"{part}{d.name[2:]}"] = {"pass": ok, "counts": cnt, "need": NEED[part], "heard": heard}; print(part, d.name, ok, cnt, flush=True)
json.dump(res, open(P / "build" / "brandword.json", "w"), indent=1)
