"""Reference-match gate sheets (usage_budget.md): the reference (top row) and our H1 (bottom row) at 1 frame per 2 s, one sheet per section -> qa/sbs_<section>.jpg
    python edit/sbs.py [master]"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
P = Path(__file__).resolve().parent.parent; REF = P / "reference" / "ref.mp4"; OUR = Path(sys.argv[1]) if len(sys.argv) > 1 else P / "out" / "COM486_H1_final.mp4"
SEC = [("1_hook_office", (0, 5.1), (0, 9.5)), ("2_cutaway_story", (5.1, 21.6), (35.0, 53.6)), ("3_offer_burst", (21.6, 35.6), (9.5, 35.0)),
       ("4_product_proof", (35.6, 49.5), (91.0, 135.4)), ("5_customer_cutaway", (49.5, 58.9), (135.4, 145.6)), ("6_close", (52.0, 61.5), (145.6, 178.0))]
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
