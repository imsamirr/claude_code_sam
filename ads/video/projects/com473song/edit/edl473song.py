"""COM473S edit decision list: which scene plays on which lyric. Lyrics = the strategist's script, word for word (user, 2026-12-02: "follow the script completely").
Each anchor is (first words of the lyric where the shot starts, source[, options]).
  ("v", clip id, in-point s, usable s)  a generated clip (gen/V_<id>.mp4); if the lyric runs longer the first/last frame is held
  ("s", keyframe id)                    a still with a slow push-in and a beat bob (pose swaps = two stills in a row)
  ("card", n)                           Step n title card
options: dt (shift the cut, s), callout (small top text, numbered-feature style), offer (large top text), colour (keep colour), nocap (no caption), zoom, fy, pre."""

HOOK_TAKE = {"H1": ("h1", 0), "H2": ("h2", 0), "H3": ("h3", 1)}       # song/<name>_<take>.mp3 (same voice persona as the body)
BODY_TAKE = ("body", 1)
BODY_IN, BODY_OUT = 5.55, 225.6       # body take: "Step one!" starts at 6.10 s; last word ends 222.6 s
HOOK_LEAD, HOOK_TAIL = 0.30, 0.50     # audio kept before the first / after the last sung word of the hook
CUT_LEAD = 0.10                       # picture cuts this long before the word
FADE_OUT = 1.6
CAP_SIZE, CAP_Y = 84, 1330            # captions: white, black outline (reference look), house size, y of the text baseline block
LABEL_SIZE, LABEL_Y = 54, 150         # hook label: 2 small lines at the top, 0-3 s only
OFFER_SIZE, OFFER_Y = 92, 230

HOOK_TEXT = {
 "H1": "If you are a nurse on a 12-hour shift with heels on fire by noon, why did nurses in the 1960s walk for miles without that squishy shoe? Explained like you are five!",
 "H2": "Attention nurses! Why do your squishy running sneakers feel like a cloud at seven in the morning, but by two in the afternoon your heels hit rock bottom? Explained like you are five!",
 "H3": "Podiatrists agree: your heavy nursing shift was never meant for track shoes! Here is why nurses across the country are ditching soft foam for doctor-recommended comfort. Explained like you are five!",
}
LABEL = {  # the brief's in-scene headlines
 "H1": r"WHY 1960s NURSES\NDID NOT WEAR FOAM",
 "H2": r"WHY SQUISHY FOAM\NFAILS BY 2 PM",
 "H3": r"TRACK FOAM IS RUINING\NNURSE FEET",
}
BODY_TEXT = (
 "Step one! Back in the 1970s, American shoes changed fast! The jogging boom arrived, and running-style foam soles were suddenly under every foot from coast to coast. "
 "Foam soles were cheap to mold and soft to the touch, so within 20 years, almost every working woman wore them. But a 12-hour hospital shift is not a 20-minute jog! "
 "Step two! Back in the 60s, work shoes had real structure. They were stiff and clunky, but they never turned to mush. "
 "When the shoe giants switched to foam, they asked if it was cheaper, not if it holds up through hour ten! "
 "Step three! Here is why soft foam fails on hospital tile. Soft foam acts like a mattress. It feels plush in the store because you feel nothing. "
 "But your body weight presses down hour after hour! By hour four, that soft foam flattens out completely. Your arch caves in, your heel slams the hard floor, and your plantar fascia takes every single jolt! "
 "But here is the good news! Podiatrists recommend firm anatomical arch support that never packs down. ComfortWear's built-in arch holds its shape all shift long, "
 "while the cushioned rocker sole takes the shock off your knees and back! "
 "No more flattened foam, no more burning heel! Support that holds its shape is the real deal! Glide through hour twelve like you just began, ComfortWear gives your feet a brand-new plan! "
 "Step four! Now look at the running sneakers in your locker. They taper to a sharp, narrow point, squeezing your toes together. And after hours on your feet, what happens? Your feet swell up! "
 "ComfortWear gives you a wide stretch-knit toe box, so all five toes spread out with room to breathe! It stretches gently as your feet swell, with slip-resistant grip and no laces to tie, just pull the tab! "
 "Step five! ComfortWear is doctor and podiatrist-recommended, designed specifically for women on their feet all day. Nine stylish colorways to match your favorite scrubs! "
 "Right now, get 60% off sitewide plus free shipping for our holiday sale running through December 31st! Backed by a full 30-day money-back guarantee, and HSA or FSA eligible! "
 "Click the link below right now, choose your favorite color, and give your feet the support that lasts all twelve hours!"
)

HX = [("Explained like you", ("v", "hx", 0.0, 7.8))]
HOOK = {
 "H1": [("If you are a nurse", ("v", "h1a", 0.0, 4.0)),
        ("with heels on fire", ("v", "h1a", 4.6, 3.2)),
        ("why did nurses in", ("s", "K_h1b", ), {"zoom": (1.0, 1.07)}),
        ("without that squishy shoe", ("s", "K_h1b"), {"zoom": (1.12, 1.18), "fy": 0.62})] + HX,
 "H2": [("Attention nurses!", ("s", "K_h2c"), {"zoom": (1.0, 1.06)}),
        ("Why do your squishy", ("s", "K_h2a"), {"zoom": (1.0, 1.05)}),
        ("feel like a cloud", ("s", "K_h2a"), {"zoom": (1.3, 1.4), "fy": 0.85}),
        ("but by two in", ("s", "K_h2b"), {"zoom": (1.04, 1.0)}),
        ("your heels hit rock bottom", ("s", "K_h2b"), {"zoom": (1.14, 1.2), "fy": 0.7})] + HX,
 "H3": [("Podiatrists agree:", ("v", "h3a", 0.0, 3.9)),
        ("was never meant for", ("v", "h3a", 4.0, 3.8)),
        ("Here is why nurses", ("s", "K_h3b"), {"zoom": (1.0, 1.06)}),
        ("for doctor-recommended comfort", ("s", "K_h3b"), {"zoom": (1.12, 1.17), "fy": 0.55})] + HX,
}
BODY = [
 ("Step one!", ("card", 1)),
 ("Back in the 1970s", ("v", "b1a", 0.0, 3.9)),
 ("The jogging boom arrived", ("v", "b1a", 4.0, 3.8)),
 ("were suddenly under every", ("s", "K_b1c"), {"zoom": (1.0, 1.08)}),
 ("Foam soles were cheap", ("v", "b1b", 0.0, 4.8)),
 ("so within 20 years", ("s", "K_b2a"), {"zoom": (1.0, 1.06)}),
 ("But a 12-hour hospital", ("v", "b2b", 0.0, 3.9)),
 ("is not a 20-minute", ("v", "b2b", 4.0, 3.8)),
 ("Step two!", ("card", 2)),
 ("Back in the 60s", ("v", "b3a", 0.0, 4.6)),
 ("They were stiff and", ("v", "b3a", 5.9, 2.0), {"slow": 1.7}),
 ("When the shoe giants", ("v", "b3b", 0.0, 3.6)),
 ("not if it holds", ("v", "b3b", 3.6, 4.2)),
 ("Step three!", ("card", 3)),
 ("Here is why soft", ("v", "b4a", 0.0, 4.2)),
 ("Soft foam acts like", ("v", "b4a", 4.4, 3.4)),
 ("It feels plush in", ("s", "K_b4c"), {"zoom": (1.0, 1.07)}),
 ("But your body weight", ("v", "b4b", 0.0, 2.7), {"slow": 1.5}),
 ("By hour four", ("s", "K_b5a"), {"zoom": (1.0, 1.05)}),
 ("Your arch caves in", ("s", "K_b5a"), {"zoom": (1.16, 1.22), "fy": 0.72}),
 ("your heel slams the", ("s", "K_b5c"), {"zoom": (1.0, 1.1), "fy": 0.6}),
 ("and your plantar fascia", ("v", "b5b", 0.0, 4.8), {"slow": 1.35}),
 ("But here is the good", ("s", "K_b6n"), {"zoom": (1.0, 1.08)}),
 ("Podiatrists recommend firm", ("v", "b6a", 0.0, 3.9)),
 ("that never packs down", ("v", "b6a", 4.0, 3.8)),
 ("ComfortWear's built-in arch", ("v", "b6b", 0.0, 4.8), {"callout": r"ARCH SUPPORT\NTHAT HOLDS ITS SHAPE"}),
 ("while the cushioned rocker", ("v", "b6c", 0.0, 4.8)),
 ("No more flattened foam", ("v", "b7a", 0.0, 3.9)),
 ("Support that holds its", ("v", "b7b", 0.0, 4.8)),
 ("Glide through hour twelve", ("s", "K_b7c"), {"zoom": (1.0, 1.08)}),
 ("ComfortWear gives your feet", ("v", "b7a", 4.0, 3.8)),
 ("Step four!", ("card", 4)),
 ("Now look at the", ("v", "b7d", 0.0, 4.8), {"dt": -8.0, "slow": 1.25}),
 ("Now look at the", ("v", "b8l", 0.0, 7.8), {"dt": -2.2, "pre": 0.1}),
 ("They taper to a", ("v", "b8a", 0.0, 4.8)),
 ("And after hours on", ("s", "K_b8b"), {"zoom": (1.0, 1.06)}),
 ("Your feet swell up", ("s", "K_b8b"), {"zoom": (1.15, 1.22), "fy": 0.35}),
 ("ComfortWear gives you a", ("s", "K_b9a"), {"callout": r"WIDE TOE-BOX\N& NON-SLIP GRIP", "zoom": (1.0, 1.06)}),
 ("so all five toes", ("v", "b9a", 0.0, 4.8), {"callout": r"WIDE TOE-BOX\N& NON-SLIP GRIP", "slow": 1.2, "pre": 0.0}),
 ("It stretches gently as", ("s", "K_b9a"), {"zoom": (1.1, 1.18), "fy": 0.75}),
 ("with slip-resistant grip", ("v", "b9b", 0.0, 2.6), {"callout": r"WIDE TOE-BOX\N& NON-SLIP GRIP", "slow": 1.4}),
 ("and no laces to", ("v", "b9b", 2.6, 2.3), {"callout": r"WIDE TOE-BOX\N& NON-SLIP GRIP", "slow": 1.5}),
 ("Step five!", ("card", 5)),
 ("ComfortWear is doctor and", ("s", "K_b10a"), {"zoom": (1.0, 1.07)}),
 ("designed specifically for women", ("s", "K_b10c"), {"zoom": (1.0, 1.07)}),
 ("Nine stylish colorways to", ("s", "K_b10b"), {"colour": True, "zoom": (1.0, 1.08), "fy": 0.4}),
 ("Right now, get 60%", ("s", "K_b11a"), {"zoom": (1.0, 1.06), "fy": 0.2}),
 ("for our holiday sale", ("s", "K_b11c"), {"zoom": (1.0, 1.05)}),
 ("through December 31st", ("s", "K_b11c"), {"zoom": (1.5, 1.62), "fy": 0.16, "fx": 0.05}),
 ("Backed by a full", ("s", "K_b11b"), {"zoom": (1.25, 1.3), "fy": 1.0}),
 ("and HSA or FSA", ("s", "K_b11b"), {"zoom": (1.42, 1.5), "fy": 0.9, "fx": 0.75}),
 ("Click the link below", ("v", "b12a", 0.0, 3.9)),
 ("and give your feet", ("v", "b12a", 4.0, 3.8)),
 ("all twelve hours!", ("s", "K_end"), {"colour": True, "zoom": (1.0, 1.04), "dt": 0.9, "nocap": True,
                                       "offer": r"60% OFF SITEWIDE\N+ FREE SHIPPING\N{\fs58}Holiday Sale through Dec 31{\r}\N{\fs46}30-Day Money-Back Guarantee  |  HSA/FSA Eligible"}),
]
# in-scene words painted onto stills (x, y on a 1000-wide frame; text; size; rotation; colour)
INK = (25, 25, 25, 255)
PAINT = {
 "K_b11a": [(570, 392, "60% OFF", 128, 3, INK), (575, 500, "+ FREE SHIPPING", 50, 3, INK)],
 "K_b11b": [(312, 1140, "30-DAY\nMONEY-BACK\nGUARANTEE", 33, 0, INK), (684, 1206, "HSA / FSA\nELIGIBLE", 30, 12, INK)],
 "K_b11c": [(232, 440, "DEC", 62, 4, INK), (236, 520, "31", 100, 4, INK)],
}
