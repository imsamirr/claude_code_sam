"""Reviews screen (COM55 62.77-65.40 s): the English caption is fixed while the review screenshots scroll beneath it. Caption mask =
pixels that stay constant through the shot (white letters and their dark outline); each frame's hidden picture is taken from nearby
frames, aligned with a homography fitted on features outside the caption, accepted where it agrees around the caption.
Imported by capfill.py; python edit/revfill.py t ... writes a test sheet."""
import sys, subprocess, numpy as np, cv2
REF = "reference/COM55_notion.mp4"; FPS = 30
A, B = int(round(62.77 * FPS)) + 1, int(round(65.40 * FPS))   # B exclusive: frame 1961 is the last reviews frame (cut at 1962)
Y0, Y1 = 1250, 1530

def frames():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{A / FPS:.4f}", "-i", REF, "-frames:v", str(B - A), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3)

def capmask(F):
    s = F[::3, Y0:Y1].astype(np.float32); sd = s.std(0).mean(2); mn = s.mean(0)
    const = (sd < 6) & ((mn.min(2) > 225) | (mn.max(2) < 110))
    const &= ~((mn.min(2) > 225) & (s.min(0).min(2) > 225))           # white paper that never changes is not caption
    m = np.zeros((1920, 1080), np.uint8); m[Y0:Y1] = const
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); return cv2.dilate(m, np.ones((7, 7), np.uint8))

def fill_all(F):
    M = capmask(F); orb = cv2.ORB_create(3000); G = [cv2.cvtColor(f, cv2.COLOR_RGB2GRAY) for f in F]
    keep = (cv2.dilate(M, np.ones((41, 41), np.uint8)) == 0).astype(np.uint8)
    KD = [orb.detectAndCompute(g, keep) for g in G]; bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    ring = (cv2.dilate(M, np.ones((31, 31), np.uint8)) > 0) & (M == 0); out = []
    for i in range(len(F)):
        b = F[i].copy(); todo = M > 0
        for d in sorted(range(-40, 41), key=abs):
            j = i + d
            if d == 0 or j < 0 or j >= len(F) or not todo.any(): continue
            (ki, di), (kj, dj) = KD[i], KD[j]
            if di is None or dj is None: continue
            mt = bf.match(dj, di)
            if len(mt) < 20: continue
            src = np.float32([kj[m.queryIdx].pt for m in mt]); dst = np.float32([ki[m.trainIdx].pt for m in mt])
            Hm, inl = cv2.findHomography(src, dst, cv2.RANSAC, 2.0)
            if Hm is None or inl.sum() < 15: continue
            wj = cv2.warpPerspective(F[j], Hm, (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            # in frame j the caption sits at the same screen place, so the warped content is clean where (warp of M) is 0
            mj = cv2.warpPerspective(M, Hm, (1080, 1920), flags=cv2.INTER_NEAREST, borderValue=1) > 0
            diff = np.abs(wj.astype(int) - b.astype(int)).mean(2)
            if (diff[ring] < 18).mean() < 0.85: continue
            ok = todo & ~mj; b[ok] = wj[ok]; todo &= ~ok
        if todo.any(): b = cv2.inpaint(b, todo.astype(np.uint8), 5, cv2.INPAINT_TELEA)
        out.append(b[Y0:Y1])
    return A, out

if __name__ == "__main__":
    from PIL import Image
    F = frames(); a, out = fill_all(F[:]); rows = []
    for t in map(float, sys.argv[1:]):
        i = int(round(t * FPS)) - A; rows.append(np.hstack([F[i][Y0:Y1], out[i]]))
    Image.fromarray(np.vstack(rows)).resize((1080, (Y1 - Y0) * len(rows) // 2)).save("build/revfill_test.jpg")

def save_into_clean():
    """write the reviews frames into build/cb/clean.npy (made by capfill.py), same band and x range"""
    import json
    meta = json.load(open("build/cb/meta.json")); C = np.load("build/cb/clean.npy", mmap_mode="r+")
    F = frames(); a, out = fill_all(F)
    for k, b in enumerate(out):
        i = a + k - meta["F0"]
        if 0 <= i < meta["N"]: C[i] = b[:, meta["X0"]:meta["X0"] + C.shape[2]]
    C.flush(); print("reviews frames written", len(out))
