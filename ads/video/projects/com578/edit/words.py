"""Word timings for every final Spanish line: Whisper medium word timestamps on vo/<key>.wav, mapped onto the brief's own words
(digits and spelled numbers normalised) so captions show the brief's spelling. Also the word-for-word check of every final take.
python edit/words.py -> vo/words.json, vo/words_check.txt"""
import json, re, difflib, sys, numpy as np, librosa
from faster_whisper import WhisperModel
sys.path.insert(0, "edit"); from lines import DOC, MALE
NUM = {"2": "dos", "3": "tres", "4": "cuatro", "10": "diez", "60": "sesenta", "200": "doscientos", "30": "treinta", "500000": "quinientasmil", "500,000": "quinientasmil", "500.000": "quinientasmil"}
def norm(w):
    w = w.lower().strip("¿?¡!.,:;\"'"); w = w.replace("%", "porciento")
    for k, v in NUM.items():
        if w.replace("porciento", "") == k.replace(",", "").replace(".", "") or w.replace("porciento", "") == k: w = w.replace(k.replace(",", "").replace(".", ""), v) if k.isdigit() else v
    return re.sub(r"[^a-záéíóúñü]", "", w)
wm = WhisperModel("medium", device="cpu", compute_type="int8")
out, rep = {}, []
for k, txt in {**DOC, **MALE}.items():
    y, _ = librosa.load(f"vo/{k}.wav", sr=16000)
    segs, _ = wm.transcribe(y, language="es", word_timestamps=True)
    ws = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    bt = txt.split(); a = [norm(x) for x in bt]; b = [norm(x[0]) for x in ws]
    times = [None] * len(bt)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes():
        if tag in ("equal", "replace") and j2 > j1:
            for n, i in enumerate(range(i1, i2)):
                j = j1 + min(n * (j2 - j1) // max(1, i2 - i1), j2 - j1 - 1); jl = j1 + min((n + 1) * (j2 - j1) // max(1, i2 - i1), j2 - j1) - 1
                times[i] = [ws[j][1], ws[max(j, jl)][2]]
    known = [i for i, t in enumerate(times) if t]
    for i, t in enumerate(times):                                     # interpolate any brief word Whisper did not return
        if t is None:
            p = max([x for x in known if x < i], default=None); q = min([x for x in known if x > i], default=None)
            s = times[p][1] if p is not None else 0.0; e = times[q][0] if q is not None else len(y) / 16000
            times[i] = [s, e]
    out[k] = [[w, round(t[0], 3), round(t[1], 3)] for w, t in zip(bt, times)]
    m = difflib.SequenceMatcher(a=a, b=b).ratio(); rep.append(f"{k}\t{m:.3f}\t{' '.join(x[0] for x in ws)}")
    print(rep[-1], flush=True)
json.dump(out, open("vo/words.json", "w"), ensure_ascii=False, indent=0); open("vo/words_check.txt", "w").write("\n".join(rep) + "\n")
