"""4:5 safe-area sheet (user, 2026-12-03: "Everything needs to be visible within 4:5 ratio on a 9:16 video").
One frame per shot with its caption, the area Meta crops away (above y=285 and below y=1635 on 1080x1920) darkened and outlined.
    python edit/safe45.py H1 [file] -> build/safe_<hook>_N.jpg"""
import subprocess, sys, io
from PIL import Image, ImageDraw
import engine4 as E, edl4
h = sys.argv[1]; f = sys.argv[2] if len(sys.argv) > 2 else str(E.P / "out" / f"{E.CODE}_{h}_preview.mp4")
audio, words, off, total = E.timeline_audio(h)
shots = E.build([dict(x) for x in edl4.HOOKS[h] + edl4.BODY], words, total)
tiles = []
for s in shots:
    t = s["t0"] + min(1.0, s["n"] / 60)
    b = subprocess.run(["ffmpeg", "-v", "quiet", "-ss", f"{t:.3f}", "-i", f, "-frames:v", "1", "-vf", "scale=216:384", "-f", "image2pipe", "-c:v", "mjpeg", "-"], capture_output=True).stdout
    if not b: continue
    im = Image.open(io.BytesIO(b)).convert("RGB"); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle((0, 0, 216, 57), fill=(0, 0, 0, 120)); d.rectangle((0, 327, 216, 384), fill=(0, 0, 0, 120)); d.line((0, 57, 216, 57), fill=(255, 60, 60, 255)); d.line((0, 327, 216, 327), fill=(255, 60, 60, 255))
    d.text((3, 3), f"{s['sb']} {s['t0']:.0f}s", fill="yellow"); tiles.append(im)
per = 40
for k in range(0, len(tiles), per):
    g = tiles[k:k + per]; S = Image.new("RGB", (216 * 10, 384 * ((len(g) + 9) // 10)))
    for j, im in enumerate(g): S.paste(im, ((j % 10) * 216, (j // 10) * 384))
    S.save(E.P / "build" / f"safe_{h}_{k // per}.jpg", quality=84); print(f"build/safe_{h}_{k // per}.jpg", len(g))
