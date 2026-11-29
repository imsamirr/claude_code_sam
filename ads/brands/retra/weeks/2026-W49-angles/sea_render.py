"""4K Kie scenes for the Southeast Asia statics (S1-S6) from StefanBrain's scene lines.
Photo templates: T1, T5, T7 one scene; T12 two scenes (a: phone handed over, b: Retra handed over).
python3 sea_render.py [ids...]   (writes sea_colours.json)"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import render, batch2

HERE = Path(__file__).resolve().parent
CON = json.load(open(HERE / "copy_sea.json"))["concepts"]
CYCLE = ["sol", "pine", "blossom", "chalk", "dune", "obsidian"]
COLS = {c["id"]: CYCLE[i % 6] for i, c in enumerate(CON)}
NAMED = {"sol": "sol", "yellow": "sol", "pine": "pine", "green": "pine", "chalk": "chalk", "cream": "chalk", "white": "chalk",
         "red": "blossom", "blossom": "blossom", "brown": "dune", "midnight": "obsidian"}
for c in CON:  # a colour named in the scene wins
    low = c["scene"].lower()
    for name, key in NAMED.items():
        if name in low:
            COLS[c["id"]] = key
            break
json.dump(COLS, open(HERE / "sea_colours.json", "w"), indent=1)
G = batch2.GRIP
TRAVEL = "Candid travel photo, warm tropical light, natural colours, mild grain."
FRIENDLY = (" Everyone looks relaxed and friendly; the moment is warm and positive, a normal kind exchange between"
            " travellers or with a smiling local.")
J = {}
for c in CON:
    t = c["template"].split()[0].upper()
    col = COLS[c["id"]]
    import re
    c = dict(c, scene=re.sub(r"\b(Sol yellow|Pine green|Chalk White|cream|Sol|Pine|Chalk)\s+", "", c["scene"]))
    cam = f" The {render.COLOURS[col]} Retra camera is clearly visible, front facing the viewer." + G
    if t in ("T1", "T5", "T7"):
        J[f"sea_{c['id']}"] = dict(refs=[col], ar="9:16", style=TRAVEL, prompt=c["scene"].strip().rstrip(".") + "."
                                   + FRIENDLY + " Keep the top 30% of the frame calmer for text." + cam)
    elif t == "T12":
        base = "Bright midday on a viewpoint over the green Bali rice terraces, a solo traveller in their late 20s."
        J[f"sea_{c['id']}a"] = dict(refs=[], ar="3:4", style=TRAVEL, prompt=(
            base + " This frame: a traveller hands their large smartphone (plain, no logo, screen dark) to a smiling"
            " passer-by to take their photo, the traveller's face showing slight hesitation." + FRIENDLY))
        J[f"sea_{c['id']}b"] = dict(refs=[col], ar="3:4", style=TRAVEL, prompt=(
            base + " This frame: the same kind of traveller happily hands a small Retra camera to a smiling passer-by"
            " to take their photo, relaxed and laughing." + FRIENDLY + cam))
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
    ids = [k for k in J if not sys.argv[1:] or any(k.startswith(f"sea_{i}") for i in sys.argv[1:])]
    for i in ids:
        for col in J[i]["refs"]:
            render.ref_url(col)
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(render.render, ids))
