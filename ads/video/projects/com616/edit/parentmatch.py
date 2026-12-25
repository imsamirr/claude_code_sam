"""Which library clips are shots of the parent ad (brief: none of Kyro369v2's clips)?  python edit/parentmatch.py <files...> -> build/parent_match.json {name: best correlation}
Reference frames at 2 fps and clip frames at 1 fps, 36x64 gray, rows 30-64 % (between the parent's hook box and caption), zero-mean normalised correlation."""
import sys, subprocess, json, os, numpy as np
def frames(p, fps):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", f"fps={fps},scale=36:64:force_original_aspect_ratio=increase,crop=36:64,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, 64, 36)[:, 19:41].astype(np.float32).reshape(-1, 22 * 36)
    a -= a.mean(1, keepdims=True); return a / (np.linalg.norm(a, axis=1, keepdims=True) + 1e-6)
R = frames("reference/REF_kyro369v2_h2.mp4", 2); out = json.load(open("build/parent_match.json")) if os.path.exists("build/parent_match.json") else {}
for p in sys.argv[1:]:
    n = os.path.basename(p)
    if n in out: continue
    try: c = frames(p, 1); out[n] = round(float((c @ R.T).max()), 3)
    except Exception as e: out[n] = -1
json.dump(out, open("build/parent_match.json", "w"), indent=0)
print(sorted(((v, k) for k, v in out.items()), reverse=True)[:40])
