"""For each clip: Whisper word times -> a frame in the middle of the friend's line and one in the middle of the lead's answer,
   upper 45 % of the frame, so the open mouth shows who is speaking. Also mouth-area motion left (lead) vs right (friend) in each window."""
import sys, subprocess, numpy as np, cv2
from faster_whisper import WhisperModel
wm = WhisperModel("medium", device="cpu", compute_type="int8", cpu_threads=4); rows = []
for v in sys.argv[2:]:
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    segs, _ = wm.transcribe(np.frombuffer(pcm, np.int16).astype(np.float32) / 32768, language="en", word_timestamps=True)
    W = [w for s in segs for w in s.words]; wi = next(i for i, w in enumerate(W) if "wait" in w.word.lower())
    f0, f1, l0, l1 = W[0].start, W[wi - 1].end, W[wi].start, W[-1].end
    cap = cv2.VideoCapture(v); fps = cap.get(cv2.CAP_PROP_FPS); fr = []
    while True:
        ok, f = cap.read()
        if not ok: break
        fr.append(cv2.resize(f, (540, 960)))
    g = [cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.int16) for f in fr]
    def mot(a, b, x0, x1):
        i0, i1 = int(a * fps), min(int(b * fps), len(g) - 1)
        return float(np.mean([np.abs(g[i + 1][int(960 * .2):int(960 * .38), int(540 * x0):int(540 * x1)] - g[i][int(960 * .2):int(960 * .38), int(540 * x0):int(540 * x1)]).mean() for i in range(i0, i1)]))
    print(f"{v.split('/')[-1]:34s} friend line {f0:.2f}-{f1:.2f}s, lead {l0:.2f}-{l1:.2f}s | face motion during friend line: lead {mot(f0,f1,.05,.45):.1f} friend {mot(f0,f1,.55,.98):.1f} | during lead line: lead {mot(l0,l1,.05,.45):.1f} friend {mot(l0,l1,.55,.98):.1f}", flush=True)
    pick = [fr[min(int((f0 + (f1 - f0) * p) * fps), len(fr) - 1)][:430] for p in (.3, .7)] + [fr[min(int((l0 + (l1 - l0) * p) * fps), len(fr) - 1)][:430] for p in (.35, .8)]
    row = np.hstack(pick); cv2.putText(row, v.split('/')[-1][:-4], (8, 22), cv2.FONT_HERSHEY_SIMPLEX, .7, (0, 255, 255), 2); rows.append(row)
h = len(rows) // 2
cv2.imwrite(sys.argv[1] + "_a.jpg", np.vstack(rows[:h]), [cv2.IMWRITE_JPEG_QUALITY, 88]); cv2.imwrite(sys.argv[1] + "_b.jpg", np.vstack(rows[h:]), [cv2.IMWRITE_JPEG_QUALITY, 88])
