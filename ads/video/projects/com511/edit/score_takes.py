import json, re, subprocess, numpy as np, sys, glob, warnings; warnings.filterwarnings("ignore")
sys.argv = ["x", "build/com55_audio.wav", "3.8:13.5,19.4:29.8,29.8:43.4"]; exec(open("edit/spk.py").read().split("ref = sys.argv[1]")[0])
from faster_whisper import WhisperModel
W = WhisperModel("small.en", device="cpu", compute_type="int8")
L = json.load(open("edit/vo_lines.json"))
R = [emb(load("build/com55_audio.wav", s, e)) for s, e in [(3.8,13.5),(19.4,29.8),(29.8,43.4)]]; c = np.mean(R,0); c /= np.linalg.norm(c)
norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("-", " ").replace("$160","one hundred sixty dollars").replace("160","one hundred sixty").replace("60%","sixty percent").replace("30","thirty").replace("10","ten"))
out = {}
for f in sorted(glob.glob("gen/vo/[HR][0-9]_[0-9].mp3")):
    k = f.split("/")[-1][:-4]; y = load(f)
    segs, _ = W.transcribe(y, word_timestamps=True); ws = [w for s in segs for w in s.words]
    txt = " ".join(w.word.strip() for w in ws); a, b = ws[0].start, ws[-1].end
    ok = norm(txt).split() == norm(L[k[:2]]).split()
    sim = float(emb(y) @ c); wpm = 60 * len(L[k[:2]].split()) / (b - a)
    gaps = max([ws[i+1].start - ws[i].end for i in range(len(ws)-1)] or [0])
    out[k] = dict(sim=round(sim,3), wpm=round(wpm), exact=ok, span=[round(a,2), round(b,2)], maxgap=round(gaps,2), txt=txt)
    print(f"{k} sim {sim:.3f} wpm {wpm:.0f} gap {gaps:.2f} exact {ok}  {'' if ok else txt}")
json.dump(out, open("gen/vo/scores.json","w"), indent=1)
