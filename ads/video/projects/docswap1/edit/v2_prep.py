"""DOCSWAP1 v2 overlays (StefanBrain lines, user approved 2026-12-14 "Fix both in v2"):
 1. caption "Además, te damos 45" -> "...30": the two digits redrawn in place (TikTok Sans 600, the caption font, weight 700 by ink density) -> work/v2_digits.png (+xy)
 2. caption "se asustan a los 30." -> "no los aceptan usados." on the same baseline, same box style -> work/v2_cap2.png (+xy)
 3. end-card banner "40%" -> "60%": work/banner_patch.png tracked per frame -> edit/banner_track.json
 4. exact frame ranges of the changed caption states -> edit/v2_ranges.json  (all in 720 coords; composited after upscaling)"""
import cv2, numpy as np, subprocess, json
from PIL import Image, ImageDraw, ImageFont
FT = "../../fonts/TikTokSans-700.ttf"; W, H = 720, 1280
def frames(a, b):
    p = subprocess.Popen(["ffmpeg","-v","error","-i","src/original.mp4","-f","rawvideo","-pix_fmt","bgr24","-"], stdout=subprocess.PIPE); f = 0
    while True:
        x = p.stdout.read(W*H*3)
        if len(x) < W*H*3 or f >= b: p.kill(); return
        if f >= a: yield f, np.frombuffer(x, np.uint8).reshape(H, W, 3)
        f += 1
F = {f: im.copy() for f, im in frames(2300, 2767)}
def size_for(text, width):
    for s10 in range(400, 700):
        fn = ImageFont.truetype(FT, s10/10); bb = fn.getbbox(text)
        if bb[2]-bb[0] >= width: return fn
# --- exact state ranges (caption band difference between consecutive frames)
band = lambda im: im[880:1040, 60:660].astype(int)
ch = [f for f in range(2301, 2500) if np.abs(band(F[f]) - band(F[f-1])).mean() > 12]
print("caption changes", ch)
s45 = [c for c in ch if 2300 <= c <= 2312][0]; sMay = [c for c in ch if 2390 <= c <= 2400][0]; sSe = [c for c in ch if 2428 <= c <= 2436][0]; sSi = [c for c in ch if 2470 <= c <= 2478][0]
R = {"digits": [int(s45), int(sMay)], "cap2": [int(sSe), int(sSi)]}; json.dump(R, open("edit/v2_ranges.json", "w")); print(R)
# --- 1. digits: line 1 of the "Además, te damos 45" state
ref = F[s45 + 20]; g = ref.min(axis=2)
L = ref[885:955, 40:690]; ink = L.min(axis=2) < 110; ys, xs = np.where(ink)
cols = ink.sum(0); nz = np.flatnonzero(cols); gaps = [i for i in range(nz[0], nz[-1]) if cols[i] == 0 and cols[i-1] > 0]
# the last word ("45") starts after the last gap wider than 8 px
runs = []; i = nz[0]
while i <= nz[-1]:
    if cols[i] == 0:
        j = i
        while j <= nz[-1] and cols[j] == 0: j += 1
        runs.append((i, j)); i = j
    else: i += 1
wide = [r for r in runs if r[1]-r[0] >= 8]; dx0 = wide[-1][1] + 40; dx1 = nz[-1] + 40
dy = np.flatnonzero(ink[:, wide[-1][1]:].any(1)); dy0, dy1 = dy[0] + 885, dy[-1] + 885
base_y = dy1                                              # digits sit on the baseline
print("digits box", dx0, dy0, dx1, dy1)
fn = size_for("se asustan a los 30.", 527)                # size measured on the caption line at 81.6 s
pad = 3; X0, Y0, X1, Y1 = dx0 - pad, dy0 - pad, dx1 + pad + 1, dy1 + pad + 1
patch = np.full((Y1-Y0, X1-X0, 3), 255, np.uint8)
img = Image.fromarray(cv2.cvtColor(patch, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(img)
bb = fn.getbbox("30"); d.text((pad - bb[0], (Y1 - Y0 - pad - 1) - bb[3]), "30", font=fn, fill=(0, 0, 0))
p = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR); cv2.imwrite("work/v2_digits.png", p); json.dump([int(X0), int(Y0)], open("work/v2_digits_xy.json", "w"))
# --- 2. new caption line on the old line's baseline and centre
old = F[sSe + 15]; B = old[926:981, 90:629]; ink = B.min(axis=2) < 110; ys, xs = np.where(ink)
ox0, ox1, otop, obase = xs.min()+90, xs.max()+90, ys.min()+926, ys.max()+926     # "se asustan a los 30." has no descenders: ink bottom = baseline
cx = (85 + 633) / 2
text = "no los aceptan usados."; bb = fn.getbbox(text); tw = bb[2] - bb[0]
asc_bb = fn.getbbox("se asustan a los 30.")             # same baseline as the old line
tx = cx - tw / 2 - bb[0]; ty = obase - asc_bb[3]
ink_top = ty + bb[1]; ink_bot = ty + bb[3]
bx0, bx1 = int(round(cx - tw/2 - 11)), int(round(cx + tw/2 + 11)); by0, by1 = int(round(ink_top - 11)) if text[0].isupper() else 923, int(round(ink_bot + 9))
canvas = np.zeros((H, W, 4), np.uint8); img = Image.fromarray(canvas, "RGBA"); d = ImageDraw.Draw(img)
d.rounded_rectangle((bx0, by0, bx1, by1), radius=9, fill=(255, 255, 255, 255))
d.text((tx, ty), text, font=fn, fill=(0, 0, 0, 255))
c = np.array(img); c = cv2.cvtColor(c, cv2.COLOR_RGBA2BGRA)
cv2.imwrite("work/v2_cap2.png", c); print("new caption box", bx0, by0, bx1, by1, "old ink", ox0, otop, ox1, obase)
# old box (to clear the old caption when the picture under it is the woman, not footage): rows 923-983, cols 85-633
json.dump({"old_box": [85, 923, 633, 983]}, open("work/v2_cap2_meta.json", "w"))
# --- 3. banner tracking on the end card
ref = cv2.imread("work/banner_ref.png"); T = ref[600:720, 150:930]; X0b, Y0b = 150, 600
track = {}
for f in range(2581, max(F) + 1):
    im = cv2.resize(F[f], (1080, 1920), interpolation=cv2.INTER_LANCZOS4); best = None
    for s in np.r_[np.arange(0.3, 0.9, 0.05), np.arange(0.9, 1.25, 0.01)]:
        t = cv2.resize(T, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        r = cv2.matchTemplate(im[400:900], t, cv2.TM_CCOEFF_NORMED); _, mx, _, loc = cv2.minMaxLoc(r)
        if best is None or mx > best[0]: best = (mx, s, loc[0], loc[1] + 400)
    mx, s, x, y = best; track[f] = [round(float(mx), 3), round(float(s), 3), float(x - s*X0b), float(y - s*Y0b)]
json.dump(track, open("edit/banner_track.json", "w"))
for f in list(track)[:20] + list(track)[-3:]: print(f, track[f])
