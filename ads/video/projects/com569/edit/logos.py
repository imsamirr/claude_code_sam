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
    # v2: hand-read boxes for the window used (0.37-2.0 s); the tracker drifted when the shoe turned
    src = "lib/sketchers.mp4"; d = tracks.setdefault(src, {})
    for pts, pad in [([(0.3, (398, 452, 443, 488)), (0.4, (395, 450, 440, 485)), (0.7, (300, 405, 365, 450)), (1.0, (209, 365, 289, 410)), (1.3, (230, 355, 310, 400)), (1.6, (250, 350, 330, 395)), (1.9, (232, 325, 310, 368)), (2.2, (214, 300, 289, 340)), (2.6, (214, 290, 289, 335))], 22),
                     ([(0.3, (335, 565, 385, 600)), (0.4, (335, 565, 385, 600)), (0.8, (250, 520, 300, 560)), (0.85, (250, 520, 250, 520))], 20)]:
        o, w, h = seeds(src, pts, pad=pad); d.update(w=w, h=h)
        for k, v in o.items(): d.setdefault(k, []).extend(v)
    # black Skechers in a store (H3): big S, tongue tag, blue side tag, box wordmark
    # v2: hand-read boxes (template tracking drifted on the black knit): S, tongue tag, blue side tag, box wordmark
    src = "lib/snaptik_7474372737029442822_v3.mp4"; d = tracks.setdefault(src, {})
    for pts in [[(1.9, (160, 500, 320, 645)), (2.6, (162, 470, 324, 610)), (3.2, (148, 425, 278, 550)), (3.8, (142, 410, 252, 530)), (4.2, (140, 400, 250, 520))],
                [(1.9, (270, 365, 340, 420)), (2.6, (309, 350, 369, 395)), (3.2, (308, 345, 363, 390)), (3.8, (297, 325, 347, 365)), (4.2, (295, 318, 345, 358))],
                [(1.9, (405, 560, 470, 630)), (2.6, (414, 570, 464, 625)), (3.2, (353, 575, 413, 620)), (3.8, (362, 550, 417, 595)), (4.2, (362, 545, 417, 590))],
                [(1.9, (315, 240, 375, 320)), (2.6, (324, 240, 369, 300)), (3.2, (323, 230, 388, 300)), (3.8, (312, 220, 392, 280)), (4.2, (312, 215, 392, 275))]]:
        o, w, h = seeds(src, pts, pad=16); d.update(w=w, h=h)
        for k, v in o.items(): d.setdefault(k, []).extend(v)
    # v2: the doctor's Skechers (S already blurred on the keyframe before lip-sync): soften that patch again with the clean blur
    o, w, h = track("gen/avatar/d1.mp4", 0.0, 2.6, (793, 1087, 866, 1171), pad=18); tracks["DOC:d1"] = dict(w=w, h=h, **o)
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
