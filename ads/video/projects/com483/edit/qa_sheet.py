"""Labelled frame sheet of a rendered cut: one frame per shot (at 60 % of the shot) with the shot id, time and its own VO words,
so every picture can be checked against the words it sits under.
    python edit/qa_sheet.py H1 [file]  -> build/qa_<hook>_<n>.jpg"""
import subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import engine4 as E, edl4
h = sys.argv[1]; f = sys.argv[2] if len(sys.argv) > 2 else None
if not f:
    f = E.P / "out" / f"{E.CODE}_{h}_final.mp4"
    if not f.exists(): f = E.P / "out" / f"{E.CODE}_{h}_preview.mp4"
only = sys.argv[3].split(",") if len(sys.argv) > 3 else None
audio, words, off, total = E.timeline_audio(h)
shots = E.build([dict(x) for x in edl4.HOOKS[h] + edl4.BODY], words, total)
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 13)
w, hh = 216, 384
raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", str(f), "-vf", f"fps=30,scale={w}:{hh}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, hh, w, 3)
tiles = []
for i, s in enumerate(shots):
    if only and s["sec"] not in only: continue
    t1 = shots[i + 1]["t0"] if i + 1 < len(shots) else total
    ws = [x["w"] for x in words[s["sec"]] if s["t0"] - 0.05 <= x["s"] < t1 - 0.05]
    k = min(len(F) - 1, s["f0"] + int(s["n"] * 0.6))
    c = Image.new("RGB", (w, hh + 48), (0, 0, 0)); c.paste(Image.fromarray(F[k]), (0, 0)); d = ImageDraw.Draw(c)
    d.text((3, hh + 1), f'{s["sb"]} {s["t0"]:.1f}s +{s["n"] / 30:.1f}', font=font, fill=(255, 255, 0))
    txt = " ".join(ws); d.text((3, hh + 16), txt[:30], font=font, fill=(255, 255, 255)); d.text((3, hh + 31), txt[30:60], font=font, fill=(255, 255, 255))
    tiles.append(c)
per = 32
for k in range(0, len(tiles), per):
    sh = Image.new("RGB", (w * 8, (hh + 48) * 4))
    for j, t in enumerate(tiles[k:k + per]): sh.paste(t, ((j % 8) * w, (j // 8) * (hh + 48)))
    p = E.P / "build" / f"qa_{h}_{k // per}.jpg"; sh.save(p, quality=80); print(p)
