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
    def add(src, parts):
        for t0, t1, seed, pad in parts:
            o, w, h = track(src, t0, t1, seed, pad=pad)
            d = tracks.setdefault(src, dict(w=w, h=h))
            for k, v in o.items(): d.setdefault(k, []).extend(v)
    # the black Skechers knit turning in a hand (body P1): the S on the side panel until it turns away
    add("lib/Broll_showing_180_degrees_of_Skechers_shoes.mov", [(0.33, 1.6, (185, 670, 265, 770), 24)])
    # pink Skechers Arch Fit try-on (body P1): side S and the S on the outsole heel; second window from 3.0 s
    add("lib/sketchers.mp4", [(0.33, 3.0, (392, 451, 426, 477), 12), (0.33, 3.0, (332, 574, 375, 596), 12), (3.0, 6.0, (131, 605, 174, 622), 12)])
    # black Skechers in a store (H3): big S, tongue tag, blue side tag, box wordmark
    add("lib/snaptik_7474372737029442822_v3.mp4", [(1.9, 4.2, s, 14) for s in [(177, 528, 305, 588), (279, 366, 330, 392), (407, 579, 459, 639), (305, 238, 375, 341)]])
    json.dump(tracks, open(P / "build" / "logo_tracks.json", "w"))
    print({k: len(v) - 2 for k, v in tracks.items()})

def check(src, t0, t1):
    tr = json.load(open(P / "build" / "logo_tracks.json"))[src]; key = src.replace("DOC:", "gen/doc/") + (".mp4" if src.startswith("DOC:") else "")
    fr, w, h = frames(key, t0, t1, fps=6); tiles = []
    for i, f in enumerate(fr):
        k = str(round((t0 + i / 6) * 30)); f = f.copy()
        for b in tr.get(k, []): cv2.rectangle(f, (int(b[0]), int(b[1])), (int(b[2]), int(b[3])), (0, 0, 255), 3)
        cv2.putText(f, f"{t0 + i / 6:.2f}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
        tiles.append(cv2.resize(f, (w * 300 // h, 300)))
    rows = [np.hstack(tiles[i:i + 8] + [np.zeros_like(tiles[0])] * (8 - len(tiles[i:i + 8]))) for i in range(0, len(tiles), 8)]
    cv2.imwrite(str(P / "build" / "logo_check.jpg"), np.vstack(rows))

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "check": check(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]))
    else: main()
