"""Pin the customer question (StefanBrain's words, edit/onscreen_text.json, drawn by gfx486.monitor) onto the green monitor screen of a lip-synced hook clip, frame by frame at 1080x1920
(method from com467/edit/tablet_page.py). The green original is kept as gen/V_<id>_green.mp4.    python edit/monitor_pin.py h1_read H1 [h2_over H2 h3_lean H3]"""
import subprocess, sys, shutil, numpy as np, cv2
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gfx486 as GX
P = Path(__file__).resolve().parent.parent; G = P / "gen"; W, H = 1080, 1920
def order(q):
    q = q[np.argsort(q[:, 1])]; t, b = q[:2], q[2:]; t = t[np.argsort(t[:, 0])]; b = b[np.argsort(b[:, 0])]; return np.float32([t[0], t[1], b[1], b[0]])
def pin(sid, hook):
    src = G / f"V_{sid}_green.mp4"
    if not src.exists(): shutil.copy(G / f"V_{sid}.mp4", src)
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", str(src), "-vf", f"scale={W}:{H}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    F = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3); page = None
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", str(G / f"V_{sid}.mp4")], stdin=subprocess.PIPE)
    prev = None; bad = 0; areas = []
    for fr in F:
        hsv = cv2.cvtColor(fr, cv2.COLOR_BGR2HSV); m = cv2.inRange(hsv, (40, 110, 110), (85, 255, 255))
        cs, _ = cv2.findContours(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8)), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); quad = None
        if cs:
            c = max(cs, key=cv2.contourArea); hull = cv2.convexHull(c); areas.append(cv2.contourArea(c))
            for eps in (0.02, 0.03, 0.05, 0.08):
                ap = cv2.approxPolyDP(hull, eps * cv2.arcLength(hull, True), True)
                if len(ap) == 4: quad = order(ap.reshape(4, 2).astype(np.float32)); break
            if quad is None: quad = order(cv2.boxPoints(cv2.minAreaRect(hull)).astype(np.float32)); bad += 1
        if quad is None: quad = prev; bad += 1
        if prev is not None and quad is not None: quad = 0.6 * quad + 0.4 * prev
        prev = quad; out = fr.copy()
        band = cv2.dilate(m, np.ones((61, 61), np.uint8)) > 0
        b_, g_, r_ = [out[..., i].astype(np.int16) for i in range(3)]; lim = np.maximum(b_, r_); spill = band & (g_ > lim)
        g_[spill] = lim[spill]; out[..., 1] = g_.astype(np.uint8); fr2 = out.copy()
        if quad is not None:
            if page is None:
                qw = np.linalg.norm(quad[1] - quad[0]); qh = np.linalg.norm(quad[3] - quad[0]); page = GX.monitor(GX.TXT["monitor"][hook], 900, int(900 * qh / qw))
            ph, pw = page.shape[:2]
            M = cv2.getPerspectiveTransform(np.float32([[0, 0], [pw, 0], [pw, ph], [0, ph]]), quad); wp = cv2.warpPerspective(page, M, (W, H), flags=cv2.INTER_AREA)
            a = cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5), np.uint8)), (0, 0), 1.6).astype(np.float32)[..., None] / 255.0
            scr = np.clip(wp.astype(np.float32) * 0.95 + 8, 0, 255); out = (fr2.astype(np.float32) * (1 - a) + scr * a).astype(np.uint8)
        enc.stdin.write(out.tobytes())
    enc.stdin.close(); enc.wait(); print(sid, len(F), "frames; fallback frames", bad, "; screen area px min/max", int(min(areas)), int(max(areas)))
if __name__ == "__main__":
    a = sys.argv[1:]
    for sid, hook in zip(a[::2], a[1::2]): pin(sid, hook)
