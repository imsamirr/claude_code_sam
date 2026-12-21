"""Per-ad measurements for the 2026-12-21 winners study.
python3 -I tools/measure.py <name> ...   (reads media/<name>.mp4, out/<name>/cuts.json, out/<name>.words.json)
Writes out/<name>.measure.json and out/<name>.shots.tsv (one row per shot: start, len, words, face area %, face y, caption band y/height).
Face = OpenCV YuNet on the shot's middle frame. Caption band = rows of bright text with a dark outline/box edge,
measured on the middle frame at 1080 wide (heights are line heights, roughly cap height + descender)."""
import sys, json, subprocess, re, statistics as st
import numpy as np, cv2

FACE = cv2.FaceDetectorYN.create("models/yunet.onnx", "", (540, 960), 0.6)

def frame(path, t):
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", f"{t:.2f}", "-i", path, "-frames:v", "1",
                          "-vf", "scale=1080:1920", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3) if len(raw) == 1920 * 1080 * 3 else None

def faces(img):
    small = cv2.resize(img, (540, 960)); _, f = FACE.detect(small)
    if f is None: return 0.0, None
    big = max(f, key=lambda r: r[2] * r[3])
    return round(100 * big[2] * big[3] / (540 * 960), 2), round((big[1] + big[3] / 2) / 960, 2)

def caption_bands(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    white = (g > 225).astype(np.uint8); dark = (g < 40).astype(np.uint8)
    # text = white pixels that touch dark pixels within 4 px (outline or box edge)
    near_dark = cv2.dilate(dark, np.ones((9, 9), np.uint8))
    txt = white & near_dark
    rows = txt.sum(1)
    on = rows > 25
    bands = []; y = 0
    while y < 1920:
        if on[y]:
            y0 = y
            while y < 1920 and on[y]: y += 1
            if 30 <= y - y0 <= 180:
                cols = np.where(txt[y0:y].sum(0) > 0)[0]
                bands.append((y0, y - y0, int(cols.min()), int(cols.max())))
        y += 1
    return bands

def loud(path):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", e)
    return float(m[-1]) if m else None

def rms_track(path):
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", path, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    hop = 1600  # 0.1 s
    n = len(a) // hop
    return 20 * np.log10(np.sqrt((a[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-6)

for name in sys.argv[1:]:
    path = f"media/{name}.mp4"
    shots = json.load(open(f"out/{name}/cuts.json"))["shots"]
    try: W = json.load(open(f"out/{name}.words.json"))
    except Exception: W = []
    rows = []
    for s in shots:
        t = s["start"] + s["len"] / 2
        img = frame(path, t)
        fa, fy = faces(img) if img is not None else (0, None)
        bands = caption_bands(img) if img is not None else []
        ws = [w["w"] for w in W if s["start"] - 0.05 <= w["s"] < s["end"] - 0.05]
        rows.append({"start": s["start"], "len": s["len"], "words": len(ws), "text": " ".join(ws),
                     "face_pct": fa, "face_y": fy, "bands": bands})
    # speech rate: words over time spans between words with gaps < 1.0 s
    talk = 0.0
    for a, b in zip(W, W[1:]):
        talk += min(b["s"] - a["s"], 1.0)
    wpm = round(60 * len(W) / talk) if talk else None
    gaps = [(a["e"], b["s"]) for a, b in zip(W, W[1:]) if b["s"] - a["e"] > 0.4]
    R = rms_track(path)
    sp = [R[int(w["s"] * 10):int(w["e"] * 10) + 1].mean() for w in W if w["e"] - w["s"] > 0.15]
    gp = [R[int(a * 10) + 1:int(b * 10) - 1].mean() for a, b in gaps if int(b * 10) - int(a * 10) > 3]
    lens = [r["len"] for r in rows]
    face_shots = [r for r in rows if r["face_pct"] >= 0.6]
    big_face = [r for r in rows if r["face_pct"] >= 4]
    cap_y = [b[0] + b[1] / 2 for r in rows for b in r["bands"]]
    cap_h = [b[1] for r in rows for b in r["bands"]]
    out = {"name": name, "dur": shots[-1]["end"], "shots": len(rows), "median": st.median(lens),
           "share_lt1": round(sum(l < 1 for l in lens) / len(lens), 2),
           "face_share_time": round(sum(r["len"] for r in face_shots) / shots[-1]["end"], 2),
           "bigface_share_time": round(sum(r["len"] for r in big_face) / shots[-1]["end"], 2),
           "words": len(W), "wpm": wpm, "words_per_shot_med": st.median([r["words"] for r in rows]),
           "first_word": W[0]["s"] if W else None,
           "lufs": loud(path),
           "speech_db": round(float(np.median(sp)), 1) if sp else None,
           "gap_db": round(float(np.median(gp)), 1) if gp else None, "n_gaps": len(gp),
           "cap_y_med": round(st.median(cap_y)) if cap_y else None,
           "cap_y_p10_p90": [round(float(np.percentile(cap_y, 10))), round(float(np.percentile(cap_y, 90)))] if cap_y else None,
           "cap_line_h_med": round(st.median(cap_h)) if cap_h else None,
           "frames_with_text_band": round(sum(1 for r in rows if r["bands"]) / len(rows), 2)}
    json.dump(out, open(f"out/{name}.measure.json", "w"), indent=1)
    with open(f"out/{name}.shots.tsv", "w") as f:
        f.write("i\tstart\tlen\tface_pct\tface_y\tbands\twords\n")
        for i, r in enumerate(rows, 1):
            f.write(f"{i}\t{r['start']:.2f}\t{r['len']:.2f}\t{r['face_pct']}\t{r['face_y']}\t{r['bands']}\t{r['text']}\n")
    print(json.dumps(out), flush=True)
