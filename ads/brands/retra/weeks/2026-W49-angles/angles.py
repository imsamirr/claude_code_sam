"""Europe travel (E1-E3), gift for a nostalgic teen (Y1-Y3), camping trip (C1-C3). Templates reused from holiday.py
(T1 hero, T5 iOS alert, T6 notes list, T7 text bubbles, T10 comparison) plus T12 two-photo split.
    python3 angles.py [E1 ...]  -> output/RET_A49_<id>_..._{9x16,4x5}.png   (Sam wants 4:5)
Copy: copy_angles.json (StefanBrain). Scenes: renders/ang_<id>[a|b] (angles_render.py)."""
import json
import sys
from pathlib import Path

from PIL import Image, ImageOps

from lib import *  # noqa: F401,F403
import lib
from layouts import COPY, S
import b2
import holiday as h

HERE = Path(__file__).resolve().parent
CON = {c["id"]: c for c in json.load(open(HERE / "copy_angles.json"))["concepts"]}
COPY.update(CON)
COLS = json.load(open(HERE / "ang_colours.json")) if (HERE / "ang_colours.json").exists() else {}
PICK = {}


def R(cid, part=""):
    k = f"ang_{cid}{part}"
    return Image.open(HERE / "renders" / f"{PICK.get(k, k + '_t1')}.png").convert("RGB")


h.R = R
h.colour = lambda cid: COLS.get(cid, "chalk")


def t12(c):
    img = canvas(WHITE)
    y = b2.head(img, S(c, "headline"), 320, INK, 88, 58, 2)
    top = int(y + 30)
    ph = 760
    b2.photo(img, None, (40, top, 530, top + ph), (0.5, 0.45), 22, src=R(c, "a"))
    b2.photo(img, None, (550, top, 1040, top + ph), (0.5, 0.45), 22, src=R(c, "b"))
    pill(img, S(c, "left_label"), inter(30, "Bold"), 285, top + ph - 60, (255, 255, 255), h.RED_, padx=22, pady=10)
    pill(img, S(c, "right_label"), inter(30, "Bold"), 795, top + ph - 60, INK, WHITE, padx=22, pady=10)
    b2.sub(img, S(c, "sub"), top + ph + 40, BODY, 38, 28, 3)
    return img


T = dict(h.T, T12=t12)

if __name__ == "__main__":
    ids = sys.argv[1:] or list(CON)
    for i in ids:
        lib.TEXT_BOXES.clear()
        c = CON[i]
        slug = "".join(ch if ch.isalnum() else "-" for ch in c["angle"].lower()).strip("-")[:26].strip("-")
        try:
            print(save(T[c["template"].split()[0].upper()](i), f"RET_A49_{i}_{c['funnel'].lower()}_{slug}"))
        except Exception as e:  # noqa: BLE001
            import traceback
            traceback.print_exc()
            print("FAIL", i, repr(e))
