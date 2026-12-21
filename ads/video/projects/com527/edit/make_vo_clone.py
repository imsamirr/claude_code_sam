"""v2 voice (user 2026-12-21: "the voiceover sounds way too robotic. Make her sound more human"): the on-screen actor's own voice,
cloned on Kie bytedance/seed-audio-1-5 from 13 s of her real take (debra_pf 48.8-61.8 s), 3 takes per line (gen/vo/jobs.json),
best take by speaker similarity + exact words (edit/score_takes.py). Each line: long pauses compressed softly (0.35 s + up to 0.5 s, order and variety kept), levelled, tempo to ~145 wpm (voice gate: within 10 % of her own 134 wpm)
(hooks ~150), joined into takes with 0.32 s between lines; then whisper word times -> vo3/<take>_final.wav/json (build.py format)."""
import os, json, re, difflib, subprocess, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
PICK = dict(H1="H1_1", H2="H2_0", H3=os.environ.get("PICK_H3", "H3_1"), P1="P1_0", P2="P2_0", P3="P3_1", P4="P4_0", P5="P5_2", P6="P6_0", P7="P7_0", P8="P8_1", P9="P9_0", P10="P10_1")
TAKES = {"H1": ["H1"], "H2": ["H2"], "H3": ["H3"], "bodyA": [f"P{i}" for i in range(1, 6)], "bodyB": [f"P{i}" for i in range(6, 11)]}
SR, MAXGAP, GAP_LINE = 48000, 0.7, 0.38
S = {r["id"]: r["text"] for r in json.load(open("edit/vo_script.json"))}
W = WhisperModel("small.en", device="cpu", compute_type="int8")
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
def rd(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", p, "-af", "loudnorm=I=-18:TP=-2:LRA=7", "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
def words(a):
    a16 = a[::3]; segs, _ = W.transcribe(a16, word_timestamps=True, language="en"); return [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
def tighten(a):
    ws = words(a); keep, t, f = [], 0.0, int(0.02 * SR)
    import os
    def soft(g):   # MODE=soft: compress long pauses, keep their order; MODE=hard: cap at MAXGAP (voice gate picks per take)
        if os.environ.get("MODE", "soft") == "hard": return min(g, MAXGAP)
        return g if g <= 0.35 else 0.35 + 0.5 * (1 - np.exp(-(g - 0.35) / 0.45))
    cuts = [(x[2] + soft(y[1] - x[2]) / 2, y[1] - soft(y[1] - x[2]) / 2) for x, y in zip(ws, ws[1:]) if y[1] - x[2] > (MAXGAP if os.environ.get("MODE", "soft") == "hard" else 0.35)]
    cuts = [(max(0.0, ws[0][1] - 0.08), max(0.0, ws[0][1] - 0.08))] + cuts
    a = a[int(max(0, ws[0][1] - 0.08) * SR): int((ws[-1][2] + 0.15) * SR)]; off = max(0, ws[0][1] - 0.08)
    cuts = [(c0 - off, c1 - off) for c0, c1 in cuts[1:]]
    for c0, c1 in cuts + [(len(a) / SR, len(a) / SR)]:
        p = a[int(t * SR):int(c0 * SR)].copy()
        if len(p) > 2 * f: p[:f] *= np.linspace(0, 1, f); p[-f:] *= np.linspace(1, 0, f)
        keep.append(p); t = c1
    return np.concatenate(keep)
def tempo(a, r):
    if abs(r - 1) < 0.02: return a
    sf.write("build/_t.wav", a, SR); subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", "build/_t.wav", "-af", f"atempo={r:.3f}", "build/_t2.wav"], check=True)
    return sf.read("build/_t2.wav")[0].astype(np.float32)
report = {}
for take, secs in TAKES.items():
    parts, spans, t = [], {}, 0.0
    for sec in secs:
        a = tighten(rd(f"gen/vo/{PICK[sec]}.wav")); ws = words(a); dur = ws[-1][2] - ws[0][1]
        wpm = 60 * len(S[sec].split()) / dur; target = 150 if sec.startswith("H") else 145
        r = min(1.25, max(0.97, target / wpm)); a = tempo(a, r)
        spans[sec] = (t, t + len(a) / SR); parts += [a, np.zeros(int(GAP_LINE * SR), np.float32)]; t += len(a) / SR + GAP_LINE
        report[sec] = dict(take=PICK[sec], wpm_in=round(wpm), tempo=round(r, 3), wpm_out=round(wpm * r))
    b = np.concatenate(parts[:-1]); OUT = os.environ.get("OUT", "edit/vo3"); os.makedirs(OUT, exist_ok=True); sf.write(f"{OUT}/{take}_final.wav", b, SR)
    ww = words(b); dur = len(b) / SR
    seq = [(sec, w) for sec in secs for w in S[sec].split()]; times = [None] * len(seq)
    sm = difflib.SequenceMatcher(a=[norm(w) for _, w in seq], b=[norm(w[0]) for w in ww], autojunk=False)
    for blk in sm.get_matching_blocks():
        for i in range(blk.size): times[blk.a + i] = ww[blk.b + i][1:]
    miss = sum(x is None for x in times)
    for i in range(len(seq)):
        if times[i] is None:
            p = next((times[j][1] for j in range(i - 1, -1, -1) if times[j]), spans[seq[i][0]][0])
            n = next((times[j][0] for j in range(i + 1, len(seq)) if times[j]), dur)
            times[i] = (p, p + max(0.1, (n - p) / 2))
    out = {s: [] for s in secs}
    for (sec, w), (s0, e0) in zip(seq, times): out[sec].append({"w": w, "s": round(s0, 3), "e": round(e0, 3)})
    json.dump({"take": take, "dur": round(dur, 3), "sections": out, "unaligned": miss, "voice": "Debra clone (Kie seed-audio-1-5)"}, open(f"{OUT}/{take}_final.json", "w"))
    print(take, f"{dur:.1f}s unaligned {miss}", {s: report[s] for s in secs}, flush=True)
json.dump(report, open("gen/vo/picks.json", "w"), indent=1)
