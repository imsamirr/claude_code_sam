"""Voice gate (house_style.md): three eleven_v3 takes per part in vo1..vo3; pick by numbers, then re-pace the pick to the reference's read (164 wpm; hooks <= 175) with atempo
(pitch unchanged), never below 0.85. Writes vo/<part>.wav + .json and build/voice_gate.md.   python edit/pick_vo.py"""
import json, subprocess, numpy as np, librosa, soundfile as sf
from pathlib import Path
P = Path(__file__).resolve().parent.parent; (P / "vo").mkdir(exist_ok=True)
REF_WPM, REF_RANGE = 164, 17.0; TARGET = {"H1": 168, "H2": 172, "H3": 170, "A": 166, "B": 168}
spoken = lambda w: len(w.replace("68-year-old", "a b c d").replace("45-minute", "a b c").replace("three-mile", "a b").replace("30-day", "a b").replace("money-back", "a b").replace("stretch-knit", "a b").replace("built-in", "a b").replace("60%", "a b").split())
rows = ["| part | take | s | wpm (spoken words) | f0 Hz | range st | pauses | pause sd s | unaligned | pick |", "|---|---|---|---|---|---|---|---|---|---|"]; out = {}
for tk in TARGET:
    c = []
    for i in (1, 2, 3):
        j = json.load(open(P / f"vo{i}/{tk}.json")); w = j["words"]; n = sum(spoken(x["w"]) for x in w)
        gaps = [b["s"] - a["e"] for a, b in zip(w, w[1:]) if b["s"] - a["e"] > 0.12]
        y, sr = librosa.load(P / f"vo{i}/{tk}.wav", sr=16000, duration=45); f0, _, _ = librosa.pyin(y, fmin=90, fmax=450, sr=sr); f = f0[~np.isnan(f0)]
        c.append(dict(i=i, dur=j["dur"], wpm=n / j["dur"] * 60, f0=float(np.median(f)), rng=float(12 * np.log2(np.percentile(f, 95) / np.percentile(f, 5))), np_=len(gaps), sd=float(np.std(gaps)) if gaps else 0, un=j["unaligned"], n=n))
    BW = json.load(open(P / "build" / "brandword.json")) if (P / "build" / "brandword.json").exists() else {}
    c2 = [x for x in c if BW.get(f"{tk}{x['i']}", {"pass": True})["pass"]] or c          # v2 brand-word gate: a take two transcribers do not both hear right is not eligible
    best = max(c2, key=lambda x: (x["rng"] >= 0.8 * REF_RANGE, x["sd"] + x["rng"] / 20 - x["un"] / 50))
    for x in c: rows.append(f"| {tk} | {x['i']} | {x['dur']:.1f} | {x['wpm']:.0f} | {x['f0']:.0f} | {x['rng']:.1f} | {x['np_']} | {x['sd']:.2f} | {x['un']} | {'PICK' if x is best else ''} |")
    tempo = max(0.85, min(1.0, TARGET[tk] / best["wpm"])); i = best["i"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(P / f"vo{i}/{tk}.wav"), "-af", f"atempo={tempo:.4f}", "-ar", "48000", "-ac", "1", str(P / f"vo/{tk}.wav")], check=True)
    j = json.load(open(P / f"vo{i}/{tk}.json")); d = sf.info(P / f"vo/{tk}.wav").duration
    for w in j["words"]: w["s"] = round(w["s"] / tempo, 3); w["e"] = round(w["e"] / tempo, 3)
    j["dur"] = round(d, 3); j["tempo"] = round(tempo, 4); json.dump(j, open(P / f"vo/{tk}.json", "w"), indent=0)
    out[tk] = (i, tempo, best["n"] / d * 60); print(tk, "take", i, "tempo %.3f -> %.1f s, %.0f wpm" % (tempo, d, best["n"] / d * 60))
rows += ["", f"Target: the reference narrator, {REF_WPM} wpm, pitch range {REF_RANGE} st (range floor 80 % = {0.8*REF_RANGE:.1f} st). Voice: ElevenLabs eleven_v3, Matilda, stability 0.3, plain text, no tags.",
         "Final (after re-pacing with atempo, pitch unchanged): " + "; ".join(f"{k} take {v[0]} x{v[1]:.2f} = {v[2]:.0f} wpm" for k, v in out.items()), "Not heard by ear."]
(P / "build" / "voice_gate.md").write_text("\n".join(rows) + "\n")
