"""Track the end-card pill (only the pill, not the headline) per frame: scale 0.25-1.25 in 0.01 steps. -> edit/banner_track.json {f: [score, s, tx, ty]} (ref 1080 coords -> frame)"""
import cv2, numpy as np, subprocess, json
ref = cv2.imread("work/banner_ref.png"); PX0, PY0, PX1, PY1 = 171, 612, 916, 715; T = ref[PY0:PY1, PX0:PX1]
p = subprocess.Popen(["ffmpeg","-v","error","-ss",f"{2581/30:.4f}","-i","src/original.mp4","-f","rawvideo","-pix_fmt","bgr24","-"], stdout=subprocess.PIPE)
track = {}; f = 2581
while True:
    b = p.stdout.read(720*1280*3)
    if len(b) < 720*1280*3: break
    im = cv2.resize(np.frombuffer(b, np.uint8).reshape(1280, 720, 3), (1080, 1920), interpolation=cv2.INTER_LANCZOS4)[400:900]
    best = None
    for s in np.arange(0.25, 1.26, 0.01):
        t = cv2.resize(T, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        r = cv2.matchTemplate(im, t, cv2.TM_CCOEFF_NORMED); _, mx, _, loc = cv2.minMaxLoc(r)
        if best is None or mx > best[0]: best = (mx, s, loc[0], loc[1] + 400)
    mx, s, x, y = best; track[f] = [round(float(mx), 3), round(float(s), 3), float(x - s*PX0), float(y - s*PY0)]; f += 1
json.dump(track, open("edit/banner_track.json", "w"))
for k in range(2581, 2600): print(k, track[k])
