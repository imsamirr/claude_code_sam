"""Build the VO takes of the COM572 timeline -> build/takes/<take>.wav (48k mono) + <take>.json {"dur", "sections": {sec: [{w,s,e}]}}.
New takes: vo/<pick>.wav (ElevenLabs, StefanBrain's words), optional tempo. Master takes: slices of COM483 H1's voice stem
(demucs) for the sections whose words are unchanged. Word times: whisper, aligned to the script words."""
import json, re, subprocess, difflib, os, sys
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
os.makedirs("build/takes", exist_ok=True)
SR = 48000
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
NEW = json.load(open("edit/vo_lines.json")); OLD = {r["id"]: r["text"] for r in json.load(open("../com483/edit/vo_script.json"))}
P7 = OLD["P7"]; P10 = OLD["P10"]
OLD["P7a"] = P7[:P7.index("Second,")].strip(); OLD["P10a"] = P10[:P10.index("Tap the link")].strip()
PICK = {"H1": ("H1_2", 1.0), "H2": ("H2_1", 1.0), "H3": ("H3_1", 1.0), "P4": ("P4_2", 1.07), "P5": ("P5_1", 1.0), "P7b": ("P7b_1", 1.0),
        "P8": ("P8_1", 0.96), "P9": ("P9_1", 1.05), "P10x": ("P10x_2", 1.0)}
if os.path.exists("edit/takes_pick.json"): PICK.update({k: tuple(v) for k, v in json.load(open("edit/takes_pick.json")).items()})
# master slices of build/demucs/htdemucs/m1/vocals.wav: (take, [sections], first word, last word, search window)
MASTER = [("mA", ["P1", "P2", "P3"], 12.0, 79.7), ("mB", ["P6", "P7a"], 173.0, 215.0), ("mC", ["P10a"], 271.0, 290.0)]
wm = WhisperModel("small.en", device="cpu", compute_type="int8")
def whisper(a, sr):
    a16 = np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32)
    segs, _ = wm.transcribe(a16, word_timestamps=True, language="en")
    return [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
def align(secs, texts, ww, dur):
    words = [(sec, w) for sec in secs for w in texts[sec].split()]; times = [None] * len(words)
    sm = difflib.SequenceMatcher(a=[norm(w) for _, w in words], b=[norm(w[0]) for w in ww], autojunk=False)
    for b in sm.get_matching_blocks():
        for i in range(b.size): times[b.a + i] = ww[b.b + i][1:]
    miss = sum(t is None for t in times)
    for i in range(len(words)):
        if times[i] is None:
            p = next((times[j][1] for j in range(i - 1, -1, -1) if times[j]), 0.0)
            n = next((times[j][0] for j in range(i + 1, len(words)) if times[j]), dur)
            times[i] = (p, p + max(0.08, (n - p) / 2))
    out = {s: [] for s in secs}
    for (sec, w), (s, e) in zip(words, times): out[sec].append({"w": w, "s": round(s, 3), "e": round(e, 3)})
    return out, miss
def load(f):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", f, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    return a
only = sys.argv[1:]
for take, (pick, tempo) in PICK.items():
    if only and take not in only: continue
    src = f"vo/{pick}.wav"; a = load(src)
    if tempo != 1.0:
        a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", src, "-af", f"atempo={tempo}", "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    dur = len(a) / SR; sf.write(f"build/takes/{take}.wav", a, SR)
    secs, miss = align([take], NEW, whisper(a, SR), dur)
    json.dump({"take": take, "src": pick, "tempo": tempo, "dur": round(dur, 3), "sections": secs, "unaligned": miss}, open(f"build/takes/{take}.json", "w"))
    print(take, pick, f"{dur:.2f}s unaligned {miss}", flush=True)
m = load("build/demucs/htdemucs/m1/vocals.wav"); mw = json.load(open("build/words_m1.json"))
for take, secs, t0, t1 in MASTER:
    if only and take not in only: continue
    ww = [(w["w"], w["s"], w["e"]) for w in mw if t0 <= w["s"] < t1]
    secw, miss = align(secs, OLD, ww, t1)
    first, last = secw[secs[0]][0]["s"], secw[secs[-1]][-1]["e"]
    s0 = first - 0.12; s1 = last + 0.18                     # cut inside the silences around the slice
    a = m[int(s0 * SR):int(s1 * SR)].copy(); f = int(0.015 * SR); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
    sf.write(f"build/takes/{take}.wav", a, SR)
    for sec in secw:
        for w in secw[sec]: w["s"] = round(w["s"] - s0, 3); w["e"] = round(w["e"] - s0, 3)
    json.dump({"take": take, "src": "COM483_H1 voice stem", "m0": round(s0, 3), "m1": round(s1, 3), "dur": round(s1 - s0, 3), "sections": secw, "unaligned": miss}, open(f"build/takes/{take}.json", "w"))
    print(take, f"master {s0:.2f}-{s1:.2f} unaligned {miss}", flush=True)
