"""COM469 voiceover: a warm American woman in her early 60s telling a friend the story over coffee (brief: relaxed, conversational, not rushed).
ElevenLabs eleven_v3, voice Serena (middle-aged American; chosen over Matilda on a test line: median pitch 169 Hz against 195 Hz, so she reads older),
speed 1.0, NO tempo push. Takes: each hook, bodyA = the problem and the cafe (P1-P3), bodyB = the shoe, the trial, the homecoming and the offer (P4-P8).
Pauses are kept: only silences longer than the caps below are trimmed (mid-sentence 0.45 s, sentence end 0.70 s, section change 1.0 s).
    python make_vo_v3.py H1 H2 H3 bodyA bodyB
Out: vo3/<take>_final.wav (48k mono) + vo3/<take>_final.json {"sections": {sec: [{w,s,e}]}, "dur": ..}"""
import json, os, re, difflib, subprocess, sys
import numpy as np, requests, soundfile as sf
from faster_whisper import WhisperModel
VOICE = "pMsXgVXv3BLzUgSXRplE"   # Serena
SPEED = float(os.environ.get("VO_SPEED", "1.0"))
os.makedirs("vo3", exist_ok=True)
wm = WhisperModel("small.en", device="cpu", compute_type="int8")
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
# delivery direction only (not copy): the register changes at the confession, at the shoe, at the homecoming and at the offer
TAGS = {"H1": "[very slowly, warm, confiding, a pause after each sentence] ", "H2": "[very slowly, warm, rueful, a pause after each sentence] ", "H3": "[slowly, friendly, sincere] ", "P1": "[slowly, warm, conversational] ", "P2": "[slowly, wry, a little tired] ",
        "P3": "[slowly, confiding, pausing between sentences] ", "P4": "[clear, matter-of-fact] ", "P5": "[slowly, relieved, lighter] ", "P6": "[slowly, fond, amused, pausing between sentences] ", "P7": "[sincere] ", "P8": "[brighter, inviting] "}
REP = (("at 62", "at sixty-two"), ("is 68. 68.", "is sixty-eight. Sixty-eight."), ("you're 68.", "you're sixty-eight."), ("20 years", "twenty years"), ("$400 custom", "four hundred dollar custom"),
       ("500,000", "five hundred thousand"), ("60%", "sixty percent"), ("30-day", "thirty-day"), ("cafe", "caf\u00e9"))
def say(sec, t):
    for a, b in REP: t = t.replace(a, b)
    return TAGS.get(sec, "") + t
SCRIPT = {r["id"]: r["text"] for r in json.load(open("vo_script.json"))}
TAKES = {"bodyA": ["P1", "P2", "P3"], "bodyB": ["P4", "P5", "P6", "P7", "P8"], "H1": ["H1"], "H2": ["H2"], "H3": ["H3"]}

def tts(text, out):
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                      json={"text": text, "model_id": "eleven_v3", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "speed": SPEED}}, timeout=600)
    if r.status_code != 200: raise SystemExit(f"{r.status_code} {r.text[:300]}")
    open(out, "wb").write(r.content)

def align(take):
    secs = TAKES[take]; mp3, wav = f"vo3/{take}.mp3", f"vo3/{take}.wav"
    if not os.path.exists(mp3): tts("\n\n".join(say(s, SCRIPT[s]) for s in secs), mp3)
    subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", mp3, "-af", "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,aresample=48000", "-ac", "1", wav])
    pcm = subprocess.run(["ffmpeg", "-v", "quiet", "-i", wav, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768; dur = len(a) / 16000
    segs, _ = wm.transcribe(a, word_timestamps=True, language="en")
    ww = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    heard = " ".join(w[0] for w in ww)
    words = [(sec, w) for sec in secs for w in SCRIPT[sec].split()]; times = [None] * len(words)
    sm = difflib.SequenceMatcher(a=[norm(w) for _, w in words], b=[norm(w[0]) for w in ww], autojunk=False)
    for b in sm.get_matching_blocks():
        for i in range(b.size): times[b.a + i] = ww[b.b + i][1:]
    miss = sum(t is None for t in times)
    extra = [ww[j][0] for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag in ("insert", "replace") for j in range(j1, j2)]   # words heard that are not in the script (spoken tags, ad-libs)
    for i in range(len(words)):
        if times[i] is None:
            p = next((times[j][1] for j in range(i - 1, -1, -1) if times[j]), 0.0)
            n = next((times[j][0] for j in range(i + 1, len(words)) if times[j]), dur)
            times[i] = (p, p + max(0.1, (n - p) / 2))
    # whisper glues a word's start to the previous word's end across a pause: move each start to the real voice onset
    env = np.sqrt(np.convolve(a ** 2, np.ones(320) / 320, "same")); thr = max(0.012, 0.06 * np.percentile(env, 95))
    for i in range(1, len(times)):
        s, e = times[i]
        if e - s > 0.32:
            seg = env[int(s * 16000):int((s + e) / 2 * 16000) + 1600]; q = np.flatnonzero(seg < thr)      # last silent sample before the word really starts
            if len(q) and q[-1] / 16000 > 0.12: times[i] = (s + q[-1] / 16000 - 0.03, e)
    out = {s: [] for s in secs}
    for (sec, w), (s, e) in zip(words, times): out[sec].append({"w": w, "s": round(s, 3), "e": round(e, 3)})
    gaps = [(words[i][1], round(times[i + 1][0] - times[i][1], 2)) for i in range(len(words) - 1)
            if times[i + 1][0] - times[i][1] > 0.55 and not re.search(r"[.,?!:;]$", words[i][1])]
    json.dump({"take": take, "dur": round(dur, 3), "sections": out, "unaligned": miss, "midsentence_gaps": gaps, "heard_not_in_script": extra}, open(f"vo3/{take}.json", "w"))
    print(take, f"{dur:.1f}s", round(len(words) / dur * 60), "wpm raw | unaligned", miss, "| mid-sentence gaps", gaps, "| heard, not in script:", extra, flush=True)

CAP_MID, CAP_SENT, CAP_SEC, MIN_SEC = 0.50, 0.85, 1.10, 0.80
def tighten(take):
    """trim only over-long silences; no tempo change. Word times are remapped."""
    j = json.load(open(f"vo3/{take}.json")); a, sr = sf.read(f"vo3/{take}.wav")
    ws = [(sec, w) for sec, s in j["sections"].items() for w in s]; cuts = []
    for (s0, x), (s1, y) in zip(ws, ws[1:]):
        cap = CAP_SEC if s0 != s1 else (CAP_SENT if re.search(r"[.?!]$", x["w"]) else CAP_MID)
        if y["s"] - x["e"] > cap:
            c0, c1 = x["e"] + 0.5 * cap, y["s"] - 0.5 * cap
            seg = a[int(c0 * sr):int(c1 * sr)]
            if len(seg) and np.sqrt(np.mean(seg ** 2)) < 0.01: cuts.append((c0, c1))
    keep, t, f = [], 0.0, int(0.02 * sr)
    for c0, c1 in cuts + [(len(a) / sr, len(a) / sr)]:
        p = a[int(t * sr):int(c0 * sr)].copy()
        if len(p) > 2 * f: p[:f] *= np.linspace(0, 1, f); p[-f:] *= np.linspace(1, 0, f)
        keep.append(p); t = c1
    b = np.concatenate(keep)
    remap0 = lambda x: x - sum(min(c1, max(x, c0)) - c0 for c0, c1 in cuts)
    # a section change (problem -> solution -> offer) gets room to breathe: at least MIN_SEC of silence, added inside the existing pause
    ins = []
    for (s0, x), (s1, y) in zip(ws, ws[1:]):
        g = y["s"] - x["e"]
        if s0 != s1 and 0.12 < g < MIN_SEC: ins.append((remap0((x["e"] + y["s"]) / 2), MIN_SEC - g))
    for at, d in sorted(ins, reverse=True): b = np.concatenate([b[:int(at * sr)], np.zeros(int(d * sr)), b[int(at * sr):]])
    sf.write(f"vo3/{take}_final.wav", b, sr)
    remap = lambda x: remap0(x) + sum(d for at, d in ins if remap0(x) > at)
    for s in j["sections"].values():
        for w in s: w["s"], w["e"] = round(remap(w["s"]), 3), round(remap(w["e"]), 3)
    j["dur"] = round(len(b) / sr, 3); j["cuts"] = len(cuts)
    n = sum(len(s) for s in j["sections"].values())
    pauses = {sec: round(s[0]["s"] - prev[-1]["e"], 2) for prev, (sec, s) in zip(list(j["sections"].values()), list(j["sections"].items())[1:])}
    j["wpm"] = round(n / j["dur"] * 60); j["section_pauses"] = pauses
    json.dump(j, open(f"vo3/{take}_final.json", "w")); print(take, "final", f"{j['dur']:.1f}s", j["wpm"], "wpm | trimmed", len(cuts), "silences | pauses before sections", pauses)

for take in sys.argv[1:] or list(TAKES): align(take); tighten(take)
