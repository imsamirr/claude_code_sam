"""COM494 voiceover: ElevenLabs eleven_v3, voice Eric (closest median pitch to the original COM320 doctor: 164 Hz vs about 150 Hz), speed 1.0.
Brief script word for word (edit/vo_script.json). Each hook is its own take; body = bodyA (P1-P5, the rivals) + bodyB (P6-P8, Comfortwear + offer).
    python edit/make_vo.py H1 H2 H3 bodyA bodyB   -> build/vo/<take>.wav (48k mono) + <take>.json {"sections": {sec: [{w,s,e}]}}"""
import json, os, re, difflib, subprocess, sys
import numpy as np, requests
from faster_whisper import WhisperModel
VOICE = os.environ.get("VO_VOICE", "cjVigY5qzO86Huf0OWal")
os.makedirs("build/vo", exist_ok=True)
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
REP = [("Comfortwear", "Comfort Wear"), ("Skechers", "Sketchers"), ("Hokas", "Hoh-kuhs"), ("$130", "a hundred and thirty dollars"), ("$180", "a hundred and eighty dollars"), ("$165", "a hundred and sixty-five dollars"),
       ("$140", "a hundred and forty dollars"), ("$90", "ninety dollars"), ("$60", "sixty dollars"), ("45-minute", "forty-five minute"), ("20,000", "twenty thousand"), ("22,000", "twenty-two thousand"),
       ("90 minutes", "ninety minutes"), ("2:00 PM", "two P.M."), ("60%", "sixty percent"), ("30-day", "thirty-day"), ("HSA and FSA", "H.S.A. and F.S.A.")]
SPOKEN = {"$130": 5, "$180": 5, "$165": 5, "$140": 5, "$90": 2, "$60": 2, "$60.": 2, "45-minute": 2, "20,000": 2, "22,000": 2, "2:00": 1, "60%": 2, "30-day": 2}
def say(t):
    for a, b in REP: t = t.replace(a, b)
    return t
SCRIPT = {r["id"]: r["text"] for r in json.load(open("edit/vo_script.json"))}
TAKES = {"bodyA": ["P1", "P2", "P3", "P4", "P5"], "bodyB": ["P6", "P7", "P8"], "H1": ["H1"], "H2": ["H2"], "H3": ["H3"]}
def tts(text, out):
    r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                      json={"text": text, "model_id": "eleven_v3", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "speed": 1.0}}, timeout=600)
    if r.status_code != 200: raise SystemExit(f"{r.status_code} {r.text[:300]}")
    open(out, "wb").write(r.content)
if __name__ == "__main__":
    wm = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=2)
    for take in sys.argv[1:]:
        secs = TAKES[take]; mp3, wav = f"build/vo/{take}.mp3", f"build/vo/{take}.wav"
        if not os.path.exists(mp3): tts("\n\n".join(say(SCRIPT[s]) for s in secs), mp3)
        subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", mp3, "-af", "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,aresample=48000", "-ac", "1", wav])
        pcm = subprocess.run(["ffmpeg", "-v", "quiet", "-i", wav, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
        a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768; dur = len(a) / 16000
        segs, _ = wm.transcribe(a, word_timestamps=True, language="en")
        ww = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
        heard = " ".join(w[0] for w in ww)
        # align on the SPOKEN form (numbers written out), then fold back to the script's display words
        sp = [(sec, i, tok) for sec in secs for i, w in enumerate(SCRIPT[sec].split()) for tok in say(w).split()] 
        # multi-word replacements ("2:00 PM", "90 minutes", "HSA and FSA") are handled word by word above except these:
        times = [None] * len(sp)
        sm = difflib.SequenceMatcher(a=[norm(t) for _, _, t in sp], b=[norm(w[0]) for w in ww], autojunk=False)
        for b in sm.get_matching_blocks():
            for i in range(b.size): times[b.a + i] = ww[b.b + i][1:]
        miss = sum(t is None for t in times)
        for i in range(len(sp)):
            if times[i] is None:
                p = next((times[j][1] for j in range(i - 1, -1, -1) if times[j]), 0.0); n = next((times[j][0] for j in range(i + 1, len(sp)) if times[j]), dur)
                times[i] = (p, p + max(0.08, (n - p) / 2))
        out = {s: [] for s in secs}
        for sec in secs:
            for i, w in enumerate(SCRIPT[sec].split()):
                idx = [k for k, (s2, i2, _) in enumerate(sp) if s2 == sec and i2 == i]
                out[sec].append({"w": w, "s": round(times[idx[0]][0], 3), "e": round(times[idx[-1]][1], 3)})
        flat = [w for s in secs for w in out[s]]
        gaps = [(flat[i]["w"], round(flat[i + 1]["s"] - flat[i]["e"], 2)) for i in range(len(flat) - 1) if flat[i + 1]["s"] - flat[i]["e"] > 0.55 and not re.search(r"[.,?!:;]$", flat[i]["w"])]
        json.dump({"take": take, "dur": round(dur, 3), "sections": out, "unaligned": miss, "midsentence_gaps": gaps, "heard": heard}, open(f"build/vo/{take}.json", "w"))
        print(take, f"{dur:.1f}s", round(len(flat) / dur * 60), "wpm", "unaligned", miss, "of", len(sp), "gaps", gaps, flush=True)
