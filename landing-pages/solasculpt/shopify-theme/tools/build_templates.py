"""Builds templates/index.json and templates/product.solasculpt.json for the SolaSculpt theme.
Every visible word is StefanBrain's (copy/01-stefanbrain-page-copy.md, chat chat_d8e1e48a0ac241eea071c2044deb3f50).
Run only before the owner starts editing in the theme editor; afterwards edit the JSON on the theme instead."""
import json, os, html

IMG = lambda f: f"shopify://shop_images/solasculpt-{f}"
OUT = os.path.join(os.path.dirname(__file__), '..', 'templates')
E = html.escape

FAQ = [
 ("How soon can I expect to notice a difference in my skin?", "Most users notice that their skin feels warmer, softer, and more invigorated immediately following their very first 15-minute session. Noticeable improvements in skin texture, firmness, and the appearance of crepey laxity typically emerge after 8 to 12 weeks of faithful, daily use, matching the natural biological timeline for collagen support."),
 ("Does dynamic cupping cause dark round bruises?", "No, provided you follow the instructions. Unlike traditional stationary cups that remain sealed in one spot for minutes, SolaSculpt uses dynamic, moving suction designed to constantly glide across your skin with conductive gel. The quick RELEASE button also lets you drop suction instantly at any second, preventing painful pulling."),
 ("Can I use SolaSculpt on my face and neck?", "Yes. SolaSculpt includes dedicated Face and Body modes along with two cup sizes. Swap on the smaller cup and switch to Face Mode for delicate areas along your jawline, under the chin, and down the neck. Always use lower suction settings on facial contours and maintain a continuous, gentle gliding motion."),
 ("Do I have to use the conductive gel with the device?", "Yes. The conductive gel serves two vital functions: it allows the cupping head to glide effortlessly across your skin without friction or tugging, and it carries the microcurrent impulses safely into the underlying tissue. Using the device on dry skin will disrupt suction and significantly diminish microcurrent benefits."),
 ("Will SolaSculpt remove excess hanging skin or melt fat?", "No. SolaSculpt is a non-invasive cosmetic device, not a surgical procedure. It is designed to support collagen, improve surface firmness, and soften the look of crepey skin, dimples, and stretch mark texture. It cannot physically remove large hanging skin folds, erase deep white scars, or eliminate fat stores."),
 ("Is SolaSculpt safe for postpartum skin?", "Yes, once you are fully cleared by your doctor for normal abdominal activity (typically 6 weeks or more postpartum, or longer following a C-section). It provides a comforting, non-invasive way to care for stretched belly skin. Note that microcurrent should never be used while pregnant."),
 ("Is this a one-time purchase or a subscription?", "Your order is strictly a one-time purchase. We do not automatically enroll you in recurring subscriptions, hidden refill clubs, or surprise monthly credit card charges. When you run low on SolaSculpt Pro Gel, you can return to our website and purchase refills whenever you decide you need them."),
 ("What happens if I am not happy with my results?", "Every SolaSculpt kit comes backed by our 30-day money-back guarantee. If you use it consistently and decide it is not the right fit for your self-care routine, simply reach out to our customer care team within 30 days of delivery to initiate an easy, hassle-free return and receive your refund."),
]
MINI = [
 ("How does SolaSculpt work?", "It pairs four non-invasive modalities in one handheld device. Red light supports skin quality and natural collagen appearance, gentle warmth relaxes tissue and boosts local circulation, moving cupping lifts and massages stubborn spots, and EMS pulses gently stimulate muscles underneath for a firmer look and feel."),
 ("What does a daily session feel like?", "Like a comforting, warm deep-tissue massage with a gentle tingling sensation. Dynamic cupping glides smoothly across the skin rather than staying fixed in one place, so there is no harsh pinching. The one-touch release button gives you full control of suction at every second of your 15-minute routine."),
 ("Where can I use it on my body?", "Use Body Mode on your lower belly, upper arms, thighs, hips, buttocks, and around knees. Switch to Face Mode with the smaller cup to gently treat the jawline and under the chin. Two interchangeable cup sizes let you comfortably target both large muscle areas and smaller contours."),
]


def blocks(items):
    b, order = {}, []
    for i, (t, s) in enumerate(items, 1):
        k = f"{t}_{i}"; b[k] = {"type": t, "settings": s}; order.append(k)
    return b, order


def section(type_, settings, items=()):
    s = {"type": type_, "settings": settings}
    if items:
        s["blocks"], s["block_order"] = blocks(items)
    return s


def page(product_handle):
    buy_items = [
        ("bullet", {"text": "4-in-1 routine: red light, soothing warmth, dynamic cupping, and EMS microcurrent together."}),
        ("bullet", {"text": "Helps skin look firmer and softens the look of stretch marks across belly, arms, and thighs."}),
        ("bullet", {"text": "Gentle moving suction with instant release button: comfortable, needle-free, no downtime."}),
    ] + [("accordion", {"title": q, "use_description": False, "content": f"<p>{E(a)}</p>"}) for q, a in MINI] + [
    ]
    buy = {
        "product": product_handle or "", "rating_text": "",
        "descriptor": "The 4-in-1 Daily Body Contouring System",
        "subtitle": "Smooth the look of loose skin, stretch marks, and stubborn areas in 15 minutes a day. Combines red light, gentle warmth, cupping, and EMS in one easy handheld device.",
        "save_pill": "SAVE $260 OFF",
        "show_bundle_picker": True, "bundle_heading": "Choose Your Bundle:",
        "b1_title": "1x SolaSculpt Kit", "single_note": "", "b2_title": "Buy 2, Get 1 Free", "b2_badge": "MOST POPULAR",
        "b3_title": "Buy 3, Get 2 Free", "b3_badge": "BEST VALUE",
        "b1_gifts": "solasculpt-pro-conductive-gel|Includes 1x Pro Gel tube (80g)",
        "b2_gifts": "solasculpt-gift-gel|+2 FREE Extra Pro Gel Tubes\nsolasculpt-gift-warranty|+ FREE 1-Year Extended Warranty",
        "b3_gifts": "solasculpt-gift-gel|+3 FREE Extra Pro Gel Tubes\nsolasculpt-gift-bag|+ FREE Deluxe Travel Bag\nsolasculpt-gift-warranty|+ FREE 1-Year Extended Warranty",
        "default_option": "1", "lowstock_text": "",
        "atc_label": "CLAIM YOUR KIT", "added_label": "Kit added to cart!",
        "offer_note": "One-time purchase: never an auto-ship trap.",
        "stock_text": "In stock: official kits ready to dispatch",
        "guarantee_badge": IMG("badge-30.png"),
        "guarantee_text": "Try it at home for 30 days. If you are not satisfied, return your kit for a full refund.",
        "warn_title": "Beware of Cheap Imitations",
        "warn_text": "Only official kits include dual cup sizes, the release button, and SolaSculpt Pro Gel.",
        
        "sticky_show": True, "sticky_sub": "SolaSculpt Kit: Save $260", "sticky_label": "CLAIM OFFER",
    }
    S = {}
    S["buybox"] = section("solasculpt-buybox", buy, buy_items)
    S["benefits"] = section("solasculpt-feature", {
        "image": IMG("s-relax.jpg"), "video": "shopify://files/videos/solasculpt-presenter.mp4", "video_controls": True, "dark": True, "ratio": "4/5", "flip": False, "kicker": "",
        "heading": "Target Loose Skin,", "heading_2": "Reveal Your Hard Work",
        "text": "Creams only sit on the surface, while surgery brings heavy downtime. SolaSculpt gives you an active daily ritual that works deeper.",
        "button_label": "GET YOUR KIT TODAY", "button_link": "#sola-cta"}, [
        ("row", {"icon": "star", "title": "Skin That Looks and Feels Firmer", "text": "Stretched skin and visible marks after weight loss or baby need gentle care. Red light and soothing warmth support skin texture, helping areas look smoother and feel firmer to the touch."}),
        ("row", {"icon": "cup", "title": "Smoother Look on Stubborn Areas", "text": "Gliding cupping massage and gentle heat target the bumpy texture of cellulite and persistent lower-belly pouches, encouraging healthy circulation and leaving your skin looking visibly smoother."}),
        ("row", {"icon": "heart", "title": "Comfort in Your Own Clothes Again", "text": "Stop dreading sleeveless tops, fitted waistbands, or changing in front of your partner. A consistent 15-minute session helps you feel at home in your body again without scars, needles, or downtime."}),
    ])
    S["tech"] = section("solasculpt-feature", {
        "anchor": "tech", "image": IMG("s-tech.jpg"), "video": "shopify://files/videos/solasculpt-v-anim2.mp4", "caption": "CGI illustration: simulated skin smoothing over daily use.", "dark": True, "ratio": "1/1", "flip": True, "kicker": "THE 4-IN-1 SYSTEM",
        "heading": "Four Clinical-Grade Technologies", "heading_2": "in One Device",
        "text": "Instead of booking expensive appointments for separate sessions, SolaSculpt stacks four complementary technologies into a single 15-minute home routine.",
        "foot": "Working together rather than alone, they give you layered skin and contour care without appointments or needles."}, [
        ("row", {"icon": "light", "title": "Red Light Therapy", "text": "Penetrates the surface layer to energize skin cells and support natural collagen and elastin. Helps soften the appearance of fine wrinkles and crepey texture over consistent weeks of use."}),
        ("row", {"icon": "heat", "title": "Gentle Thermal Warmth", "text": "Comforting warmth soothes stagnant tissue and widens local blood vessels. It relaxes tight muscles, primes skin for active movement, and makes every 15-minute session feel like a spa visit."}),
        ("row", {"icon": "cup", "title": "Dynamic Vacuum Cupping", "text": "Rhythmic negative pressure lifts tissue and increases local blood flow. Gliding suction smooths the look of dimpled thighs and tight waistlines without leaving static bruising or marks."}),
        ("row", {"icon": "bolt", "title": "EMS & Microcurrent", "text": "Mild electrical impulses gently contract underlying muscles and stimulate sluggish areas. Delivers a toned, refreshed feeling while boosting the glide of your conductive gel."}),
    ])
    S["how"] = section("solasculpt-how", {
        "kicker": "SIMPLE DAILY ROUTINE", "heading": "Four Easy Steps,", "heading_2": "15 Minutes",
        "text": "A relaxing daily ritual you can do while watching television or unwinding."}, [
        ("step", {"image": IMG("step-1.jpg"), "video": "shopify://files/videos/solasculpt-v-step1.mp4", "title": "Charge & Prep", "text": "Plug in your SolaSculpt using the included USB cable. Choose the small cup for face or jawline, or the large cup for arms, belly, and legs."}),
        ("step", {"image": IMG("step-2.jpg"), "video": "shopify://files/videos/solasculpt-v-step2.mp4", "title": "Apply the Gel", "text": "Smooth a generous layer of SolaSculpt Pro Gel over the target area. The gel ensures smooth gliding and optimal microcurrent conductivity."}),
        ("step", {"image": IMG("step-3.jpg"), "video": "shopify://files/videos/solasculpt-v-step3.mp4", "title": "Choose Levels", "text": "Power on the device and set your preferred suction and EMS strength. Start on level 1 and adjust upward as your comfort increases."}),
        ("step", {"image": IMG("step-4.jpg"), "video": "shopify://files/videos/solasculpt-v-step4.mp4", "title": "Glide & Release", "text": "Glide slowly across your skin for 15 minutes. Press the RELEASE button anytime you want to pause or reset suction. Clean cup after use."}),
    ])
    S["compare"] = section("solasculpt-compare", {
        "kicker": "HOW WE COMPARE", "heading": "SolaSculpt,", "heading_2": "Versus Alternatives",
        "text": "See how a 15-minute daily home ritual compares to messy creams, costly clinic visits, and invasive surgery.",
        "corner": "", "img_1": IMG("m-device.jpg"), "name_1": "SolaSculpt", "img_2": IMG("c-creams.jpg"), "name_2": "Creams & Lotions",
        "img_3": IMG("c-clinic.jpg"), "name_3": "Clinic Treatments", "img_4": IMG("c-surgery.jpg"), "name_4": "Surgery",
        "button_label": "CLAIM YOUR KIT"}, [
        ("row", {"label": "Targeted depth", "col_1": "yes|Surface and muscle layers", "col_2": "no|Skin surface only", "col_3": "mid|Deep tissue focus", "col_4": "no|Cuts tissue away"}),
        ("row", {"label": "Technology", "col_1": "yes|4 integrated modalities", "col_2": "no|Topical hydration only", "col_3": "mid|1 method per machine", "col_4": "no|Scalpel excision"}),
        ("row", {"label": "Pain & downtime", "col_1": "yes|Zero pain, zero downtime", "col_2": "yes|Painless, zero downtime", "col_3": "mid|Often painful, redness", "col_4": "no|6 to 8+ weeks recovery"}),
        ("row", {"label": "Scars & complications", "col_1": "yes|No scars or surgical risk", "col_2": "yes|No scars", "col_3": "mid|Risk of burns or marks", "col_4": "no|Permanent surgical scars"}),
        ("row", {"label": "Convenience", "col_1": "yes|15 min a day at home", "col_2": "yes|Daily home application", "col_3": "no|Appointments and travel", "col_4": "no|Hospital stay & leave"}),
        ("row", {"label": "Cost", "col_1": "yes|$109.95 one-time", "col_2": "mid|$17 to $84/mo recurring", "col_3": "no|$1,500 to $3,000/session", "col_4": "no|$8,000 to $16,500+ fees"}),
    ])
    S["techmap"] = section("solasculpt-techmap", {
        "heading": "The Technology Behind SolaSculpt",
        "text": "Four complementary modalities work together on skin texture, circulation, and tone in one 15-minute routine.",
        "image": IMG("m-device-tech.jpg"), "button_label": "CLAIM YOUR KIT"}, [
        ("item", {"icon": "light", "title": "Red Light Therapy", "text": "Reaches into the dermis to support natural collagen and skin elasticity, helping crepey folds look smoother over weeks of use."}),
        ("item", {"icon": "heat", "title": "Gentle Thermal Warmth", "text": "Warms stagnant tissue, boosts local surface blood flow, and relaxes tight muscles to keep every daily session comfortable."}),
        ("item", {"icon": "cup", "title": "Dynamic Vacuum Cupping", "text": "Rhythmic moving suction lifts tissue, encouraging healthy fluid movement and smoothing the appearance of dimpled areas."}),
        ("item", {"icon": "bolt", "title": "EMS & Microcurrent", "text": "Mild electrical impulses gently contract underlying muscles, delivering a toned, refreshed feeling beneath your skin."}),
    ])
    S["why"] = section("solasculpt-science", {
        "kicker": "THE SCIENCE OF MULTI-MODALITY", "heading": "Why It", "heading_2": "Really Works",
        "text": "SolaSculpt stacks four complementary actions that work together across surface, deeper tissue, and muscle base in one 15-minute daily home routine.",
        "image": IMG("why-callouts.jpg"), "lead": "The Four Technologies, Explained:", "button_label": "CLAIM YOUR KIT"}, [
        ("item", {"title": "Red Light, Collagen Support", "text": "Red light penetrates into the dermis where skin fibroblasts live. Over weeks of daily use, light exposure supports skin collagen and texture, helping crepey folds and the look of stretch marks appear softer, smoother, and more resilient."}),
        ("item", {"title": "Thermal Heat, Tissue Activation", "text": "Areas with loose skin or persistent fat deposits often have sluggish blood flow and feel cool to the touch. Soothing thermal warmth widens local vessels, inviting fresh circulation and nutrients into tired tissue while making each treatment comfortable."}),
        ("item", {"title": "Dynamic Cupping, Smoothing", "text": "Unlike stationary cups that leave dark circle bruises, moving suction creates continuous negative pressure. It gently lifts and manipulates the subcutaneous layer, softening the appearance of dimples and helping fluid drain for a smoother silhouette."}),
        ("item", {"title": "EMS Microcurrent, Muscle Tone", "text": "Electrical muscle stimulation sends mild microcurrent pulses into the muscle base beneath your skin. Gentle contractions help wake up inactive muscle tone around the lower abdomen, arms, and thighs, providing a firmer foundation beneath your skin."}),
    ])
    S["guarantee"] = section("solasculpt-guarantee", {
        "badge": IMG("badge-30.png"), "heading": "Try SolaSculpt at Home,", "heading_2": "Risk-Free for 30 Days",
        "p1": "We understand skepticism. You have likely tried firming lotions that did nothing or looked into clinic procedures that cost thousands. That is why we want you to test SolaSculpt in the comfort of your own home first.",
        "p2": "Use your device 15 minutes a day with the included conductive gel. Feel the soothing warmth, the active moving cupping, and the gentle microcurrent pulses working together on your arms, belly, thighs, or jawline.",
        "p3": "If you are not delighted with how your skin looks and feels after consistent daily use, send it back within 30 days of receiving it for a prompt refund. No stressful arguments, no hidden catches.",
        "button_label": "CLAIM YOUR 30-DAY TRIAL"})
    S["study"] = section("solasculpt-study", {"show": False}, [("stat", {"value": "", "label": ""}) for _ in range(3)] + [("doc", {"caption": ""}) for _ in range(2)])
    S["study"]["disabled"] = True
    S["plan"] = section("solasculpt-plan", {
        "before": IMG("slider-before.jpg"), "after": IMG("slider-after.jpg"), "badge": IMG("badge-30.png"),
        "kicker": "THE 30-DAY CONTOUR PLAN",
        "heading": "Give Your Skin 15 Minutes a Day, Backed by Our 30-Day Guarantee",
        "text": "Real change comes from consistency, not overnight promises. Glide SolaSculpt over target areas for 15 minutes a day. If you do not love how your skin looks and feels, return your kit within 30 days for a prompt refund.",
        "button_label": "START YOUR 30-DAY PLAN",
        "disclaimer": "Images illustrate areas of focus. Results vary by person and require daily consistency. This cosmetic device does not replace surgical or medical procedures."}, [
        ("stat", {"value": "30", "title": "Days to Try It at Home", "sub": "Full refund if you are not satisfied."}),
        ("stat", {"value": "15", "title": "Minutes of Daily Care", "sub": "Comfortable sessions while you unwind."}),
        ("stat", {"value": "4", "title": "Technologies in One Device", "sub": "Layered care across skin and muscle."}),
    ])
    S["checklist"] = section("solasculpt-checklist", {
        "kicker": "FEEL LIKE YOURSELF AGAIN", "heading": "Built for Real Life,", "heading_2": "So You Can...",
        "offer": "Complete kit on sale today for $109.95. Save $260 off original retail.",
        "button_label": "CLAIM YOUR KIT", "note": "Holiday batch available now while current supplies last."}, [
        ("item", {"text": t}) for t in [
            "Wear sleeveless tops and short sleeves without feeling the urge to keep your arms covered.",
            "Button your favorite jeans without worrying about soft skin folding over the waistband.",
            "Feel confident undressing in front of your partner without dimming the lights or hiding.",
            "Put on swimwear or shorts for summer vacations and pool days without second-guessing yourself.",
            "Enjoy the body you worked so hard to uncover after weight loss, baby, or years of changes."]])
    S["results"] = section("solasculpt-results", {
        "kicker": "TARGET TREATMENT ZONES", "heading": "Targeted Care,", "heading_2": "Area by Area",
        "disclaimer": "Images illustrate areas of focus. Results vary by person and require daily consistency. This cosmetic device does not replace surgical or medical procedures."}, [
        ("card", {"image": IMG("t-1.jpg"), "title": "Lower Belly & Waistline", "text": "15 minutes daily showing a smoother appearance along the lower pouch."}),
        ("card", {"image": IMG("t-3.jpg"), "title": "Underarm Crepey Texture", "text": "Smoother looking skin and firmer texture across the upper tricep zone."}),
        ("card", {"image": IMG("t-4.jpg"), "title": "Back of Thigh Dimpling", "text": "Dynamic cupping and warmth smoothing the appearance of cellulite."}),
        ("card", {"image": IMG("t-5.jpg"), "title": "Postpartum Tummy Area", "text": "Red light and cupping softening the look of postpartum stretch marks."}),
        ("card", {"image": IMG("ba-jaw.jpg"), "title": "Jawline and Under-Chin", "text": "Face Mode with small cup helping define contours along the jawline."}),
        ("card", {"image": IMG("ba-knees.jpg"), "title": "Above-the-Knee Crepiness", "text": "Gradual smoothing of crepey texture above knees with regular sessions."}),
    ])
    S["faq"] = section("solasculpt-faq", {
        "kicker": "COMMON QUESTIONS", "heading": "Got Questions?", "heading_2": "We Have Answers",
        "support": "Need help? Contact our friendly support team anytime.",
        "photo_1": IMG("s-faq-1.jpg"), "photo_2": IMG("s-man.jpg"), "photo_3": IMG("s-faq-2.jpg"), "photo_4": IMG("s-face.jpg")},
        [("question", {"question": q, "answer": f"<p>{E(a)}</p>"}) for q, a in FAQ])
    S["reviews"] = section("solasculpt-reviews", {
        "kicker": "COMMUNITY FEEDBACK", "heading": "Real Customer Reviews,", "heading_2": "Coming Soon", "rating_text": "",
        "empty_text": "Be among our first verified users to share your honest SolaSculpt journey."},
        [("review", {"name": "", "meta": "", "stars": 5, "text": ""}) for _ in range(6)])
    for k in ("techmap", "plan", "results"): S[k]["disabled"] = True
    order = ["buybox", "benefits", "tech", "how", "compare", "why", "guarantee", "checklist", "faq", "reviews", "techmap", "plan", "results", "study"]
    return {"layout": "solasculpt", "sections": S, "order": order}


if __name__ == '__main__':
    for name, handle in (("index.json", "solasculpt-4-in-1-body-system"), ("product.solasculpt.json", "")):
        json.dump(page(handle), open(os.path.join(OUT, name), 'w'), indent=1, ensure_ascii=False)
        print('wrote', name)
