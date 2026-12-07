"""Frame-accurate alignment of a library original to a source shot: in-point, speed and the editor's reframing (similarity transform).
    python edit/align.py [shot numbers]  (default: every shot in build/match.json with score >= MIN) -> build/align.json, build/libcut/<n>.mp4, build/sheets/align_*.jpg"""
import json, os, subprocess, sys, numpy as np, cv2
MIN = 0.72; SW, SH = 720, 1280
S = {s["n"]: s for s in json.load(open("build/src_shots.json"))}; M = {m["n"]: m for m in json.load(open("build/match.json"))}
OV = json.load(open("edit/match_override.json")) if os.path.exists("edit/match_override.json") else {}
AF = "build/align.json"; A = json.load(open(AF)) if os.path.exists(AF) else {}
os.makedirs("build/libcut", exist_ok=True)
cap = cv2.VideoCapture("reference/SOURCE.mp4")
def src(f): cap.set(cv2.CAP_PROP_POS_FRAMES, f); return cap.read()[1]
def tmask(top):
    m = np.full((SH, SW), 255, np.uint8); m[int(SH * .73):int(SH * .88)] = 0
    if top: m[int(SH * .11):int(SH * .27)] = 0
    return m
def small(g, m=None):
    g = cv2.resize(g, (72, 128), interpolation=cv2.INTER_AREA).astype(np.float32)
    k = np.ones((128, 72), bool); k[int(128 * .73):int(128 * .88)] = False; k[int(128 * .11):int(128 * .27)] = False
    v = g[k]; v = v - v.mean(); return v / (np.linalg.norm(v) + 1e-6)
orb = cv2.ORB_create(4000); sift = cv2.SIFT_create(3000)
def affine(sf, lf, top):
    """similarity transform taking library frame pixels (as decoded, any size) to source pixels (720x1280)"""
    g1 = cv2.cvtColor(sf, cv2.COLOR_BGR2GRAY); g2 = cv2.cvtColor(lf, cv2.COLOR_BGR2GRAY)
    k1, d1 = sift.detectAndCompute(g1, tmask(top)); k2, d2 = sift.detectAndCompute(g2, None)
    if d1 is None or d2 is None or len(k1) < 8 or len(k2) < 8: return None, 0
    mm = cv2.BFMatcher().knnMatch(d2, d1, k=2); good = [a for a, b in mm if a.distance < 0.75 * b.distance]
    if len(good) < 8: return None, len(good)
    p2 = np.float32([k2[g.queryIdx].pt for g in good]); p1 = np.float32([k1[g.trainIdx].pt for g in good])
    T, inl = cv2.estimateAffinePartial2D(p2, p1, method=cv2.RANSAC, ransacReprojThreshold=4)
    return (T, int(inl.sum())) if T is not None else (None, 0)
todo = [int(x) for x in sys.argv[1:]] or [n for n, m in M.items() if m["score"] >= MIN or str(n) in OV]
for n in todo:
    s = S[n]; m = dict(M.get(n, {})); m.update(OV.get(str(n), {})); dur = s["t1"] - s["t0"]
    c0 = max(0, m["lib_t"] - 5 - dur * 2); cut = f"build/libcut/{n}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{c0:.3f}", "-t", f"{10 + dur * 4:.3f}", "-i", m["lib"], "-an", "-vf", "fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,scale=trunc(iw/2)*2:trunc(ih/2)*2", "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-pix_fmt", "yuv420p", cut], check=True)
    lc = cv2.VideoCapture(cut); L = []
    while True:
        ok, f = lc.read()
        if not ok: break
        L.append(f)
    top = s["t0"] < 7.7
    def zooms(f):
        h, w = f.shape[:2]; g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); o = []
        for z in (1.0, 1.15, 1.3):
            hh, ww = int(h / z), int(w / z); y0, x0 = (h - hh) // 2, (w - ww) // 2; o.append(small(g[y0:y0 + hh, x0:x0 + ww]))
        return o
    LZ = [zooms(f) for f in L]
    def best(fsrc):
        q = small(cv2.cvtColor(src(fsrc), cv2.COLOR_BGR2GRAY)); sc = np.array([max(float(v @ q) for v in zs) for zs in LZ]); k = int(sc.argmax()); return k, float(sc[k])
    fa, fb = s["f0"] + 1, s["f1"] - 2
    ka, sa = best(fa); kb, sb = best(fb)
    for off in (6, 12, 18):                                   # anchor landed on a transition frame: move it inward
        if sa < 0.9 and fa + off < fb - 4:
            k2, s2 = best(s["f0"] + off)
            if s2 > sa: fa, ka, sa = s["f0"] + off, k2, s2
        if sb < 0.9 and fb - off > fa + 4:
            k2, s2 = best(s["f1"] - off)
            if s2 > sb: fb, kb, sb = s["f1"] - off, k2, s2
    if fb - fa >= 8 and kb > ka: speed = (kb - ka) / (fb - fa)
    else: speed = 1.0
    if not 0.4 <= speed <= 3.2: speed = 1.0                      # no confident second anchor: play at 1x from the first
    Ta, ia = affine(src(fa), L[ka], top); kb2 = min(len(L) - 1, int(round(ka + (fb - fa) * speed))); Tb, ib = affine(src(fb), L[kb2], top)
    A[str(n)] = {"lib": m["lib"], "cut": cut, "cut_t0": round(c0, 3), "ka": ka, "fa": fa, "fb": fb, "speed": round(speed, 4), "sa": round(sa, 3), "sb": round(sb, 3),
                 "Ta": Ta.tolist() if Ta is not None else None, "Tb": Tb.tolist() if Tb is not None else None, "inl": [ia, ib], "nlib": len(L)}
    json.dump(A, open(AF, "w"), indent=0)
    # check sheet: source | warped original, at both anchors
    tiles = []
    for fs, k, T in ((fa, ka, Ta), (fb, kb2, Tb if Tb is not None else Ta)):
        sfr = src(fs); w = cv2.warpAffine(L[k], np.float32(T), (SW, SH)) if T is not None else cv2.resize(L[k], (SW, SH)); tiles += [sfr, w]
    cv2.imwrite(f"build/sheets/align_{n:02d}.jpg", cv2.resize(np.hstack(tiles), (1080, 480)), [cv2.IMWRITE_JPEG_QUALITY, 80])
    sc = lambda T: round(float(np.hypot(T[0][0], T[0][1])), 3) if T is not None else None
    print(n, s["t0"], os.path.basename(m["lib"])[:40], "ka", ka, "speed", round(speed, 3), "corr", round(sa, 2), round(sb, 2), "inliers", ia, ib, "scale", sc(Ta), sc(Tb), flush=True)
