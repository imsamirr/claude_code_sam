"""Voice and music numbers for a video (nobody here can hear it; these are measurements).
    python audio.py <video.mp4> ...  -> JSON lines: first word time, words/min, longest gap without words, tempo estimate (BPM), loudness."""
import json, subprocess, sys, os
import numpy as np
from faster_whisper import WhisperModel
M = WhisperModel("small", compute_type="int8")
def pcm(p, sr=22050):
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", p, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32), sr
def tempo(x, sr):
    hop = 512; n = len(x) // hop
    e = np.array([np.sqrt((x[i * hop:(i + 1) * hop] ** 2).mean()) for i in range(n)])
    o = np.maximum(0, np.diff(np.log1p(100 * e))); o -= o.mean()
    ac = np.correlate(o, o, "full")[len(o) - 1:]
    fps = sr / hop; lo, hi = int(fps * 60 / 180), int(fps * 60 / 60)
    k = lo + int(np.argmax(ac[lo:hi])); return round(60 * fps / k, 1), round(float(ac[k] / ac[0]), 3)
for p in sys.argv[1:]:
    segs, info = M.transcribe(pcm(p, 16000)[0], word_timestamps=True, language="en")
    W = [w for s in segs for w in s.words]
    x, sr = pcm(p); dur = len(x) / sr
    gaps = [(round(a.end, 1), round(b.start - a.end, 1)) for a, b in zip(W, W[1:])]
    bpm, strength = tempo(x, sr)
    lu = subprocess.run(["ffmpeg", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = [l for l in lu.splitlines() if l.strip().startswith("I:")]
    print(json.dumps({"file": os.path.basename(p), "dur": round(dur, 1), "first_word_s": round(W[0].start, 2) if W else None, "last_word_s": round(W[-1].end, 1) if W else None,
                      "words": len(W), "wpm": round(60 * len(W) / (W[-1].end - W[0].start)) if W else 0,
                      "gaps_over_1.5s": [g for g in gaps if g[1] > 1.5][:12], "bpm_est": bpm, "beat_strength": strength, "lufs": I[-1].strip() if I else None}), flush=True)
