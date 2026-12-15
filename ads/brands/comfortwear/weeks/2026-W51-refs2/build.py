"""Build concepts.json for 2026-W51-refs2 (set 2 of the user's inspiration ads) from StefanBrain copy in copy/<angle>.json."""
import json, pathlib, sys, re
H = pathlib.Path(__file__).parent
ANG = {"disney": ("DIS", "traveler"), "nurse": ("NUR", "nurse"), "travel": ("TRV", "traveler"),
       "knee": ("KNE", "active_retiree"), "arthritis": ("ART", "active_retiree")}
# colorway per S1..S4 (nurse: only black_purple / black_white / all_black / navy_blue)
COL = {"disney": ["navy_blue", "light_grey", "grey_pink", "purple"],
       "nurse": ["black_white", "black_purple", "navy_blue", "all_black"],
       "travel": ["light_grey", "navy_blue", "black_mint", "grey_pink"],
       "knee": ["purple", "grey_pink", "light_grey", "navy_blue"],
       "arthritis": ["grey_pink", "purple", "red_burgundy", "light_grey"]}
BENCH = ["r51b_ref_search_bar", "r51b_ref_4_reasons", "r51b_ref_stop_wearing", "r51b_ref_ms_paint"]
SCENE1 = {"disney": "a pale sun-lit theme-park walkway of concrete pavers with a blurred crowd and palm trees far behind (no castles, characters, rides, park names or logos)",
          "nurse": "a hospital corridor floor of pale speckled vinyl tile, her navy scrub trousers visible",
          "travel": "an old European cobblestone street, her linen trousers and a rolling suitcase wheel just visible",
          "knee": "a sunny neighborhood sidewalk of pale concrete, cropped leggings visible",
          "arthritis": "a front porch step of pale wood, cropped trousers visible"}
SHOE = ("Every shoe is EXACTLY the knit shoe from the product reference in the named colorway: slim sock-knit upper, "
        "bungee no-tie laces with a toggle, cushioned rocker sole, true proportions, sharp and large.")
TAIL = ("ALL words in black, deep navy or white only (no red, yellow, gold, orange or colored words); a colored fill (bar, box outline, pill, number circle, check icon) "
        "may sit behind or beside text. Very large readable text for women over 60 (no text smaller than about 2.6% of image height); "
        "at least 7% margin from every edge. SIDE EDGES: the left and right 8% of the image contain ONLY plain background "
        "or soft out-of-focus scenery; no text, box, pill, shoe, product or partial object touches or comes near the left or right edge, "
        "and nothing is cut off at the sides. Spell every quoted word exactly and render each quoted text once. ONLY the quoted texts "
        "appear as words: no other headline, tagline, badge, logo, star rating or callout, and never the reference's own words, brand, product, prices or claims.")

def q(s): return '"' + s.replace('"', "'") + '"'
def plain(s): return re.sub(r"\s+", " ", s.replace("[", "").replace("]", "")).strip()

def bolded(s):
    m = re.search(r"\[(.+?)\]", s)
    return f"{q(plain(s))} with the words {q(m.group(1))} in bold" if m else q(s)

def prompt(angle, r, s, col):
    if r == "S1":
        sug = "; ".join(bolded(s[f"suggestion{i}"]) for i in (1, 2, 3))
        return (f"Recreate the reference ad's layout closely: a real, warm, slightly grainy close-up photo looking down at a woman's foot and hands: "
                f"she is crouched and her older hands (natural skin texture, a simple ring) pull the toggle of the bungee laces on our Ortho Stretch "
                f"Cushion Shoe in {col}, which she is wearing; the shoe fills the lower-middle of the frame, sharp, three-quarter view; setting: {SCENE1[angle]}. "
                f"Over the top 30% of the image, a translucent white rounded phone search box (like a mobile search app, magnifier icon at left, small X and "
                f"microphone icons at right) with the typed query in dark grey {q(s['query'])}, and under it three autocomplete suggestion rows, each with a small "
                f"magnifier icon, in dark grey regular text: {sug}. The search box sits between 9% and 91% of the width. No brand logo. {SHOE} {TAIL}")
    if r == "S2":
        items = " ".join(f"Item {i}: a gold-tan circle with the white number {i}, then the bold black title {q(s[f'item{i}_title'])} with the dark grey line {q(s[f'item{i}_sub'])} under it." for i in (1, 2, 3, 4))
        return (f"Recreate the reference ad's layout closely (numbered reasons list). Warm cream background with a soft vignette. Top centre: a big two-line "
                f"black SERIF headline (like a classic newspaper serif, regular weight, large) {q(s['headline'])}. Left half: four numbered items stacked "
                f"with even spacing. {items} Right half: three of our Ortho Stretch Cushion Shoes in {col} stacked diagonally from top right to bottom, "
                f"each about 34% of the width, soft studio shadows. {SHOE} {TAIL}")
    if r == "S3":
        checks = ", ".join(q(s[f"check{i}"]) for i in (1, 2, 3, 4))
        return (f"Recreate the reference ad's layout closely (STOP WEARING callout ad) but on a LIGHT background: soft pale grey-beige studio backdrop with a "
                f"subtle floor shadow. TYPEFACE for EVERY word in this ad: Poppins ExtraBold / Poppins SemiBold, a WIDE round geometric sans whose letters are about as wide as they are tall. Do NOT copy the reference's tall narrow condensed font: no Impact, Bebas, Anton, Oswald or League Gothic look anywhere. Top centre: a big two-line uppercase headline in Poppins ExtraBold, black, fitting comfortably inside the centre 80% of the width: "
                f"{q(s['headline'])}. Centre: one of our Ortho Stretch Cushion Shoes in {col}, side/three-quarter view, about 45% of the width, floating slightly "
                f"with a soft shadow. Left side: two short black uppercase labels with hand-drawn black curved arrows pointing at the shoe: {q(s['callout1'])} "
                f"(upper, arrow to the knit upper) and {q(s['callout2'])} (lower, arrow to the sole). Bottom: a centred 2x2 grid of four light grey rounded bars, each with a "
                f"black check mark and short Poppins SemiBold uppercase text: {checks}. The whole grid sits inside the centre 80% of the width with clear space on both sides; every bar shows its full text. {SHOE} {TAIL}")
    if r == "S4":
        hl = [x.strip() for x in re.split(r"\s*/\s*|\n", s["headline"]) if x.strip()]
        return (f"Recreate the reference ad's layout closely: it looks made in MS Paint. White canvas. Top edge: a grey MS Paint toolbar strip (tool icons, "
                f"shapes, a colour palette) spanning the width. Under it, top left: a small orange hand-drawn tag shape with white bold marker text {q(s['tag'])}. "
                f"Left side: one of our Ortho Stretch Cushion Shoes in {col}, side view tilted slightly, about 42% of the width, like a pasted cut-out. "
                f"Right side: a hand-drawn orange rectangle outline (wobbly marker line) around a 3-line black hand-lettered marker headline: "
                + " / ".join(q(x) for x in hl) + f" (all lines black, same size). Under it, big black hand-lettered marker text {q(s['price_line1'])} and "
                f"below that an even bigger {q(s['price_line2'])}. Bottom right: small black hand-lettered marker text {q(s['guarantee'])}. "
                f"Playful scrappy hand-made look, but every letter clean and legible. No crossed-out price, no stars. {SHOE} {TAIL}")

def headline(r, s):
    if r == "S1": return plain(s["query"])
    if r == "S2": return s["headline"]
    if r == "S3": return s["headline"]
    return plain(s["headline"].replace("\n", " / "))

def main(angles):
    path = H / "concepts.json"
    data = json.load(open(path)) if path.exists() else {"week": "2026-W51-refs2", "notes": "User 2026-12-15: set 2 of user-sent inspiration ads (search bar, 4 reasons, stop wearing, MS Paint) x Disney/Nurse/Travel/Knee Pain/Arthritis. Copy by StefanBrain.", "concepts": []}
    keep = {c["id"]: c for c in data["concepts"]}
    for angle in angles:
        cp = json.load(open(H / "copy" / f"{angle}.json"))
        pre, persona = ANG[angle]
        for ad in cp["ads"]:
            r = ad["ref"]; n = int(r[1]) - 1; col = COL[angle][n]
            cid = f"R51B_{pre}_{r}"; s = ad["slots"]
            keep[cid] = {"id": cid, "group": "net_new", "persona": persona, "persona_sb": ad.get("persona"), "angle": angle,
                "colorway": col, "benchmark": BENCH[n], "format_ref": True, "funnel": "offer" if r == "S4" else "tof",
                "format": BENCH[n].replace("r51b_ref_", ""), "based_on": f"User-sent inspiration {BENCH[n]} (2026-12-15)",
                "headline": headline(r, s), "on_image_text": [plain(v) for v in s.values()], "primary_text": ad["primary_text"],
                "fb_headline": ad["fb_headline"], "fb_description": ad["fb_description"], "copy_source": "stefanbrain",
                "stefanbrain_chat": cp.get("chat"), "prompt": prompt(angle, r, s, col.replace("_", " ") + " colorway")}
    data["concepts"] = sorted(keep.values(), key=lambda c: c["id"])
    json.dump(data, open(path, "w"), indent=1, ensure_ascii=False)
    print(len(data["concepts"]), "concepts")
main(sys.argv[1:])
