"""Builds templates/product.bamboo.json and templates/index.json for The Bamboo Sheet Company theme.

Copy: StefanBrain, persona "The Overheated Waker" (copy/02-stefanbrain-fixes-labels.md and
copy/03-stefanbrain-micro-labels.md). Only punctuation is added here (a colon after the option labels).
Size table cells are measurements, not copy: Ecoy's size guide (cm) converted to inches, under the US size names
in HANDOFF.md. Run this only before the owner starts editing in the theme editor; it overwrites both templates."""
import json, os, html

OUT = os.path.join(os.path.dirname(__file__), '..', 'templates')
IMG = lambda f: f"shopify://shop_images/bamboo-{f}"
P = lambda t: f"<p>{html.escape(t, quote=False)}</p>"

SOLID, STRIPES = 'the-bamboo-sheet-set', 'the-bamboo-sheet-set-stripes'

ACCORDIONS = [
    ("Care & Set Details", "Each set includes 1 fitted sheet, 1 flat sheet, and 2 pillowcases (1 pillowcase on Twin/Twin XL). Deep 17.7 in pockets fit thick mattresses (15.7 in on Twin/Twin XL). Machine wash cold or warm on gentle cycle. Line dry in shade; do not tumble dry. Expect about 5% shrinkage after the first wash. Darker colors can show natural body oil over time like any dark bedding."),
    ("What Bamboo Sateen Is", "100% bamboo viscose woven in a 400 thread count sateen weave, pre-washed for instant softness. The sateen weave puts long, flat threads on the surface so more silky fabric touches your skin for immediate cool-to-the-touch comfort. Bamboo viscose absorbs moisture into the fiber instead of leaving it on skin. The 400TC weave is tightly woven yet light, keeping airflow steady all night."),
    ("Returns & Guarantee", "Sleep on your sheets for up to 100 nights. Wash them, test them in your bedroom, and see how cool you rest. If you are not completely satisfied with your sleep, contact us for a full refund. No stress, no risk."),
]
BENEFITS = [("snow", "Silky cool to the touch"), ("wave", "Breathable 400TC sateen"), ("ruler", "Deep 17.7 in wall fit"), ("moon", "100-night sleep trial")]
HOW = [
    ("how-1.jpg", "Surface Sateen Threads", "The sateen weave lays long, flat threads across the top. More silky fabric touches skin with every turn, giving an immediate cool-to-the-touch sensation."),
    ("how-2.jpg", "Moisture Absorption", "Bamboo viscose absorbs moisture deep into the fiber rather than leaving it sitting on skin. You wake up feeling comfortably dry, not clammy."),
    ("how-3.jpg", "Light 400TC Airflow", "Tightly woven at 400TC for smooth durability without dense, stifling weight. Heat dissipates naturally through the fabric while you sleep."),
]
COMPARE = [
    ("Touch sensation", "Cool to the touch", "Neutral or warm", "Traps heat quickly", "Airy, rough initial"),
    ("Surface feel", "Silky and smooth", "Crisp or matte", "Slick synthetic", "Coarse texture"),
    ("Moisture handling", "Absorbs into fiber", "Holds surface damp", "Repels, feels sticky", "Absorbs and dries"),
    ("Weave and weight", "Light 400TC sateen", "Can feel heavy", "Dense polyester", "Heavy open weave"),
    ("Breathability", "High, light airflow", "Moderate airflow", "Low, traps warmth", "High, open weave"),
    ("First-night softness", "Pre-washed and soft", "Stiff until washed", "Soft synthetic", "Scratchy at start"),
]
FAQ = [
    ("Will the fitted sheet fit my deep mattress or topper?", "Yes. Our fitted sheets feature extra-deep 17.7-inch pocket walls on Full, Queen, and King sets (15.7 inches on Twin/Twin XL). They stay tucked around deep pillow-top mattresses and memory foam toppers without slipping off the corners."),
    ("How do I care for these sheets, and will they shrink?", "Wash on a cold or warm gentle cycle and line dry in the shade. Do not tumble dry. About 5% shrinkage in the first wash is normal. Darker colors can show natural body oil over time, like any dark bedding. The pre-washed fabric and 17.7-inch pocket walls leave plenty of room for deep mattresses."),
    ("How does the 100-night satisfaction guarantee work?", "Sleep on your bamboo sheet set for up to 100 nights. Wash it, test it, and see how cool you sleep. If you are not completely happy with your experience, contact us for a full refund. Zero stress, full money back."),
    ("What is the difference between Solid and Stripes styles?", "Both styles use the identical 400TC 100% bamboo viscose sateen weave at the exact same price. Solid offers 25 rich single colors; Stripes offers 20 two-tone stripe colorways. Our Buy 1, Get 1 Free offer lets you mix and match styles freely."),
    ("What is included in each bamboo sheet set?", "Each set includes 1 fitted sheet, 1 flat sheet, and 2 pillowcases (Twin/Twin XL sets include 1 pillowcase). With our Buy 1 Get 1 Free promotion, you receive 2 complete sheet sets (or 4 complete sets when choosing Buy 2 Get 2)."),
    ("Why does bamboo sateen feel cooler than cotton?", "The sateen weave lays long, flat threads on the surface, keeping more cool fabric against skin. Bamboo viscose absorbs moisture deep into the fiber rather than leaving dampness on skin, while the light 400TC weave keeps air flowing freely."),
]
# Ecoy size guide (https://ecoy.com.au/products/sateen-bamboo-sheet-sets), cm -> in, rounded to the inch.
# US size <- AU size: Twin/Twin XL <- King Single, Full <- Double, Queen <- Queen, King <- Super King.
SIZES = [
    ("Twin / Twin XL", "42 × 80 in, 15.7 in walls", "83 × 102 in", "1", "Twin 38 × 75 in, Twin XL 38 × 80 in"),
    ("Full", "54 × 76 in, 17.7 in walls", "94 × 102 in", "2", "54 × 75 in"),
    ("Queen", "60 × 80 in, 17.7 in walls", "100 × 102 in", "2", "60 × 80 in"),
    ("King", "80 × 80 in, 17.7 in walls", "130 × 118 in", "2", "76 × 80 in"),
]


def blocks(prefix, items):
    b = {f"{prefix}-{i + 1}": it for i, it in enumerate(items)}
    return b, list(b)


def buybox(product=None):
    bl, order = blocks('benefit', [{"type": "benefit", "settings": {"icon": i, "text": t}} for i, t in BENEFITS])
    ab, aorder = blocks('acc', [{"type": "accordion", "settings": {"title": t, "open": False, "use_description": False, "content": P(c)}} for t, c in ACCORDIONS])
    bl.update(ab)
    s = {
        "solid_handle": SOLID, "stripes_handle": STRIPES, "default_color": "Sage", "default_size": "Queen",
        "badge_1": "Cool to Touch", "badge_1_icon": "snow", "badge_2": "100% Bamboo", "badge_2_icon": "leaf",
        "rating_text": "", "sale_pill": "B1G1", "promo": "Buy 1, get 1 free: mix any sizes, colors, and styles.",
        "style_label": "Style:", "solid_label": "Solid", "stripes_label": "Stripes",
        "color_label": "Color:", "size_label": "Size:", "size_guide_label": "Size Guide",
        "show_offers": True, "offer_heading": "SELECT YOUR BUNDLE",
        "o1_title": "Buy 1, Get 1 Free (2 Sets)", "o1_sub": "2 complete sheet sets",
        "o2_title": "Buy 2, Get 2 Free (4 Sets)", "o2_sub": "4 complete sheet sets", "o2_badge": "BEST VALUE",
        "items_label": "Choose your sets:", "default_offer": "2",
        "atc_label": "Add to Cart -", "added_label": "Item Added!",
        "error_label": "This option is out of stock. Please choose another color or size.",
        "guarantee_line": "100-night trial. Full refund if unhappy.",
        "assure_title": "100-Night Home Sleep Trial", "assure_sub": "Try them in your bed. Full refund if unhappy.",
        "sticky_show": True, "sticky_sub": "(Buy 1, Get 1 Free)", "sticky_label": "Add to Cart -",
    }
    if product:
        s["product"] = product
    return {"type": "bamboo-buybox", "blocks": bl, "block_order": order + aorder, "settings": s}


def page(product=None):
    hb, ho = blocks('col', [{"type": "col", "settings": {"image": IMG(f), "title": t, "text": x}} for f, t, x in HOW])
    cb, co = blocks('row', [{"type": "row", "settings": dict(zip(["label", "c1", "c2", "c3", "c4"], r))} for r in COMPARE])
    fb, fo = blocks('qa', [{"type": "qa", "settings": {"q": q, "a": P(a)}} for q, a in FAQ])
    zb, zo = blocks('size', [{"type": "size", "settings": dict(zip(["size", "fitted", "flat", "pillow", "fits"], r))} for r in SIZES])
    gb, go = blocks('icon', [{"type": "icon", "settings": {"icon": i, "text": t}} for i, t in [("moon", "100-Night Trial"), ("return", "Full Money Back"), ("feather", "Pre-Washed Soft")]])
    sections = {
        "buybox": buybox(product),
        "guarantee": {"type": "bamboo-guarantee", "blocks": gb, "block_order": go, "settings": {
            "pill": "100-NIGHT GUARANTEE", "heading": "Sleep On Them for 100 Nights",
            "sub": "Try them in your bed. If you are not sleeping cooler, receive a full refund.",
            "button": "Shop B1G1 Sheets", "button_url": "#bamboo-cta"}},
        "materials": {"type": "bamboo-split", "settings": {
            "image": IMG("material.jpg"), "flip": False, "eyebrow": "100% BAMBOO VISCOSE", "heading": "Woven to Keep You Cool All Night",
            "text": P("Crafted from 100% bamboo viscose in a 400 thread count sateen weave. The sateen structure places long, flat threads across the surface, maximizing cool skin contact. The viscose fibers absorb moisture directly inside instead of trapping it on skin, creating a silky, pre-washed feel that stays breezy.")}},
        "how": {"type": "bamboo-how", "blocks": hb, "block_order": ho, "settings": {"eyebrow": "HOW IT KEEPS COOL", "heading": "Three Ways Bamboo Sateen Works"}},
        "compare": {"type": "bamboo-compare", "blocks": cb, "block_order": co, "settings": {
            "heading": "How Bamboo Sateen Compares", "col_1": "Bamboo Sateen", "col_2": "Cotton", "col_3": "Microfibre", "col_4": "Linen"}},
        "reviews": {"type": "bamboo-reviews", "settings": {"heading": "Customer Sleep Experiences", "note": "Customer reviews will appear here once our first sleepers test them."}},
        "faq": {"type": "bamboo-faq", "blocks": fb, "block_order": fo, "settings": {"heading": "Frequently Asked Questions"}},
        "sizes": {"type": "bamboo-sizes", "blocks": zb, "block_order": zo, "settings": {
            "heading": "Sheet Set Dimensions",
            "intro": "Find your fit. Fitted sheets have 17.7 in walls (15.7 in on Twin/Twin XL) to fit thick mattresses and toppers securely.",
            "h_size": "Size", "h_fitted": "Fitted Sheet", "h_flat": "Flat Sheet", "h_pillow": "Pillowcases", "h_fits": "Fits Mattress"}},
    }
    return {"layout": "bamboo", "sections": sections, "order": list(sections)}


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for name, data in [("product.bamboo.json", page()), ("index.json", page(SOLID))]:
        with open(os.path.join(OUT, name), 'w') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            f.write('\n')
        print('wrote', name)
