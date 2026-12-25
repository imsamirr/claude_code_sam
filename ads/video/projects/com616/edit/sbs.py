"""Reference-match sheets (usage_budget.md): the reference (top row) and our H1 (bottom row), one sheet per section, 1 frame per 2 s (hook: 2 fps).
    python edit/sbs.py [hook=H1]  -> qa/sbs_<section>.jpg"""
import sys, json, subprocess, io
from PIL import Image, ImageDraw
hook = sys.argv[1] if len(sys.argv) > 1 else "H1"; shots = json.load(open(f"build/{hook}_shots.json")); M = f"out/COM616_{hook}_v1.mp4"; R = "reference/REF_kyro369v2_h2.mp4"
t = lambda sec: next(s["t"] for s in shots if s["anchor"].startswith(sec)); end = shots[-1]["t"] + shots[-1]["d"]
SEC = [("hook", 0, 8.7, 0, t("P1"), 0.5), ("hoka", 44.3, 77, t("P1"), t("P2"), 2), ("nike", 19.2, 44.3, t("P2"), t("P3"), 2), ("skechers", 77, 104.5, t("P3"), t("P4"), 2),
       ("comfortwear", 104.5, 152, t("P4"), t("P5"), 2), ("offer", 152, 175.5, t("P5"), end, 2)]
def grab(f, ts, tw=180):
    out = []
    for x in ts:
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{x:.2f}", "-i", f, "-frames:v", "1", "-vf", f"scale={tw}:{tw * 16 // 9}", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        out.append(Image.open(io.BytesIO(r)).convert("RGB"))
    return out
for name, r0, r1, o0, o1, step in SEC:
    rs = [r0 + 0.3 + k * step for k in range(int((r1 - r0 - 0.3) / step) + 1)]; os_ = [o0 + 0.3 + k * step for k in range(int((o1 - o0 - 0.3) / step) + 1)]
    a, b = grab(R, rs), grab(M, os_); n = max(len(a), len(b)); sh = Image.new("RGB", (n * 180, 2 * 320 + 4), (30, 30, 30)); d = ImageDraw.Draw(sh)
    for i, im in enumerate(a): sh.paste(im, (i * 180, 0)); d.text((i * 180 + 4, 4), f"ref {rs[i]:.0f}s", fill=(255, 255, 0))
    for i, im in enumerate(b): sh.paste(im, (i * 180, 324)); d.text((i * 180 + 4, 328), f"ours {os_[i]:.1f}s", fill=(255, 255, 0))
    sh.save(f"qa/sbs_{name}.jpg", quality=85); print(name, len(a), len(b))
