"""COM486 on-screen graphics. Every word comes from edit/onscreen_text.json (StefanBrain); this file only draws them.
burst(text): the sale starburst above Archie (reference: yellow burst with red/white lettering at 25 s).  badge(lines): closing offer badge.  lower(text): closing lower third.
monitor(text): the customer question as it glows on Archie's monitor (pinned onto the green screen by edit/monitor_pin.py)."""
import json, math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from text376 import FM, MONT, MONT6, tl, td, wrap
TXT = json.load(open(Path(__file__).resolve().parent / "onscreen_text.json"))
RED, GOLD, CREAM, INK, GREEN = (196, 30, 46), (255, 205, 60), (255, 246, 226), (40, 22, 18), (22, 92, 60)
def _star(Wd, Hd, n, r0, r1, fill, edge):
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx, cy = Wd / 2, Hd / 2
    pts = [(cx + (r1 if k % 2 else r0) * math.cos(math.pi * k / n - math.pi / 2) * Wd / Hd * 0.93, cy + (r1 if k % 2 else r0) * math.sin(math.pi * k / n - math.pi / 2)) for k in range(2 * n)]
    d.polygon(pts, fill=fill, outline=edge, width=8); return im
def _shadow(im, blur=10, off=8):
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); a = im.split()[3].point(lambda v: int(v * 0.55)); sh.paste((0, 0, 0, 255), (0, off), a)
    return Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)), im)
def burst(text=None):
    """HOLIDAY SALE: / 60% OFF SITEWIDE as a gold starburst with red lettering."""
    text = text or TXT["burst_L02"]; top, _, big = text.partition(": "); Wd, Hd = 900, 520
    im = _star(Wd, Hd, 18, 248, 196, GOLD, RED); d = ImageDraw.Draw(im)
    f1, f2 = FM(58), FM(92); words = big.split(); l1, l2 = " ".join(words[:2]), " ".join(words[2:])
    td(d, (Wd - tl(top + ":", f1, 0)) / 2, 108, top + ":", f1, CREAM, 0, 7, RED)
    td(d, (Wd - tl(l1, f2, 0)) / 2, 178, l1, f2, RED, 0, 7, CREAM)
    f3 = FM(70); td(d, (Wd - tl(l2, f3, 0)) / 2, 288, l2, f3, RED, 0, 6, CREAM)
    im = _shadow(im); return np.asarray(im.resize((int(im.size[0] * 0.94), int(im.size[1] * 0.94)), Image.LANCZOS), np.float32)
def badge(lines=None):
    """Closing offer badge: a red ribbon-banner with the offer, the second line on a green tab under it."""
    lines = lines or TXT["badge_L11"]; a, _, b = lines[0].partition(" 60% OFF"); l1, l2 = a, ("60% OFF" + b).strip(); f1, f2, f3 = FM(60), FM(84), FM(44)
    Wd = int(max(tl(l1, f1, 0), tl(l2, f2, 0))) + 150; Hd = 330
    im = Image.new("RGBA", (Wd, Hd + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, Wd - 1, 240), 40, fill=RED, outline=GOLD, width=8)
    td(d, (Wd - tl(l1, f1, 0)) / 2, 26, l1, f1, GOLD, 0); td(d, (Wd - tl(l2, f2, 0)) / 2, 104, l2, f2, CREAM, 0)
    w3 = int(tl(lines[1], f3, 0)) + 70; x3 = (Wd - w3) // 2
    d.rounded_rectangle((x3, 222, x3 + w3, 302), 26, fill=GREEN, outline=GOLD, width=6); td(d, x3 + 35, 236, lines[1], f3, CREAM, 0)
    im = _shadow(im); k = 960 / im.size[0]; return np.asarray(im.resize((960, int(im.size[1] * k)), Image.LANCZOS), np.float32)
def lower(text=None):
    """Closing lower third: cream bar with a red edge, dark lettering, two lines."""
    text = text or TXT["lower_third_L12"]; a, _, b = text.partition(" + "); f1, f2 = FM(56), FM(48, MONT6); l2 = "+ " + b
    Wd = int(max(tl(a, f1, 0), tl(l2, f2, 0))) + 110; Hd = 190
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, Wd - 1, Hd - 1), 30, fill=CREAM, outline=RED, width=8)
    td(d, (Wd - tl(a, f1, 0)) / 2, 26, a, f1, RED, 0); td(d, (Wd - tl(l2, f2, 0)) / 2, 102, l2, f2, INK, 0)
    return np.asarray(_shadow(im), np.float32)
def monitor(text, w=900, h=700):
    """The question on the monitor: one message bubble on a light inbox page (BGR uint8 for cv2)."""
    im = Image.new("RGB", (w, h), (244, 247, 252)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, 74), fill=(58, 92, 168))
    for k in range(3): d.ellipse((24 + 44 * k, 24, 50 + 44 * k, 50), fill=(255, 255, 255))
    size = 66
    while size > 30:
        f = FM(size, MONT6); lines = wrap(text, f, 0, w - 250); lh = int(size * 1.22)
        if lh * len(lines) < h - 220: break
        size -= 4
    bh = lh * len(lines) + 70; y0 = 74 + (h - 74 - bh) // 2
    d.ellipse((34, y0, 134, y0 + 100), fill=(236, 150, 110)); d.ellipse((66, y0 + 18, 102, y0 + 54), fill=(255, 235, 215)); d.pieslice((48, y0 + 52, 120, y0 + 130), 180, 360, fill=(255, 235, 215))
    d.rounded_rectangle((160, y0, w - 34, y0 + bh), 34, fill=(255, 255, 255), outline=(200, 210, 228), width=4)
    for i, l in enumerate(lines): d.text((196, y0 + 32 + i * lh), l, font=f, fill=(28, 34, 48))
    return np.asarray(im)[..., ::-1].copy()
if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "build"
    for n, a in (("burst", burst()), ("badge", badge()), ("lower", lower())): Image.fromarray(a.astype(np.uint8), "RGBA").save(out / f"gfx_{n}.png")
    for h, t in TXT["monitor"].items(): Image.fromarray(monitor(t)[..., ::-1]).save(out / f"gfx_monitor_{h}.png")
    bg = Image.new("RGBA", (1900, 1500), (90, 70, 55, 255)); y = 20
    for n in ("burst", "badge", "lower"): g = Image.open(out / f"gfx_{n}.png"); bg.alpha_composite(g, (30, y)); y += g.size[1] + 20
    x = 960
    for k, h in enumerate(TXT["monitor"]): g = Image.open(out / f"gfx_monitor_{h}.png").convert("RGBA").resize((600, 467)); bg.alpha_composite(g, (x + (k % 1) * 0, 20 + k * 487))
    bg.convert("RGB").resize((950, 750)).save(out / "gfx_sheet.jpg", quality=85)
