"""Skechers logo boxes per source frame (skechers_blur.md: blur only the logo, never the shoe).
    python edit/logos.py            # writes build/logo_tracks.json
    python edit/logos.py check SRC t0 t1   # sheet of the boxes drawn on frames every 0.17 s
Boxes are in the source's displayed pixels (after rotation); keys = round(source_time * 30).
Two ways to get boxes: TRACK = template tracking from one seed box (stable shoe in hand), SEEDS = hand-read boxes linearly interpolated."""
import json, subprocess, sys
from pathlib import Path
import numpy as np, cv2
P = Path(__file__).resolve().parent.parent

def frames(src, t0, t1, fps=30):
    w, h = probe(src)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-i", str(P / src), "-t", f"{t1 - t0:.3f}", "-vf", f"fps={fps}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    n = len(raw) // (w * h * 3)
    return [np.frombuffer(raw[i * w * h * 3:(i + 1) * w * h * 3], np.uint8).reshape(h, w, 3) for i in range(n)], w, h

def probe(src):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height:stream_side_data=rotation", "-of", "json", str(P / src)], capture_output=True, text=True)
    s = json.loads(r.stdout)["streams"][0]; w, h = s["width"], s["height"]
    rot = next((abs(int(d.get("rotation", 0))) for d in s.get("side_data_list", []) if "rotation" in d), 0)
    return (h, w) if rot in (90, 270) else (w, h)

def track(src, t0, t1, seed, pad=14, search=50):
    fr, w, h = frames(src, t0, t1); x0, y0, x1, y1 = seed; out = {}
    tpl = cv2.cvtColor(fr[0][y0:y1, x0:x1], cv2.COLOR_BGR2GRAY); bx, by = x0, y0; tw, th = x1 - x0, y1 - y0
    for i, f in enumerate(fr):
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        sx0, sy0 = max(0, bx - search), max(0, by - search); sx1, sy1 = min(w, bx + tw + search), min(h, by + th + search)
        res = cv2.matchTemplate(g[sy0:sy1, sx0:sx1], tpl, cv2.TM_CCOEFF_NORMED); _, sc, _, loc = cv2.minMaxLoc(res)
        if sc > 0.45:
            bx, by = sx0 + loc[0], sy0 + loc[1]
            tpl = cv2.addWeighted(tpl, 0.8, g[by:by + th, bx:bx + tw], 0.2, 0)
        out[str(round((t0 + i / 30) * 30))] = [[bx - pad, by - pad, bx + tw + pad, by + th + pad]]
    return out, w, h

def seeds(src, pts, pad=22):
    w, h = probe(src); out = {}
    for (ta, ba), (tb, bb) in zip(pts, pts[1:]):
        for k in range(round(ta * 30), round(tb * 30) + 1):
            a = (k / 30 - ta) / max(1e-6, tb - ta); b = [ba[j] + (bb[j] - ba[j]) * a for j in range(4)]
            out[str(k)] = [[b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad]]
    return out, w, h

def main():
    tracks = {}
    # presenter holding the Skechers (v2: Kling avatar clip gen/doc2/d3.mp4, 1072x1920, of keyframe K2): the S mark on the side panel
    o, w, h = track("gen/doc2/d3.mp4", 0.0, 13.6, (198, 1098, 288, 1148)); tracks["DOC:d3"] = dict(w=w, h=h, **o)
    # creator clip: pink Skechers in hand, then on the foot (hand-read from a 0.5 s gridded sheet)
    o1, w, h = track("lib/sketchers.mp4", 0.6, 3.0, (338, 420, 398, 460), pad=18)
    o2, w, h = track("lib/sketchers.mp4", 4.4, 7.6, (150, 395, 202, 422), pad=18); o = {**o1, **o2}
    tracks["lib/sketchers.mp4"] = dict(w=w, h=h, **o)
    # keyframe still of the presenter holding the Skechers (1080x1920 render with a 4 % push-in)
    tracks["gen/stills/K2_skechers.mp4"] = dict(w=1080, h=1920, **{str(k): [[170, 1075, 320, 1180]] for k in range(0, 100)})
    json.dump(tracks, open(P / "build" / "logo_tracks.json", "w"))
    print({k: len(v) - 2 for k, v in tracks.items()})

def check(src, t0, t1):
    tr = json.load(open(P / "build" / "logo_tracks.json"))[src]; key = src.replace("DOC:", "gen/doc2/") + (".mp4" if src.startswith("DOC:") else "")
    fr, w, h = frames(key, t0, t1, fps=6); tiles = []
    for i, f in enumerate(fr):
        k = str(round((t0 + i / 6) * 30)); f = f.copy()
        for b in tr.get(k, []): cv2.rectangle(f, (int(b[0]), int(b[1])), (int(b[2]), int(b[3])), (0, 0, 255), 3)
        cv2.putText(f, f"{t0 + i / 6:.2f}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
        tiles.append(cv2.resize(f, (w * 300 // h, 300)))
    rows = [np.hstack(tiles[i:i + 8] + [np.zeros_like(tiles[0])] * (8 - len(tiles[i:i + 8]))) for i in range(0, len(tiles), 8)]
    cv2.imwrite("/tmp/claude-0/s/292487481651/scratchpad/logo_check.jpg", np.vstack(rows))

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "check": check(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    else: main()
