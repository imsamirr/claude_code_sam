"""ASR every gen/vo/<id>.wav and diff against lines.json (numbers/brand normalised)."""
import json, re, subprocess, numpy as np, sys
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4)
N = {"12": "twelve", "7": "seven", "2": "two", "8": "eight", "3": "three", "200": "two hundred", "165": "one hundred and sixty five",
     "60": "sixty", "30": "thirty", "%": " percent"}
def norm(s):
    s = s.lower().replace("comfortorthowear.com", "comfort ortho wear dot com").replace("comfortwear", "comfort wear").replace("comfort-wear","comfort wear")
    s = s.replace("$", "").replace("-", " ")
    for a, b in N.items(): s = re.sub(rf"\b{re.escape(a)}\b" if a.isdigit() else re.escape(a), b, s)
    s = s.replace("a hundred", "one hundred").replace("hundred and", "hundred")
    return re.sub(r"[^a-z ]", "", s).split()
L = json.load(open("edit/lines.json")); only = set(sys.argv[1:]); bad = []
for l in L:
    if only and l["id"] not in only: continue
    pcm = subprocess.run(["ffmpeg","-v","quiet","-i",f"gen/vo/{l['id']}.wav","-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32)/32768
    got = " ".join(s.text for s in m.transcribe(a, language="en")[0])
    g, w = norm(got), norm(l["text"])
    if g != w: bad.append(l["id"]); print("DIFF", l["id"], "| want:", " ".join(w), "| got:", " ".join(g))
print("checked", len(L) if not only else len(only), "diffs", bad)
