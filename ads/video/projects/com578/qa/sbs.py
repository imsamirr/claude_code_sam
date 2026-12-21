"""Reference-match gate (usage_budget.md): COM55 (top row) against our opener A (bottom row), 1 frame per 2 s of OUR cut, each paired with
the COM55 frame it comes from (stretched spans mapped back), one sheet per section -> qa/sbs_<section>.jpg.  python qa/sbs.py"""
import sys, subprocess, numpy as np
sys.path.insert(0, "edit"); import build as B
from PIL import Image, ImageDraw
T, V, shots, total, lines = B.timeline(); OL = B.opener_len("A")
def src_of(t):
    if t < OL: return t
    bt = t - OL; sh = next((s for s in shots if s["t0"] <= bt < s["t1"]), None)
    if sh is None:
        sg = next((s for s in T if s["t0"] <= bt < s["t0"] + s["dur"]), T[-1]); return sg["src"][0] + (bt - sg["t0"]) / (B.SP[sg["key"]].get("factor") or 1.0)
    return 72.63 + bt - sh["t0"] if sh.get("end") else B.src_time(sh, bt - sh["t0"])
def grab(p, t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", p, "-frames:v", "1", "-vf", "scale=216:384", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return Image.fromarray(np.frombuffer(raw, np.uint8).reshape(384, 216, 3))
SECTIONS = {"1_open_rivals": (0, OL + T[5]["t0"] + T[5]["dur"]), "2_reveal_broll": (OL + T[6]["t0"], OL + lines["P8a"]), "3_offer_end": (OL + lines["P8a"], OL + total)}
for name, (a, b) in SECTIONS.items():
    ts = list(np.arange(a + 0.5, b, 2.0)); n = len(ts); im = Image.new("RGB", (216 * n, 384 * 2 + 20), (255, 255, 255)); d = ImageDraw.Draw(im)
    for i, t in enumerate(ts):
        s = src_of(t); im.paste(grab("reference/COM55_notion.mp4", s), (i * 216, 0)); im.paste(grab("out/COM578-ES-A.mp4", t), (i * 216, 404))
        d.text((i * 216 + 4, 386), f"ours {t:.1f}s / COM55 {s:.1f}s", fill=(0, 0, 0))
    im.save(f"qa/sbs_{name}.jpg", quality=85); print(name, n)
