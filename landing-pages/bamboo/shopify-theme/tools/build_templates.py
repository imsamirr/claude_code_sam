"""Builds templates/product.bamboo.json and templates/index.json for Bamboo Sheets Co. theme.

Copy: StefanBrain, persona "The Overheated Waker" (copy/02-stefanbrain-fixes-labels.md,
copy/03-stefanbrain-micro-labels.md) and, for the benefits grid and fur-friendly section, "The Pet-Sharing Sleeper"
(copy/04-stefanbrain-benefits-fur.md); the buy-box feature row, the "How Bamboo Keeps You Cool" section, the results row in
the materials section and the Fleece-style FAQ come from copy/05-stefanbrain-cooling-results-faq.md. Only punctuation is added here (a colon after the option labels).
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
# copy/05 section A (persona "The Overheated Waker" / "The Discerning Comfort Upgrader").
BENEFITS = [("snow", "Silky Cool to Touch"), ("feather", "Buttery Soft Texture"), ("wave", "Always Breathable"), ("ruler", "Deep 17.7\" Stay-Put")]
# copy/05 section B (persona "The Overheated Waker"). [lab figure] = the owner's Q-max result, to fill in.
HOW = [
    ("how-1.jpg", "1. Pulls Heat Away on Contact", "Our sateen weave lays long, flat threads across the surface so more fabric touches your skin with every turn, creating an immediate cool-to-the-touch sensation.", "Tested cool contact: Q-max touch score of [lab figure]."),
    ("how-2.jpg", "2. Absorbs Sweat Into the Fiber", "Unlike polyester that traps moisture on your skin, bamboo viscose absorbs perspiration deep into the cellulose core to keep you comfortably dry instead of clammy.", "Moisture regain: ~11% of fiber weight (ASTM D1909 standard)."),
    ("how-3.jpg", "3. Stays Smooth, Light & Breezy", "Tightly woven at 400 thread count and pre-washed for first-night drape. The smooth sateen weave stays light and airy, allowing body heat to dissipate naturally.", "400TC sateen: tightly woven, smooth and light, not heavy."),
]
# copy/05 section C. Stat values stay XX% (dashed placeholder) until the owner adds their own survey figures.
RESULTS = [("XX%", "Reported waking up feeling cooler and less sweaty"), ("XX%", "Confirmed overall sleep quality improved after switching"), ("XX%", "Noticed less nighttime flipping searching for a cold spot")]
CHECKS = ["Cool sensation the moment you slide into bed", "Fewer sweaty, overheated midnight wake-ups", "Less flipping to find a cool spot in bed", "Fewer temperature battles with your partner"]
RESULTS_NOTE = "*Based on a post-sleep survey of [XX] US hot sleepers conducted in [Month, Year]. Individual sleep results may vary."
COMPARE = [
    ("Touch sensation", "Cool to the touch", "Neutral or warm", "Traps heat quickly", "Airy, rough initial"),
    ("Surface feel", "Silky and smooth", "Crisp or matte", "Slick synthetic", "Coarse texture"),
    ("Moisture handling", "Absorbs into fiber", "Holds surface damp", "Repels, feels sticky", "Absorbs and dries"),
    ("Weave and weight", "Light 400TC sateen", "Can feel heavy", "Dense polyester", "Heavy open weave"),
    ("Breathability", "High, light airflow", "Moderate airflow", "Low, traps warmth", "High, open weave"),
    ("First-night softness", "Pre-washed and soft", "Stiff until washed", "Soft synthetic", "Scratchy at start"),
    ("Pet hair release", "Wipes or shakes off", "Can work into fabric", "Can hold onto fur", "Can catch in weave"),
]
# copy/05 section D (Fleece-style FAQ; personas "The Overheated Waker", "The Pet-Sharing Sleeper", "The Discerning Comfort Upgrader").
FAQ = [
    ("How should I wash and care for my bamboo sheets?", "Machine wash on a cold or warm gentle cycle with mild detergent. Line dry in the shade to preserve the silky sateen finish, and avoid tumble drying. Like any dark bedding, darker colors can show natural body oil over time. Following these simple steps keeps the fibers light, smooth, and cool wash after wash."),
    ("Are bamboo sateen sheets suitable for all seasons?", "Yes. In warmer months, the smooth sateen weave feels cool to the touch and absorbs moisture into the fiber to keep you feeling dry and comfortable. During cooler months, pairing the sheets with your favorite duvet or comforter adds cozy warmth while maintaining a silky, breathable layer against your skin."),
    ("Why are bamboo sheets better than regular cotton sheets?", "Bamboo viscose feels significantly silkier and cooler against the skin than standard cotton. The sateen weave places long, flat threads on the surface for immediate cool contact. While cotton holds moisture against you, bamboo absorbs moisture deep into the fiber core (about 11% moisture regain vs. 8.5% for cotton), so you sleep comfortably dry."),
    ("Do bamboo sheets shrink after washing?", "About 5% shrinkage during your first gentle wash is normal for 100% bamboo viscose. Our sheets come pre-washed for softness. To care for them, machine wash cold or warm on a gentle cycle, line dry in the shade, and avoid tumble drying. With 17.7-inch deep walls (15.7 inches on Twin/Twin XL), the fitted sheet leaves room to spare over thick mattresses."),
    ("How long do these bamboo sheets last?", "How long sheets last depends largely on laundry care. To protect the smooth 400TC sateen weave, machine wash on a cold or warm gentle cycle, line dry in the shade, and do not tumble dry. We encourage you to try them in your own bed and see how they hold up during our risk-free 100-night satisfaction guarantee, with a full refund if you are not happy."),
    ("Will the fitted sheet stay put on thick mattresses or toppers?", "Yes. Our fitted sheets feature extra-deep 17.7-inch pocket walls on Full, Queen, and King sizes (15.7 inches on Twin and Twin XL). They stay tucked around deep pillow-top mattresses and memory foam toppers without slipping off the corners while you sleep."),
    ("Do these sheets attract or hold onto pet hair?", "Because our 400TC bamboo sateen is woven with long, flat surface threads, loose pet fur has far less rough texture to catch on compared to coarse cotton or synthetic microfiber. While pet hair can settle on any bed, it does not cling the same way, meaning a quick wipe, brush, or morning shake easily clears fur off the sheets."),
    ("How does the 100-night sleep guarantee work?", "Try your sheets in your own bed for up to 100 nights. Wash them, sleep on them, and experience the cooling comfort firsthand. If you are not completely satisfied that you are sleeping cooler and more comfortably, contact our team for a hassle-free, full refund. Zero risk, 100% money back."),
]
# copy/04-stefanbrain-benefits-fur.md (personas "The Overheated Waker" and "The Pet-Sharing Sleeper").
BENEFIT_TILES = [
    ("snow", "Cool to the Touch", "Long flat surface threads maximize contact with your skin, giving an immediate cool sensation when you slide into bed."),
    ("drop", "High Moisture Absorption", "Bamboo viscose absorbs moisture deep into the fiber, keeping your bed feeling fresh and dry rather than clammy.*"),
    ("paw", "Less Pet Fur Cling", "Smooth sateen threads lack the rough texture pet hair weaves into. Loose fur wipes, brushes, or shakes off easily."),
    ("leaf", "Plant-Based Cellulose", "Made from 100% bamboo viscose cellulose, shedding zero plastic microfibers in the wash unlike synthetic polyester."),
    ("feather", "Silky 400TC Glide", "Tightly woven at 400 thread count for a fluid, silky drape that glides against your body without rough friction."),
    ("wash", "Simple Gentle Washing", "Pre-washed for first-night softness. Just machine wash cold or warm on gentle and line dry in the shade."),
]
FUR_BODY = "If you share your bed with dogs or cats, you know how hair can work into textured cotton or cling to synthetic microfiber. Our 400TC bamboo sateen is woven with long, flat surface threads, giving fur far less texture to catch on. Loose pet hair does not cling the same way, so a quick wipe, brush, or shake sends it right off the bed."
FUR_BULLETS = ["Smooth sateen threads give loose pet hair less to catch on", "Loose fur wipes, brushes, or shakes right off the surface", "Plant-based fibre sheds no plastic microfibres in the wash"]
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
        "badge_1": "100% Bamboo Sateen", "badge_1_icon": "leaf", "badge_2": "Easy Fur Release", "badge_2_icon": "paw",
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
    hb, ho = blocks('col', [{"type": "col", "settings": {"image": IMG(f), "title": t, "text": x, "stat": st}} for f, t, x, st in HOW])
    cb, co = blocks('row', [{"type": "row", "settings": dict(zip(["label", "c1", "c2", "c3", "c4"], r))} for r in COMPARE])
    fb, fo = blocks('qa', [{"type": "qa", "settings": {"q": q, "a": P(a)}} for q, a in FAQ])
    rb, ro = blocks('res', [{"type": "stat", "settings": {"value": v, "label": l}} for v, l in RESULTS] + [{"type": "check", "settings": {"text": c}} for c in CHECKS])
    zb, zo = blocks('size', [{"type": "size", "settings": dict(zip(["size", "fitted", "flat", "pillow", "fits"], r))} for r in SIZES])
    tb, to = blocks('tile', [{"type": "tile", "settings": {"icon": i, "title": t, "text": x}} for i, t, x in BENEFIT_TILES])
    gb, go = blocks('icon', [{"type": "icon", "settings": {"icon": i, "text": t}} for i, t in [("moon", "100-Night Trial"), ("return", "Full Money Back"), ("feather", "Pre-Washed Soft")]])
    sections = {
        "buybox": buybox(product),
        "guarantee": {"type": "bamboo-guarantee", "blocks": gb, "block_order": go, "settings": {
            "pill": "100-NIGHT GUARANTEE", "heading": "Sleep On Them for 100 Nights",
            "sub": "Try them in your bed. If you are not sleeping cooler, receive a full refund.",
            "button": "Shop B1G1 Sheets", "button_url": "#bamboo-cta"}},
        "benefits": {"type": "bamboo-benefits", "blocks": tb, "block_order": to, "settings": {
            "eyebrow": "THE BAMBOO ADVANTAGE", "heading": "Six Reasons to Switch to Bamboo",
            "sub": "Woven from 100% plant-based bamboo for cooler sleep, silky softness, and easier daily bed-making.",
            "note": "*Standard ASTM D1909 fiber moisture regain values: bamboo viscose ~11%, cotton ~8.5%, polyester microfiber ~0.4%, linen ~12%."}},
        "materials": {"type": "bamboo-split", "blocks": rb, "block_order": ro, "settings": {
            "image": IMG("material.jpg"), "flip": False, "eyebrow": "100% BAMBOO VISCOSE", "heading": "Woven to Keep You Cool All Night",
            "text": P("Crafted from 100% bamboo viscose in a 400 thread count sateen weave. The sateen structure places long, flat threads across the surface, maximizing cool skin contact. The viscose fibers absorb moisture directly inside instead of trapping it on skin, creating a silky, pre-washed feel that stays breezy."),
            "res_heading": "Proven Results for Hot Sleepers", "res_note": RESULTS_NOTE}},
        "fur": {"type": "bamboo-split", "settings": {
            "image": IMG("fur-dog.jpg"), "flip": True, "eyebrow": "PET-FRIENDLY BEDDING", "heading": "Finally, Sheets You Can Share With Your Pet",
            "text": P(FUR_BODY) + "<ul>" + "".join(f"<li>{html.escape(b, quote=False)}</li>" for b in FUR_BULLETS) + "</ul>",
            "button_label": "Shop B1G1 Sheets", "button_url": ""}},
        "how": {"type": "bamboo-how", "blocks": hb, "block_order": ho, "settings": {
            "eyebrow": "THE COOLING SCIENCE", "heading": "How Bamboo Keeps You Cool", "numbered": False,
            "sub": "Engineered with 400TC bamboo sateen to pull heat away on contact, absorb moisture into the fiber, and keep airflow moving all night long."}},
        "compare": {"type": "bamboo-compare", "blocks": cb, "block_order": co, "settings": {
            "heading": "How Bamboo Sateen Compares", "col_1": "Bamboo Sateen", "col_2": "Cotton", "col_3": "Microfibre", "col_4": "Linen"}},
        "reviews": {"type": "bamboo-reviews", "settings": {"heading": "Customer Sleep Experiences", "note": "Customer reviews will appear here once our first sleepers test them."}},
        "faq": {"type": "bamboo-faq", "blocks": fb, "block_order": fo, "settings": {
            "image": IMG("fur-cat.jpg"), "eyebrow": "LEARN MORE", "heading": "Frequently Asked Questions"}},
        "sizes": {"type": "bamboo-sizes", "blocks": zb, "block_order": zo, "settings": {
            "heading": "Sheet Set Dimensions",
            "intro": "Find your fit. Fitted sheets have 17.7 in walls (15.7 in on Twin/Twin XL) to fit thick mattresses and toppers securely.",
            "h_size": "Size", "h_fitted": "Fitted Sheet", "h_flat": "Flat Sheet", "h_pillow": "Pillowcases", "h_fits": "Fits Mattress"}},
    }
    order = ["buybox", "guarantee", "benefits", "materials", "how", "fur", "compare", "reviews", "faq", "sizes"]
    assert sorted(order) == sorted(sections)
    return {"layout": "bamboo", "sections": sections, "order": order}


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for name, data in [("product.bamboo.json", page()), ("index.json", page(SOLID))]:
        with open(os.path.join(OUT, name), 'w') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
            f.write('\n')
        print('wrote', name)
