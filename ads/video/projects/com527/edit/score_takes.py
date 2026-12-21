"""Pick a cloned take per line: WeSpeaker similarity to the actor's real voice (debra_pf 0-17 s, 34-48 s, 62-80 s), exact words (whisper), wpm."""
import json, re, subprocess, glob, numpy as np, onnxruntime as ort, librosa, warnings; warnings.filterwarnings("ignore")
from faster_whisper import WhisperModel
S = ort.InferenceSession("/tmp/claude-0/s/704965301448/scratchpad/models/ws.onnx")
def load(p, s=0, e=None):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", p, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    return a[int(s * 16000): int(e * 16000) if e else None]
def emb(y):
    m = librosa.feature.melspectrogram(y=y * 32768, sr=16000, n_fft=512, win_length=400, hop_length=160, n_mels=80, power=2.0, center=False)
    f = np.log(np.maximum(m, 1e-10)).T; f -= f.mean(0); e = S.run(None, {"feats": f[None].astype(np.float32)})[0][0]; return e / np.linalg.norm(e)
R = [emb(load("gen/actors/debra_pf.mov", s, e)) for s, e in [(0, 17), (34, 48), (62, 80)]]; c = np.mean(R, 0); c /= np.linalg.norm(c)
print("real-vs-real", [round(float(R[i] @ R[j]), 2) for i in range(3) for j in range(i + 1, 3)])
W = WhisperModel("small.en", device="cpu", compute_type="int8")
L = {r["id"]: r["text"] for r in json.load(open("edit/vo_script.json"))}
def norm(s):
    s = s.lower().replace("-", " ").replace("$140 to $165", "140 to 165").replace("$", "").replace("31st", "31").replace("thirty first", "31").replace("60%", "60").replace("sixty percent", "60").replace("%", "")
    s = s.replace("comfort wear", "comfortwear").replace("h.s.a.", "hsa").replace("f.s.a.", "fsa").replace("h s a", "hsa").replace("f s a", "fsa").replace("thirty day", "30 day").replace("a hundred and forty", "140").replace("one hundred and forty", "140").replace("a hundred and sixty five dollars", "165").replace("one hundred and sixty five dollars", "165").replace("165 dollars", "165")
    return re.sub(r"[^a-z0-9 ]", "", s).split()
out = {}
for f in sorted(glob.glob("gen/vo/[HP]*_[0-9].wav")):
    k = f.split("/")[-1][:-4]; line = k.rsplit("_", 1)[0]; y = load(f)
    segs, _ = W.transcribe(y, word_timestamps=True, language="en"); ws = [w for s in segs for w in s.words]
    txt = " ".join(w.word.strip() for w in ws); a, b = ws[0].start, ws[-1].end
    hn, ln = norm(txt), norm(L[line]); import difflib; ratio = difflib.SequenceMatcher(a=hn, b=ln).ratio()
    out[k] = dict(sim=round(float(emb(y) @ c), 3), wpm=round(60 * len(L[line].split()) / (b - a)), words=round(ratio, 3), maxgap=round(max([ws[i + 1].start - ws[i].end for i in range(len(ws) - 1)] or [0]), 2), txt=txt)
    print(k, out[k]["sim"], out[k]["wpm"], out[k]["words"], out[k]["maxgap"], "" if ratio > 0.97 else txt)
json.dump(out, open("gen/vo/scores.json", "w"), indent=1)
