"""v2 render (spanish-ads skill): original frames, original timing except the listed slowed sentences, words replaced in place.
    python edit/build2.py body        -> build/v2_body.mp4   (B01 .. end card; identical for every hook)
    python edit/build2.py H1|H2|H3    -> build/v2_<hook>.mp4 (opening only)"""
import json, os, re, subprocess, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
import gfx2
from plan2 import display_tokens, END_SRC
FPS, W, H = 30, 1080, 1920; SRC = "reference/COM320_H1_EN.mp4"
SKX = [((129.867, 130.833), [(330, 1100, 510, 1225), (835, 1070, 940, 1180)]), ((130.833, 131.600), [(0, 715, 185, 855), (100, 490, 200, 620)])]   # user's Skechers rule: wordmark fragments the original left readable
NEW_HOOKS = {"H2": (("h2a", "h2b"), "pero"), "H3": (("h3a", "h3b"), "esperando")}     # new openings asked for in the task comment; second shot starts on the cue word
class Reader:
    def __init__(self, path, start_frame=0, vf=None):
        self.i = start_frame - 1; self.cur = None
        cmd = ["ffmpeg", "-v", "error", "-ss", f"{start_frame / FPS:.4f}", "-i", path] + (["-vf", vf] if vf else []) + ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
        self.p = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=W * H * 3)
    def get(self, idx):
        while self.i < idx:
            b = self.p.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            self.cur = b; self.i += 1
        return np.frombuffer(self.cur, np.uint8).reshape(H, W, 3).copy()
def encoder(out):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                             "-pix_fmt", "yuv420p", "-g", "60", "-video_track_timescale", "15360", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
def skx(a, st):
    import cv2
    from PIL import ImageDraw, ImageFilter
    for (t0, t1), boxes in SKX:
        if t0 <= st < t1:
            img = Image.fromarray(a)
            for x0, y0, x1, y1 in boxes:
                reg = a[y0:y1, x0:x1]; h, w = reg.shape[:2]
                bl = cv2.GaussianBlur(cv2.resize(cv2.resize(reg, (max(2, w // 14), max(2, h // 14))), (w, h)), (0, 0), 7)
                m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).ellipse((2, 2, w - 3, h - 3), fill=255); img.paste(Image.fromarray(bl), (x0, y0), m.filter(ImageFilter.GaussianBlur(8)))
            a[:] = np.array(img)
def hook_chunks(words):
    """new openings: caption phrases in the original's style (3-5 words, up to two lines of ~22 characters)"""
    toks = display_tokens(words); ch = []; cur = []
    for t in toks:
        if cur and (len(" ".join(x["w"] for x in cur + [t])) > 40 or len(cur) >= 6): ch.append(cur); cur = []
        cur.append(t)
        if re.search(r"[.?!,]$", t["w"]) and len(" ".join(x["w"] for x in cur)) > 12: ch.append(cur); cur = []
    if cur: ch.append(cur)
    WEAK = {"a", "de", "del", "el", "la", "los", "las", "y", "que", "en", "con", "lo", "un", "una", "por", "para", "se", "te", "al", "o", "su", "no", "es"}
    for i in range(len(ch) - 1):
        while len(ch[i]) > 1 and ch[i][-1]["w"].lower() in WEAK: ch[i + 1].insert(0, ch[i].pop())
    return [{"t": re.sub(r"[.,;:]+$", "", " ".join(x["w"] for x in c)), "s": c[0]["s"] - 0.05, "e": (ch[i + 1][0]["s"] - 0.05) if i + 1 < len(ch) else c[-1]["e"] + 0.4} for i, c in enumerate(ch)]
E0 = None
def hook_el(text):
    """a label where the original puts its hook caption (elements 0 and 1 of the original)"""
    f = gfx2.font("Montserrat-Bold", gfx2.CAP_FS)
    if f.getlength(text) + 2 * gfx2.CAP_PAD <= 1000: return {"lines": [{"box": [540 - 10, 426, 540 + 10, 546]}]}
    return {"lines": [{"box": [530, 378, 550, 499]}, {"box": [530, 473, 550, 594]}]}
def render(part):
    hook = part if part in ("H1", "H2", "H3") else "H1"; P = json.load(open(f"build/plan2_{hook}.json")); E = {e["id"]: e for e in json.load(open("build/elements.json"))}
    ES = {x["id"]: x["es"] for r in P["rows"] for x in r.get("els", [])}; EL = sorted(E.values(), key=lambda e: e["F0"])
    rows = P["rows"]; b0 = rows[0]["o1"]; t0, t1 = (0.0, b0) if part != "body" else (b0, P["dur"])
    enc = encoder(f"build/v2_{part}.mp4"); src = None; clips = {}; chunks = hook_chunks(rows[0]["words"]) if part in NEW_HOOKS else None
    ei = 0
    for n in range(round(t0 * FPS), round(t1 * FPS)):
        t = n / FPS
        if part in NEW_HOOKS:
            (ca, cb), cue = NEW_HOOKS[part]; tc = next(w["s"] for w in rows[0]["words"] if gfx2.re.sub(r"[^a-z]", "", w["w"].lower().replace("á", "a")) == cue) - 0.08
            if not clips: clips["a"] = Reader(f"gen/{ca}.mp4", round(0.8 * FPS)); clips["b"] = Reader(f"gen/{cb}.mp4", round(1.3 * FPS))
            a = clips["a"].get(round(0.8 * FPS) + n) if t < tc else clips["b"].get(round(1.3 * FPS) + round((t - tc) * FPS)); img = Image.fromarray(a)
            c = next((c for c in chunks if c["s"] <= t < c["e"]), None)
            if c: gfx2.draw_caption(img, hook_el(c["t"]), c["t"])
            enc.stdin.write(img.tobytes()); continue
        if t >= P["end_card"] - 1e-9: st = END_SRC[0] + (t - P["end_card"]); f = min(int(st * FPS + 1e-6), 7008)
        else:
            r = next(x for x in rows if x["o0"] - 1e-9 <= t < x["o1"] - 1e-9); st = r["src0"] + (t - r["o0"]) / r["k"]; f = min(int(st * FPS + 1e-6), int(round(r["src1"] * FPS)) - 1)
        if src is None: src = Reader(SRC, f)
        a = src.get(f); skx(a, f / FPS)
        if 480 <= f <= 590: gfx2.lower_third(a)
        if 6356 <= f <= 6419: gfx2.sticker(a)
        if f >= 6827: gfx2.end_card(a, f)
        img = Image.fromarray(a)
        for e in EL:                                  # every label that is up on this original frame
            if e["F0"] <= f < e["F1"]: gfx2.draw_caption(img, e, ES.get(e["id"], ""))
        enc.stdin.write(img.tobytes())
        if n % 900 == 0: print(part, f"{t:.1f}s src {f / FPS:.1f}s", flush=True)
    enc.stdin.close(); enc.wait(); print("wrote", f"build/v2_{part}.mp4", flush=True)
if __name__ == "__main__": render(sys.argv[1])
