"""Builds templates/index.json and templates/product.na.json for the NaturalAway theme.
Copy: StefanBrain (copy/01-stefanbrain-page-copy.json, fixes in copy/02-stefanbrain-fixes.json).
Run only before the owner starts editing in the theme editor: it overwrites both templates."""
import json, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
C = json.load(open(os.path.join(ROOT, 'copy', '01-stefanbrain-page-copy.json')))
fx = os.path.join(ROOT, 'copy', '02-stefanbrain-fixes.json')
if os.path.exists(fx):
    C.update(json.load(open(fx)))
R = json.load(open(os.path.join(ROOT, 'copy', 'r2.json')))  # round 2 (03 + 04 fixes), owner's review of the draft
import re
PB = json.load(open(os.path.join(ROOT, 'copy', '05-stefanbrain-problem.json')))  # "The problem" section
_pf = os.path.join(ROOT, 'copy', '06-stefanbrain-problem-fixes.json')
if os.path.exists(_pf):
    _fx = json.load(open(_pf))
    for k, v in _fx.items():
        if k == 'cards' and isinstance(v, dict):  # {"1": {...}} partial card updates
            for i, cv in v.items():
                PB['cards'][int(i)].update(cv)
        else:
            PB[k] = v
MARK = lambda t: re.sub(r'\s*\[\d+(?:,\s*\d+)*\]\s*$', '', t).strip()  # page adds the footnote marks
NUM = lambda t: re.sub(r'^\s*\d+\.\s*', '', t)
VIDEOS = {}
vf = os.path.join(ROOT, 'gen', 'video-urls.json')
if os.path.exists(vf):
    VIDEOS = json.load(open(vf))
IMG = lambda f: f"shopify://shop_images/na-{f}.jpg"
P = lambda t: "<p>" + html.escape(t) + "</p>"
HANDLE = 'naturalaway-dust-mite-catcher'

# STAND-IN PROOF: review texts below are the competitor's (TrueClean) published reviews, used at the owner's request
# to see the layout filled in on the unpublished draft. Replace with NaturalAway's own reviews before publishing.
REVIEWS = [
 ("Fred R.", "Actually saw what it caught", "I put one under our mattress and one under the couch. After a few weeks I checked with my phone light and could see dark specks on the card. It was disgusting, but also weirdly satisfying.", "u1"),
 ("David", "No chemical smell", "I used sprays before and hated the smell around my kids' beds. These just sit under the mattress. No scent, no residue, no extra laundry routine.", "u2"),
 ("Carol N.", "Morning stuffiness improved", "I still wash bedding, but this was the first thing that felt like it was dealing with what was inside the mattress instead of only the sheets.", "u3"),
 ("Desert734", "Simple and low effort", "Slide it under, forget it, check it later. That is exactly the kind of allergy routine I can actually keep up with.", "u4"),
 ("Rebecca", "Good for the whole house", "I bought the 12 pack for our bed, guest room, couch, and the kids' beds. The cards are thin enough that nobody notices them.", ""),
 ("Andy F.", "Better than guessing", "I like that you can see the trap has done something. With sprays I never knew if I was helping or just making the room smell like cleaner.", ""),
]

def section(type_, settings, items=()):
    s = {"type": type_, "settings": settings}
    if items:
        s["blocks"], s["block_order"] = {}, []
        for i, (t, st) in enumerate(items, 1):
            k = f"{t}_{i}"; s["blocks"][k] = {"type": t, "settings": st}; s["block_order"].append(k)
    return s

def mark(v):  # compare cell: True/False -> checkbox
    return bool(v)

def page():
    gallery_alt = ["NaturalAway box and cards", "NaturalAway cards, front and mesh back", R["img_badge"]["headline"],
                   R["img_check"]["title"], R["img_mechanism"]["title_line2"], R["img_layers"]["title"], R["img_install"]["headline_line1"]]
    buy = [("image", {"image": IMG(f"t{i}"), "alt": gallery_alt[i-1]}) for i in range(1, 8)]
    buy += [("bullet", {"icon": ic, "text": t}) for ic, t in zip(["wash", "bed", "eye"], R["headline_benefits"])]
    buy += [("accordion", {"title": a["title"], "body": P(a["body"])}) for a in C["acc"]]
    S = {}
    S["buy"] = section("na-buybox", {
        "product": HANDLE, "rating_label": R["rating_label"], "title": "Non-Toxic Dust Mite Catcher", "subline": R["subline"],
        "step_label": R["supply_label"], "step_note": "", "tile_titles": "4 Cards|Buy 4, Get 4 FREE|Buy 6, Get 6 FREE|Buy 10, Get 10 FREE", "tile_labels": "|".join(t["sub"] for t in R["tiers"]),
        "tile_bands": "|".join(t["band"] for t in R["tiers"]), "opt_image": IMG("g1"), "chips": "|".join(R["icon_chips"]),
        "default_tile": 3, "popular_tile": 3, "value_tile": 4, "badge_popular": C["badge_popular"], "badge_value": C["badge_value"],
        "per_card_suffix": C["per_card_suffix"], "price_lead": R["save_line"], "stock_line": C["stock_line"], "cta": R["cta"],
        "error_label": C.get("error_label", ""), "notice_bold": C["notice_bold"], "notice_text": C["notice_text"],
        "trust_1": C["trust_1"], "trust_2": C["trust_2"], "trust_3": C["trust_3"],
        "sticky_text": C["sticky_text"], "sticky_btn": C["sticky_btn"]}, buy)
    rows = [("row", {"label": r["label"], "us_text": "", "col_1": mark(r["sprays"]), "text_1": "", "col_2": mark(r["covers"]),
                     "text_2": "", "col_3": mark(r["purifiers"]), "text_3": ""}) for r in R["rows"]]
    S["compare"] = section("na-compare", {"heading": C["compare_head"], "sub": C["compare_sub"], "us_img": IMG("g1"),
        "img_1": IMG("c1"), "name_1": R["col_names"][0], "img_2": IMG("c2"), "name_2": R["col_names"][1],
        "img_3": IMG("c3"), "name_3": R["col_names"][2]}, rows)
    S["reasons"] = section("na-reasons", {"heading": C["reasons_head"], "sub": C["reasons_sub"]},
        [("card", {"image": IMG(f"r{i}"), "title": r["title"], "tick_1": r["ticks"][0], "tick_2": r["ticks"][1], "tick_3": r["ticks"][2]})
         for i, r in enumerate(C["reasons"], 1)])
    S["problem"] = section("na-problem", {"kicker": PB["kicker"], "heading": PB["head"], "intro": PB["intro"],
        "hero_image": IMG("x0"), "hero_video": VIDEOS.get("na-x0", ""), "stat": MARK(PB["stat"]), "stat_foot": (re.findall(r'\[(\d+)\]\s*$', PB["stat"]) or [""])[0],
        "bridge": PB["bridge"], "doctor": PB["doctor_note"],
        "foot_1": NUM(PB["footnotes"][0]), "foot_2": NUM(PB["footnotes"][1])},
        [("card", {"image": IMG(f"x{i}"), "video_url": VIDEOS.get(f"na-x{i}", ""), "title": c["title"], "text": MARK(c["text"]),
                   "foot": str(c.get("foot", ""))}) for i, c in enumerate(PB["cards"], 1)])
    step_img = ["t7", "t5", "t4"]
    S["how"] = section("na-how", {"kicker": R["kicker"], "heading": R["head"], "intro": R["intro"], "subhead": R["subhead"],
        "under_head": R["under_head"], "under_intro": R["under_intro"]},
        [("step", {"title": NUM(st["title"]), "image": IMG(step_img[i]), "video_url": "", "text": st["text"]}) for i, st in enumerate(R["steps"])] +
        [("point", {"title": u["title"], "text": u["text"]}) for u in R["under_cards"]])
    S["why"] = section("na-why", {"image": IMG("why"), "heading": C["why_head"], "p1": C["why_p1"], "p2": C["why_p2"], "link": C["why_link"]})
    S["places"] = section("na-places", {"heading": C["places_head"], "cta": C["places_cta"], "note": C["places_note"]},
        [("tile", {"image": IMG(f"p{i}"), "label": t}) for i, t in enumerate(C["places_tiles"], 1)])
    ric = ["leaf", "flask", "eye", "star"]
    S["research"] = section("na-research", {"heading": C["research_head"], "stats_note": C["stats_note"],
        "foot_1": C["research_footnotes"][0], "foot_2": C["research_footnotes"][1]},
        [("card", {"icon": ric[i], "title": r["title"], "body": r["body"]}) for i, r in enumerate(C["research_cards"])] +
        [("stat", {"figure": s["figure"], "label": s["label"]}) for s in C["stats"]])
    S["guarantee"] = section("na-guarantee", {"image": IMG("guar"), "heading": C["guarantee_head"], "p1": C["guarantee_p1"],
        "p2": C["guarantee_p2"], "p3": C["guarantee_p3"], "cta": C["guarantee_cta"]})
    S["faq"] = section("na-faq", {"heading": C["faq_head"], "cta": C.get("faq_cta", C["cta"])},
        [("question", {"question": q["q"], "answer": P(q["a"])}) for q in C["faq"]])
    S["reviews"] = section("na-reviews", {"heading": C["reviews_head"], "sub": C["reviews_sub"], "show_photos": True},
        [("review", {"name": n, "verified": C.get("review_verified", ""), "date": "", "stars": 5, "title": t, "text": x,
                     **({"image": IMG(im)} if im else {})}) for n, t, x, im in REVIEWS])
    S["final"] = section("na-final", {"heading": C["final_head"], "sub": C["final_sub"], "cta": C["final_cta"]})
    order = ["buy", "compare", "reasons", "problem", "how", "why", "places", "research", "guarantee", "faq", "reviews", "final"]
    return {"layout": "na", "sections": S, "order": order}

def groups():
    """Settings for the sections rendered statically from the layout ({% section %}); stored in settings_data-free form
    as section defaults is not possible, so they are written to a snippet of JSON the deploy step merges."""
    return {
        "na-header": {"type": "na-header", "settings": {"announce": "Free Shipping for orders $50+"}},  # owner's own wording (2026-12-10)
        "na-footer": {"type": "na-footer", "settings": {"tagline": C["footer_tagline"], "news_head": C["newsletter_head"],
                      "news_sub": C["newsletter_sub"], "news_btn": C["newsletter_btn"], "disclaimer": C["footer_disclaimer"]},
                      "blocks": {"l1": {"type": "link", "settings": {"label": "Contact", "url": "/pages/contact"}},
                                 "l2": {"type": "link", "settings": {"label": "Refund policy", "url": "/policies/refund-policy"}},
                                 "l3": {"type": "link", "settings": {"label": "Privacy policy", "url": "/policies/privacy-policy"}},
                                 "l4": {"type": "link", "settings": {"label": "Terms of service", "url": "/policies/terms-of-service"}}},
                      "block_order": ["l1", "l2", "l3", "l4"]},
        "na-cart-drawer": {"type": "na-cart-drawer", "settings": {"title": C["cart_title"], "empty": C["cart_empty"],
                      "continue": C["cart_continue"], "remove": C.get("cart_remove", ""), "total": C.get("cart_total", ""),
                      "savings_label": C["cart_savings_label"], "checkout": C["cart_checkout"], "guarantee": C["cart_guarantee"]}},
    }

def patch_defaults():
    """Static sections ({% section %} in the layout) take their text from schema defaults until the owner edits them."""
    import re
    for name, sec in groups().items():
        f = os.path.join(HERE, '..', 'sections', name + '.liquid')
        src = open(f).read()
        m = re.search(r'{% schema %}(.*?){% endschema %}', src, re.S)
        sch = json.loads(m.group(1))
        for st in sch.get('settings', []):
            if st.get('id') in sec['settings'] and st['type'] in ('text', 'textarea', 'richtext'):
                st['default'] = sec['settings'][st['id']]
        src = src[:m.start(1)] + '\n' + json.dumps(sch, ensure_ascii=False) + '\n' + src[m.end(1):]
        open(f, 'w').write(src)

if __name__ == '__main__':
    patch_defaults()
    out = os.path.join(HERE, '..', 'templates'); os.makedirs(out, exist_ok=True)
    p = page()
    for name in ('index.json', 'product.na.json'):
        json.dump(p, open(os.path.join(out, name), 'w'), indent=1, ensure_ascii=False)
    json.dump(groups(), open(os.path.join(HERE, 'static_sections.json'), 'w'), indent=1, ensure_ascii=False)
    print('ok', len(json.dumps(p)))
