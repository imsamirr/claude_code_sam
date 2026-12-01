"""COM459 v2 read (2026-12-01): ElevenLabs eleven_v3, voice Sarah, speed 1.0, NO tempo push.
Review note on the sister ad (COM458): "robotic, fast, very little room to breathe, not much change in emphasis between
the problem, the solution and the offer". So: three hook takes + bodyA (P1-P4 = the problem) + bodyB (P5-P7 = solution + offer),
each one continuous take; pauses inside a sentence are only trimmed above 0.55 s, sentence ends keep up to 0.75 s,
and the breaks between sections keep up to 1.0 s.
    python make_vo_v3.py H1 H2 H3 bodyA bodyB
Out: vo3/<take>_final.wav (48k mono) + vo3/<take>_final.json {"sections": {sec: [{w,s,e}]}, "dur": ..}"""
import json, os, re, difflib, subprocess, sys
import numpy as np, requests
from faster_whisper import WhisperModel
VOICE = "EXAVITQu4vr4xnSDxMaL"   # Sarah: mature, reassuring (approved on COM458 as the natural woman doctor)
SPEED = float(os.environ.get("VO_SPEED", "1.0"))
os.makedirs("vo3", exist_ok=True)
wm = WhisperModel("small.en", device="cpu", compute_type="int8")
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
TAGS = {"That is why Comfort Wear built": "[warmly] That is why Comfort Wear built", "Right now, for the Holiday Sale": "[brightly] Right now, for the Holiday Sale",
        "Because you flew all the way": "[slowly, with feeling] Because you flew all the way", "You do not want to be the person": "[softly] You do not want to be the person"}
def say(t):
    t = t.replace("$160", "one-hundred-sixty-dollar")
    for a, b in TAGS.items(): t = t.replace(a, b)
    return t
SCRIPT = {r["id"]: r["text"] for r in json.load(open("vo_script.json"))}
TAKES = {"bodyA": ["P1", "P2", "P3", "P4"], "bodyB": ["P5", "P6", "P7"], "H1": ["H1"], "H2": ["H2"], "H3": ["H3"]}

def tts(text, out):
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                      json={"text": text, "model_id": "eleven_v3", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "speed": SPEED}}, timeout=600)
    if r.status_code != 200: raise SystemExit(f"{r.status_code} {r.text[:300]}")
    open(out, "wb").write(r.content)

for take in sys.argv[1:] or list(TAKES):
    secs = TAKES[take]; mp3, wav = f"vo3/{take}.mp3", f"vo3/{take}.wav"
    if not os.path.exists(mp3): tts("\n\n".join(say(SCRIPT[s]) for s in secs), mp3)
    subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", mp3, "-af", "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,aresample=48000", "-ac", "1", wav])
    pcm = subprocess.run(["ffmpeg", "-v", "quiet", "-i", wav, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768; dur = len(a) / 16000
    segs, _ = wm.transcribe(a, word_timestamps=True, language="en")
    ww = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    open(f"vo3/{take}_heard.txt", "w").write(" ".join(w[0] for w in ww))
    words = [(sec, w) for sec in secs for w in SCRIPT[sec].split()]; times = [None] * len(words)
    sm = difflib.SequenceMatcher(a=[norm(w) for _, w in words], b=[norm(w[0]) for w in ww], autojunk=False)
    for b in sm.get_matching_blocks():
        for i in range(b.size): times[b.a + i] = ww[b.b + i][1:]
    miss = sum(t is None for t in times)
    for i in range(len(words)):
        if times[i] is None:
            p = next((times[j][1] for j in range(i - 1, -1, -1) if times[j]), 0.0)
            n = next((times[j][0] for j in range(i + 1, len(words)) if times[j]), dur)
            times[i] = (p, p + max(0.1, (n - p) / 2))
    out = {s: [] for s in secs}
    for (sec, w), (s, e) in zip(words, times): out[sec].append({"w": w, "s": round(s, 3), "e": round(e, 3)})
    gaps = [(words[i][1], round(times[i + 1][0] - times[i][1], 2)) for i in range(len(words) - 1)
            if times[i + 1][0] - times[i][1] > 0.55 and not re.search(r"[.,?!:;]$", words[i][1])]
    json.dump({"take": take, "dur": round(dur, 3), "sections": out, "unaligned": miss, "midsentence_gaps": gaps}, open(f"vo3/{take}.json", "w"))
    print(take, f"{dur:.1f}s", round(len(words) / dur * 60), "wpm", "unaligned", miss, "gaps", gaps, flush=True)

# ---- tidy pauses only (no tempo change): trim true silence above the cap for that kind of pause, 20 ms fades; rewrite word times
GAP_IN, GAP_SENT, GAP_SEC = 0.55, 0.75, 1.0
import soundfile as sf
def tighten(take):
    j = json.load(open(f"vo3/{take}.json")); a, sr = sf.read(f"vo3/{take}.wav")
    ws = [(sec, w) for sec, s in j["sections"].items() for w in s]; cuts = []
    for (sx, x), (sy, y) in zip(ws, ws[1:]):
        g = y["s"] - x["e"]; cap = GAP_SEC if sx != sy else GAP_SENT if re.search(r"[.?!]$", x["w"]) else GAP_IN
        if g > cap:
            c0, c1 = x["e"] + 0.5 * cap, y["s"] - 0.5 * cap
            seg = a[int(c0 * sr):int(c1 * sr)]
            if len(seg) and np.sqrt(np.mean(seg ** 2)) < 0.01: cuts.append((c0, c1))
    keep, t, f = [], 0.0, int(0.02 * sr)
    for c0, c1 in cuts + [(len(a) / sr, len(a) / sr)]:
        p = a[int(t * sr):int(c0 * sr)].copy()
        if len(p) > 2 * f: p[:f] *= np.linspace(0, 1, f); p[-f:] *= np.linspace(1, 0, f)
        keep.append(p); t = c1
    b = np.concatenate(keep); sf.write(f"vo3/{take}_final.wav", b, sr)
    remap = lambda x: x - sum(min(c1, max(x, c0)) - c0 for c0, c1 in cuts)
    for s in j["sections"].values():
        for w in s: w["s"], w["e"] = round(remap(w["s"]), 3), round(remap(w["e"]), 3)
    j["dur"] = round(len(b) / sr, 3); j["cuts"] = len(cuts)
    json.dump(j, open(f"vo3/{take}_final.json", "w"))
    n = sum(len(s) for s in j["sections"].values())
    print(take, "pauses trimmed", len(cuts), "->", f"{j['dur']:.1f}s", round(n / j["dur"] * 60), "wpm",
          {sec: round(len(s) / (s[-1]["e"] - s[0]["s"]) * 60) for sec, s in j["sections"].items()})
for take in sys.argv[1:] or list(TAKES): tighten(take)
