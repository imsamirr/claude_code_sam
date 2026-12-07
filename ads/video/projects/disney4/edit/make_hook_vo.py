"""New hook lines (edit/hooks.json) in the ElevenLabs voice that measured closest to the source narrator (edit/voice_match.py: River, similarity 0.46, 190 Hz vs the source's 195 Hz).
eleven_v3, speed 1.0, one take per hook, silence trimmed, level matched to the source's hook, whisper word times.
    python edit/make_hook_vo.py [H1 H2 H3] -> build/hooks/<H>.wav (44.1k mono) + <H>.json {dur, words}"""
import json, os, re, subprocess, sys, difflib, numpy as np, requests, soundfile as sf
from faster_whisper import WhisperModel
VOICE = os.environ.get("VO_VOICE", "SAz9YHcvj6GT2YYXdXww"); HK = json.load(open("edit/hooks.json")); os.makedirs("build/hooks", exist_ok=True)
wm = WhisperModel("small.en", device="cpu", compute_type="int8"); norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
src, sr = sf.read("build/src.wav"); src = src.mean(1)[:int(7.5 * sr)]; ref_rms = np.sqrt((src[np.abs(src) > 0.02] ** 2).mean())
for h in sys.argv[1:] or ["H1", "H2", "H3"]:
    mp3 = f"build/hooks/{h}.mp3"
    if not os.path.exists(mp3):
        r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}", headers={"xi-api-key": os.environ["ElevenLabKey"]},
                          json={"text": HK[h]["say"], "model_id": "eleven_v3", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "speed": 1.0}}, timeout=300)
        if r.status_code != 200: raise SystemExit(f"{r.status_code} {r.text[:300]}")
        open(mp3, "wb").write(r.content)
    wav = f"build/hooks/{h}.wav"
    subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", mp3, "-af", "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,aresample=44100", "-ac", "1", wav], check=True)
    a, _ = sf.read(wav); a = a * (ref_rms / np.sqrt((a[np.abs(a) > 0.02] ** 2).mean())); a = np.clip(a, -0.98, 0.98); sf.write(wav, a, 44100)
    pcm = subprocess.run(["ffmpeg", "-v", "quiet", "-i", wav, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
    segs, _ = wm.transcribe(np.frombuffer(pcm, np.int16).astype(np.float32) / 32768, word_timestamps=True, language="en")
    ww = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]; words = HK[h]["vo"].split(); times = [None] * len(words)
    said = HK[h]["say"].split()
    sm = difflib.SequenceMatcher(a=[norm(w) for w in said], b=[norm(w[0]) for w in ww], autojunk=False)
    st = [None] * len(said)
    for b in sm.get_matching_blocks():
        for i in range(b.size): st[b.a + i] = ww[b.b + i][1:]
    # map "say" tokens back onto the display words by position ratio (number words differ in count)
    dur = len(a) / 44100; heard = " ".join(w[0] for w in ww)
    if len(said) == len(words): times = st
    else:
        sm2 = difflib.SequenceMatcher(a=[norm(w) for w in words], b=[norm(w) for w in said], autojunk=False)
        for b in sm2.get_matching_blocks():
            for i in range(b.size): times[b.a + i] = st[b.b + i]
    for i in range(len(words)):
        if times[i] is None:
            p = next((times[j][1] for j in range(i - 1, -1, -1) if times[j]), 0.0); n = next((times[j][0] for j in range(i + 1, len(words)) if times[j]), dur); times[i] = (p, n)
    json.dump({"dur": round(dur, 3), "words": [{"w": w, "s": round(float(s), 3), "e": round(float(e), 3)} for w, (s, e) in zip(words, times)], "heard": heard}, open(f"build/hooks/{h}.json", "w"), indent=0)
    print(h, f"{dur:.2f}s", round(len(said) / dur * 60), "wpm | heard:", heard, flush=True)
