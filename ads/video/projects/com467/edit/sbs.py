"""Reference-match gate sheets (usage_budget.md): the reference (top row) and our H1 (bottom row) at 1 frame per 2 s, one sheet per section -> qa/sbs_<section>.jpg
    python edit/sbs.py [master]"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
P = Path(__file__).resolve().parent.parent; REF = P / "reference" / "REF.mp4"; OUR = Path(sys.argv[1]) if len(sys.argv) > 1 else P / "out" / "COM467_H1_final.mp4"
SEC = [("1_hook", (0, 10.1), (0, 13.2)), ("2_neighbour", (10.1, 47.8), (13.2, 62.5)), ("3_secret_flashback", (47.8, 72.8), (62.5, 96.5)),
       ("4_podiatrist_product", (72.8, 93.6), (96.5, 131.5)), ("5_result", (93.6, 116.2), (131.5, 166.5)), ("6_offer", (116.2, 138.1), (166.5, 195))]
W, H = 216, 384
def row(src, a, b):
    ts = [a + 0.6 + 2 * k for k in range(int((b - a - 0.6) // 2) + 1)]; ims = []
    for t in ts:
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", str(src), "-frames:v", "1", "-vf", f"scale={W}:{H}", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True).stdout
        import io; ims.append((t, Image.open(io.BytesIO(r)).convert("RGB")))
    return ims
(P / "qa").mkdir(exist_ok=True)
for name, ra, oa in SEC:
    r, o = row(REF, *ra), row(OUR, *oa); n = max(len(r), len(o)); S = Image.new("RGB", (W * n, (H + 18) * 2), (20, 20, 20)); d = ImageDraw.Draw(S)
    for y, ims, lab in ((0, r, "REF"), (H + 18, o, "OURS")):
        for k, (t, im) in enumerate(ims): S.paste(im, (k * W, y + 18)); d.text((k * W + 4, y + 3), f"{lab} {t:.1f}s", fill=(255, 255, 0))
    S.save(P / "qa" / f"sbs_{name}.jpg", quality=82); print(name, S.size)
