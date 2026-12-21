"""Reference-match gate sheets: the reference (top row) and our cut (bottom row) per section, 1 frame / 2 s.
    python edit/sbs.py out/COM556_H1_preview.mp4 H1  -> qa/sbs_<section>.jpg"""
import sys, subprocess, io
sys.path.insert(0, "edit"); cut, hook = sys.argv[1], sys.argv[2]; sys.argv = ["x", "plan", hook]
import build as B
from PIL import Image, ImageDraw, ImageFont
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
REF = "reference/REF_kyro369v2_h2.mp4"
ref_secs = [("hook", 0, 8.7), ("frame", 8.7, 19.2), ("nike", 19.2, 44.3), ("hoka", 44.3, 77), ("skechers", 77, 104.5), ("comfortwear", 104.5, 139), ("payoff_offer", 139, 176)]
a, w, t = B.timeline(hook); sh = B.shots_for(hook, w, t)
st = lambda anc: next(s["t"] for s in sh if s["anchor"] == anc)
ours_b = [0, st("P1|When you're"), st("P1|First up"), st("P2|Next, Hokas"), st("P3|Then Skechers"), st("P4|Then we tested"), st("P5|After a full"), t]
def frames(src, a, b, step=2.0):
    out = []; x = a
    while x < b:
        raw = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", f"{x:.2f}", "-i", src, "-frames:v", "1", "-vf", "scale=144:256", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        if raw: im = Image.open(io.BytesIO(raw)).convert("RGB"); ImageDraw.Draw(im).text((3, 3), f"{x:.0f}", fill=(255, 255, 0), font=F); out.append(im)
        x += step
    return out
for k, (name, ra, rb) in enumerate(ref_secs):
    r, o = frames(REF, ra, rb), frames(cut, ours_b[k], ours_b[k + 1])
    n = max(len(r), len(o)); W = Image.new("RGB", (144 * n, 256 * 2 + 20), (30, 30, 30)); d = ImageDraw.Draw(W)
    for i, im in enumerate(r): W.paste(im, (i * 144, 0))
    for i, im in enumerate(o): W.paste(im, (i * 144, 276))
    d.text((4, 258), f"{name}: reference {ra:.0f}-{rb:.0f}s (top) / ours {ours_b[k]:.0f}-{ours_b[k+1]:.0f}s (bottom)", fill=(255, 255, 255), font=F)
    W.save(f"qa/sbs_{k}_{name}.jpg"); print(name, len(r), len(o))
