"""Reference-match gate (usage_budget): the original (top row) and our Spanish master (bottom row) at 1 frame per 2 s, one sheet per
~40 s section -> qa/sbs_<k>_<n>.jpg   python sbs.py <k>"""
import sys, subprocess, numpy as np, cv2
k = sys.argv[1]; CODE = {"vid1": "DECWK2-VID1-ES", "vid2": "DECWK2-VID2-ES", "ho3": "COM450-HO3-ES"}[k]; TW, TH = 216, 384
def grab(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", f"fps=1/2,scale={TW}:{TH}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, TH, TW, 3)
A = grab(f"{k}/reference/ORIGINAL_EN.mp4"); B = grab(f"{k}/out/{CODE}_1080.mp4"); n = min(len(A), len(B)); per = 20
for s in range(0, n, per):
    a = [x.copy() for x in A[s:s + per]]; b = [x.copy() for x in B[s:s + per]]
    for j, x in enumerate(a): cv2.putText(x, f"{(s + j) * 2}s", (4, 20), 0, 0.6, (0, 255, 255), 2)
    while len(a) < per: a.append(np.zeros_like(A[0])); b.append(np.zeros_like(A[0]))
    cv2.imwrite(f"qa/sbs_{k}_{s // per + 1}.jpg", np.vstack([np.hstack(a[:10]), np.hstack(b[:10]), np.hstack(a[10:]), np.hstack(b[10:])]), [cv2.IMWRITE_JPEG_QUALITY, 85])
print(k, n, "frames per row;", (n + per - 1) // per, "sheets")
