"""Find the caption-free library original of each source shot: thumbnail correlation of source frames against every pulled clip in lib/ at 4 fps
(per-file cache in build/libf/). Three zoom variants of the library frame, because the editor punched in on some clips.
    python edit/match_lib.py -> build/match.json (best clip, time and zoom per shot)"""
import json, os, subprocess, glob, hashlib, numpy as np, cv2
W, H = 36, 64; BW, BH = 54, 96
os.makedirs("build/libf", exist_ok=True)
def frames(path, fps):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-skip_frame", "nokey", "-i", path, "-vsync", "passthrough", "-frame_pts", "1", "-vf", f"scale={BW}:{BH}:force_original_aspect_ratio=increase,crop={BW}:{BH},format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, BH, BW)
R = np.load("build/src_thumbs.npy"); S = json.load(open("build/src_shots.json"))
mask = np.ones((H, W), bool); mask[int(H * .73):int(H * .88)] = False; mask[int(H * .11):int(H * .27)] = False
def nz(a):
    a = a[..., mask]; a = a - a.mean(-1, keepdims=True); return a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-6)
ZOOMS = (1.0, 1.15, 1.3)
def variants(fr):                                     # fr: n x BH x BW uint8 -> {zoom: n x H x W float}
    out = {}
    for z in ZOOMS:
        h, w = int(BH / z), int(BW / z); y0, x0 = (BH - h) // 2, (BW - w) // 2
        out[z] = np.array([cv2.resize(f[y0:y0 + h, x0:x0 + w], (W, H), interpolation=cv2.INTER_AREA) for f in fr], np.float32)
    return out
lib = {z: [] for z in ZOOMS}; owner = []
files = [f for f in sorted(glob.glob("lib/**/*.*", recursive=True)) if f.lower().endswith((".mp4", ".mov", ".m4v"))]
def ktimes(path):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-skip_frame", "nokey", "-show_entries", "frame=pts_time", "-of", "csv=p=0", path], capture_output=True, text=True).stdout.split()
    return [float(x.strip(",")) for x in o if x.strip(",")]
def cache(f):
    c = "build/libf/" + hashlib.md5(f.encode()).hexdigest() + ".npz"
    if not os.path.exists(c):
        try: fr = frames(f, 0); kt = ktimes(f)[:len(fr)]; fr = fr[:len(kt)]
        except Exception: fr = np.zeros((0, BH, BW), np.uint8); kt = []
        np.savez(c, fr=fr, kt=np.array(kt))
    return c
import concurrent.futures as cf
with cf.ThreadPoolExecutor(8) as ex: cs = list(ex.map(cache, files))
for f, c in zip(files, cs):
    z_ = np.load(c); fr, kt = z_["fr"], z_["kt"]
    if len(fr) == 0: continue
    v = variants(fr)
    for z in ZOOMS: lib[z].append(nz(v[z]))
    owner += [(f, float(t)) for t in kt]
LN = {z: np.concatenate(lib[z]) for z in ZOOMS}; print(len(files), "files", len(owner), "lib frames", flush=True)
out = []
for s in S:
    if s["f1"] - s["f0"] < 4: continue
    best = (0, None, None, None)
    for f in sorted(set([s["f0"] + 2, (s["f0"] + s["f1"]) // 2, s["f1"] - 3])):
        q = nz(R[f][None])[0]
        for z in ZOOMS:
            c = LN[z] @ q; k = int(c.argmax())
            if c[k] > best[0]: best = (float(c[k]), owner[k], f, z)
    out.append({"n": s["n"], "t0": s["t0"], "t1": s["t1"], "score": round(best[0], 3), "lib": best[1][0], "lib_t": float(best[1][1]), "src_f": best[2], "zoom": best[3]})
    print(s["n"], s["t0"], round(best[0], 2), best[3], best[1][0][8:], best[1][1], flush=True)
json.dump(out, open("build/match.json", "w"), indent=0)
