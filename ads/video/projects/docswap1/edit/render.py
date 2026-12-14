"""DOCSWAP1 renderer: the original ad with only the doctor replaced (output 1080x1920, 30 fps, picture only).
    python edit/render.py <first_frame> <last_frame_excl> <out.mp4>
Layers per frame (see README.md):
  full-frame avatar shots: woman office clip (Kling) warped to the original's framing (punch-ins from edit/framing.json)
                           + shoe cut-outs at the original's tracked scale/position (edit/shoe_track.json)
                           + caption boxes copied pixel for pixel from the original
  PiP shots:               original frame (b-roll) + man's silhouette covered by the keyed woman (edit/pip_place.json, edit/pip_fit.json);
                           pockets the woman does not cover: her own edge pixels grown in (<= 25 px), else inpainted
                           + caption boxes copied from the original
  end card:                the original, upscaled"""
import sys; sys.path.insert(0, "edit")
from comp_lib import *
from rembg import remove, new_session
from PIL import Image
F0, F1, OUT = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
W, H = 720, 1280
FRAMING = json.load(open("edit/framing.json")); SHOE = json.load(open("edit/shoe_track.json"))
PP = json.load(open("edit/pip_place.json")); FIT = json.load(open("edit/pip_fit.json"))
CAP = json.load(open("edit/capbox.json"))
FF = [(0, 1105), (1651, 1685), (1829, 1877), (2058, 2095), (2306, 2581)]
PIPR = [(1105, 1651), (1685, 1829), (1877, 2058), (2095, 2306)]
GR = lambda f: "g82" if f < 1253 else "g51" if f < 1651 else "g74" if f < 2058 else "g80"
CUT = {n: cv2.imread(f"work/shoes/{n}.png", cv2.IMREAD_UNCHANGED) for n in ["hoka", "crocs", "skechers", "nike", "brooks", "cw"]}
BB = json.load(open("work/shoes/bbox.json"))
BM = cv2.imread("work/base_man_mask.png", 0)
ses = new_session("isnet-general-use")
yunet = cv2.FaceDetectorYN.create("work/yunet.onnx", "", (1072, 1920), 0.6)

class Reader:
    def __init__(s, path, w, h): s.path, s.w, s.h, s.p, s.i, s.last = path, w, h, None, -1, None
    def get(s, idx):
        if s.p is None or idx < s.i:
            if s.p: s.p.kill()
            s.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{idx / FPS:.4f}", "-i", s.path, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
            s.i = idx - 1
        while s.i < idx:
            b = s.p.stdout.read(s.w * s.h * 3)
            if len(b) < s.w * s.h * 3: return s.last          # past the clip's end: hold the last frame
            s.last = np.frombuffer(b, np.uint8).reshape(s.h, s.w, 3); s.i += 1
        return s.last
readers = {}
def clip_frame(name, t):
    if name not in readers: readers[name] = Reader(f"gen/avatar/{name}.mp4", 1072, 1920)
    return readers[name].get(max(0, round((t - SEG[name][2]) * FPS)))
def seg_for(t, kind):
    c = [n for n, v in SEG.items() if n[0] == kind and v[0] - 0.02 <= t < v[1] + 0.02]
    return c[0]

def caption_mask(f, orig):
    """union of the original's caption boxes in this frame (output coords, bool)."""
    a = f - f % 3; cands = [k for k in (a, a + 3) if str(k) in CAP]
    best, bm = None, None
    for k in cands:
        m = np.zeros((H, W), np.uint8)
        for L, T, R, B, x0, y0, x1, y1 in CAP[str(k)]:
            L = x0 - min(max(x0 - L, 2), 12); R = x1 + min(max(R - x1, 2), 12)
            T = y0 - min(max(y0 - T, 2), 12); B = y1 + min(max(B - y1, 2), 12)
            box = orig[T:B, L:R].min(axis=2); ink = box < 150
            if ((box >= 240) | ink).mean() < 0.85: continue      # not a white caption box (footage text)
            cv2.rectangle(m, (L, T), (R - 1, B - 1), 1, -1)
        if not m.any(): continue
        # the right sample is the one whose boxes are white in this frame
        sc = (orig.min(axis=2)[m > 0] >= 240).mean() + (orig.min(axis=2)[m > 0] < 150).mean()
        if best is None or sc > best: best, bm = sc, m
    if bm is None: return None
    bm = cv2.resize(bm, (OW, OH), interpolation=cv2.INTER_NEAREST)
    return cv2.dilate(bm, np.ones((3, 3), np.uint8)) > 0

def shoe_layer(f):
    n, s, cx, cy = SHOE[str(f)]
    if s <= 0: return None, None
    c = CUT[n]; x, y, w, h = BB[n]; ox, oy = x + w / 2, y + h / 2
    # cut-out (720 coords) scaled by s about its centre, centre moved to (cx,cy), then x1.5 to output
    M = np.float32([[1.5 * s, 0, 1.5 * (cx - s * ox)], [0, 1.5 * s, 1.5 * (cy - s * oy)]])
    rgb = cv2.warpAffine(c[..., :3], M, (OW, OH), flags=cv2.INTER_CUBIC)
    a = cv2.warpAffine(cv2.GaussianBlur(c[..., 3], (3, 3), 0).astype(np.float32) / 255, M, (OW, OH), flags=cv2.INTER_LINEAR)
    return rgb, a

def man_mask(orig, s, tx, ty):
    reg = cv2.warpAffine(BM, np.float32([[s, 0, tx], [0, s, ty]]), (W, H)); ys, xs = np.where(reg > 0)
    x0, y0, x1 = max(0, xs.min() - 40), max(0, ys.min() - 40), min(W, xs.max() + 40)
    mm = np.array(remove(Image.fromarray(cv2.cvtColor(orig[y0:, x0:x1], cv2.COLOR_BGR2RGB)), session=ses, only_mask=True, post_process_mask=True))
    man = np.zeros((H, W), np.uint8); man[y0:, x0:x1] = mm
    man = ((man > 128) & (cv2.dilate(reg, np.ones((31, 31), np.uint8)) > 0)).astype(np.uint8)
    return cv2.resize(man, (OW, OH), interpolation=cv2.INTER_LINEAR) > 0

face_cache = {}
def pip_woman(f, t):
    p = [q for q in PP if q[0] <= f < q[1]]
    if not p: p = [min(PP, key=lambda q: min(abs(q[0] - f), abs(q[1] - f)))]
    s, tx, ty = p[0][2:5]; name = seg_for(t, "P"); cf = clip_frame(name, t)
    fg, al = key_green(cf); al[:965, :230] = 0                        # foot model left of her shoulder in the green keyframe
    if name not in face_cache:
        _, fc = yunet.detect(cf); fx, fy, fw, fh = fc[0][:4]; face_cache[name] = (fx + fw / 2, fy + fh / 2)
    A = clip_to_out(name, s, tx, ty); cc = A @ np.array([*face_cache[name], 1])
    k, dx, dy = FIT[GR(f)]
    S = np.array([[k, 0, cc[0] * (1 - k) + dx], [0, k, cc[1] * (1 - k) + dy], [0, 0, 1]]); A2 = (S @ np.vstack([A, [0, 0, 1]]))[:2]
    return cv2.warpAffine(fg, A2, (OW, OH), flags=cv2.INTER_LINEAR), cv2.warpAffine(al, A2, (OW, OH), flags=cv2.INTER_LINEAR), (s, tx, ty)

def render(f, orig):
    t = f / FPS; O = cv2.resize(orig, (OW, OH), interpolation=cv2.INTER_LANCZOS4)
    if any(a <= f < b for a, b in FF):
        name = seg_for(t, "F"); s, tx, ty = next(FRAMING[str(g)] for g in (f, f + 1, f + 2, f + 3, f - 1) if str(g) in FRAMING)[:3]
        out = cv2.warpAffine(clip_frame(name, t), clip_to_out(name, s, tx, ty), (OW, OH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        if f < 1105:
            rgb, a = shoe_layer(f)
            if rgb is not None: out = (rgb * a[..., None] + out * (1 - a[..., None])).astype(np.uint8)
    elif any(a <= f < b for a, b in PIPR):
        fg, al, (s, tx, ty) = pip_woman(f, t)
        man = man_mask(orig, s, tx, ty); man = cv2.dilate(man.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        cover = al > 0.5; res = man & ~cover
        base = O.copy()
        if res.any():
            # where she does not cover him: b-roll filled in from around his whole silhouette (never from his own pixels), plus matched grain
            ys, xs = np.where(man); y0, y1, x0, x1 = max(0, ys.min() - 24), OH, max(0, xs.min() - 24), min(OW, xs.max() + 25)
            crop = O[y0:y1, x0:x1]; mk = man[y0:y1, x0:x1].astype(np.uint8) * 255
            small = cv2.inpaint(cv2.resize(crop, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA), cv2.resize(mk, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_NEAREST), 5, cv2.INPAINT_TELEA)
            fill = cv2.GaussianBlur(cv2.resize(small, (x1 - x0, y1 - y0), interpolation=cv2.INTER_CUBIC), (5, 5), 0).astype(np.float32)
            fill += np.random.default_rng(f).normal(0, 2.5, fill.shape).astype(np.float32)
            r = cv2.GaussianBlur(res[y0:y1, x0:x1].astype(np.float32), (5, 5), 0)[..., None]
            base[y0:y1, x0:x1] = (fill.clip(0, 255) * r + crop * (1 - r)).astype(np.uint8)
        out = (fg * al[..., None] + base * (1 - al[..., None])).astype(np.uint8)
    else:
        out = O
    cm = caption_mask(f, orig)
    if cm is not None: out[cm] = O[cm]
    return out

src = Reader("src/original.mp4", W, H)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OW}x{OH}", "-r", "30", "-i", "-",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", OUT], stdin=subprocess.PIPE)
for f in range(F0, F1):
    enc.stdin.write(render(f, src.get(f)).tobytes())
    if f % 50 == 0: print(OUT, f, flush=True)
enc.stdin.close(); enc.wait(); print("done", OUT)
