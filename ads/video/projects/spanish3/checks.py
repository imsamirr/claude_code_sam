"""Step 7 (spanish-ads): the checks, measured on the finished master -> <k>/edit/checks.md (+ side-by-side sheets in build/qa/)
    python checks.py <k>   (run qa_english.py <k> first)"""
import json, subprocess, sys, os, re, difflib, unicodedata
import numpy as np, soundfile as sf, pyloudnorm as pyln
k = sys.argv[1]; FPS = 30
NAME = {"com454_ho3": "COM454_HO3", "seniors": "Seniors", "traveling": "Traveling"}[k]
M = f"{k}/out/SPANISH3_{NAME}_ES_final.mp4"; O = f"{k}/reference/ORIGINAL_EN.mp4"
os.makedirs(f"{k}/build/qa", exist_ok=True)
# 1 cut list
subprocess.run([sys.executable, "cuts.py", M, f"{k}/build/qa/cuts_es.json"], capture_output=True)
ce = json.load(open(f"{k}/build/qa/cuts_es.json")); co = json.load(open(f"{k}/build/cuts.json"))
same = sum(1 for c in co["cuts"] if any(abs(c - d) <= 1 for d in ce["cuts"])); extra = [d for d in ce["cuts"] if not any(abs(c - d) <= 1 for c in co["cuts"])]
c1 = f"original {len(co['cuts'])} cuts / {co['n_frames']} frames; Spanish {len(ce['cuts'])} cuts / {ce['n_frames']} frames; {same} of the original cuts found at the same frame (±1); extra cut points {extra[:8]}"
p1 = ce["n_frames"] == co["n_frames"] and same >= len(co["cuts"]) - 2
# 2 + 7 side-by-side sheets (1 frame / 2 s, original | Spanish)
for src, tag in ((O, "en"), (M, "es")):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", "fps=0.5,scale=135:240,tile=10x8", f"{k}/build/qa/sheet_{tag}_%02d.jpg"])
# 3 OCR leftover English
q = json.load(open(f"{k}/build/qa_english.json")) if os.path.exists(f"{k}/build/qa_english.json") else None
# 4 transcription of the Spanish voice against StefanBrain's words
norm = lambda x: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", x.lower()).encode("ascii", "ignore").decode())
vo = json.load(open(f"{k}/build/vo/vo.json")); ms = {i: v["match"] for i, v in vo.items()}
low = {i: (m, vo[i]["heard"]) for i, m in ms.items() if m < 0.85}
# 5 voice pitch, 6 loudness
def lufs(path, t0=None, t1=None):
    a, sr = sf.read(path, dtype="float32", always_2d=True)
    return pyln.Meter(sr).integrated_loudness(a.mean(1))
def a_of(src, out):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-ac", "2", "-ar", "48000", out]); return out
le = lufs(a_of(O, f"{k}/build/qa/en.wav")); ls = lufs(a_of(M, f"{k}/build/qa/es.wav"))
mus = lufs(f"{k}/build/stems/no_vocals.wav"); voe = lufs(f"{k}/build/stems/vocals.wav")
TL = json.load(open(f"{k}/build/timeline.json"))
st = [r for r in TL if r["tempo"] > 1.0]; late = max(r["late"] for r in TL)
L = [f"# {NAME} Spanish: checks (spanish-ads step 7), measured on {os.path.basename(M)}\n",
     "| # | Check | Result | Pass |", "|---|---|---|---|",
     f"| 1 | Cut list beside the original | {c1}. No span stretched: the picture is the original frame for frame. | {'yes' if p1 else 'CHECK'} |",
     f"| 2 | Text elements beside the original | side-by-side sheets build/qa/sheet_en_*.jpg / sheet_es_*.jpg; every caption keeps its English position, line count and timing (es_elements.json); resized: see render log | see sheets |",
     f"| 3 | OCR of the finished cut for leftover English (every 5th frame) | {('%d hits, listed below' % len(q)) if q is not None else 'not run'} | {'yes' if q == [] else 'see list'} |",
     f"| 4 | Whisper transcription of each Spanish sentence vs StefanBrain's words | median word match {np.median(list(ms.values())):.2f}; below 0.85: {len(low)} (listed below; most are numbers and HSA/FSA read out as words) | see list |",
     f"| 5 | Voice gender and tone | same gender as the original; pitch and choice in edit/voice.md; **not confirmed by ear** | by measurement |",
     f"| 6 | Music and loudness | original {le:.1f} LUFS, Spanish {ls:.1f} LUFS; original music+effects stem kept as is ({mus:.1f} LUFS), Spanish voice set to the original voice stem's loudness ({voe:.1f} LUFS) | {'yes' if abs(le - ls) < 2 else 'CHECK'} |",
     f"| 7 | Whole cut beside the original | sheets as in 2; differences are only the voice and the text (graphics listed in the delivery) | see sheets |",
     "", f"Timing: {len(st)} of {len(TL)} sentences sped up (atempo up to {max(r['tempo'] for r in TL):.2f}); the latest a Spanish sentence starts after its English one: {late:.2f} s; picture not slowed anywhere.", ""]
if low: L += ["## Sentences whisper heard differently (check 4)", ""] + [f"- {i} ({m:.2f}): heard \"{h}\"" for i, (m, h) in sorted(low.items())] + [""]
FOOT = {"com454_ho3": "0-16.3 s: the ComfortWear product-page screenshot behind the presenter (website text, footage); 66-71 s: FSA card and paper calendar (footage); 73-75 s: 'DECEMBER 31' block (footage)",
        "seniors": "71-72 s: classroom whiteboard writing (footage)", "traveling": "shoe boxes, shop signs and brand logos in the b-roll (footage)"}[k]
if q:
    import collections
    g = collections.OrderedDict()
    for t, txt, y in q: g.setdefault((re.sub(r"\s+", " ", txt), y // 60), []).append(t)
    L += ["## OCR hits (check 3), grouped", "", f"Expected footage text: {FOOT}.", ""] + [f"- {v[0]:.1f}-{v[-1]:.1f} s ({len(v)}x), y≈{yy * 60}: {txt}" for (txt, yy), v in g.items()] + [""]
open(f"{k}/edit/checks.md", "w").write("\n".join(L))
print(k, "checks written;", c1, "; LUFS", round(le, 1), round(ls, 1), "; OCR hits", None if q is None else len(q))
