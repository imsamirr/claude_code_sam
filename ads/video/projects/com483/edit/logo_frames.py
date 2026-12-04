"""logo_frames.py: for every shot with a logo id, a sheet of base-clip frames (1080x1920 coords, 100 px grid) every 0.5 s -> build/logo_<id>.jpg"""
import sys, importlib
import numpy as np
from PIL import Image, ImageDraw
import engine4 as E, edl4
seen = {}
for h in ("H1", "H2", "H3"):
    a, w, o, t = E.timeline_audio(h)
    for s in E.build([dict(x) for x in edl4.HOOKS[h] + edl4.BODY], w, t):
        lid = s.get("logo_id")
        if not lid or lid in seen or ([a for a in sys.argv[1:] if a != "--check"] and lid not in sys.argv[1:]): continue
        seen[lid] = 1; base = E.base_clip(s); n = s["n"]; ks = list(range(0, n, 15))[:8]; tiles = []
        boxes = E.logo_frames(s, base) if "--check" in sys.argv else {}
        for k, fr in enumerate(E.frames(base, n)):
            if k not in ks: continue
            im = Image.fromarray(fr).resize((540, 960)); d = ImageDraw.Draw(im)
            for g in range(0, 1080, 100): d.line((g / 2, 0, g / 2, 960), fill=(255, 255, 0), width=1); d.text((g / 2 + 2, 2), str(g), fill=(255, 255, 0))
            for g in range(0, 1920, 100): d.line((0, g / 2, 540, g / 2), fill=(255, 255, 0), width=1); d.text((2, g / 2 + 2), str(g), fill=(255, 255, 0))
            for b in boxes.get(k, []): d.rectangle([v / 2 for v in b], outline=(255, 0, 0), width=3)
            d.text((200, 20), f"{lid} t={k / 30:.2f}", fill=(255, 0, 255)); tiles.append(im)
        sh = Image.new("RGB", (540 * 4, 960 * ((len(tiles) + 3) // 4)))
        for j, im in enumerate(tiles): sh.paste(im, ((j % 4) * 540, (j // 4) * 960))
        sh.save(E.P / "build" / f"logo_{lid}.jpg", quality=80); print(lid, s["sb"], n / 30, len(tiles))
