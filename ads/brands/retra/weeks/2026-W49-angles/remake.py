"""Remakes of Sam's 5 reference ads (4 KLIK, 1 Camp Snap) in Retra's site look (navy / sand / cream, Tinos + Inter).
    python3 remake.py [R1 ...]  -> output/RET_A49_<id>_..._{9x16,4x5}.png   (Sam wants 4:5)
Copy: copy_remake.json (StefanBrain). R2 reuses the k66 ribbon-stack render; R5 renders/r5 (remake_render.py)."""
import json
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

from lib import *  # noqa: F401,F403
import lib
from layouts import COPY, S, raw, SAMPLES
import b2
from b2 import head, sub, scrim_top, SH

HERE = Path(__file__).resolve().parent
CON = {c["id"]: c for c in json.load(open(HERE / "copy_remake.json"))["concepts"]}
COPY.update(CON)
TAN = (236, 214, 190)
SANDBG = (226, 206, 180)


def tinos_i(size, track=-0.02):
    f = ImageFont.truetype(str(lib.FONTS / "Tinos-Italic.ttf"), size)
    f.track = track * size
    return f


def rich(img, text, x, y, w, size=40, color=INK, lead=1.32):
    """Draw text with **bold** runs, word-wrapped to width w. Returns the bottom y."""
    fr, fb = inter(size, "Regular"), inter(size, "Bold")
    toks = []
    for i, part in enumerate(re.split(r"\*\*", text)):
        for wd in part.split():
            toks.append((wd, i % 2 == 1))
    d = ImageDraw.Draw(img)
    sp = measure(fr, " ")
    lh = sum(fr.getmetrics()) * lead
    cx, cy = x, y
    for wd, bold in toks:
        f = fb if bold else fr
        ww = measure(f, wd)
        if cx > x and wd[0] in ".,;:!?)":  # punctuation right after a bold run: no space before it
            cx -= sp
        if cx > x and cx + ww > x + w:
            cx, cy = x, cy + lh
        draw_text(d, (cx, cy), wd, f, color)
        cx += ww + sp
    lib.TEXT_BOXES.append((x, y, x + w, cy + lh))
    return cy + lh


def wordmark(img, x, y, size=64, color=INK, center=False):
    f = tinos(size, -0.03)
    if center:
        x = W / 2 - measure(f, "Retra") / 2
    draw_text(ImageDraw.Draw(img), (x, y), "Retra", f, color)
    lib.TEXT_BOXES.append((x, y, x + measure(f, "Retra"), y + size))


# ---------------------------------------------------------------- R1 founder-style note (signed by the team)
def r1(c):
    img = canvas(CREAM)
    wordmark(img, 80, 320, 64)
    y = 440
    for k in ("greeting", "para_1", "para_2", "para_3", "para_4"):
        t = S(c, k)
        if t:
            y = rich(img, t, 80, y, 900, 38, (24, 32, 40)) + 26
    d = ImageDraw.Draw(img)
    fl = inter(38, "Regular")
    lk = S(c, "link")
    draw_text(d, (80, y + 10), lk, fl, (24, 32, 40))
    d.line([(80, y + 58), (80 + measure(fl, lk), y + 58)], fill=(24, 32, 40), width=3)
    draw_lines(img, [S(c, "signoff")], shantell(52), 80, y + 110, INK, "left", 1, None, 520)
    lib.multiply(img, lib.product("p34_pine", 330), W - 250, min(y + 140, 1500))
    return img


# ---------------------------------------------------------------- R2 big % + ticker + ribboned stack
def r2(c):
    img = canvas((246, 214, 222))
    stack = Image.open(HERE / "renders/k66_t1.png").convert("RGB")
    sw_ = 720  # whole stack, smaller, between the % block and the CTA; edges feathered into the canvas pink
    ph = ImageOps.fit(stack, (sw_, int(sw_ * stack.height / stack.width)), Image.LANCZOS)
    ph = ph.crop((0, int(ph.height * 0.44), sw_, int(ph.height * 0.97)))
    m = Image.new("L", ph.size, 0)
    ImageDraw.Draw(m).rectangle((50, 40, sw_ - 50, ph.height - 30), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(28))
    img.paste(ph, ((W - sw_) // 2, 845), m)
    d = ImageDraw.Draw(img)
    # ticker bar
    d.rectangle((0, 285, W, 350), fill=INK)
    t = "   ".join([S(c, "ticker").upper()] * 6)
    ft = inter(30, "Bold")
    draw_text(d, (-60, 302), t, ft, (246, 214, 222))
    lib.TEXT_BOXES.append((0, 285, W, 350))
    y = 410
    fb = tinos(280, -0.04)
    num = S(c, "big_number")
    nw = measure(fb, num)
    fs = tinos(110, -0.03)
    sw = measure(fs, S(c, "big_suffix").upper())
    x0 = (W - nw - 24 - sw) / 2
    draw_lines(img, [S(c, "top_line").upper()], tinos(76, -0.03), x0 + 10, y, INK, "left", 1, None, 760)
    draw_text(d, (x0, y + 40), num, fb, INK)
    draw_text(d, (x0 + nw + 24, y + 170), S(c, "big_suffix").upper(), fs, INK)
    lib.TEXT_BOXES.append((x0, y + 40, x0 + nw + 24 + sw, y + 340))
    ul = "   ".join(" ".join(S(c, "under_line").upper().split()))
    ul = " ".join(S(c, "under_line").upper())
    draw_lines(img, [ul], inter(38, "SemiBold"), 80, y + 360, INK, "center", 1, None, 920)
    pill(img, S(c, "cta"), inter(36, "SemiBold"), W / 2, 1575, "cta", WHITE, padx=56, pady=18)
    return img


# ---------------------------------------------------------------- R3 your phone vs Retra, two columns
def r3(c):
    img = canvas(CREAM)
    l1, l2, it = S(c, "headline_line1").upper(), S(c, "headline_line2").upper(), S(c, "italic_word").upper()
    f1, _ = fit(l1, lambda q: tinos(q, -0.03), 980, 1, 84, 50)
    draw_lines(img, [l1], f1, 50, 320, INK, "center", 1, None, 980)
    # second line with the italic word
    fi = tinos_i(f1.size, -0.03)
    words = l2.split()
    parts = [(w_, fi if w_.strip(".,") == it.strip(".,") else f1) for w_ in words]
    tw = sum(measure(f, w_ + " ") for w_, f in parts) - measure(f1, " ")
    x = W / 2 - tw / 2
    d = ImageDraw.Draw(img)
    for w_, f in parts:
        draw_text(d, (x, 415), w_, f, INK)
        x += measure(f, w_ + " ")
    lib.TEXT_BOXES.append((40, 320, 1040, 510))
    d.line([(W / 2, 560), (W / 2, 1380)], fill=(190, 180, 165), width=2)
    b2.phone_icon(d, 270, 680, 210, (90, 100, 110), 8)
    place(img, cam("pine", 300, 0), 810, 680, shadow=0.35, blur=14, drop=(4, 12))
    fl = inter(34, "Medium")
    for i in range(1, 5):
        draw_lines(img, [S(c, f"left_{i}")], fl, 40, 820 + (i - 1) * 52, (60, 66, 72), "center", 1, None, 460)
        draw_lines(img, [S(c, f"right_{i}")], fl, 580, 820 + (i - 1) * 52, INK, "center", 1, None, 460)
    # blurry, grey phone shots vs film-look prints (illustrative)
    from compose_gallery import retra_filter
    keys = ["party", "ferry", "sand"]
    for j, k in enumerate(keys):
        im = ImageOps.fit(raw(SAMPLES[k]), (170, 200), Image.LANCZOS)
        blur = ImageOps.grayscale(im.filter(ImageFilter.GaussianBlur(7))).convert("RGB")
        card = Image.new("RGBA", (186, 216), (250, 250, 250, 255))
        card.paste(blur, (8, 8))
        place(img, card.rotate([-8, 4, 10][j], Image.BICUBIC, expand=True), 170 + j * 85, 1170 + j * 22, shadow=0.3,
              blur=8, drop=(3, 6))
        pr = retra_filter(im, ["Vintage", "Film", "Natural"][j])
        card = Image.new("RGBA", (186, 230), (252, 251, 248, 255))
        card.paste(pr, (8, 8))
        place(img, card.rotate([6, -5, 9][j], Image.BICUBIC, expand=True), 690 + j * 90, 1160 + j * 24, shadow=0.35,
              blur=8, drop=(3, 6))
    draw_lines(img, [S(c, "footer")], tinos(70, -0.03), 40, 1430, (120, 78, 48), "center", 1, None, 1000)
    wordmark(img, 0, 1530, 52, INK, center=True)
    return img


# ---------------------------------------------------------------- R4 two-tone hero, front-on camera
def r4(c):
    img = canvas(CREAM)
    ImageDraw.Draw(img).rectangle((0, 0, W, 930), fill=SANDBG)
    hl = S(c, "headline").upper()
    parts = re.split(r"(?<=\.)\s+", hl, maxsplit=1)
    y = 380
    for p_ in parts:
        f_, ls = fit(p_, lambda q: tinos(q, -0.03), 940, 1, 76, 46)
        y = draw_lines(img, ls, f_, 70, y, INK, "center", 1.1, None, 940) + 6
    # front camera photo: cut-out so it sits across both tones
    place(img, front("obsidian", 820), W / 2, 1060, shadow=0.35, blur=22, drop=(0, 22))
    pill(img, S(c, "pill"), inter(36, "SemiBold"), W / 2, 1520, PILL_DARK, WHITE, padx=40, pady=16)
    return img


# ---------------------------------------------------------------- R5 retro serif over moody bow shot
def r5(c):
    band = ImageOps.fit(b2.R("r5"), (W, 1350), Image.LANCZOS, centering=(0.5, 0.6))
    img = ImageOps.fit(band, (W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30)).convert("RGBA")
    img.paste(band, (0, 285))
    y = head(img, S(c, "headline"), 360, (250, 246, 238), 92, 60, 2, shadow=SH)
    sub(img, S(c, "sub"), y + 6, (250, 246, 238), 60, 40, 1, shadow=SH) if False else \
        draw_lines(img, [S(c, "sub")], tinos(60, -0.02), 60, y + 6, (250, 246, 238), "center", 1, SH, 960)
    return img


BUILDERS = {"R1": r1, "R2": r2, "R3": r3, "R4": r4, "R5": r5}
SLUG = {"R1": "remake-team-note", "R2": "remake-50-off-stack", "R3": "remake-phone-vs-moments",
        "R4": "remake-first-camera", "R5": "remake-retro-christmas"}

if __name__ == "__main__":
    sys.path.insert(0, str(HERE.parents[1] / "gallery"))
    ids = sys.argv[1:] or list(BUILDERS)
    for i in ids:
        lib.TEXT_BOXES.clear()
        c = CON[i]
        try:
            print(save(BUILDERS[i](i), f"RET_A49_{i}_{c['funnel'].lower()}_{SLUG[i]}"))
        except Exception as e:  # noqa: BLE001
            import traceback
            traceback.print_exc()
            print("FAIL", i, repr(e))
