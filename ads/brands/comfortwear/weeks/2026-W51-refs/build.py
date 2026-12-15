"""Build concepts.json for 2026-W51-refs from StefanBrain copy files in copy/<angle>.json."""
import json, pathlib, sys
H = pathlib.Path(__file__).parent
ANG = {"disney": ("DIS", "traveler"), "nurse": ("NUR", "nurse"), "travel": ("TRV", "traveler"),
       "knee": ("KNE", "active_retiree"), "arthritis": ("ART", "active_retiree")}
COL = {"disney": ["light_grey", "grey_pink", "purple", "light_grey", "navy_blue"],
       "nurse": ["black_purple", "black_white", "all_black", "black_white", "black_purple"],
       "travel": ["navy_blue", "light_grey", "black_mint", "grey_pink", "light_grey"],
       "knee": ["grey_pink", "navy_blue", "light_grey", "light_grey", "purple"],
       "arthritis": ["purple", "red_burgundy", "grey_pink", "grey_pink", "black_mint"]}
BENCH = ["r51_ref_comparison_table", "r51_ref_sticky_knee", "r51_ref_benefit_list", "r51_ref_sorry_letter", "r51_ref_flare_glow"]
SCENE = {"disney": "a sunny theme-park walkway of pale concrete with palm trees and a blurred crowd (no castles, characters, rides, park names or logos)",
         "nurse": "a hospital staff break room",
         "travel": "a hotel room with a suitcase by the window, an old European street visible outside",
         "knee": "a bright living room",
         "arthritis": "a bright kitchen with morning light"}
WOMAN = {"disney": "a woman about 62 in a t-shirt and capri pants, sunglasses on her head",
         "nurse": "a woman about 50 in navy scrubs",
         "travel": "a woman about 63 in a linen shirt and cropped trousers",
         "knee": "a woman about 66 in a soft cardigan and cropped leggings",
         "arthritis": "a woman about 70 with grey hair in a cardigan and cropped trousers"}
SHOE = ("Every shoe is EXACTLY the knit shoe from the product reference in the named colorway: slim sock-knit upper, "
        "bungee no-tie laces with a toggle, cushioned rocker sole, true proportions, sharp and large.")
TAIL = ("ALL words in black, deep navy or white only (no red, yellow, gold or colored words); a colored fill (bar, highlight, pill, check/X icon) "
        "may sit behind or beside text. Very large readable text for women over 60 (no text smaller than about 2.6% of image height); "
        "at least 7% margin from every edge. SIDE EDGES: the left and right 8% of the image contain ONLY plain background "
        "or soft out-of-focus scenery; no text, bar, highlight, pill, shoe, insole, product or partial object touches or "
        "comes near the left or right edge, and nothing is cut off at the sides. Headline type is a heavy geometric sans "
        "(like Poppins ExtraBold), never a condensed font. Spell every quoted word exactly and render each quoted text once. ONLY the quoted texts "
        "appear as words: no other headline, tagline, badge, logo or callout, and never the reference's own words, brand, product, prices or claims.")

def q(s): return '"' + s.replace('"', "'") + '"'

def prompt(angle, r, s, col):
    if r == "R1":
        hl1, hl2 = s["headline_line1"], s["headline_line2_highlight"]
        return (f"Recreate the reference ad's layout closely (comparison table ad). Soft blush-pink seamless background. Top: two-line bold black headline, "
                f"line 1 {q(hl1)}, line 2 {q(hl2)} set on a bright yellow highlight bar, both lines the same size and weight. "
                f"Middle: three items standing in a row on the pink surface, each about 26% of the width: left a plain generic unbranded "
                f"item matching {q(s['col1_label'])} (no logo, no stripes, clearly NOT our shoe), centre a plain generic unbranded item matching "
                f"{q(s['col2_label'])} (clearly NOT our shoe), right our Ortho Stretch Cushion Shoe in {col}, shown three-quarter view and slightly larger. "
                f"Bottom: a clean 3-column table aligned under the items. Column headers in bold black with a smaller dark-navy sub-label under each: "
                f"{q(s['col1_label'])} / {q(s['col1_sub'])}; {q(s['col2_label'])} / {q(s['col2_sub'])}; {q(s['col3_label'])} / {q(s['col3_sub'])}, the third column "
                f"on a white rounded highlight panel. Three rows with bold black labels on the left: {q(s['row1'])}, {q(s['row2'])}, {q(s['row3'])}; "
                f"red X icons in the first two columns and green check icons in our column for every row. Thin light divider lines. {SHOE} {TAIL}")
    if r == "R2":
        return (f"Recreate the reference ad's layout closely: a real, unpolished iPhone photo taken from the woman's point of view while she sits on "
                f"her couch in {SCENE[angle] if angle!='disney' else 'a hotel room after a park day'}; {WOMAN[angle]}. One bare knee and shin fill the right half of the frame "
                f"(natural older skin texture, cropped trousers rolled up). Her hand on the left holds our Ortho Stretch Cushion Shoe in {col} up to the "
                f"camera, large and sharp, three-quarter view. Two square paper sticky notes stuck on her knee/shin, one above the other: a yellow note "
                f"handwritten in black marker {q(s['note1'])}, below it a pink note handwritten in black marker {q(s['note2'])}. Handwriting is neat, "
                f"large and legible, each note about 30% of the image width. Natural window light, slight grain, home background softly blurred. "
                f"{SHOE} The ONLY words are the two notes. {TAIL}")
    if r == "R3":
        hl = s["headline"]
        pre, rest = (hl.split("[", 1) + [""])[:2]
        hi, post = (rest.split("]", 1) + [""])[:2] if rest else ("", "")
        pill = f" Above the button a red (#D7141A) rounded pill with white text {q(s['offer_pill'])}." if s.get("offer_pill") else ""
        return (f"Recreate the reference ad's layout closely (clean benefit-list ad). Warm off-white background. Top left: big bold black headline "
                f"{q((pre+hi+post).strip())}, with a soft pink highlight block behind the words {q(hi.strip())} only; all headline words same size and weight. "
                f"Under it a two-line dark-navy subhead {q(s['subhead'])}. Left column: four bullet points, each with a round dusty-pink dot: "
                f"{q(s['bullet1'])}; {q(s['bullet2'])}; {q(s['bullet3'])}; {q(s['bullet4'])}, black text, generous line spacing. "
                f"Right side: three of our Ortho Stretch Cushion Shoes in {col} staggered in depth (front one largest, about 40% of the width), soft shadows. "
                f"Bottom left: a deep navy pill button with white text {q(s['button'])}.{pill} {SHOE} {TAIL}")
    if r == "R4":
        hl = s["headline"].replace("\\n", "\n").replace(" / ", "\n")
        lines = [x.strip() for x in hl.split("\n") if x.strip()]
        return (f"Recreate the reference ad's layout closely: a plain typed letter on a solid deep-navy (#0E1B2E) screen, like a brand's apology email. "
                f"Top centre: small simple wordmark text {q('Comfort Wear')} in white. Then a very large bold white uppercase headline in "
                f"{len(lines)} centred lines: " + " / ".join(q(x) for x in lines) + ". Below, centred white body text in a clean sans-serif, generous "
                f"line spacing, two short paragraphs: {q(s['paragraph1'])} then {q(s['offer_paragraph'])} (bold the words 60% off sitewide and $59.95). "
                f"Then the sign-off on two lines {q('Sorry again,')} and {q(s['signoff'])}, then the line {q(s['ps'])} with 'P.S.' in bold. "
                f"Near the bottom, small but clear, one of our Ortho Stretch Cushion Shoes in {col} (light colored, clearly visible on the navy), "
                f"about 28% of the width. Body text large enough to read on a phone. {SHOE} {TAIL}")
    if r == "R5":
        return (f"Recreate the reference ad's layout closely: a real photo at home, {WOMAN[angle]} standing in {SCENE[angle] if angle in ('knee','arthritis','nurse') else 'her living room'}, "
                f"framed from mid-chest to feet, face cropped out above the mouth. One hand holds a mug of tea, the other holds our Ortho Stretch Cushion "
                f"Shoe in {col} toward the camera, large and sharp. A glowing orange-red heat/fire effect drawn over her knees and the tops of her feet "
                f"(like a pain heat-map overlay), clearly an illustration on the photo. She is barefoot or in socks. Top: a two-line bold uppercase "
                f"headline across the image: line 1 white text with a soft dark shadow {q(s['headline_line1'])}; line 2 white text on a solid red (#D7141A) "
                f"bar {q(s['headline_line2'])}; same size and weight. Warm lamp light, slight grain. {SHOE} {TAIL}")

def main(angles):
    path = H / "concepts.json"
    data = json.load(open(path)) if path.exists() else {"week": "2026-W51-refs", "notes": "User 2026-12-15: statics from 5 user-sent inspiration ads x Disney/Nurse/Travel/Knee Pain/Arthritis. Copy by StefanBrain.", "concepts": []}
    keep = {c["id"]: c for c in data["concepts"]}
    for angle in angles:
        cp = json.load(open(H / "copy" / f"{angle}.json"))
        pre, persona = ANG[angle]
        for i, ad in enumerate(cp["ads"]):
            r = ad["ref"]; n = int(r[1]) - 1; col = COL[angle][n]
            cid = f"R51_{pre}_{r}"
            s = ad["slots"]
            keep[cid] = {"id": cid, "group": "net_new", "persona": persona, "persona_sb": ad.get("persona"), "angle": angle,
                "colorway": col, "benchmark": BENCH[n], "format_ref": True, "funnel": "offer" if r == "R4" or s.get("offer_pill") else "tof",
                "format": BENCH[n].replace("r51_ref_", ""), "based_on": f"User-sent inspiration {BENCH[n]} (2026-12-15)",
                "headline": s.get("headline") or s.get("headline_line1", "") + " " + s.get("headline_line2", s.get("headline_line2_highlight", "")) if not s.get("note1") else s["note1"] + " / " + s["note2"],
                "on_image_text": [v for k, v in s.items()], "primary_text": ad["primary_text"], "fb_headline": ad["fb_headline"],
                "fb_description": ad["fb_description"], "copy_source": "stefanbrain", "stefanbrain_chat": cp.get("chat"),
                "prompt": prompt(angle, r, s, col.replace("_", " ") + " colorway")}
    data["concepts"] = sorted(keep.values(), key=lambda c: c["id"])
    json.dump(data, open(path, "w"), indent=1, ensure_ascii=False)
    print(len(data["concepts"]), "concepts")
main(sys.argv[1:])
