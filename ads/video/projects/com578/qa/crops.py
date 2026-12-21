"""Full-size crops for the reference-match gate (v1.2): COM55 beside our opener A at matched beats, the text areas at 1:1 (title box, caption band,
seal, end card) -> qa/crops_<n>.jpg.  python qa/crops.py"""
import sys, subprocess, numpy as np
sys.path.insert(0, "edit"); sys.path.insert(0, "qa")
from PIL import Image, ImageDraw
import importlib.util
spec = importlib.util.spec_from_file_location("sbs_map", "qa/sbs.py")
B = __import__("build"); T, V, shots, total, lines = B.timeline(); OL = B.opener_len("A")
def src_of(t):
    if t < OL: return t
    bt = t - OL; sh = next((s for s in shots if s["t0"] <= bt < s["t1"]), None)
    if sh is None:
        sg = next((s for s in T if s["t0"] <= bt < s["t0"] + s["dur"]), T[-1]); return sg["src"][0] + (bt - sg["t0"]) / (B.SP[sg["key"]].get("factor") or 1.0)
    return 72.63 + bt - sh["t0"] if sh.get("end") else B.src_time(sh, bt - sh["t0"])
def crop(p, t, box):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", p, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return Image.fromarray(np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3)).crop(box)
CAP = (40, 1290, 1040, 1480)
ITEMS = [("title", 1.0, (90, 370, 990, 600)), ("rival S", OL + 2.3, CAP), ("rival H", OL + 8.5, (60, 760, 1020, 1480)), ("rival O + $200", OL + 36.0, (60, 600, 1060, 1480)),
         ("reveal", OL + 41.6, (60, 760, 1020, 1480)), ("glow", OL + 48.0, CAP), ("park", OL + 50.5, CAP), ("toe box", OL + 55.0, CAP), ("sore foot", OL + 58.5, CAP),
         ("scale", OL + 61.5, CAP), ("slip", OL + 64.0, CAP), ("garden", OL + 68.0, CAP), ("reviews", OL + 71.0, CAP), ("putting on", OL + 74.0, CAP),
         ("burgundy", OL + 77.0, CAP), ("chair + seal", OL + 81.0, (0, 60, 1080, 480)), ("chair caption", OL + 84.5, CAP), ("end card", OL + 87.8, (0, 120, 1080, 1900))]
for n in range(0, len(ITEMS), 6):
    part = ITEMS[n:n + 6]; rows = []
    for name, t, box in part:
        a = crop("reference/COM55_notion.mp4", src_of(t), box); b = crop("out/COM578-ES-A.mp4", t, box)
        w = 1000; s = w / a.width; a = a.resize((w, int(a.height * s))); b = b.resize((w, int(b.height * s)))
        r = Image.new("RGB", (2 * w + 10, a.height + 30), (255, 255, 255)); r.paste(a, (0, 30)); r.paste(b, (w + 10, 30))
        ImageDraw.Draw(r).text((6, 6), f"{name}: COM55 {src_of(t):.1f}s | ours {t:.1f}s", fill=(0, 0, 0)); rows.append(r)
    out = Image.new("RGB", (rows[0].width, sum(r.height for r in rows)), (255, 255, 255)); y = 0
    for r in rows: out.paste(r, (0, y)); y += r.height
    out.save(f"qa/crops_{n // 6 + 1}.jpg", quality=85); print("crops", n // 6 + 1)
