"""4K Kie scenes for the Europe / nostalgic-teen gift / camping statics (E1-E3, Y1-Y3, C1-C3).
python3 angles_render.py [ids...]   (writes ang_colours.json)"""
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import render, batch2

HERE = Path(__file__).resolve().parent
CON = json.load(open(HERE / "copy_angles.json"))["concepts"]
CYCLE = ["sol", "pine", "blossom", "chalk", "dune", "obsidian"]
COLS = {c["id"]: CYCLE[i % 6] for i, c in enumerate(CON)}
NAMED = {"sol": "sol", "yellow": "sol", "green forest": "pine", "pine": "pine", "white": "chalk", "chalk": "chalk",
         "blossom": "blossom", "pink": "blossom", "red": "blossom", "brown": "dune", "midnight": "obsidian"}
for c in CON:
    low = c["scene"].lower()
    for name, key in NAMED.items():
        if name in low:
            COLS[c["id"]] = key
            break
json.dump(COLS, open(HERE / "ang_colours.json", "w"), indent=1)
G = batch2.GRIP
STYLE = {"E": "Candid travel photo, warm European daylight, natural colours, mild grain.",
         "Y": render.FLASH + " Warm cosy indoor light.",
         "C": "Candid outdoor photo, warm dusk light and firelight, natural colours, mild grain."}
COLWORDS = r"\b(Sol yellow|Green Forest|Midnight black|Blossom pink|Sol|Pine|Chalk|Brown|Midnight|Blossom)\s+"
J = {}
for c in CON:
    t = c["template"].split()[0].upper()
    col = COLS[c["id"]]
    scene = re.sub(COLWORDS, "", c["scene"]).strip().rstrip(".") + "."
    cam = f" The {render.COLOURS[col]} Retra camera is clearly visible, front facing the viewer."
    st = STYLE[c["id"][0]]
    if t in ("T1", "T5", "T7"):
        J[f"ang_{c['id']}"] = dict(refs=[col], ar="9:16", style=st, prompt=(
            scene + " Keep the top 30% of the frame calmer for text. No printed photos or prints anywhere." + cam + G))
    elif t == "T4":
        J[f"ang_{c['id']}"] = dict(refs=[col], ar="9:16", style="Real product photo, warm cosy window light, festive.",
            prompt=("A small gift box wrapped in dark green paper with a red satin ribbon beside the Retra camera, which"
                    " has its own ribbon bow that does NOT cover the gold 'Retra' wordmark or lens, on a wooden table"
                    " with pine sprigs; no gift tag, no labels, no writing. Leave the lower-right quarter calm." + cam))
    elif t == "T12":
        J[f"ang_{c['id']}a"] = dict(refs=[], ar="3:4", style=st, prompt=(
            "Sunny day in Rome with the Colosseum behind: a tourist in their late 20s stands staring down at a plain"
            " smartphone (no logo, no readable screen), missing the view, slightly hunched."))
        J[f"ang_{c['id']}b"] = dict(refs=[col], ar="3:4", style=st, prompt=(
            "Sunny day in Rome with the Colosseum behind: the same kind of traveller looks up and around, laughing,"
            " the small Retra camera hanging on its wrist strap, held up ready to shoot." + cam + G))
orig = render.build_prompt


def bp(job, fix=""):
    p = orig(job, fix)
    if not job["refs"]:
        p = p.replace(", except the gold serif 'Retra' wordmark printed on the camera exactly as in the reference.",
                      ". No brand names, wordmarks, logos or lettering anywhere, including on phones.")
    return p


render.build_prompt = bp
render.COLOURS["dune"] = "caramel brown"
render.JOBS.update(J)
if __name__ == "__main__":
    ids = [k for k in J if not sys.argv[1:] or any(k.startswith(f"ang_{i}") for i in sys.argv[1:])]
    for i in ids:
        for col in J[i]["refs"]:
            render.ref_url(col)
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(render.render, ids))
