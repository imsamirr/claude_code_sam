"""pitch (median, p90-p10), wpm, pause std, whisper text for audio files.  python edit/vstats.py [--model medium.en] f1[:s:e] ..."""
import sys, subprocess, numpy as np, librosa, warnings; warnings.filterwarnings("ignore")
from faster_whisper import WhisperModel
args = sys.argv[1:] or ["x"]; model = "small.en"
if args[0] == "--model": model = args[1]; args = args[2:]
W = WhisperModel(model, device="cpu", compute_type="int8")
def load(p, s=0, e=None):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", p, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
    return a[int(s * 16000): int(e * 16000) if e else None]
def stats(y):
    f0, v, _ = librosa.pyin(y, fmin=65, fmax=420, sr=16000, frame_length=1024); f0 = f0[v]
    segs, _ = W.transcribe(y, word_timestamps=True, language="en"); ws = [w for s in segs for w in s.words]
    gaps = [b.start - a.end for a, b in zip(ws, ws[1:]) if b.start - a.end > 0.12]
    return dict(f0=round(float(np.median(f0)), 1), rng=round(float(np.percentile(f0, 90) - np.percentile(f0, 10)), 1), wpm=round(60 * len(ws) / (ws[-1].end - ws[0].start)),
                pause_std=round(float(np.std(gaps)) if len(gaps) > 1 else 0.0, 3), npause=len(gaps), dur=round(len(y) / 16000, 1), text=" ".join(w.word.strip() for w in ws))
if __name__ == "__main__":
    for a in args:
        p, *r = a.split(":"); st = stats(load(p, *(float(x) for x in r))); t = st.pop("text"); print(a.split("/")[-1], st, "|", t[:400], flush=True)
