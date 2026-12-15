"""Build concepts.json for 2026-W51-refs3 (set 3: T1-T5) and 2026-W51-refs4 (set 4: U1-U2) from StefanBrain copy
in weeks/2026-W51-refs3/copy/<angle>.json (one file per angle holding all 7 ads)."""
import json, pathlib, sys, re
H = pathlib.Path(__file__).parent
W = H.parent
ANG = {"disney": ("DIS", "traveler"), "nurse": ("NUR", "nurse"), "travel": ("TRV", "traveler"),
       "knee": ("KNE", "active_retiree"), "arthritis": ("ART", "active_retiree")}
REFS = ["T1", "T2", "T3", "T4", "T5", "U1", "U2"]
# colorway per ref (nurse: only black_purple / black_white / all_black / navy_blue)
COL = {"disney": ["light_grey", "grey_pink", None, "navy_blue", "purple", "black_mint", "grey_pink"],
       "nurse": ["black_purple", "black_white", None, "navy_blue", "all_black", "black_purple", "navy_blue"],
       "travel": ["navy_blue", "black_mint", None, "light_grey", "grey_pink", "purple", "light_grey"],
       "knee": ["grey_pink", "light_grey", None, "purple", "navy_blue", "red_burgundy", "black_mint"],
       "arthritis": ["purple", "red_burgundy", None, "grey_pink", "light_grey", "navy_blue", "purple"]}
TRIO = {"disney": ["light_grey", "grey_pink", "navy_blue"], "nurse": ["black_purple", "black_white", "navy_blue"],
        "travel": ["navy_blue", "black_mint", "light_grey"], "knee": ["grey_pink", "purple", "light_grey"],
        "arthritis": ["purple", "red_burgundy", "grey_pink"]}
BENCH = {"T1": "r51c_ref_question_callout", "T2": "r51c_ref_festive_sale_brace", "T3": "r51c_ref_still_in_cart",
         "T4": "r51c_ref_short_lines_icons", "T5": "r51c_ref_floors_fsa", "U1": "r51d_ref_hsa_callouts", "U2": "r51d_ref_warehouse_pov"}
FUNNEL = {"T1": "tof", "T2": "offer", "T3": "offer", "T4": "tof", "T5": "hsa", "U1": "hsa", "U2": "offer"}
INSET = {"disney": "a smiling woman in her sixties in a sun hat walking on a sunny theme-park concrete walkway, palm trees behind (no castles, characters, rides or logos)",
         "nurse": "a smiling woman in her fifties in navy scrubs walking down a bright hospital corridor",
         "travel": "a smiling woman in her sixties pulling a rolling suitcase along a sunny European cobblestone street",
         "knee": "a smiling woman in her sixties on a morning walk along a leafy neighborhood sidewalk",
         "arthritis": "a smiling woman in her sixties stepping off her front porch into the garden"}
FLOOR = {"disney": "pale sun-bleached concrete pavers", "nurse": "pale speckled hospital vinyl floor tiles",
         "travel": "pale sand-colored cobblestones", "knee": "light natural oak hardwood floor boards",
         "arthritis": "light cream ceramic entryway tiles"}
SHOE = ("Every shoe is EXACTLY the knit shoe from the product reference in the named colorway: slim sock-knit upper, "
        "bungee no-tie laces with a toggle, cushioned rocker sole, true proportions, sharp and large.")
TAIL = ("ALL words in black, deep navy or white only (no red, yellow, gold, orange, purple or colored words); a colored fill (bar, block, pill, button, tag) "
        "may sit behind text. Every line of a headline is the same size, weight and color. Heavy clean sans (like Poppins), never condensed. "
        "Very large readable text for women over 60 (no text smaller than about 2.6% of image height); at least 7% margin from every edge. "
        "SIDE EDGES: the left and right 8% of the image contain ONLY plain background or soft out-of-focus scenery; no text, box, pill, shoe, product or "
        "partial object touches or comes near the left or right edge, and nothing is cut off at the sides. Spell every quoted word exactly and render each "
        "quoted text once. ONLY the quoted texts appear as words: no other headline, tagline, badge, logo, star rating, price or callout, and never the "
        "reference's own words, brand, product, prices or claims.")

def q(s): return '"' + str(s).replace('"', "'") + '"'
def lines(s): return [x.strip() for x in re.split(r"\s*/\s*|\n", s) if x.strip()]
def cw(c): return c.replace("_", " ") + " colorway"

def prompt(angle, r, s, col):
    if r == "T1":
        return (f"Recreate the reference ad's layout closely. Soft peach-cream background. Top centre: a one-line heavy black headline {q(s['headline'])}, "
                f"under it an italic dark grey line {q(s['sub'])}. Centre: one of our Ortho Stretch Cushion Shoes in {cw(col)}, side view, about 55% of the "
                f"width; directly below it the same shoe turned over showing its outsole tread, about 50% of the width. Upper left: a small thin line-drawn "
                f"shoe icon above a small navy pill with white text {q(s['callout'])}, joined by a thin dashed line to the toe of the shoe. Upper right: a round "
                f"circular inset photo (about 24% of the width, white ring) of {INSET[angle]}. Bottom: a white rounded bar spanning 10% to 90% of the width, three "
                f"parts split by thin grey dividers: black text \"Comfort Wear\" | bold black {q(s['bar_offer'])} | black {q(s['bar_cta'])}. {SHOE} {TAIL}")
    if r == "T2":
        return (f"Recreate the reference ad's layout closely (festive sale ad). Light grey-white soft gradient studio background. Top left: a two-line heavy "
                f"black headline {q(s['headline_line1'])} / {q(s['headline_line2'])} (both lines same size and color), under it a two-line dark grey sub "
                f"{q(s['sub'])}. Centre-left: a woman's lower leg and foot (cropped at mid-calf, natural skin) wearing our Ortho Stretch Cushion Shoe in "
                f"{cw(col)}, mid-step, three-quarter view, about 45% of the width. Right side, stacked: a small black square-bracket tag with black italic text "
                f"{q(s['tag'])}; a big warm yellow block with huge heavy black text {q(s['offer_big'])}; small dark grey text {q(s['offer_small'])}; a small "
                f"navy pill button with white text {q(s['button'])}. Bottom: a navy rounded bar spanning 8% to 92% of the width with white text "
                f"\"Comfort Wear.\" followed by {q(s['bottom_bar'])}. {SHOE} {TAIL}")
    if r == "T3":
        a, b, c = (cw(x) for x in TRIO[angle])
        return (f"Recreate the reference ad's layout closely (cart reminder). Clean white background. Top left: a small black shopping-cart icon with a small "
                f"red dot. Top centre: black text \"Comfort Wear\". Top right (inside the 8% side margin): a red rectangle tag with white bold text "
                f"{q(s['corner_tag'])}. Below: a giant heavy black uppercase headline {q(s['headline'])}, then a dark grey line {q(s['sub'])}. Middle: three "
                f"of our Ortho Stretch Cushion Shoes in a row, three-quarter side view, each about 25% of the width, evenly spaced: one in {a}, one in {b}, one "
                f"in {c}. Under them a black line {q(s['line'])}. Then a green rounded button spanning 10% to 90% of the width with white bold text "
                f"{q(s['button'])}. Bottom: small dark grey line {q(s['trust_line'])}. {SHOE} {TAIL}")
    if r == "T4":
        b = " ".join(f"Bullet {i}: a small thin navy line icon, then black text {q(s[f'bullet{i}'])}." for i in (1, 2, 3, 4))
        return (f"Recreate the reference ad's layout closely. Very pale lavender background with a soft glow. Top centre: a heavy black headline "
                f"{q(s['headline'])} (one or two lines, same size and color). Upper middle: a pair of our Ortho Stretch Cushion Shoes in {cw(col)}, "
                f"three-quarter view, one slightly behind the other, together about 60% of the width, soft shadow. Below: four bullet rows, left-aligned at "
                f"14% of the width. {b} Bottom centre: a deep purple pill with white text {q(s['pill'])}. {SHOE} {TAIL}")
    if r == "T5":
        return (f"Recreate the reference ad's layout closely. Upper 75%: a real top-down photo of a pair of our Ortho Stretch Cushion Shoes in {cw(col)} "
                f"standing side by side on {FLOOR[angle]}, soft natural daylight, the pair centred and about 40% of the width. Over the upper part of the photo: "
                f"a two-line heavy black uppercase headline {q(s['headline'])}, under it a black typewriter-style (monospace, not condensed) line "
                f"{q(s['sub'])}, and under that a warm yellow rectangle button with bold black text {q(s['button'])}. Bottom 20%: a white strip with a small "
                f"product carousel: three small images of our shoe in {cw(TRIO[angle][0])}, {cw(TRIO[angle][1])} and {cw(TRIO[angle][2])}, side view, between "
                f"two small light-grey round arrow buttons placed at 12% and 88% of the width. {SHOE} {TAIL}")
    if r == "U1":
        checks = " ".join(f"a circled black check mark then black text {q(s[f'check{i}'])};" for i in (1, 2, 3, 4))
        return (f"Recreate the reference ad's layout closely. Light grey soft gradient background. Top left: a two-line heavy black uppercase headline "
                f"{q(s['headline_line1'])} / {q(s['headline_line2'])} (both lines the same size, weight and color). Top right: a round seal with a green "
                f"ring, small stars and black text {q(s['seal'])}. Under the headline: bold black {q(s['product_name'])} and under it dark grey "
                f"{q(s['product_sub'])}. Right half: one of our Ortho Stretch Cushion Shoes in {cw(col)}, floating at an angle, heel slightly raised so the "
                f"cushioned rocker sole shows, about 50% of the width, two thin curved black arrows pointing at the heel and at the toggle laces (no labels). "
                f"Left half, middle: bold black uppercase {q(s['list_title'])} then four rows: {checks} Bottom centre: dark grey text {q(s['tagline'])} and "
                f"under it a navy rounded button with white text {q(s['button'])}. {SHOE} {TAIL}")
    if r == "U2":
        pl = lines(s["pov_line"])
        return (f"Recreate the reference ad's layout closely. A real, slightly grainy phone photo inside a warehouse aisle: tall shelves of plain brown cartons "
                f"on both sides (blurred), a blurred forklift far back. Centre foreground: a big open cardboard bin on a wooden pallet, overflowing with plain "
                f"white shoe boxes each with the Comfort Wear logo from the attached logo reference, and three of our Ortho Stretch Cushion Shoes in "
                f"{cw(col)} resting on top of the pile. Top centre: a black pill with white bold text \"POV:\", under it a white rounded box with heavy black "
                f"uppercase text " + " / ".join(q(x) for x in pl) + f" (all lines same size and color). Lower part, over the bin: a warm yellow rounded bar "
                f"with heavy black uppercase text {q(s['offer_line1'])}, under it a black pill with white bold uppercase text {q(s['offer_line2'])}. No signs, "
                f"no other text on shelves or boxes except the logo. {SHOE} {TAIL}")

def headline(r, s):
    if r == "T2": return f"{s['headline_line1']} / {s['headline_line2']}"
    if r == "U1": return f"{s['headline_line1']} / {s['headline_line2']}"
    if r == "U2": return " / ".join(lines(s["pov_line"]))
    return " / ".join(lines(s["headline"]))

def main(angles):
    out = {}
    for folder, tag in (("2026-W51-refs3", "R51C"), ("2026-W51-refs4", "R51D")):
        p = W / folder / "concepts.json"
        out[folder] = json.load(open(p)) if p.exists() else {"week": folder, "notes": "User 2026-12-15: user-sent inspiration ads (" + ("set 3: question callout, festive sale, still in cart, short lines + icons, floors + FSA" if tag == "R51C" else "set 4: HSA/FSA callouts, warehouse POV") + ") x Disney/Nurse/Travel/Knee Pain/Arthritis. Copy by StefanBrain.", "concepts": []}
    keep = {f: {c["id"]: c for c in d["concepts"]} for f, d in out.items()}
    for angle in angles:
        cp = json.load(open(H / "copy" / f"{angle}.json"))
        pre, persona = ANG[angle]
        for ad in cp["ads"]:
            r = ad["ref"]; i = REFS.index(r); col = COL[angle][i] or TRIO[angle][0]
            folder, tag = ("2026-W51-refs3", "R51C") if r[0] == "T" else ("2026-W51-refs4", "R51D")
            cid = f"{tag}_{pre}_{r}"; s = ad["slots"]
            keep[folder][cid] = {"id": cid, "group": "net_new", "persona": persona, "persona_sb": ad.get("persona"), "angle": angle,
                "colorway": col, "benchmark": BENCH[r], "format_ref": True, "funnel": FUNNEL[r], "logo": r == "U2",
                "format": BENCH[r].split("_ref_")[1], "based_on": f"User-sent inspiration {BENCH[r]} (2026-12-15)",
                "headline": headline(r, s), "on_image_text": [str(v) for v in s.values()], "primary_text": ad["primary_text"],
                "fb_headline": ad["fb_headline"], "fb_description": ad["fb_description"], "copy_source": "stefanbrain",
                "stefanbrain_chat": cp.get("chat"), "prompt": prompt(angle, r, s, col)}
    for f, d in out.items():
        d["concepts"] = sorted(keep[f].values(), key=lambda c: c["id"])
        json.dump(d, open(W / f / "concepts.json", "w"), indent=1, ensure_ascii=False)
        print(f, len(d["concepts"]), "concepts")
main(sys.argv[1:])
