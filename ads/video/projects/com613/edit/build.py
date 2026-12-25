"""COM613 V1 builder. Source: 807 HOOK03 master (1080x1920, 60 fps; the brief's INPUT A is a 320 px, 30 fps copy of it).
Output 1080x1920 at 30 fps (every second source frame). All indices below are 60 fps source frames, measured with probe.py.
  python edit/build.py V1            -> build/V1_video.mp4 + build/V1_audio.wav -> out/COM613_V1_raw.mp4
  python edit/build.py test <frames> -> build/test_<i>.jpg of patched source frames"""
import sys, json, subprocess, cv2, numpy as np
sys.path.insert(0, "edit"); import textlib as T
SRC = "reference/807_HOOK03.mp4"; COPY = json.load(open("edit/copy.json")); FPS = 60; SR = 48000
# --- cut points (source frames) ---
X = (6758, 7028)          # CLIP X: face shot, "I actually picked up an extra shift ... do it."
Y = (6430, 6748)          # CLIP Y: door shot from "I've" (the "and" ends at 6430), to the caption change
A_END = 6422              # body: ends on "which is a huge win." (picture cut to the door shot)
B_START = 7028            # body resumes on "If you have wasted money"
CUT45 = (7896, 7958)      # "45-day": 131.600-132.633 s, between "a" and "money"
PUNCH_END = 8018          # next shot change after the 45-day join
N = 8612
# --- patches, by source frame ---
SUPER = (0, 520); CHK4 = (5330, 5484); ENDCARD = 8314
CAPS = [(5330, 5404, "slip-resistant for"), (5404, 5474, "wet hospital floors."), (6414, 6422, "a huge win"),
        (6430, 6450, "i've been"), (7862, 7968, "there's a money")]
def super_box(f, lines, size, top, min_box=None, lead=1.18, padv=34):
    """One white rounded box with centred black bold lines (the parent's opening-super look, one box so it covers the old one)."""
    from PIL import Image, ImageDraw
    fnt = T.font(700, size); im = Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(im)
    lh = int(size * lead); w = max(T.width(l, fnt) for l in lines) + 56; h = lh * len(lines) + padv
    x0, x1, y0, y1 = 540 - w / 2, 540 + w / 2, top, top + h
    if min_box: x0, y0, x1, y1 = min(x0, min_box[0]), min(y0, min_box[1]), max(x1, min_box[2]), max(y1, min_box[3])
    d.rounded_rectangle((x0, y0, x1, y1), 16, fill=(255, 255, 255))
    cy = (y0 + y1) / 2 - lh * (len(lines) - 1) / 2
    for k, l in enumerate(lines): d.text((540, cy + k * lh), l, font=fnt, fill=(0, 0, 0), anchor="mm")
    f[:] = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR); return (int(x0), int(y0), int(x1), int(y1))
BOXES = {}
def patch(i, f, hook=None):
    from PIL import Image, ImageDraw
    if SUPER[0] <= i < SUPER[1]:
        BOXES["B"] = super_box(f, COPY["B_body_super"], 62, 344, min_box=(134, 350, 942, 503))
    if CHK4[0] <= i < CHK4[1]:
        im = Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(im); fnt = T.font(800, CHK_SIZE)
        d.rectangle((140, 640, 974, 716), fill=(255, 255, 255)); d.rectangle((72, 722, 240, 780), fill=(255, 255, 255))
        d.text((149, 698), COPY["C_checklist_4"][0], font=fnt, fill=(0, 0, 0), anchor="ls")
        d.text((84, 764), COPY["C_checklist_4"][1], font=fnt, fill=(0, 0, 0), anchor="ls")
        f[:] = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
    for a, b, text in CAPS:
        if a <= i < b: T.erase_caption(f); T.draw_caption(f, text)
    if i >= ENDCARD:
        band = f[596:660]; white = (band.min(2) > 215).astype(np.uint8); ys, xs = np.nonzero(white)
        if len(xs) > 50:
            yb = int(ys.max()) + 596 if i < 8352 else 642                       # the line slides down from a clip edge at y 600
            m = cv2.dilate(white, np.ones((9, 9), np.uint8)); 
            for k in (3, 6): m = np.maximum(m, np.roll(np.roll(m, k, 0), k, 1))
            f[596:660] = cv2.inpaint(band, m * 255, 5, cv2.INPAINT_TELEA)
            layer = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(layer); fnt = T.font(800, END_SIZE)
            text = COPY["D_endcard_line"]; x = 540 - T.width(text, fnt, END_TRACK) / 2
            for ch in text:
                d.text((x + 3, yb + 3), ch, font=fnt, fill=(0, 0, 0, 200), anchor="ls"); d.text((x, yb), ch, font=fnt, fill=(255, 255, 255, 255), anchor="ls")
                x += d.textlength(ch, font=fnt) + END_TRACK
            L = np.array(layer); L[:600] = 0                                     # same clip edge as the original animation
            al = L[..., 3:4].astype(np.float32) / 255; f[:] = (f * (1 - al) + L[..., 2::-1] * al).astype(np.uint8)
    if hook: BOXES["A"] = super_box(f, hook, 60, 269, lead=1.12, padv=22)   # 269 = end of Meta's top 14 %; 60 px is the largest two-line size that ends at her hairline in the closest frames
    return f
CHK_SIZE = T.fit("Slipper-resistant for vet hospital", 800, 820)
END_SIZE = 34; END_TRACK = (876 - T.width("45-DAY MONEY BACK GUARANTEE", T.font(800, 34))) / 26
def punch(f, z=1.06, cx=540, cy=1248):
    M = np.float32([[z, 0, cx * (1 - z)], [0, z, cy * (1 - z)]]); return cv2.warpAffine(f, M, (1080, 1920), flags=cv2.INTER_LANCZOS4)
def read(a, b):
    c = cv2.VideoCapture(SRC); c.set(cv2.CAP_PROP_POS_FRAMES, a)
    for i in range(a, b):
        ok, f = c.read()
        if not ok: break
        if (i - a) % 2 == 0: yield i, f
SEGS = {"V1": [("X", X, COPY["A_v1_hook_super"]), ("Y", Y, None), ("A", (0, A_END), None), ("B1", (B_START, CUT45[0]), None), ("B2", (CUT45[1], N), None)]}
def audio(segs):
    pcm = subprocess.run(["ffmpeg", "-v", "quiet", "-i", SRC, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True).stdout
    a = np.frombuffer(pcm, np.float32).reshape(-1, 2); out = []; XF = int(0.045 * SR); FD = int(0.012 * SR)
    for name, (s, e), _ in segs:
        s0, e0 = s * SR // FPS, e * SR // FPS
        if name == "B1": seg = a[s0:e0 + XF // 2].copy()                           # 45 ms equal-power crossfade across the 45-day join
        elif name == "B2": seg = a[s0 - XF // 2:e0].copy()
        else: seg = a[s0:e0].copy()
        if len(seg) < (e0 - s0): seg = np.vstack([seg, np.zeros(((e0 - s0) - len(seg), 2), np.float32)])
        if name == "B2":
            t = np.linspace(0, np.pi / 2, XF)[:, None]; prev = out[-1]
            prev[-XF:] = prev[-XF:] * np.cos(t) + seg[:XF] * np.sin(t); seg = seg[XF:]
        else:
            r = np.linspace(0, 1, FD)[:, None]; seg[:FD] *= r
            if name != "B1": seg[-FD:] *= r[::-1]
        out.append(seg)
    return np.vstack(out)
if __name__ == "__main__":
    if sys.argv[1] == "test":
        for i in map(int, sys.argv[2:]):
            c = cv2.VideoCapture(SRC); c.set(cv2.CAP_PROP_POS_FRAMES, i); f = c.read()[1]
            f = patch(i, f, COPY["A_v1_hook_super"] if X[0] <= i < X[1] else None)
            if CUT45[1] <= i < PUNCH_END: f = punch(f)
            cv2.imwrite(f"build/test_{i}.jpg", f)
        print(BOXES, CHK_SIZE, END_TRACK); sys.exit()
    v = sys.argv[1]; segs = SEGS[v]
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", f"build/{v}_video.mp4"], stdin=subprocess.PIPE)
    n = 0; marks = []
    for name, (s, e), hook in segs:
        marks.append((name, n / 30))
        for i, f in read(s, e):
            f = patch(i, f, hook)
            if name == "B2" and i < PUNCH_END: f = punch(f)
            enc.stdin.write(f.tobytes()); n += 1
    enc.stdin.close(); enc.wait()
    import soundfile as sf
    a = audio(segs); sf.write(f"build/{v}_audio.wav", a, SR, subtype="PCM_24")
    json.dump({"frames": n, "dur_v": n / 30, "dur_a": len(a) / SR, "marks": marks, "boxes": BOXES}, open(f"build/{v}_marks.json", "w"))
    print(n, n / 30, len(a) / SR, marks)
