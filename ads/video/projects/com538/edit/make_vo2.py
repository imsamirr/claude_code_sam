"""COM538 v2 voice: ElevenLabs eleven_v3 text-to-dialogue (both speakers in ONE generation, so turns react to each other), plain text, no tags,
no atempo, no pause cutting (v1's per-turn reads, slowed 5-12 % and pause-capped, drew "sounds like a robot").
  python edit/make_vo2.py gen <name> <docvoice> [stability]   -> edit/vo4/raw/<name>_body.mp3 (P1..P11) and <name>_H1..H3.mp3 (hook + P1 for context)
  python edit/make_vo2.py stats <name>                         -> per turn: f0, range (Hz and semitones), wpm, pause std, words
  python edit/make_vo2.py build <name> [H1=<name2> ...]        -> edit/vo3/{H1,H2,H3,body}_final.wav/json (builder format)"""
import json, os, re, sys, subprocess, difflib, requests, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__)); from tts import say
SCRIPT = json.load(open("edit/vo_script.json")); S = {r["id"]: r for r in SCRIPT}; RAW = "edit/vo4/raw"
HOST = "cgSgspJ2msm6clMCkdW9"; BODY = [r["id"] for r in SCRIPT if r["id"].startswith("P")]
def dialogue(turns, out, stab):
    if os.path.exists(out): return
    r = requests.post("https://api.elevenlabs.io/v1/text-to-dialogue", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                      json={"inputs": [{"text": say(S[i]["text"]), "voice_id": v} for i, v in turns], "model_id": "eleven_v3", "settings": {"stability": stab}}, timeout=900)
    if r.status_code != 200: raise SystemExit(f"{r.status_code} {r.text[:300]}")
    open(out, "wb").write(r.content)
def gen(name, doc, stab=0.5):
    v = lambda i: HOST if S[i]["who"] == "host" else doc
    dialogue([(i, v(i)) for i in BODY], f"{RAW}/{name}_body.mp3", stab)
    for h in ("H1", "H2", "H3"): dialogue([(h, HOST), ("P1", doc)], f"{RAW}/{name}_{h}.mp3", stab)
def pcm(p, sr): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", p, "-f", "s16le", "-ac", "1", "-ar", str(sr), "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
_W = {}
def align(p, ids, model="small.en"):
    """word times for the script of turns ids in file p -> {id: [{w,s,e}]}, unaligned count"""
    from faster_whisper import WhisperModel
    if model not in _W: _W[model] = WhisperModel(model, device="cpu", compute_type="int8")
    a = pcm(p, 16000); segs, _ = _W[model].transcribe(a, word_timestamps=True, language="en"); ww = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    words = [(i, w) for i in ids for w in S[i]["text"].split()]; n1 = lambda x: re.sub(r"[^a-z0-9]", "", x.lower()); times = [None] * len(words)
    sm = difflib.SequenceMatcher(a=[n1(w) for _, w in words], b=[n1(w[0]) for w in ww], autojunk=False)
    for b in sm.get_matching_blocks():
        for k in range(b.size): times[b.a + k] = ww[b.b + k][1:]
    miss = sum(t is None for t in times); dur = len(a) / 16000
    for k in range(len(words)):
        if times[k] is None:
            p0 = next((times[j][1] for j in range(k - 1, -1, -1) if times[j]), 0.0); n0 = next((times[j][0] for j in range(k + 1, len(words)) if times[j]), dur); times[k] = (p0, p0 + max(0.1, (n0 - p0) / 2))
    out = {i: [] for i in ids}
    for (i, w), (s, e) in zip(words, times): out[i].append({"w": w, "s": round(float(s), 3), "e": round(float(e), 3)})
    return out, miss, " ".join(w[0] for w in ww)
def turn_stats(a16, ws):
    import librosa
    y = a16[int(max(0, ws[0]["s"] - 0.05) * 16000):int((ws[-1]["e"] + 0.1) * 16000)]
    f0, v, _ = librosa.pyin(y, fmin=65, fmax=420, sr=16000, frame_length=1024); f0 = f0[v]
    gaps = [b["s"] - a["e"] for a, b in zip(ws, ws[1:]) if b["s"] - a["e"] > 0.12]; durs = [w["e"] - w["s"] for w in ws]
    p10, p90 = np.percentile(f0, 10), np.percentile(f0, 90)
    return dict(f0=round(float(np.median(f0))), rng=round(float(p90 - p10)), st=round(float(12 * np.log2(p90 / p10)), 1), wpm=round(60 * len(ws) / (ws[-1]["e"] - ws[0]["s"])),
                pause_std=round(float(np.std(gaps)), 3) if len(gaps) > 1 else 0.0, npause=len(gaps), maxpause=round(max(gaps), 2) if gaps else 0)
def stats(name):
    import warnings; warnings.filterwarnings("ignore"); res = {}
    for part, ids in [("body", BODY)] + [(h, [h, "P1"]) for h in ("H1", "H2", "H3")]:
        p = f"{RAW}/{name}_{part}.mp3"
        if not os.path.exists(p): continue
        al, miss, txt = align(p, ids, "medium.en"); a16 = pcm(p, 16000)
        ref = " ".join(S[i]["text"] for i in ids); n = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("-", " ")).split()
        print(part, "dur", round(len(a16) / 16000, 1), "unaligned", miss, "words", round(difflib.SequenceMatcher(a=n(txt), b=n(ref)).ratio(), 3), flush=True)
        for i in (ids if part == "body" else ids[:1]):
            st = turn_stats(a16, al[i]); res[f"{part}:{i}"] = st; print("  ", i, S[i]["who"], st, flush=True)
    json.dump(res, open(f"{RAW}/{name}_stats.json", "w"), indent=1)
def cut(p, ids, keep):
    """-> (audio 48k of turns `keep`, {id: words rel. to its start}); cuts in the middle of the silence between turns, 15 ms fades, nothing else touched"""
    al, miss, _ = align(p, ids); a = pcm(p, 48000); order = ids; t0 = max(0.0, al[keep[0]][0]["s"] - 0.12)
    k1 = order.index(keep[-1]); t1 = (al[keep[-1]][-1]["e"] + al[order[k1 + 1]][0]["s"]) / 2 if k1 + 1 < len(order) else len(a) / 48000
    t1 = min(t1, al[keep[-1]][-1]["e"] + 0.35); seg = a[int(t0 * 48000):int(t1 * 48000)].copy(); f = int(0.015 * 48000); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    return seg, {i: [{"w": w["w"], "s": round(w["s"] - t0, 3), "e": round(w["e"] - t0, 3)} for w in al[i]] for i in keep}, miss
def build(name, over):
    os.makedirs("edit/vo3", exist_ok=True)
    seg, secs, miss = cut(f"{RAW}/{over.get('body', name)}_body.mp3", BODY, BODY); sf.write("edit/vo3/body_final.wav", seg, 48000)
    json.dump({"take": "body", "dur": round(len(seg) / 48000, 3), "sections": secs}, open("edit/vo3/body_final.json", "w")); print("body", round(len(seg) / 48000, 1), "s unaligned", miss)
    for h in ("H1", "H2", "H3"):
        seg, secs, miss = cut(f"{RAW}/{over.get(h, name)}_{h}.mp3", [h, "P1"], [h]); sf.write(f"edit/vo3/{h}_final.wav", seg, 48000)
        json.dump({"take": h, "dur": round(len(seg) / 48000, 3), "sections": secs}, open(f"edit/vo3/{h}_final.json", "w")); print(h, round(len(seg) / 48000, 2), "s unaligned", miss)
if __name__ == "__main__":
    c = sys.argv[1]
    if c == "gen": gen(sys.argv[2], sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else 0.5)
    elif c == "stats": stats(sys.argv[2])
    else: build(sys.argv[2], dict(x.split("=") for x in sys.argv[3:]))
