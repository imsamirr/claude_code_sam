"""Captions in the style of the task's reference (Hike Footwear, Atria m1166990789313159), measured on its frames:
- one caption per clause, 1-2 short lines, sentence case; it appears on the cut and never runs across a cut;
- small: TikTok Sans semibold, about 38 px at 720 wide (57 px at 1080), line pitch 72 px, centred at about 56 % of the height;
- white with a soft dark shadow and no box. The reference boxes its hook caption; the user asked for ONE style across the whole video (2026-12-03), so ours never has a box.
- 4:5 safe area (user, 2026-12-03): captions stay between y = 285 and y = 1635; a shot may set its own height ("cy") so the text is never on a face or on the thing the line names.
The house caption (text376: bold 83 px in boxes, 2-4 words) covered the scene and changed inside and across shots (user note, 2026-12-02)."""
import re
from functools import lru_cache
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONT = str(Path(__file__).resolve().parents[3] / "fonts" / "TikTokSans-600.ttf")
SIZE, PITCH, MAXC, Y_BODY, Y_HOOK = 57, 72, 27, 1076, 1000
F = ImageFont.truetype(FONT, SIZE)
KEEP = {"I", "I'm", "I'd", "I'll", "Sylvie", "Sylvie's", "Sylvie,", "American", "European", "Paris", "France", "France,", "France.", "Boston", "Hokas", "Brooks.", "Comfort", "Ortho", "HSA", "FSA", "Holiday", "Mom,", "States,"}

def lines_of(text):
    ws = text.split()
    if len(text) <= MAXC or len(ws) < 2: return [text]
    bal = lambda k: abs(len(" ".join(ws[:k])) - len(" ".join(ws[k:]))) - (9 if ws[k - 1][-1] in ",.?!" and abs(len(" ".join(ws[:k])) - len(" ".join(ws[k:]))) < 12 else 0)     # prefer to break the line at a comma
    best = min(range(1, len(ws)), key=bal)
    return [" ".join(ws[:best]), " ".join(ws[best:])]

@lru_cache(maxsize=1024)
def caption(text, boxed=False):
    ls = lines_of(text); wd = [F.getlength(l) for l in ls]; pad = 40
    W = int(max(wd)) + 2 * pad + 40; H = PITCH * len(ls) + 2 * pad
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if boxed:
        for i, (l, w) in enumerate(zip(ls, wd)):
            x0 = (W - w) / 2 - 22; y0 = pad + i * PITCH - 4
            d.rounded_rectangle((x0, y0, x0 + w + 44, y0 + PITCH + 6), 16, fill=(255, 255, 255, 255))
        for i, (l, w) in enumerate(zip(ls, wd)): d.text(((W - w) / 2, pad + i * PITCH + 4), l, font=F, fill=(0, 0, 0, 255))
    else:
        sh = Image.new("L", (W, H), 0); ds = ImageDraw.Draw(sh)
        for i, (l, w) in enumerate(zip(ls, wd)): ds.text(((W - w) / 2, pad + i * PITCH + 4), l, font=F, fill=255, stroke_width=3, stroke_fill=255)
        sh = sh.filter(ImageFilter.GaussianBlur(5)).point(lambda v: min(255, int(v * 1.5)))
        im = Image.merge("RGBA", (Image.new("L", (W, H), 0),) * 3 + (sh,)); d = ImageDraw.Draw(im)
        for i, (l, w) in enumerate(zip(ls, wd)): d.text(((W - w) / 2, pad + i * PITCH + 4), l, font=F, fill=(255, 255, 255, 255), stroke_width=1, stroke_fill=(30, 30, 30, 255))
    return np.asarray(im, np.float32)

def clean(t):
    t = re.sub(r"(?i)\bover 500,000\b", "500,000+", t); t = t.replace("68. 68.", "68.")          # the repeated beat is spoken, not flashed (user note); t = t.replace("'", "'")
    t = re.sub(r"(^|\s)'", r"\1", t); t = re.sub(r"'(?=[\s.,?!]|$)", "", t)          # quote marks around speech go, apostrophes inside words stay
    t = re.sub(r"[.,;:]+$", "", t.strip()); t = re.sub(r"[;:]", "", t)
    w = t.split(" ", 1)
    if w and w[0] not in KEEP and not re.match(r"^[\d$]", w[0]): t = w[0][:1].lower() + w[0][1:] + (" " + w[1] if len(w) > 1 else "")
    return t

def split_shot(ws):
    """words of one shot -> clauses of at most two lines; tiny clauses are joined to a neighbour"""
    cl, cur = [], []
    for w in ws:
        cur.append(w)
        if re.search(r"[.,?!;:]['\"]?$", w["w"]): cl.append(cur); cur = []
    if cur: cl.append(cur)
    L = lambda c: len(" ".join(x["w"] for x in c))
    out = []
    for c in cl:                                                      # join short neighbours ("68." "68.", "Meanwhile,")
        if out and (len(out[-1]) <= 2 or c[0]["s"] - out[-1][0]["s"] < 1.0 or (L(out[-1]) + 1 + L(c) <= 2 * MAXC - 6 and (len(c) <= 2 or c[0]["s"] - out[-1][0]["s"] < 1.3))): out[-1] = out[-1] + c   # a one- or two-word clause never stands alone
        else: out.append(c)
    fin = []
    for c in out:                                                     # split what does not fit two lines
        while L(c) > 2 * MAXC - 4:
            k = min(range(2, len(c) - 1), key=lambda k: abs(L(c[:k]) - L(c) / (2 if L(c) <= 4 * MAXC - 10 else 3)))
            fin.append(c[:k]); c = c[k:]
        fin.append(c)
    return fin

def plan(shots, words, hook, wi):
    """captions for the whole cut: [{s, e, text, boxed}]; every caption lives inside one shot"""
    out = []
    for k, s in enumerate(shots):
        if s.get("nocap"): continue
        ws = words[s["sec"]]; i0 = wi(words, s["sec"], s.get("w", 0)); nx = shots[k + 1] if k + 1 < len(shots) else None
        i1 = wi(words, nx["sec"], nx.get("w", 0)) if nx is not None and nx["sec"] == s["sec"] else len(ws)
        t0 = s["t0"]; t1 = t0 + s["n"] / 30.0; parts = split_shot(ws[i0:i1])
        for j, c in enumerate(parts):
            a = t0 if j == 0 else c[0]["s"] - 0.04; b = parts[j + 1][0]["s"] - 0.04 if j + 1 < len(parts) else min(t1, c[-1]["e"] + 1.2)
            out.append({"s": a, "e": b, "text": clean(" ".join(x["w"] for x in c)), "boxed": False, "y": s.get("cy", Y_BODY)})   # one caption style from first frame to last (user, 2026-12-03); "cy" moves it off a face or the subject
    return out
