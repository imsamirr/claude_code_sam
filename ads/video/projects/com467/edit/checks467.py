"""COM467 measurable checks (cartoon-ads/references/checks.md 1, 2, 6, 11, 13 + master length and format): python edit/checks467.py [H1 H2 H3] -> build/checks.json"""
import json, subprocess, sys, statistics as st, re, collections
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import engine4 as E, edl4
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower()); out = {}
SAY = {"68yearold": "68yearold", "60": "60"}
for h in sys.argv[1:] or ["H1", "H2", "H3"]:
    fin = E.P / "out" / f"COM467_{h}_final.mp4"; audio, words, off, total = E.timeline_audio(h); shots = E.build([dict(x) for x in edl4.shots(h)], words, total)
    pr = subprocess.run(["ffprobe", "-v", "quiet", "-select_streams", "v", "-show_entries", "stream=width,height,r_frame_rate:format=duration", "-of", "csv=p=0", str(fin)], capture_output=True, text=True).stdout.split()
    w, hh = 96, 170; raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", str(fin), "-vf", f"scale={w}:{hh}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
    F = np.frombuffer(raw, np.uint8).reshape(-1, hh, w).astype(np.float32); d = np.abs(np.diff(F[:, :120], axis=0)).mean((1, 2))          # top 70 % only: captions change below
    stills, freezes = [], []
    for s in shots:
        a, b = s["f0"] + 3, min(len(F) - 1, s["f0"] + s["n"] - 3)
        if b - a > 6 and np.abs(F[a, :120] - F[b, :120]).mean() < 1.2 and d[a:b].mean() < 0.25: stills.append((s["_clip"], round(s["t0"], 1)))
        run = 0
        for k in range(a, b):
            run = run + 1 if d[k] < 0.02 else 0
            if run == 5: freezes.append((s["_clip"], round(k / E.FPS, 1)))
    rep = [c for c, n in collections.Counter(s["_clip"] for s in shots).items() if n > 1]
    dur = [s["n"] / E.FPS for s in shots]
    from faster_whisper import WhisperModel
    pcm = subprocess.run(["ffmpeg", "-v", "quiet", "-i", str(fin), "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout; au = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    script = " ".join(w["w"] for ws in words.values() for w in ws); heard = {}
    for m in ("small.en", "medium.en"):
        segs, _ = WhisperModel(m, device="cpu", compute_type="int8", cpu_threads=4).transcribe(au, language="en"); heard[m] = " ".join(x.text.strip() for x in segs)
    key = ["ComfortWear", "Ortho", "Stretch", "Cushion", "podiatrist", "Hokas", "Skechers", "Nikes", "bunions", "Burgundy", "Brenda", "guarantee", "refund", "sitewide", "shipping"]
    kw = {k: [len(re.findall(norm(k)[:6], norm(heard[m]))) for m in heard] + [len(re.findall(norm(k)[:6], norm(script)))] for k in key if norm(k)[:6] in norm(script)}
    out[h] = {"probe": pr, "timeline_s": round(total, 2), "length_ok": abs(float(pr[-1]) - total) < 0.3, "shots": len(shots), "median_shot_s": round(st.median(dur), 2), "under_1s": sum(x < 1 for x in dur), "max_shot_s": round(max(dur), 2),
              "first_cuts_s": [round(s["t0"], 2) for s in shots[1:4]], "stills": stills, "freezes": freezes, "repeated_clips": rep, "keywords_heard_small_medium_script": kw, "heard_medium": heard["medium.en"]}
    print(h, {k: v for k, v in out[h].items() if k not in ("heard_medium",)}, flush=True)
json.dump(out, open(E.P / "build" / "checks.json", "w"), indent=1)
