"""Word gate on the finished master (v4): faster-whisper large-v3 on the master's own audio against the caption script.
Any word that is not in the script fails (it caught 10 % of COM55's next sentence leaking under each recorded line).
    python edit/words_master.py out/COM562_H1_v4.mp4"""
import subprocess, numpy as np, re, sys, difflib, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import build as B
from faster_whisper import WhisperModel
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", sys.argv[1], "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, np.float32)
segs, _ = WhisperModel("large-v3", device="cpu", compute_type="int8").transcribe(x, beam_size=5, word_timestamps=True, condition_on_previous_text=False)
ws = [w for s in segs for w in s.words]; txt = " ".join(w.word.strip() for w in ws)
T, total = B.timeline(); bf, _ = B.broll_plan(T)
n = lambda t: re.sub(r"[^a-z0-9 ]", "", t.lower().replace("-", " ").replace("500,000", "500000").replace("500 ,000", "500000").replace(" ten", " 10").replace("gowalk", "go walk")).split()
a, b = n(" ".join(c[2] for c in B.captions(T))), n(txt)
d = [(a[i1:i2], b[j1:j2]) for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b).get_opcodes() if tag != "equal"]
doc = [w for w in ws if 2.5 <= w.start < bf]; br = [w for w in ws if w.start >= bf]
print("wpm presenter section", round(len(doc) / ((doc[-1].end - doc[0].start) / 60)), "| b-roll and offer", round(len(br) / ((br[-1].end - br[0].start) / 60)), "| last word ends", round(ws[-1].end, 2), "of", round(len(x) / 16000, 2))
print("script vs heard:", d if d else "identical")
