"""COM508 voiceover (from COM507/COM485): ElevenLabs eleven_v3 at speed 1.0, no tempo change (pauses over MAXGAP trimmed in true silence only).
The script is the brief's, word for word (edit/vo_script.json); R08 is the real nurse review from COM434, read by the cartoon nurse's voice.
    python edit/make_vo.py [take ...]   -> vo/<take>.wav + vo/<take>.json ;  python edit/make_vo.py tl -> tl/<H>.wav + tl/<H>_words.json"""
import json, os, re, difflib, subprocess, sys
import numpy as np, requests, soundfile as sf
from pathlib import Path
P = Path(__file__).resolve().parent.parent; VO = P / os.environ.get("VO_DIR", "vo"); TL = P / "tl"; VO.mkdir(exist_ok=True); TL.mkdir(exist_ok=True)
VOICES = {"lead": os.environ.get("LEAD_VOICE", "XrExE9yKIg1WjnnlVkGX")}   # Matilda (warm mature American woman); COM467 narrator is a woman of 62; chosen by measurement (README), not heard   # Eric: closest of five premade male voices to the reference narrator (147 Hz, 13.5 st range against 132 Hz, 19 st; build/voicetest); chosen by measurement, not heard
SCRIPT = json.load(open(P / "edit" / "vo_script.json")); TXT = {r["id"]: r["text"] for r in SCRIPT}; VC = {r["id"]: r["voice"] for r in SCRIPT}
TAKES = {"H1": ["H1"], "H2": ["H2"], "H3": ["H3"], "A": ["L%02d" % i for i in range(1, 21)], "B": ["L%02d" % i for i in range(21, 43)]}
ORDER = ["A", "B"]; GAP = 0.3; MAXGAP = 0.55; SR = 48000
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
def say(t):
    return (t.replace("ComfortWear's", "Comfort Wear's").replace("ComfortWear", "Comfort Wear").replace("60%", "sixty percent").replace("30-day", "thirty-day").replace("15,000", "fifteen thousand")
             .replace("68-year-old", "sixty-eight-year-old").replace("at 68.", "at sixty-eight.").replace("68 years old", "Sixty-eight years old").replace("7 AM", "seven A M").replace("45-minute", "forty-five-minute").replace("within 30 days", "within thirty days").replace("Hokas or Nikes", "Hoh-kahz or Nikes")
             )          # v2: "Hokas" goes to the voice as written (user, 2026-12-24: "Can you pronounce it like \"Hokas\""); the v1 respelling "Hoh-kuhs" came back as "Hokus"
def tts(text, out, voice):
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{voice}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                      json={"text": text, "model_id": os.environ.get("VO_MODEL", "eleven_v3"), "voice_settings": {"stability": float(os.environ.get("VO_STAB", "0.3")), "similarity_boost": 0.8, "speed": float(os.environ.get("VO_SPEED", "1.0"))}, "seed": int(os.environ.get("VO_SEED", "467"))}, timeout=600)
    if r.status_code != 200: raise SystemExit(f"{r.status_code} {r.text[:300]}")
    open(out, "wb").write(r.content)
def take(tk):
    from faster_whisper import WhisperModel
    wm = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=4)
    secs = TAKES[tk]; mp3, wav = VO / f"{tk}.mp3", VO / f"{tk}_raw.wav"
    if not mp3.exists(): tts("\n\n".join(say(TXT[s]) for s in secs), mp3, VOICES[VC[secs[0]]])
    subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", str(mp3), "-af", "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,aresample=48000", "-ac", "1", str(wav)])
    a, sr = sf.read(wav); pcm = subprocess.run(["ffmpeg", "-v", "quiet", "-i", str(wav), "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
    segs, _ = wm.transcribe(np.frombuffer(pcm, np.int16).astype(np.float32) / 32768, word_timestamps=True, language="en")
    ww = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]; heard = " ".join(w[0] for w in ww)
    words = [(sec, w) for sec in secs for w in TXT[sec].split()]; spoken = [(sec, w) for sec in secs for w in say(TXT[sec]).split()]
    # align on the spoken form, then fold multi-word spoken forms ("sixty percent", "Comfort Wear") back onto the script word
    sm = difflib.SequenceMatcher(a=[norm(w) for _, w in spoken], b=[norm(w[0]) for w in ww], autojunk=False); ts = [None] * len(spoken)
    for b in sm.get_matching_blocks():
        for i in range(b.size): ts[b.a + i] = ww[b.b + i][1:]
    miss = sum(t is None for t in ts); dur = len(a) / sr
    for i in range(len(ts)):
        if ts[i] is None:
            p = next((ts[j][1] for j in range(i - 1, -1, -1) if ts[j]), 0.0); n = next((ts[j][0] for j in range(i + 1, len(ts)) if ts[j]), dur); ts[i] = (p, p + max(0.08, (n - p) / 2))
    out, k = [], 0
    for sec, w in words:
        n = len(say(w).split()); out.append({"sec": sec, "w": w, "s": ts[k][0], "e": ts[k + n - 1][1]}); k += n
    # trim long pauses (true silence only)
    cuts = []
    for x, y in zip(out, out[1:]):
        if y["s"] - x["e"] > MAXGAP:
            c0, c1 = x["e"] + 0.5 * MAXGAP, y["s"] - 0.5 * MAXGAP; seg = a[int(c0 * sr):int(c1 * sr)]
            if len(seg) and np.sqrt(np.mean(seg ** 2)) < 0.01: cuts.append((c0, c1))
    keep, t, f = [], 0.0, int(0.015 * sr)
    for c0, c1 in cuts + [(dur, dur)]:
        p = a[int(t * sr):int(c0 * sr)].copy()
        if len(p) > 2 * f: p[:f] *= np.linspace(0, 1, f); p[-f:] *= np.linspace(1, 0, f)
        keep.append(p); t = c1
    b = np.concatenate(keep); sf.write(VO / f"{tk}.wav", b, sr)
    rm = lambda x: x - sum(min(c1, max(x, c0)) - c0 for c0, c1 in cuts)
    for w in out: w["s"], w["e"] = round(rm(w["s"]), 3), round(rm(w["e"]), 3)
    gaps = [(x["w"], round(y["s"] - x["e"], 2)) for x, y in zip(out, out[1:]) if y["s"] - x["e"] > 0.5 and not re.search(r"[.,?!:;]$", x["w"])]
    json.dump({"dur": round(len(b) / sr, 3), "words": out, "unaligned": miss, "gaps": gaps, "heard": heard}, open(VO / f"{tk}.json", "w"), indent=0)
    print(tk, f"{len(b)/sr:.1f}s", round(len(words) / (len(b) / sr) * 60), "wpm; unaligned", miss, "gaps", gaps, "cut", len(cuts), "\n  heard:", heard, flush=True)
def timeline(h):
    parts, words, t = [], {}, 0.0
    for tk in [h] + ORDER:
        j = json.load(open(VO / f"{tk}.json")); a, sr = sf.read(VO / f"{tk}.wav"); assert sr == SR
        a = a / (np.sqrt(np.mean(a[np.abs(a) > 1e-3] ** 2)) + 1e-9) * 0.1          # level-match the two voices
        for w in j["words"]: words.setdefault(w["sec"], []).append({"w": w["w"], "s": round(w["s"] + t, 3), "e": round(w["e"] + t, 3)})
        parts += [a, np.zeros(int(GAP * SR))]; t += len(a) / SR + GAP
    sf.write(TL / f"{h}.wav", np.concatenate(parts + [np.zeros(int(6 * SR))]), SR); json.dump(words, open(TL / f"{h}_words.json", "w"))
    n = sum(len(v) for v in words.values()); print(h, f"{t:.1f}s", n, "words", round(n / t * 60), "wpm")
if __name__ == "__main__":
    for x in sys.argv[1:] or list(TAKES):
        if x == "tl": [timeline(h) for h in ("H1", "H2", "H3")]
        else: take(x)
