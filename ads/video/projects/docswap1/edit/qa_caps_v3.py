"""Check 2 (v3): every caption box of the original appears unchanged in the new cut, on every frame (except the two v2 lines that were changed on purpose).
Counts pixels inside each state box (inset 3 px) that differ from the original by > 50. -> prints flagged frames"""
import cv2, numpy as np, json, subprocess, sys
W, H = 720, 1280; R = json.load(open("edit/caprects.json")); V2R = json.load(open("edit/v2_ranges.json"))
po = subprocess.Popen(["ffmpeg","-v","error","-i","src/original.mp4","-f","rawvideo","-pix_fmt","bgr24","-"], stdout=subprocess.PIPE)
pr = subprocess.Popen(["ffmpeg","-v","error","-i",sys.argv[1],"-vf","scale=720:1280:flags=area","-f","rawvideo","-pix_fmt","bgr24","-"], stdout=subprocess.PIPE)
bad = []; f = 0
while True:
    a = po.stdout.read(W*H*3); b = pr.stdout.read(W*H*3)
    if len(a) < W*H*3 or len(b) < W*H*3: break
    if str(f) in R and not (V2R["digits"][0] <= f < V2R["digits"][1] or V2R["cap2"][0] <= f < V2R["cap2"][1]):
        o = np.frombuffer(a, np.uint8).reshape(H, W, 3).astype(int); r = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(int)
        n = 0
        for L, T, Rr, B in R[str(f)]:
            d = np.abs(o[T+3:B-3, L+12:Rr-12] - r[T+3:B-3, L+12:Rr-12]).max(axis=2); n += int((d > 50).sum())
        if n > 30: bad.append((f, round(f/30, 2), n))
    f += 1
print("frames checked", f, "flagged", len(bad)); print(bad[:40])
