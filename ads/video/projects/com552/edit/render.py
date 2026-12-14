"""COM552 renderer: Expert-Recommended_16 with the doctor replaced by the AI baby doctor (output 1080x1920, 30 fps, picture only).
    python edit/render.py <first_frame> <last_frame_excl> <out.mp4>
Output frame f < 2928 shows source frame f; from 2928 the end card plays source frames from 2985 (99.5 s, the settled card).
Layers:
  full-frame presenter shots: baby office clip (Kling) -> base framing (edit/clip2base.json) -> the original's punch-in (edit/framing.json)
                              + the original's shoe cut-outs in screen space (work/shoes, edit/shoe_track.json), 0-40.23 s
  PiP shots:                  original b-roll, the doctor's PiP silhouette removed (isnet, inpainted where the baby does not cover),
                              keyed green baby clip at the doctor's PiP place (edit/pip_place.json) x the cover fit (edit/pip_fit.json)
  no-presenter b-roll:        the original
  captions / CTA pill:        copied pixel for pixel from the original (edit/caps.py); 88.9-94.0 s: "45" -> "30" in the first box,
                              then the StefanBrain line "Wear them on your shifts." in the original caption style
  end card:                   the original's settled card with the offer patched (edit/endcard.py)"""
import sys, json; sys.path.insert(0, "edit")
from comp_lib import *
from caps import cap_mask, ocr_mask
from endcard import patch_end
from rembg import remove, new_session
from PIL import Image, ImageDraw, ImageFont
F0, F1, OUT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
W, H = 720, 1280
FRAMING = {int(k): v for k, v in json.load(open("edit/framing.json")).items()}
SHOE = {int(k): v for k, v in json.load(open("edit/shoe_track.json")).items()}
PP = json.load(open("edit/pip_place.json")); FIT = json.load(open("edit/pip_fit.json"))
C2B = json.load(open("edit/clip2base.json"))
FF = [(0, 1207), (2138, 2171), (2280, 2355), (2428, 2464), (2667, 2928)]
END0, ENDSRC = 2928, 2985
LAYER = {}
for n in ["hoka", "crocs", "skechers", "nike", "brooks", "cw"]:
    # 1080p layers built straight from the 2K cut-outs, sized into the baby's chest band (edit/shoes_hd.py)
    c = cv2.imread(f"work/shoes/hd_{n}.png", cv2.IMREAD_UNCHANGED)
    LAYER[n] = (c[..., :3].astype(np.float32), cv2.GaussianBlur(c[..., 3], (3, 3), 0).astype(np.float32)[..., None] / 255)
CAPS = {int(k): v for k, v in json.load(open("edit/cap_track.json")).items()}
FONT_CTA = ImageFont.truetype("/home/user/claude_code_sam/ads/video/fonts/Montserrat-900.ttf", 48)
RED = (226, 18, 36)
BM = cv2.imread("work/base_man_mask.png", 0)
ses = new_session("isnet-general-use")
FONT = ImageFont.truetype("/home/user/claude_code_sam/ads/video/fonts/Montserrat-600.ttf", 70)
BFX, BFY, BFW, BFH = FIT["man_face"]; BCX, BCY = BFX + BFW / 2, BFY + BFH / 2
GA = np.array(C2B["F6"])     # the green keyframe has the office keyframe's layout

class Reader:
    def __init__(s, path, w, h): s.path, s.w, s.h, s.p, s.i, s.last = path, w, h, None, -1, None
    def get(s, idx):
        if s.p is None or idx < s.i:
            if s.p: s.p.kill()
            s.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{idx / FPS:.4f}", "-i", s.path, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
            s.i = idx - 1
        while s.i < idx:
            b = s.p.stdout.read(s.w * s.h * 3)
            if len(b) < s.w * s.h * 3: return s.last
            s.last = np.frombuffer(b, np.uint8).reshape(s.h, s.w, 3); s.i += 1
        return s.last
readers = {}
def clip_frame(name, t):
    if name not in readers: readers[name] = Reader(f"gen/avatar/{name}.mp4", 1072, 1920)
    return readers[name].get(max(0, round((t - SEG[name][2]) * FPS)))
def seg_for(t, kind):
    return [n for n, v in SEG.items() if n[0] == kind and v[0] - 0.02 <= t < v[1] + 0.02][0]

def framing(f):
    for g in (f, f + 1, f - 1, f + 2, f - 2):
        if g in FRAMING and FRAMING[g][3] > 50:
            s = round(FRAMING[g][0] / 0.05) * 0.05; return s, -(s - 1) * 360, -(s - 1) * 640
    return 1.0, 0.0, 0.0

def full_frame(f, t):
    name = seg_for(t, "F"); s, tx, ty = framing(f)
    A = np.vstack([np.array(C2B[name]), [0, 0, 1]]); P = np.array([[s, 0, tx], [0, s, ty], [0, 0, 1]]); U = np.diag([1.5, 1.5, 1])
    out = cv2.warpAffine(clip_frame(name, t), (U @ P @ A)[:2], (OW, OH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    if f < 1207 and SHOE.get(f):
        rgb, a = LAYER[SHOE[f][0]]; out = (rgb * a + out * (1 - a)).astype(np.uint8)
    return out

# the doctor's PiP is a window from his head top (y~603) to his hands (y=1040), centred on his face (edit/pip_place.json);
# the baby (green clip: head top y=347, hands y~1600 of 1920) is scaled into the same window and cut at its bottom edge.
PIP_TOP, PIP_BOT, B_TOP, B_HANDS, B_CX = 603, 1040, 347, 1600, 536
def pip_place(f):
    p = [q for q in PP if q[0] <= f < q[1]] or [min(PP, key=lambda q: min(abs(q[0] - f), abs(q[1] - f)))]
    return p[0][2] + p[0][4] / 2

MAN_CACHE = {}
def man_mask_one(orig, cx):
    x0, x1, y0, y1 = int(max(0, cx - 240)), int(min(W, cx + 240)), PIP_TOP - 40, PIP_BOT + 6
    mm = np.array(remove(Image.fromarray(cv2.cvtColor(orig[y0:y1, x0:x1], cv2.COLOR_BGR2RGB)), session=ses, only_mask=True, post_process_mask=True))
    n, lab, st, _ = cv2.connectedComponentsWithStats((mm > 128).astype(np.uint8))
    man = np.zeros((H, W), np.uint8); fy, fx = PIP_TOP + 60 - y0, int(cx - x0)
    k = lab[min(fy, lab.shape[0] - 1), min(max(fx, 0), lab.shape[1] - 1)]
    if k > 0: man[y0:y1, x0:x1] = (lab == k)
    return man
def shot_man(f, cx):
    """the doctor's PiP silhouette for the whole shot: union of isnet masks at 3 frames of the shot, grown 9 px (he barely moves)"""
    p = [q for q in PP if q[0] <= f < q[1]] or [min(PP, key=lambda q: min(abs(q[0] - f), abs(q[1] - f)))]
    key = p[0][0]
    if key not in MAN_CACHE:
        a, b = p[0][0], p[0][1]; u = np.zeros((H, W), np.uint8)
        for g in (a + 2, (a + b) // 2, b - 3):
            u |= man_mask_one(read_frame("src/original.mp4", g / FPS, W, H), cx)
        u = cv2.dilate(u, np.ones((19, 19), np.uint8))
        MAN_CACHE[key] = cv2.resize(u, (OW, OH), interpolation=cv2.INTER_LINEAR) > 0
    return MAN_CACHE[key]

def pip(f, t, orig, O):
    cx = pip_place(f); q = (PIP_BOT - PIP_TOP) / (B_HANDS - B_TOP)
    A = np.array([[1.5 * q, 0, 1.5 * (cx - q * B_CX)], [0, 1.5 * q, 1.5 * (PIP_TOP - q * B_TOP)]])
    fg, al = key_green(clip_frame(seg_for(t, "P"), t))
    fgw = cv2.warpAffine(fg, A, (OW, OH), flags=cv2.INTER_LINEAR); alw = cv2.warpAffine(al, A, (OW, OH), flags=cv2.INTER_LINEAR)
    yb = int(PIP_BOT * 1.5); alw[yb:] = 0; alw[yb - 4:yb] *= np.linspace(1, 0, 4)[:, None]
    man = shot_man(f, cx)
    res = man & ~(alw > 0.5); base = O.copy()
    if res.any():
        ys, xs = np.where(man); yy0, xx0, xx1 = max(0, ys.min() - 24), max(0, xs.min() - 24), min(OW, xs.max() + 25)
        crop = O[yy0:, xx0:xx1]; mk = man[yy0:, xx0:xx1].astype(np.uint8) * 255
        small = cv2.inpaint(cv2.resize(crop, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA), cv2.resize(mk, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_NEAREST), 5, cv2.INPAINT_TELEA)
        fill = cv2.GaussianBlur(cv2.resize(small, (crop.shape[1], crop.shape[0]), interpolation=cv2.INTER_CUBIC), (5, 5), 0).astype(np.float32)
        fill += np.random.default_rng(f).normal(0, 2.5, fill.shape).astype(np.float32)
        r = cv2.GaussianBlur(res[yy0:, xx0:xx1].astype(np.float32), (5, 5), 0)[..., None]
        base[yy0:, xx0:xx1] = (fill.clip(0, 255) * r + crop * (1 - r)).astype(np.uint8)
    return (fgw * alw[..., None] + base * (1 - alw[..., None])).astype(np.uint8)

def draw_captions(img, lines, dy=0, line_h=107, pad=20, rad=14):
    """the original's caption style, redrawn crisp at 1080: one white rounded box per line, black Montserrat SemiBold,
    centred where the original's line was (lines: [text, cx, top] in 720 coords)."""
    im = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(im)
    for i, (t, cx, top) in enumerate(lines):
        w = d.textlength(t, font=FONT); x = cx * 1.5; y = (top + dy) * 1.5
        d.rounded_rectangle((x - w / 2 - pad, y, x + w / 2 + pad, y + line_h), rad, fill=(255, 255, 255))
    for t, cx, top in lines:
        d.text((cx * 1.5, (top + dy) * 1.5 + 0.755 * line_h), t, font=FONT, fill=(0, 0, 0), anchor="ms")
    return im, d

CTA_LAST = {}
def draw_cta(im, d, orig, f):
    """ORDER NOW pill (pulses) and the arrow circle (bobs): redrawn at the original's measured box in this frame."""
    m = cap_mask(orig, red_only=True); n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    for x, y, w, h, a in st[1:]:
        kind = "pill" if w > 120 else "dot"; CTA_LAST[kind] = (f, (x + 2, y + 2, w - 4, h - 4))
    for kind, (g, (x, y, w, h)) in list(CTA_LAST.items()):
        if f - g > 15 or not (2758 <= f < 2928): continue
        X0, Y0, X1, Y1 = x * 1.5, y * 1.5, (x + w) * 1.5, (y + h) * 1.5
        if kind == "pill":
            d.rounded_rectangle((X0, Y0, X1, Y1), (Y1 - Y0) / 2, fill=(255, 255, 255))
            d.text(((X0 + X1) / 2, (Y0 + Y1) / 2 + 2), "ORDER NOW", font=FONT_CTA, fill=RED, anchor="mm")
        else:
            d.ellipse((X0, Y0, X1, Y1), fill=(255, 255, 255))
            d.text(((X0 + X1) / 2, (Y0 + Y1) / 2 + 2), "V", font=FONT_CTA, fill=RED, anchor="mm")

def render(f, orig):
    t = f / FPS
    if f >= END0: return patch_end(cv2.resize(orig, (OW, OH), interpolation=cv2.INTER_LANCZOS4))
    O = cv2.resize(orig, (OW, OH), interpolation=cv2.INTER_LANCZOS4)
    if any(a <= f < b for a, b in FF): out = full_frame(f, t)
    elif 2529 <= f < 2667: out = O.copy()
    else: out = pip(f, t, orig, O)
    # captions: the original's, redrawn (never copied from the 720p source); during the shoe section they sit below the bigger shoe
    lines = CAPS.get(f, [])
    dy = max(0.0, 941 - min(l[2] for l in lines)) if (lines and f < 1207) else 0.0
    im, d = draw_captions(out, lines, dy)
    draw_cta(im, d, orig, f)
    out = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
    return out

src = Reader("src/original.mp4", W, H)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OW}x{OH}", "-r", "30", "-i", "-",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", OUT], stdin=subprocess.PIPE)
for f in range(F0, F1):
    sf = f if f < END0 else ENDSRC + (f - END0)
    enc.stdin.write(render(f, src.get(sf)).tobytes())
    if f % 50 == 0: print(OUT, f, flush=True)
enc.stdin.close(); enc.wait(); print("done", OUT)
