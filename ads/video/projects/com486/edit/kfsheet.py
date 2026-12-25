"""Storyboard sheets: keyframes in story order with id + line, 4:5 guide lines. python edit/kfsheet.py [prefix] -> build/sb_N.jpg"""
import sys, importlib.util as u
from PIL import Image, ImageDraw, ImageFont
sp = u.spec_from_file_location("s", "edit/scenes486.py"); m = u.module_from_spec(sp); sp.loader.exec_module(m)
ids = sys.argv[1].split(",") if len(sys.argv) > 1 else None
S = [s for s in m.S if not ids or s[1] in ids]; f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
CW, CH, COLS = 262, 466, 7; PER = COLS * 2
for p in range(0, len(S), PER):
    sh = Image.new("RGB", (CW * COLS, (CH + 44) * 2), (25, 25, 25)); d = ImageDraw.Draw(sh)
    for k, s in enumerate(S[p:p + PER]):
        x, y = (k % COLS) * CW, (k // COLS) * (CH + 44)
        
        import os
        if os.path.exists(f"gen/K_{s[1]}.png"): im = Image.open(f"gen/K_{s[1]}.png").convert("RGB").resize((CW - 4, CH)); sh.paste(im, (x + 2, y))
        for gy in (285, 1635): d.line((x + 2, y + gy * CH / 1920, x + CW - 2, y + gy * CH / 1920), fill=(255, 255, 0), width=1)
        d.text((x + 3, y + CH + 2), s[1], font=f, fill=(255, 255, 0)); d.text((x + 3, y + CH + 18), s[2][:40], font=f, fill=(255, 255, 255))
    sh.save(f"build/sb_{p // PER}.jpg", quality=82)
print((len(S) + PER - 1) // PER, "sheets")
