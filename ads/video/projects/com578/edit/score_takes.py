"""Per take: number-normalised word match against the brief's words (the words.py normaliser), median pitch, raw length. Flags takes
whose pitch sits > 1.5 semitones from the doctor's body median (DOCSWAP1: "her tone of voice changes"). python edit/score_takes.py"""
import json, re, difflib, sys, glob, numpy as np, librosa
sys.path.insert(0, "edit"); from lines import DOC, MALE
N = {"2": "dos", "3": "tres", "4": "cuatro", "10": "diez", "60": "sesenta", "200": "doscientos", "30": "treinta", "500000": "quinientas mil", "500.000": "quinientas mil", "500,000": "quinientas mil", "60%": "sesenta por ciento", "$200": "doscientos dólares", "2.": "dos", "3.": "tres"}
def norm(t):
    t = t.lower().replace("hsa", "hache ese a").replace("fsa", "efe ese a")
    ws = []
    for w in t.split():
        w2 = w.strip("¿?¡!.,:;\"'"); w2 = N.get(w2, w2); ws += [re.sub(r"[^a-záéíóúñü]", "", x) for x in w2.split()]
    return [w for w in ws if w]
chk = json.load(open("gen/vo/check.json")); out = {}
for f in sorted(glob.glob("gen/vo/*_59[0-9].mp3")):
    k = f.split("/")[-1].split("_")[0]; txt = {**DOC, **MALE}[k]; hyp = chk.get(f, {}).get("hyp", "")
    y, sr = librosa.load(f, sr=16000); y, _ = librosa.effects.trim(y, top_db=38)
    f0, vf, _ = librosa.pyin(y, fmin=70 if k[0] == "m" else 110, fmax=400, sr=sr); v = f0[vf & ~np.isnan(f0)]
    out[f] = dict(key=k, match=round(difflib.SequenceMatcher(a=norm(txt), b=norm(hyp)).ratio(), 3), f0=round(float(np.median(v)), 1) if len(v) else 0, dur=round(len(y) / sr, 2), hyp=hyp)
body = np.median([v["f0"] for v in out.values() if v["key"][0] != "m"])
for f, v in out.items():
    v["st"] = round(float(12 * np.log2(v["f0"] / body)), 1) if v["f0"] and v["key"][0] != "m" else None
    print(f.split("/")[-1][:-4], v["match"], v["f0"], v["st"], v["dur"], "" if v["match"] == 1 else "| " + v["hyp"][:110])
print("body median", body); json.dump(out, open("gen/vo/scores.json", "w"), ensure_ascii=False, indent=1)
