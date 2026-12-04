"""COM473V2 edit decision list: which scene plays on which lyric. Lyrics = the strategist's script, word for word (user, 2026-12-02: "follow the script completely").
Each anchor is (first words of the lyric where the shot starts, source[, options]).
  ("v", clip id, in-point s, usable s)  a generated clip (gen/V_<id>.mp4); if the lyric runs longer the first/last frame is held
  ("s", keyframe id)                    a still with a slow push-in and a beat bob (pose swaps = two stills in a row)
  ("card", n)                           Step n title card
options: dt (shift the cut, s), callout (small top text, numbered-feature style), offer (large top text), colour (keep colour), nocap (no caption), zoom, fy, pre."""

HOOK_TAKE = {"H1": ("h1", 0), "H2": ("h2", 0), "H3": ("h33", 1)}   # v3: H3 re-sung, "podiatrists" respelled phonetically for the song tool       # song/<name>_<take>.mp3 (same voice persona as the body)
BODY_TAKE = ("body3a", 1)                 # v3: body re-sung with "podiatrist" respelled; no 8 s instrumental break in this take
BODY_IN, BODY_OUT = 5.60, 198.6       # "Step one!" starts at 6.14 s; last word ends 195.3 s
CARD_MAX = 1.4                        # a step card is the only static frame besides the end card
SHOE_CAP = 1640                       # caption baseline for shoe close-ups whose shoe sits in the upper half (never over the shoe)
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
# v3 (Loom review 2026-12-03): every shot is a clip of the action in its line; no held frames; no top labels; H3's repeat in the bin scene removed.
HOOK = {
 "H1": [("If you are a nurse", ("v", "h1a", 0.0, 7.8)),                      # Clara hobbles down the corridor clutching her heel
        ("with heels on fire", ("v", "h1c", 0.0, 7.8)),                      # insert: the burning heels
        ("why did nurses in", ("v", "h1b", 0.0, 7.8)),                       # the 1960s nurse strides
        ("walk for miles", ("v", "h1d", 0.0, 7.8)),                          # insert: her sturdy lace-ups
        ("without that squishy shoe", ("v", "h1b", 4.0, 3.8), {"z": 1.4, "fy": 0.25})] + HX,
 "H2": [("Attention nurses!", ("v", "h2c", 0.0, 7.8)),
        ("Why do your squishy", ("v", "h2d", 0.0, 7.8)),
        ("feel like a cloud", ("v", "h2a", 0.0, 7.8)),
        ("but by two in", ("v", "h2b", 0.0, 7.8)),
        ("your heels hit rock bottom", ("v", "h2e", 0.0, 7.8))] + HX,
 "H3": [("Podiatrists agree:", ("v", "h3a", 0.0, 3.9)),
        ("your heavy nursing shift", ("v", "h3c", 0.0, 7.8)),
        ("was never meant for", ("v", "h3d", 0.0, 7.8)),
        ("Here is why nurses", ("v", "h3b", 0.0, 7.8)),                       # one continuous take of the nurses binning foam sneakers
        ("for doctor-recommended comfort", ("v", "b10a2", 4.6, 3.2), {"cap_y": 1560})] + HX,   # the doctors' thumbs-up with our shoe
}
BODY = [
 ("Step one!", ("card", 1)),
 ("Back in the 1970s", ("v", "b1a", 0.0, 7.8)),                              # joggers bounce down a 1970s street
 ("The jogging boom arrived", ("v", "b1d", 0.0, 7.8)),                       # close: their thick foam soles
 ("were suddenly under every", ("v", "b1c", 0.0, 7.8)),                      # foam sneakers marching coast to coast
 ("Foam soles were cheap", ("v", "b1b2", 0.0, 7.8)),                         # factory stamps out foam soles
 ("so within 20 years", ("v", "b2a", 0.0, 7.8)),                             # working women, all in foam sneakers
 ("But a 12-hour hospital", ("v", "b2b", 0.0, 7.8)),                         # Clara wobbles, the clock spins
 ("Step two!", ("card", 2)),
 ("Back in the 60s", ("v", "b3a", 0.0, 5.2)),                                # the 1960s nurse taps her sturdy shoe on the scale
 ("They were stiff and", ("v", "b3c", 1.0, 6.8), {"cap_y": 1640}),       # close: knuckles knock on the solid shoe
 ("When the shoe giants", ("v", "b3b2", 0.0, 7.8)),                          # tycoons mould foam shoe soles
 ("not if it holds", ("v", "b3d", 0.0, 7.8)),                                # Clara at hour ten on flattened foam
 ("Step three!", ("card", 3)),
 ("Here is why soft", ("v", "b4a", 0.0, 7.8)),                               # Dr. Ray and the foot diagram
 ("Soft foam acts like", ("v", "b4d", 0.0, 7.8)),       # the foot sinks into a mattress-like sole
 ("It feels plush in", ("v", "b4c", 0.0, 7.8)),                              # Clara in the shoe shop
 ("But your body weight", ("v", "b4b2", 0.0, 6.5)),     # the thumb presses the foam sole down
 ("By hour four", ("v", "b5d", 0.0, 5.0)),              # the sole completely flat, like cardboard
 ("Your arch caves in", ("v", "b5a", 0.0, 2.5)),                             # the arch collapses inside the flat shoe
 ("your heel slams the", ("v", "b5f", 5.3, 2.5), {"cap_y": 1420}),       # the heel takes every step
 ("and your plantar fascia", ("v", "b5b2", 0.0, 7.8)),                       # bells and sparks along the sole of the foot
 ("But here is the good", ("v", "b6n", 0.0, 7.8)),
 ("Podiatrists recommend firm", ("v", "b6a", 0.0, 7.8)),                     # Dr. Ray presents our shoe
 ("that never packs down", ("v", "b6d", 0.0, 7.8), {"cap_y": 1500}),     # close-up of our shoe on the pedestal
 ("ComfortWear's built-in arch", ("v", "b6b2", 0.0, 7.8), {"cap_y": SHOE_CAP}),   # the arch holds under the thumb
 ("while the cushioned rocker", ("v", "b6c", 0.0, 4.8), {"cap_y": 860}),                     # close: the rocker sole rolls
 ("takes the shock off", ("v", "b6e", 0.0, 7.8)),                            # Clara walks light, knees and back
 ("No more flattened foam", ("v", "b7a", 0.0, 7.8)),
 ("Support that holds its", ("v", "b7b2", 0.0, 7.8), {"cap_y": 1620}),   # close: our shoes dancing
 ("Glide through hour twelve", ("v", "b7c", 0.0, 6.4)),
 ("ComfortWear gives your feet", ("v", "b7e", 0.0, 7.8)),                   # the kick line in our shoes
 ("Step four!", ("card", 4)),
 ("Now look at the", ("v", "b8m", 0.0, 7.8)),                                # close: pointed sneakers tumble out of the locker
 ("running sneakers in your", ("v", "b8l", 2.0, 5.8)),                       # Clara looks at the heap
 ("They taper to a", ("v", "b8a2", 0.0, 7.8)),                               # the pointed shoe as a vice on five toes
 ("And after hours on", ("v", "b8b", 0.0, 7.8)),                             # the foot swells, the thermometer climbs
 ("ComfortWear gives you a", ("v", "b9c", 0.0, 7.8), {"cap_y": SHOE_CAP}),   # top view of the wide toe box
 ("so all five toes", ("v", "b9a2", 0.0, 7.8), {"cap_y": 1700}),         # five toes spread out
 ("It stretches gently as", ("v", "b9d", 0.7, 4.3), {"cap_y": 1420}),    # the knit expands with the foot
 ("with slip-resistant grip", ("v", "b9e", 0.0, 7.8), {"cap_y": 1560}),                       # Clara walks through the puddle
 ("and no laces to", ("v", "b9f", 0.0, 7.8)),                                # she pulls the tab
 ("Step five!", ("card", 5)),
 ("ComfortWear is doctor and", ("v", "b10a2", 0.0, 7.8), {"cap_y": 1560}),
 ("designed specifically for women", ("v", "b10c", 0.0, 7.8)),
 ("Nine stylish colorways to", ("v", "b10b2", 0.0, 7.8), {"colour": True}),
 ("Right now, get 60%", ("v", "b11a2", 0.0, 7.8)),                           # the 60% OFF gift tag
 ("for our holiday sale", ("v", "b11c2", 0.0, 7.8)),                         # the calendar: DEC 31
 ("Backed by a full", ("v", "b11d", 0.0, 7.8), {"cap_y": 1580}),                              # the guarantee certificate
 ("and HSA or FSA", ("v", "b11e", 0.0, 7.8), {"cap_y": 1740}),                                # the benefits card
 ("Click the link below", ("v", "b12a", 0.0, 7.8)),
 ("and give your feet", ("v", "b12b", 0.0, 7.8), {"cap_y": 1560}),       # close: our shoes on her feet
 ("all twelve hours!", ("s", "K_end"), {"colour": True, "zoom": (1.0, 1.04), "dt": 0.9, "nocap": True,
                                       "offer": r"60% OFF SITEWIDE\N+ FREE SHIPPING\N{\fs58}Holiday Sale through Dec 31{\r}\N{\fs46}30-Day Money-Back Guarantee  |  HSA/FSA Eligible"}),
]
PAINT = {}
