"""Sync the AI nurse clips (Kling 4.0, she speaks the line in a cloned voice) to OUR VO:
find the spoken words in the clip (whisper), find the same words in the VO take, time-stretch the clip so her speech
spans exactly the VO span, keep 0.12 s lead-in. Writes gen/pres/<shot>.mp4 (1080x1920, no audio) + gen/pres/sync.json
{shot: {sec, first_word_index, vo_start, vo_end}} so the EDL can anchor the shot on that word."""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel
E = Path(__file__).resolve().parent; G = E.parent / "gen" / "pres"
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower().replace("%", "percent"))
NUM = {"500": "five hundred", "65": "sixtyfive", "180": "one hundred eighty", "300": "three hundred", "74": "seventyfour", "25": "twentyfive"}
LINES = {  # shot: (section, exact VO words the nurse says)
 "H1_01": ("H1", "If you want to avoid assisted living,"), "H3_01": ("H3", "If you want to avoid assisted living,"),
 "H2_01": ("H2", "We asked 500 women over 65"), "P1_01": ("P1", "And here is the heartbreaking truth:"),
 "P1_11": ("P1", "The shoes you put on your feet"), "P1_25": ("P1", "Let me show you the four shoes"),
 "P2_02": ("P2", "These cost around 65 dollars,"), "P2_06": ("P2", "foam has zero support. The moment"),
 "P3_01": ("P3", "Number two: New Balance. These are"), "P3_09": ("P3", "And do not get me started on the laces."),
 "P4_01": ("P4", "Number three: 180 dollar thick cushion shoes"), "P5_01": ("P5", "And number four: those 300 dollar"),
 "P5_18": ("P5", "Your mobility left because your shoes failed your feet."), "P6_01": ("P6", "This is the Ortho Stretch Cushion Shoe"),
 "P7_16": ("P7", "One 74 year old grandmother wrote to us"), "P8_06": ("P8", "But right now, for our Black Friday Sale,"),
 "P9_01": ("P9", "This is not just about a pair of shoes."),
}
SRC = {"H3_01": "H1_01"}
TAKE = lambda sec: sec if sec.startswith("H") else ("bodyA" if sec in ("P1", "P2", "P3", "P4", "P5") else "bodyB")
wm = WhisperModel("small.en", device="cpu", compute_type="int8")

def vo_span(sec, phrase):
    ws = json.load(open(E / "vo3" / f"{TAKE(sec)}_final.json"))["sections"][sec]; toks = [norm(t) for t in phrase.split()]
    for i in range(len(ws) - len(toks) + 1):
        if [norm(w["w"]) for w in ws[i:i + len(toks)]] == toks: return i, ws[i]["s"], ws[i + len(toks) - 1]["e"]
    raise KeyError(phrase)

def clip_speech(path):
    pcm = subprocess.run(["ffmpeg", "-v", "quiet", "-i", str(path), "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    w = [x for s in wm.transcribe(a, language="en", word_timestamps=True)[0] for x in s.words]
    if not w: return None
    return max(0.0, w[0].start), w[-1].end

out = json.load(open(G / "sync.json")) if (G / "sync.json").exists() else {}
for shot, (sec, phrase) in LINES.items():
    raw = G / f"raw_{SRC.get(shot, shot)}.mp4"
    if not raw.exists(): print("missing", shot); continue
    i, vs, ve = vo_span(sec, phrase); sp = clip_speech(raw)
    if not sp: print("no speech", shot); continue
    cs, ce = sp; f = (ve - vs) / max(0.3, ce - cs)          # >1 = slow the clip down
    f = min(1.4, max(0.6, f))
    lead = 0.12; ss = max(0.0, cs - lead / f)
    dur_out = (ve - vs) + lead + 0.9
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", str(raw), "-an",
                    "-vf", f"setpts={f:.4f}*PTS,fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,tpad=stop_mode=clone:stop_duration=3",
                    "-t", f"{dur_out:.2f}", "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", str(G / f"{shot}.mp4")], check=True)
    out[shot] = {"sec": sec, "phrase": phrase, "word": i, "vo_start": round(vs, 3), "vo_end": round(ve, 3), "stretch": round(f, 3)}
    print(shot, f"stretch {f:.2f}", flush=True)
json.dump(out, open(G / "sync.json", "w"), indent=1)
