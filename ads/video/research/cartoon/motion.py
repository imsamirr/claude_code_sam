"""Per-shot motion numbers: how much of a video is real animation, and how much is a still picture with a camera move.
    python motion.py <video.mp4> [...]  -> one JSON line per file
For each shot (cut times from cuts.py) take a frame 0.2 s after its start and one 0.2 s before its end (grey, 180x320).
  raw      = mean abs difference of the two frames (0-255)
  aligned  = the same after the best global zoom + shift (ECC affine fit) is removed, borders cropped
A shot is 'still' when raw < 1.5 (nothing changes), 'moved still' when raw >= 1.5 but aligned < 1.6 and aligned < 0.45 * raw
(the whole change is explained by one camera move over a fixed picture), otherwise 'animated'.
Calibration 2026-12-08: garlic (all illustrated stills with a 4-6 % move, checked by eye) vs therapet (all animated, checked by eye).
'freeze' = a run of more than 6 identical frames at 30 fps inside an animated shot."""
import json, sys, os, subprocess
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "scripts"))
import cuts as C

def grab(path, t, w=180, h=320):
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", f"{max(t,0):.3f}", "-i", path, "-frames:v", "1", "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(h, w).astype(np.float32) if len(raw) == w * h else None

def aligned(a, b):
    W = np.eye(2, 3, dtype=np.float32)
    try:
        _, W = cv2.findTransformECC(cv2.GaussianBlur(a, (5, 5), 0), cv2.GaussianBlur(b, (5, 5), 0), W, cv2.MOTION_AFFINE,
                                    (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 80, 1e-5), None, 5)
    except cv2.error:
        return None
    bb = cv2.warpAffine(b, W, (a.shape[1], a.shape[0]), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
    m = 24
    return float(np.abs(a[m:-m, m:-m] - bb[m:-m, m:-m]).mean())

def run(path, cutlist=None):
    c = cutlist or C.cut_times(path)
    edges = [0] + c["cuts"] + [c["dur"]]
    rows = []
    for a, b in zip(edges, edges[1:]):
        if b - a < 0.5: continue
        f0, f1 = grab(path, a + 0.2), grab(path, b - 0.25)
        if f0 is None or f1 is None: continue
        raw = float(np.abs(f0 - f1).mean()); al = aligned(f0, f1) if raw >= 1.5 else raw
        kind = "still" if raw < 1.5 else ("moved_still" if al is not None and al < 1.6 and al < 0.45 * raw else "animated")
        rows.append({"t": round(a, 2), "len": round(b - a, 2), "raw": round(raw, 2), "aligned": None if al is None else round(al, 2), "kind": kind})
    tot = sum(r["len"] for r in rows) or 1
    agg = lambda k: (sum(r["kind"] == k for r in rows), round(sum(r["len"] for r in rows if r["kind"] == k), 1))
    s, ms, an = agg("still"), agg("moved_still"), agg("animated")
    return {"file": os.path.basename(path), "dur": c["dur"], "detector_shots": len(c["cuts"]) + 1, "measured_shots": len(rows),
            "still_shots": s[0], "still_sec": s[1], "moved_still_shots": ms[0], "moved_still_sec": ms[1], "animated_shots": an[0], "animated_sec": an[1],
            "not_animated_pct_of_time": round(100 * (s[1] + ms[1]) / tot, 1),
            "stills_at": [(r["t"], r["len"]) for r in rows if r["kind"] == "still"][:60], "moved_stills_at": [(r["t"], r["len"]) for r in rows if r["kind"] == "moved_still"][:60]}
if __name__ == "__main__":
    cl = {}
    if os.path.exists(os.path.join(os.path.dirname(__file__), "media", "cuts_all.jsonl")):
        for l in open(os.path.join(os.path.dirname(__file__), "media", "cuts_all.jsonl")): d = json.loads(l); cl[d["file"]] = d
    for p in sys.argv[1:]: print(json.dumps(run(p, cl.get(os.path.basename(p)))), flush=True)
