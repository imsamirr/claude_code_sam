"""Generated-asset gate + speech check for a test clip.  score_clip.py clip.mp4 [more.mp4 ...]
   Prints: size, fps, bitrate, length, audio; jump scan (frame diff > 4x clip median and > 8); scene cuts (scene > 0.3);
   sharpness (Laplacian variance of the centre 60 % at native size, mean of 5 frames); Whisper transcript and word errors against the line."""
import sys, subprocess, json, re, numpy as np, cv2
LINE = "here try mine i keep an extra pair and i miss walking with you wait really".split()
from faster_whisper import WhisperModel
wm = WhisperModel("medium", device="cpu", compute_type="int8", cpu_threads=4)
def lev(a, b):
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(b, 1): p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (x != y))
    return d[-1]
for v in sys.argv[1:]:
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", v], capture_output=True, text=True).stdout)
    vs = next(s for s in pr["streams"] if s["codec_type"] == "video"); au = [s for s in pr["streams"] if s["codec_type"] == "audio"]
    cap = cv2.VideoCapture(v); fr = []
    while True:
        ok, f = cap.read()
        if not ok: break
        fr.append(f)
    g = [cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (360, 640)).astype(np.int16) for f in fr]
    d = np.array([np.abs(b - a).mean() for a, b in zip(g, g[1:])]); med = float(np.median(d))
    jumps = [(i + 1, round(float(x), 1)) for i, x in enumerate(d) if x > 4 * med and x > 8]
    freezes = int((d < 0.05).sum())
    sc = subprocess.run(["ffmpeg", "-i", v, "-vf", "select='gt(scene,0.3)',showinfo", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr.count("pts_time")
    H, W = fr[0].shape[:2]; sh = []
    for k in np.linspace(5, len(fr) - 5, 5).astype(int):
        c = cv2.cvtColor(fr[k][int(H * .2):int(H * .8), int(W * .2):int(W * .8)], cv2.COLOR_BGR2GRAY); sh.append(cv2.Laplacian(c, cv2.CV_64F).var())
    txt = ""
    if au:
        pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
        a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
        segs, _ = wm.transcribe(a, language="en", beam_size=5); txt = " ".join(s.text.strip() for s in segs)
    w = re.sub(r"[^a-z' ]", "", txt.lower().replace("’", "'")).replace("'", "").split()
    lu = subprocess.run(["ffmpeg", "-nostats", "-i", v, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", lu)
    print(json.dumps(dict(clip=v.split("/")[-1], size=f"{vs['width']}x{vs['height']}", codec=vs["codec_name"], fps=vs["r_frame_rate"], dur=round(float(pr["format"]["duration"]), 2),
        mbps=round(int(pr["format"]["bit_rate"]) / 1e6, 2), audio=(f"{au[0]['codec_name']} {au[0]['sample_rate']} {au[0].get('channels')}ch" if au else "none"),
        lufs=(m[-1] if m else None), diff_median=round(med, 2), jumps=jumps[:8], frozen_frames=freezes, scene_cuts=sc, sharp=round(float(np.mean(sh))),
        heard=txt, word_errors=f"{lev(LINE, w)}/{len(LINE)}")), flush=True)
