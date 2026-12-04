"""COM429 v3 "If you want to avoid assisted living" (v2 rebuilt after review round 1, 2026-11-30; v3 = six notes left on v2
after approval, 2026-12-02: bunions on the bunion line, a woman struggling to tie her shoes, the Hoka logo up close, an orthotic
going into a shoe, an animated insole insert, the knit giving around a bunion; plus the same fault fixed elsewhere, see
edit/remarks_v3.md). Voiceover, copy, captions and supers are unchanged.
Review notes: hook scene like the reference (woman in a wheelchair pushed down a care-home corridor), no top text that
repeats the subtitle, no animation scenes, UGC first, no scene used twice, slower cuts (MIN_SHOT 1.5 s in engine4.py).
Footage: owned ComfortWear library (../sciatica_v1/assets: 103 senior b-roll clips), TikTok UGC (licence before launch),
a few photoreal generated scenes where no real footage exists (gen/ai, gen2). No AI presenter, no text cards.
Top text: ONLY the four competitor names and the five numbered features. Offer once, on the end card.
Each tuple: (anchor = first words of the VO phrase the shot starts on, source, in-point, extra)."""
import json, re, importlib.util
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent
MUSIC_DB = -99.0                 # voice only, like the reference
SUPER_MAX = 3.6
norm = lambda x: re.sub(r"[^a-z0-9']", "", x.lower())
WORDS = {}
for take in ("H1", "H2", "H3", "bodyA", "bodyB"):
    for sec, ws in json.load(open(E / "vo3" / f"{take}_final.json"))["sections"].items(): WORDS[sec] = ws

A = "assets/"
S = A + "misc/Seniors/Broll "; SN = A + "misc/Seniors/"; PP = A + "lib/06_Pain Points/"; OT = A + "misc/Others/Broll "
N1, N2 = A + "lib/NEW CLIPS 01/", A + "lib/NEW CLIPS 02/"
L1, L2, L3, L4, L5, L7, L9 = (A + "lib/" + d + "/" for d in ("01_Cushion and Arch Support", "02_Wide Toe Box", "03_Adaptive Stretch Fabric",
                                                              "04_Slip-resistant", "05_Slip On", "07_Montage", "09_Lifestyle"))
JESSE = A + "misc/Dr. Jesse BROLL/Examinating the women in the desk .px.mp4"
AI = lambda k: f"gen/ai/{k}.mp4"
TT = "tiktok/"; C369 = "../com369/tiktok/"; H58 = "../com458/tiktok/hoka/"
NORMA = TT + "sr_chair/jessandnorma_7259495504218770714.mp4"
LR = TT + "skechers/lr_podiatry_7499918196691012886.mp4"
NB = TT + "newbalance/paulthepodiatrist_7701355007144152342.mp4"
NBCROP = {"crop": (0.2, 0.43, 0.6, 0.57)}                       # creator's blue label sits above this window
G3 = lambda k: f"gen3/{k}.mp4"                                    # owned mechanism animations set in 9:16 (edit/make_inserts.py)
V3 = TT + "v3/"                                                  # creator clips sourced for v3 (edit/sourcing_v3.json)
PF = A + "misc/Plantar Fasciitis/"
HOOK = "gen2/V_hook.mp4"                                         # reference-style open: woman in a wheelchair pushed down a care-home corridor

# Skechers logo seeds measured for COM369 on the same clip and in-points (blur ONLY the logo)
_sp = importlib.util.spec_from_file_location("edl369", P.parent / "com369" / "edit" / "edl369.py"); _m = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
LOGO = {"SKX_LIFT": _m.LOGO["SKX_LIFT"], "SKX_PRESS": _m.LOGO["SKX_PRESS"]}   # COM369 v4 renamed its keys (same seeds: v3 P5_01, P5_05)

# creator and library clips for notes 1-4 (edit/sourcing_v3.json); "exact" = the in-point is checked by eye, the take is short
BUNION_SRC, BUNION_IN, BUNION_EX = V3 + "callashoes_7498771803632979233.mp4", 5.45, {"exact": True}
TIE_SRC, TIE_IN, TIE_EX = S + "senior having a hard time putting on non-CW shoes and walked in pain after .px.mp4", 9.2, {}   # she bends down to her laces (P1 uses 3.0 and 16.0 of this take)
HOKA_SRC, HOKA_IN, HOKA_EX = H58 + "runningshoesworld_7483517265959390487.mp4", 18.05, {"exact": True, "speed": 0.76}      # HOKA wordmark, 2.0 s take slowed to cover the line
HOKA2 = (V3 + "roadrunnersports_7449056020321783086.mp4", 11.6, {"exact": True})
ORTH_SRC, ORTH_IN, ORTH_EX = V3 + "podiatristelliott_7403400581508861192.mp4", 48.3, {"exact": True}                      # hands only
ANIM = {"z": 1.0, "keep_text": True}                             # no push-in on the animation inserts
SHOTS = {
 "H1": [(0, HOOK, 0.3, {"keep": True, "z": 1.0}),
        ("get rid of", S + "Throwing Away BadShoes.mov", 1.0, {}),
        ("So many women", S + "senior in pain while sitting in a chair.mov", 1.0, {}),
        ("do not lose", S + "senior walking in pain.mov", 2.0, {}),
        ("They lose it", S + "senior with foot pain.mov", 1.0, {}),
        ("that stopped them", S + "senior in pain going outside of the house.mov", 3.0, {})],
 "H2": [(0, HOOK, 0.3, {"keep": True, "z": 1.0}),
        ("when they first", S + "senior in pain while sitting in a couch.mov", 2.0, {}),
        ("so many will", N1 + "Nurse talking to patient.MOV", 2.0, {}),
        ("It started the", S + "senior just woke up and in pain.mov", 2.0, {}),
        ("the heel pain", S + "senior massaging foot.mov", 1.0, {}),
        ("they stopped walking", AI("SCENE_08"), 0.5, {})],
 "H3": [(0, HOOK, 0.3, {"keep": True, "z": 1.0}),
        ("get rid of", S + "senior throwing non-CW shoes in the trashbin.mov", 2.0, {}),
        ("Every year, countless", AI("SCENE_23"), 0.5, {}),
        ("are told they", N1 + "Nurse talking to patient.MOV", 2.0, {}),
        ("not because of", S + "senior walking in pain.mov", 2.0, {}),
        ("but because crippling", S + "senior with foot pain.mov", 1.0, {}),
        ("trapped them in", S + "senior in pain while sitting in a chair.mov", 1.0, {})],
 "P1": [(0, NORMA, 92.0, {}),
        ("did not lose", TT + "sr_walk/grandma_droniak_7522902025273675022.mp4", 5.0, {"crop": (0.16, 0.32, 0.68, 0.68)}),
        ("They lost it", S + "in pain and massaging foot.MOV", 3.0, {}),
        ("it trapped them", AI("SCENE_03"), 0.5, {}),
        ("until they could", TT + "sr_walk/lasondrahobson1_7555713227015965982.mp4", 0.5, {}),
        ("Your shoes are", SN + "broll pointing to a non-CW shoes w_ a no gesture.mov", 1.0, {}),
        ("Not the stairs.", S + "going upstairs slowly.mov", 3.0, {}),
        ("The shoes you", S + "senior having a hard time putting on non-CW shoes and walked in pain after .px.mp4", 3.0, {}),
        ("thinking they are", S + "senior having a hard time putting on non-CW shoes and walked in pain after .px.mp4", 16.0, {}),
        ("When plantar fasciitis,", PP + "Pain point_Pointing foot.mov", 3.0, {}),
        ("and swollen feet", PP + "Larissa_Mom_Standing showing heels 02.MOV", 2.0, {}),
        ("feel like driving", S + "hammering the foot gesture .MOV", 0.2, {}),
        ("what happens? You", S + "senior walking in pain w_ a non-CW shoes on.px.mp4", 4.0, {}),
        ("You stop going", S + "senior walking in pain outside.mov", 0.5, {}),
        ("You stop visiting", S + "senior in pain after putting on a non-CW shoes.mov", 8.0, {}),
        ("You sit on", PP + "Senior_Foot pain 01.px.mp4", 3.0, {}),
        ("And within six", S + "massaging leg frontview.mov", 0.3, {}),
        ("and suddenly you", AI("SCENE_05"), 0.4, {}),
        ("Let me show", S + 'senior giving "no" gesture to a non-CW shoes.mov', 2.0, {}),
        ("and why they", S + "senior tried putting on non-CW shoes then throwing it.mov", 2.0, {})],
 "P2": [(0, LR, 11.2, {"super": ("#1 SKECHERS",), "logo": "SKX_LIFT"}),
        ("These cost around", S + "senior counting money.mov", 1.0, {}),
        ("In the store,", TT + "sr_feet/themarshmallowco_7285620302334168328.mp4", 5.5, {"crop": (0.15, 0.2, 0.7, 0.7)}),
        ("But memory foam", LR, 42.0, {"logo": "SKX_PRESS"}),
        ("no real structural", TT + "trash/runnersworldmag_7434527808124243231.mp4", 31.4, {}),
        ("The moment your", C369 + "comp_pron/runnersworldmag_7379233433735679278.mp4", 24.5, {}),
        ("it compresses flat", "../com369/gen/V_insole_cmp.mp4", 0.3, {"z": 1.12, "fy": 1.0}),
        ("By lunch, that", "../com369/gen/V_insole_pinch.mp4", 0.3, {"z": 1.12, "fy": 1.0}),
        ("You are basically", S + "WalkingPain.mov", 2.0, {}),
        ("without the firm", C369 + "comp_pron/scarletto504_7547658466374995255.mp4", 0.0, {}),
        ("placing painful strain", PP + "Female_Foot pain 02.MOV", 0.3, {}),
        ("and by 2", AI("SCENE_04"), 0.5, {})],
 "P3": [(0, C369 + "comp_nb/minahuynhartis_7382291783213944106.mp4", 2.2, {"super": ("#2 NEW BALANCE",)}),
        ("These are the", NB, 31.0, NBCROP),
        ("your doctor probably", JESSE, 3.0, {}),
        ("Look at this", "../com458/tiktok/toebox/barefootshoeguide_7515486466978434350.mp4", 10.5, {}),
        ("It squeezes your", PP + "Pain point_Putting rubberband on toes.px.mp4", 6.0, {}),
        ("rubs directly against", BUNION_SRC, BUNION_IN, BUNION_EX),                       # note 1: a real bunion on the bunion line
        ("and pinches your", A + "lib/12_Animations/Bunion Animation.mp4", 3.4, ANIM),   # owned animation: the toe box squeezing the bunion
        ("And do not", C369 + "comp_nb/minahuynhartis_7382291783213944106.mp4", 14.0, {}),
        ("If you have", AI("SCENE_11"), 0.5, {}),
        ("bending over to", TIE_SRC, TIE_IN, TIE_EX),                                      # note 2: she struggles to reach her laces
        ("is an absolute", TT + "sr_walk/thejockandbelleshow_7426176247534849323.mp4", 100.5, {})],
 "P4": [(0, HOKA_SRC, HOKA_IN, {"super": ("#3 HOKA",), **HOKA_EX}),                           # note 3: the Hoka logo up close
        ("shoes like Hoka", *HOKA2),
        ("These break my", H58 + "psaprockyxoxo11_7518821487051148574.mp4", 19.5, {}),
        ("These shoes are", TT + "sr_walk/franziskaschoebel_6913557322463776002.mp4", 2.6, {}),
        ("That sole is", H58 + "krista_detulio_7259436047388445995.mp4", 19.3, {}),
        ("of unstable, squishy", H58 + "caroline_so_fine_7490322266648268078.mp4", 16.0, {}),
        ("When you are", H58 + "shoptoday_7591977597106490638.mp4", 43.3, {}),
        ("is like trying", C369 + "comp_hoka/flamingo_foot_7203553343057448238.mp4", 23.0, {"crop": (0.2, 0.45, 0.55, 0.55)}),   # hands and shoe only: a real, named podiatrist stays faceless
        ("Your ankles roll,", SN + "Senior massaging knees.mov", 0.2, {}),   # v2 planned two shots under 1.5 s here, so both were dropped and the hands-on-shoe shot ran through the line
        ("and you have", S + "senior w_ backpain after getting up from the couch.mov", 1.0, {}),
        ("You are paying", N2 + "Senior_Unhappy with old shoe 01.mov", 3.0, {}),
        ("you are walking", "../com459/tiktok/hoka/raechelmariephoto_7339875170321976606.mp4", 40.0, {})],
 "P5": [(0, ORTH_SRC, ORTH_IN, {"super": ("#4 CUSTOM", "ORTHOTICS"), **ORTH_EX}),            # note 4: a custom orthotic going into a shoe
        ("Your podiatrist charged", AI("SCENE_12"), 0.5, {}),
        ("for a piece", S + "senior counting coins.mov", 1.0, {}),
        ("You tried them", A + "misc/Nurses/Broll nurse dismayed taking off the insole of a non-CW shoes. .MOV", 3.6, {}),   # v2 showed a woman in a plaid shirt; now an insert coming back out of a shoe
        ("They made your", S + "senior tried putting on non-CW shoes but ended throwing it.mov", 0.3, {}),
        ("bruised your arches,", S + "senior closeup view of the foot.mov", 1.0, {}),
        ("and now they", A + "misc/BROLL showing expensive runners in the closet going unused.MOV", 0.2, {}),   # owned closet shot (v2's generated closet clip was not kept)
        ("while your feet", S + "senior doing just woke up gesture.mov", 1.0, {}),
        ("Stop taking shoe", TT + "sr_feet/janedoesdsgn_7346959786941975840.mp4", 4.5, {}),
        ("that have never", S + "senior with back pain.mov", 1.0, {}),
        ("with plantar fasciitis.", S + "senior showing foot on top of massage ball.mov", 1.0, {}),
        ("Your mobility did", AI("SCENE_29"), 0.5, {}),
        ("Your mobility left", S + "hammering non-CW shoes.MOV", 1.0, {})],
 "P6": [(0, S + "senior showing 360 view of the CW shoes.px.mp4", 2.0, {}),
        ("It was specifically", S + "senior happily showing CW shoes.mov", 1.0, {}),
        ("for plantar fasciitis,", OT + "close up view of CW shoes.MOV", 1.0, {}),
        ("Podiatrists and doctors", A + "misc/Dr. Jesse BROLL/Just smiling to the camera 2.px.mp4", 1.0, {}),
        ("because it combines", L7 + "OSCS_Montage 06.MOV", 2.0, {}),
        # note 5: animated insole insert (owned 3D animations, every shot moving), the real insole between them
        ("First: the Anatomical", G3("INS_cradle"), 0.1, {"super": ("1. ANATOMICAL", "ARCH INSOLE"), **ANIM}),
        ("Instead of letting", G3("INS_collapse"), 1.3, ANIM),
        ("this supportive orthotic", S + "senior twisting insole.mov", 0.5, {}),
        ("cradles your arch", G3("INS_arch"), 1.3, ANIM),
        ("taking painful tension", G3("INS_fascia"), 4.2, ANIM),
        ("Second: the High-Rebound", OT + "close POV of shoe heel to toe .MOV", 2.4, {"super": ("2. CUSHIONING", "ROCKER MIDSOLE")}),   # v2 showed the insole on the midsole line
        ("Memory foam flattens", N2 + "OSCS_Comparison 01.px.mp4", 2.0, {}),
        ("This shock-absorbing cushion", L1 + "OSCS_Nurse_Arch Support 02.mov", 2.0, {}),
        ("And notice this", OT + "showing arch on shoe heel to toe .MOV", 1.0, {}),
        ("As you take", S + "top view of the shoes while walking.mov", 2.0, {}),
        ("It shields your", S + "senior walking outside with close up on CW shoes.mov", 1.0, {}),
        ("while letting your", S + "showing outsole of the shoes while being worn.mov", 1.0, {}),
        ("Third: the Roomy", L2 + "OSCS_Wide Toe Box 01.mov", 1.0, {"super": ("3. ROOMY", "STRETCH-KNIT UPPER")}),
        ("The front toe", L2 + "OSCS_Wide Toe Box 02.mov", 3.0, {}),
        # note 6: the knit giving, by hand and around a bunion
        ("The breathable knit", L3 + "Brianna_Nurse_Showing fabric 01.mov", 12.6, {}),
        ("bunions and swollen", G3("BUNION_knit"), 1.5, {**ANIM, "speed": 1.6}),
        ("helping avoid uncomfortable", L3 + "OSCS_Fabric 02.MOV", 1.0, {}),
        ("Fourth: the Hands-Free", S + "easy slip on feature of black CW shoes.px.mp4", 3.0, {"super": ("4. HANDS-FREE", "NO-TIE LACES")}),
        ("You never have", S + "senior putting on CW shoes.mov", 1.0, {}),
        ("or fumble with", OT + "close up view of the CW shoes' inside sole and the non-tie lace feature.px.mp4", 14.0, {}),
        ("You just slip", L5 + "OSCS_Senior_Slip on 01.px.mp4", 4.0, {}),
        ("and the elastic", L5 + "OSCS_Slip on 01.MOV", 4.0, {}),
        ("so your foot", S + "senior happily walking inside the house in CW shoes.mov", 0.5, {}),
        ("And fifth: the", L4 + "OSCS_Slip Resistant 03.MOV", 1.0, {"super": ("5. SLIP-RESISTANT", "OUTSOLE")}),
        ("The deep rubber", OT + "showing outsole of the shoes.MOV", 1.0, {}),
        ("grips slick bathroom", N2 + "Senior_Slip resistant 01.px.mp4", 5.0, {}),
        ("smooth hardwood floors,", S + "senior mopping the floor in CW shoes.mov", 2.0, {}),
        ("wet sidewalks, and", L4 + "OSCS_Slip resistant 01.px.mp4", 2.0, {}),
        ("giving you rock-solid", S + "senior going upstairs happily in CW shoes.mov", 0.5, {})],
 "P7": [(0, S + "senior happily receiving CW shoes.mov", 1.0, {}),
        ("The first morning", S + "senior happily putting on CW shoes.mov", 3.0, {}),
        ("you take that", S + "putting on black CW shoes.MOV", 4.0, {}),
        ("and instead of", S + "senior happily showing off CW shoes while wearing them.mov", 1.0, {}),
        ("your feet feel", L9 + "OSCS_Wearing Shoes 01.px.mp4", 8.0, {}),
        ("For the first", S + "senior happily walking outside in CW shoes.mov", 2.0, {}),
        ("By week two,", S + "senior washing dishes while shoes ON.mov", 2.0, {}),
        ("when you stand", AI("SCENE_21"), 0.5, {}),
        ("You walk out", S + "senior putting mail in the mailbox & happily going back to the house in CW shoes.mov", 1.0, {}),
        ("without checking every", S + "senior walking towards the house wearing CW shoes.mov", 0.3, {})],
 "P8": [(0, SN + "Broll counting money.px.mp4", 2.0, {}),
        ("and running shoes", H58 + "runningshoesworld_7483517265959390487.mp4", 13.3, {}),
        ("Our Comfortwear shoes", L7 + "OSCS_Montage 02.mov", 1.0, {}),
        ("But right now,", L7 + "OSCS_Montage 05.MOV", 1.0, {}),
        ("Comfortwear is offering", L7 + "OSCS_Montage 01.mov", 0.5, {}),
        ("Over 500,000 women", S + "senior happily walking outside .mov", 0.5, {}),
        ("and they are", OT + "close up view of the shoes.MOV", 1.0, {}),
        ("Plus, you take", S + "senior giving yes gesture to a CW shoes.mov", 2.0, {}),
        ("Every pair comes", S + "showing sides and front view of the shoes while holding it.mov", 3.0, {}),
        ("If they do", S + "senior relaxing in the couch w_ CW shoes on.mov", 2.0, {}),
        ("firm arch support,", L1 + "OSCS_Arch Support 05.MOV", 3.0, {}),
        ("you get a", S + "senior happily holding CW shoes.mov", 1.0, {})],
 "P9": [(0, L7 + "OSCS_Montage 11.MOV", 1.0, {}),
        ("This is about", AI("SCENE_24"), 0.5, {}),
        ("on your own", S + "senior walking at the park towards camera.mov", 2.0, {}),
        ("enjoying your life", AI("SCENE_18"), 0.5, {}),
        ("Or whether someone", HOOK, 4.6, {"z": 1.0}),   # callback to the opening scene
        ("down a facility", AI("SCENE_01"), 0.5, {}),
        ("Do not wait", S + "senior in pain massaging foot.mov", 3.0, {}),
        ("Click the link", S + "senior happily putting on shoes while in the stairs .mov", 2.0, {}),
        ("select your size,", L7 + "Larissa_Mom_Showing 3 OSCS.MOV", 1.0, {}),
        ("claim your 60%", OT + "topview of the shoes.MOV", 4.0, {"end": True})],
}
END_CARD = (("HOLIDAY SALE:", "60% OFF + FREE SHIPPING"), ("30-DAY MONEY-BACK GUARANTEE", "TAP BELOW 👇"))   # StefanBrain's Holiday Sale end card (same as COM369 v3)

def anchor(sec, phrase, cur):
    ws = WORDS[sec]; toks = [t for t in (norm(t) for t in phrase.split()) if t][:3]
    for i in range(cur, len(ws) - len(toks) + 1):
        if [norm(w["w"]) for w in ws[i:i + len(toks)]] == toks:
            n = sum(1 for k in range(i) if [norm(w["w"]) for w in ws[k:k + len(toks)]] == toks) + 1
            return i, (" ".join(w["w"] for w in ws[i:i + len(toks)]) + (f"#{n}" if n > 1 else ""))
    raise KeyError(f"{sec}: {phrase} after {cur}")

def build_shots(hook):
    out = []
    for sec in [hook] + [f"P{i}" for i in range(1, 10)]:
        cur = 0
        for k, (ph, src, ss, ex) in enumerate(SHOTS[sec]):
            if ph == 0: i, w = 0, 0
            else: i, w = anchor(sec, ph, cur)
            cur = i + 1
            fx = {"zoom": (1.04, 1.09)}
            if "crop" in ex: fx["crop"] = ex["crop"]
            if "z" in ex: fx["zoom"] = (ex["z"], ex["z"] + 0.04)
            if "fy" in ex: fx["fy"] = ex["fy"]
            if "speed" in ex: fx["speed"] = ex["speed"]
            s = {"sec": sec, "w": w, "sb": f"{sec}_{k + 1:02d}", "src": src, "ss": ss, "fx": fx}
            if ex.get("keep"): s["keep"] = True
            if ex.get("exact"): s["allow_cuts"] = True
            if ex.get("keep_text"): s["keep_text"] = True; s["allow_cuts"] = True      # animation inserts: nothing to clean, colour changes are not cuts
            if ex.get("super"): s["super"] = ex["super"]
            if ex.get("logo"): s["logo_blur"] = LOGO[ex["logo"]]
            if ex.get("end"): s.update(hook=END_CARD, hook_y=900, nocap=True, stickers=[{"img": "ARROW", "x": 540, "y": 1330, "t0": 0.4, "sc": 1.0}])
            out.append(s)
    return out

def sections():
    sup = [s for s in build_shots("H1") if s.get("super")]
    out = []
    for a, b in zip(sup, sup[1:] + [None]):
        out.append((a["sec"], a["w"], b["w"] if b and b["sec"] == a["sec"] else None, a["super"]))
    return out

if __name__ == "__main__":
    import collections
    for h in ("H1", "H2", "H3"):
        sh = build_shots(h); body = [s for s in sh if s["sec"].startswith("P")]
        c = collections.Counter((s["src"], s["ss"]) for s in body); c2 = collections.Counter(s["src"] for s in body)
        print(h, len(sh), "shots; body clips used more than once:", {k.split("/")[-1][:40]: v for k, v in c2.items() if v > 1})
