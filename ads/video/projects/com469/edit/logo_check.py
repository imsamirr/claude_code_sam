"""Draw the tracked logo boxes (red) on base frames with a labelled 100 px grid, so seeds can be corrected.
    python edit/logo_check.py H1 P5_01 [step_s=0.17]  -> build/logo/<shot>_check.jpg"""
import sys
from PIL import Image, ImageDraw
import engine4 as E, edl4
h, sid = sys.argv[1], sys.argv[2]; step = float(sys.argv[3]) if len(sys.argv) > 3 else 0.17
audio, words, off, total = E.timeline_audio(h)
s = next(x for x in E.build([dict(x) for x in edl4.HOOKS[h] + edl4.BODY], words, total) if x["sb"] == sid)
base = E.base_clip(s); lf = E.logo_frames(s, base); tiles = []
for k, fr in enumerate(E.frames(base, s["n"])):
    if k % max(1, int(round(step * E.FPS))): continue
    im = Image.fromarray(fr); d = ImageDraw.Draw(im)
    for x in range(0, 1080, 100): d.line([(x, 0), (x, 1920)], fill=(255, 255, 0) if x % 500 == 0 else (120, 120, 120), width=2)
    for y in range(0, 1920, 100): d.line([(0, y), (1080, y)], fill=(255, 255, 0) if y % 500 == 0 else (120, 120, 120), width=2)
    for x in range(0, 1080, 200): d.text((x + 4, 1880), str(x), fill=(255, 255, 0))
    for y in range(0, 1920, 200): d.text((4, y + 4), str(y), fill=(255, 255, 0))
    for b in lf.get(k, []): d.rectangle(b, outline=(255, 0, 0), width=6)
    d.text((10, 10), f"t={k / E.FPS:.2f}", fill=(255, 0, 0)); tiles.append(im.resize((360, 640)))
o = Image.new("RGB", (360 * min(6, len(tiles)), 640 * ((len(tiles) + 5) // 6)))
for i, t in enumerate(tiles): o.paste(t, ((i % 6) * 360, (i // 6) * 640))
o.save(E.P / "build" / "logo" / f"{sid}_check.jpg", quality=80); print(len(tiles))
