"""COM369 "I owe every patient an apology" v4 (review round 2, 2026-12-01; v3 EDL is in ../v3/edl369_v3.py).
Notes this cut answers: no clip twice, no filler shots, the pain named in the VO is on screen on that body part,
voice only like the reference (it has no music bed: reference/REF_breakdown.md section 5), StefanBrain's v4 copy.
Explicit shot list like COM429 v2: (anchor = first words of the VO phrase the shot starts on, source, in-point, extra).
Footage: owned library, TikTok creator clips (approved source, 2026-12-01), Mixkit stock actors. Brief: real people, no AI.
Real, named TikTok doctors stay faceless (hands / exam only). Our shoe is not on screen before the reveal line in P7."""
import json, re, importlib.util
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent
MUSIC_DB = -99.0                 # voice only, like the reference (its music stem is noise floor: -37 dB under the voice, no tonal content)
SUPER_MAX = 3.6
norm = lambda x: re.sub(r"[^a-z0-9']", "", x.lower())
WORDS = {}
for take in ("H1", "H2", "H3", "bodyA", "bodyB", "bodyC"):
    for sec, ws in json.load(open(E / "vo3" / f"{take}_final.json"))["sections"].items(): WORDS[sec] = ws

A = "assets/"; LIB, MIS = A + "lib/", A + "misc/"
RW, NU, SE, OT = MIS + "Retail Workers/Broll ", MIS + "Nurses/Broll ", MIS + "Seniors/", MIS + "Others/Broll "
N1, N2, PP, M10 = LIB + "NEW CLIPS 01/", LIB + "NEW CLIPS 02/", LIB + "06_Pain Points/", LIB + "10_Miscellaneous/"
L1, L2, L3, L5, L7, L8, L9 = (LIB + d + "/" for d in ("01_Cushion and Arch Support", "02_Wide Toe Box", "03_Adaptive Stretch Fabric", "05_Slip On", "07_Montage", "08_Walking", "09_Lifestyle"))
MX = lambda s: f"stock/{s}.mp4"
OLGA = lambda i: f"tiktok/doc_olga/thegentlefootdoc_{i}.mp4"
FACELESS = {"crop": (0.10, 0.54, 0.46, 0.46)}          # lower part of Olga's clinic frame: gloved hands + patient's foot; no face, name or ID badge
CAPTOP = {"crop": (0.0, 0.0, 0.7, 0.7)}                 # keep the top 70 %: creator captions sit low in the frame
T9, T29, T58, T59 = "tiktok/", "../com429/tiktok/", "../com458/tiktok/", "../com459/tiktok/"
JESSE_DESK, JESSE_BED = MIS + "Dr. Jesse BROLL/Examinating the women in the desk .MP4", MIS + "Dr. Jesse BROLL/Examinating the women in the bed .MP4"
LR = T29 + "skechers/lr_podiatry_7499918196691012886.mp4"

SHOTS = {
 # hooks (unchanged from v3: the scene is the hook, no hook card)
 "H1": [(0, JESSE_DESK, 31.0, {"fx": 0.33}),
        ("it's a weight", RW + "overweight lady going to bed and getting up in foot pain.MOV", 19.3, {})],
 "H2": [(0, T9 + "plus_walk/over50weightloss2022_7132484582443814190.mp4", 7.4, {"crop": (0.0, 0.25, 0.75, 0.75)}),
        ("when you lose", MX("doctor-writing-prescription-17540"), 3.0, {})],
 "H3": [(0, NU + "female going down in stairs in pain.MOV", 4.0, {}),
        ("your knees are", JESSE_BED, 62.0, {"fx": 0.68})],
 # P1 confession: the doctor holds through the apology, then each complaint on its body part
 "P1": [(0, MX("doctor-working-in-her-office-6434"), 1.0, {"fx": 0.52}),
        ("with aching feet.", RW + "female in pain while massaging foot.MOV", 5.0, {"dt": -0.3}),
        ("Sore knees.", SE + "Senior massaging knees.mov", 0.3, {"dt": -0.1}),
        ("A back that", SE + "back pain lower .MOV", 3.0, {"dt": 0.5}),
        ("And heard the", MX("doctor-writing-a-prescription-17475"), 2.0, {"dt": -0.2}),
        ('"You need to', N2 + "Weighing Self 02.MOV", 0.8, {"dt": -0.1}),
        ("I should have", MX("physician-checks-womans-spine-in-office-12926"), 1.0, {"fx": 0.6, "dt": 0.1}),
        ("Because when I", RW + "weighing self 206lbs.MOV", 0.8, {"dt": 0.25}),
        ("I missed a", OLGA("7056738016395758895"), 2.0, FACELESS),
        ('"What are you', MIS + "BROLL showing expensive runners in the closet going unused.MOV", 0.3, {})],
 # P2 absolution
 "P2": [(0, T9 + "plus_walk/over50weightloss2022_7132500199158631722.mp4", 9.0, {"crop": (0.0, 0.2, 0.8, 0.8)}),
        ("But walking is", NU + "female walking in pain .MOV", 3.0, {}),
        ("So you push", PP + "Larissa_Mom_Foot pain 02.MOV", 1.0, {}),
        ("Find somewhere to", NU + "female in pain while sitting in a chair.MOV", 3.0, {"dt": -0.55}),
        ("And eventually, you", RW + "overweight lady showing 360 view of her body.MOV", 4.0, {}),
        ("Weight can contribute", MX("woman-standing-on-bathroom-scales-24849"), 8.5, {"fx": 0.45}),
        ("But that doesn't", OLGA("7155578351837629739"), 23.0, {"crop": (0.0, 0.5, 0.5, 0.5)}),
        ("And it certainly", N1 + "Female_Weighing herself.MOV", 3.5, {}),
        ("before your comfort", NU + "female sad face while looking at her foot.MOV", 2.5, {})],
 # P3 Hoka: instability, ankles
 "P3": [(0, OLGA("7034195595355016494"), 11.5, {"crop": (0.10, 0.58, 0.42, 0.42)}),
        ("The shoes.", M10 + "Old shoe Broll 01.mov", 0.5, {}),
        ("and still work", N2 + "Senior_Unhappy with old shoe 01.mov", 3.0, {}),
        ("Take Hoka.", T58 + "hoka/psaprockyxoxo11_7518821487051148574.mp4", 19.5, {"super": ("#1 HOKA",)}),
        ("People see that", T58 + "hoka/runningshoesworld_7483517265959390487.mp4", 3.0, {"dt": 0.8}),
        ('"Finally, enough cushioning."', T59 + "hoka/raechelmariephoto_7339875170321976606.mp4", 40.0, {}),
        ("But when you", T9 + "plus_confident/caseygracie_7711426502344150302.mp4", 10.8, {"crop": (0.1, 0.15, 0.85, 0.85)}),
        ("standing on a", T58 + "hoka/shoptoday_7591977597106490638.mp4", 46.5, {}),
        ("creates serious instability.", T9 + "comp_hoka/flamingo_foot_7203553343057448238.mp4", 23.0, {"crop": (0.15, 0.35, 0.65, 0.65)}),
        ("When you turn,", T9 + "comp_hoka/paulthepodiatrist_7579989488890383638.mp4", 37.3, {}),
        ("your center of", T9 + "plus_lipedema/lipedemama_7647263027103862029.mp4", 1.5, CAPTOP),
        ("and that bulky", T58 + "hoka/caroline_so_fine_7490322266648268078.mp4", 16.0, {}),
        ("that strains your", PP + "Senior_Foot pain 01.mov", 6.5, {})],
 # P4 New Balance: no arch structure, overpronation, knees, tendons up the leg
 "P4": [(0, T9 + "comp_nb/minahuynhartis_7382291783213944106.mp4", 2.2, {"super": ("#2 NEW BALANCE",)}),
        ("People choose them", T29 + "newbalance/paulthepodiatrist_7701355007144152342.mp4", 41.3, {"crop": (0.2, 0.43, 0.6, 0.57), "dt": 0.1}),
        ("thinking extra width", T58 + "toebox/barefootshoeguide_7515486466978434350.mp4", 10.5, {}),
        ("But wide styles", NU + "nurse furiously taking off the insole of a non-CW shoes. .MOV", 5.0, {}),
        ("force your feet", RW + "overweight lady going to bed and getting up in pain.MOV", 16.5, {}),
        ("Over time, this", T9 + "comp_pron/runnersworldmag_7379233433735679278.mp4", 12.9, {}),
        ("your arches flatten", T9 + "comp_pron/scarletto504_7547658466374995255.mp4", 0.0, {}),
        ("your ankles collapse", T9 + "comp_pron/anatomiabiegania_7343868134157241633.mp4", 11.4, {"crop": (0.15, 0.3, 0.7, 0.7), "dt": 0.1}),
        ("and that misalignment", SE + "Broll massaging leg frontview.mov", 0.3, {}),
        ("and strains the", SE + "Broll massaging leg back view.mov", 1.0, {})],
 # P5 Skechers: memory foam packs flat (hands-on, real footage), then heel, calves, knees
 "P5": [(0, OT + "showing 180 degrees of Skechers shoes.mov", 0.5, {"super": ("#3 SKECHERS",), "logo": "SKX_OWN"}),
        ("because of their", LR, 42.0, {"logo": "SKX_PRESS"}),
        ("But memory foam", NU + "nurse dismayed taking off the insole of a non-CW shoes. .MOV", 3.0, {}),
        ("With everyday wear,", M10 + "Wearing old shoe 01.mov", 10.0, {}),
        ("packs down into", N1 + "Female_Showing thin cushion.MOV", 5.0, {}),
        ("as flat as", M10 + "Old shoe Broll 02.mov", 2.3, {}),
        ("Once flattened, all", T29 + "trash/runnersworldmag_7434527808124243231.mp4", 32.45, {"speed": 0.62}),
        ("Every footstrike sends", OT + "walking outside in a non-CW shoes.MOV", 0.5, {}),
        ("slamming directly into", N2 + "Female_Plantar Faciitis pain 01.MOV", 5.0, {}),
        ("flaring up deep", PP + "Pain point_Pointing foot.mov", 6.0, {}),
        ("exhausting your calves,", MIS + "Others/massaging calves in pain 1.mov", 9.5, {"dt": -0.15}),
        ("and grinding your", MIS + "Others/massaging calves in pain 2.mov", 2.5, {"dt": 0.1})],
 # P6 what her feet need (numbered list; our shoe stays off screen until the reveal)
 "P6": [(0, NU + "nurse throwing non-CW shoes in the trash bin.MOV", 1.0, {"keep_text": True}),
        ("let's start with", OLGA("7057854486777204014"), 12.0, FACELESS),
        ("When you're carrying", T9 + "plus_lipedema/lipedemama_7645451758545816846.mp4", 37.0, {**CAPTOP, "dt": -0.1}),
        ("there's more load", PP + "Larissa_Mom_Standing showing heels 02.MOV", 4.0, {"dt": 0.05}),
        ("That makes the", MX("doctor-writing-on-a-medical-record-17469"), 3.0, {}),
        ("You need room", N2 + "Tracing Foot.MOV", 6.5, {"super": ("1. ROOM FOR", "YOUR TOES"), "dt": -0.15}),
        ("so your toes", PP + "Pain point_Putting rubberband on toes.MOV", 6.0, {"dt": 0.05, "keep_text": True}),
        ("Cushioning underfoot, to", N2 + "Barefoot walking outside.MOV", 1.0, {"super": ("2. CUSHIONING", "UNDERFOOT")}),
        ("Firm, protective support", N1 + "Nurse_Pointing foot anatomy.mov", 2.0, {"crop": (0.52, 0.30, 0.42, 0.42), "keep_text": True, "super": ("3. FIRM ARCH", "SUPPORT")}),
        ("And an upper", M10 + "Old shoe toe box.mov", 4.0, {"super": ("4. AN UPPER THAT", "DOESN'T PRESS IN")}),
        ("rather than pressing", RW + "female in pain while putting on heels.mov", 4.0, {}),
        ("Those are the", OLGA("7371888124948925738"), 15.0, FACELESS)],
 # P7 objection, reveal, then one hands-on shot per feature (thumb on the arch and the cushion = the foam-collapse proof)
 "P7": [(0, N2 + "Female_Using Laptop 01.mov", 2.0, {}),
        ("another doctor on", M10 + "Brianna_Nurse_Using phone 01.mov", 3.0, {}),
        ("If I were", RW + "overweight lady giving thumbs down while holding non-CW shoes.MOV", 3.0, {}),
        ("But that brings", RW + "overweight lady giving thumbs up while holding CW shoes.MOV", 1.2, {}),
        ("Their podiatrist-recommended Ortho", L7 + "Larissa_Mom_Showing 3 OSCS.MOV", 0.5, {}),
        ("was engineered to", L7 + "OSCS_Montage 06.MOV", 2.0, {}),
        ("every single one", N2 + "OSCS_Showing Shoes 01.MOV", 16.5, {}),
        ("The wide toe", L2 + "OSCS_Nurse_Wide Toe Box 01.MOV", 4.0, {}),
        ("room to breathe", L2 + "OSCS_Wide Toe Box 03.mov", 10.0, {"dt": 0.05}),
        ("The built-in arch", SE + "Broll senior twisting insole.mov", 0.5, {}),
        ("that refuses to", RW + "female comparing CW and non-CW shoes.MOV", 3.0, {"dt": -0.2}),
        ("under load, stopping", L1 + "OSCS_Arch Support 05.MOV", 6.0, {"dt": 0.05}),
        ("The adaptive cushioning", L1 + "OSCS_Cushion 01.MOV", 7.0, {}),
        ("on hard tile", RW + "topview walking inside the house in CW shoes .MOV", 0.5, {}),
        ("And the stretch-knit", L3 + "OSCS_Fabric 01.MOV", 6.5, {}),
        ("gently accommodates your", L3 + "Brianna_Nurse_Showing fabric 01.mov", 9.0, {"dt": 0.7}),
        ("without friction or", L3 + "Larissa_Mom_Fabric 02.MOV", 1.5, {})],
 # (reviews: the crop drops the page banner, which shows an old offer; worn-sole take in P5 is 2.1 s long, slowed to hold its line)
 # P8 proof (500,000+, real reviews), then the timeline: each named body part again, now fine
 "P8": [(0, RW + "overweight female putting on CW shoes (side view).MOV", 3.5, {}),
        ("the recovery timeline", RW + "overweight lady walking outside in CW shoes.MOV", 7.5, {}),
        ("That is why", MIS + "5 star reviews.MOV", 3.0, {"keep_text": True, "crop": (0.06, 0.11, 0.88, 0.88)}),
        ("customers trust ComfortWear.", M10 + "OSCS_Checking Reviews 01.mov", 4.0, {"keep_text": True, "crop": (0.06, 0.11, 0.88, 0.88)}),
        ("By day three,", SE + "Broll senior just woke up and in pain.mov", 1.0, {}),
        ("you feel in", N2 + "Female_Getting up from bed.MOV", 17.5, {}),
        ("starts to quiet", RW + "female putting on shoes w/ a relief.mov", 2.0, {}),
        ("Your feet stop", L7 + "OSCS_Montage 05.MOV", 1.0, {}),
        ("because your muscles", NU + "nurse in CW shoes doing tiptoe, hop, walk in place .MOV", 3.0, {}),
        ("After one week,", L7 + "OSCS_Montage 01.mov", 0.5, {}),
        ("Because your ankles", NU + "side close up of the shoes while wearing it.MOV", 1.0, {}),
        ("your knees stop", N2 + "OSCS_Walking downstairs 01.mov", 0.4, {"dt": -0.1}),
        ("and that tightness", OT + "on tiptoe while wearing CW shoes.mov", 1.0, {"dt": 0.2}),
        ("By week two,", N2 + "OSCS_Senior_Happy with shoes 01.mov", 2.5, {}),
        ("you are standing", L9 + "Larissa_Mom_Washing dishes.MOV", 9.0, {}),
        ("or walking through", NU + "while walking in the grocery with the CW shoes ON.mov", 1.0, {}),
        ("and you haven't", N2 + "OSCS_Female_Walking with her dog 01.MOV", 1.0, {}),
        ("Your lower back", L9 + "Larissa_Mom_Carrying laundry 01.MOV", 1.0, {}),
        ("You aren't cutting", N2 + "OSCS_Senior_Walking with dog 02.mp4", 3.0, {}),
        ("You simply get", L9 + "Larissa_Mom_Playing with kids at park 01.mov", 1.0, {})],
 # P9 the apology paid off: the doctor is back on screen for the line she wishes she had said
 "P9": [(0, T9 + "plus_marathon/newyorkbucketlist_7433162206201826606.mp4", 0.5, {"crop": (0.1, 0.2, 0.8, 0.8)}),
        ("It is to", L5 + "OSCS_Senior_Slip on 01.mov", 4.0, {}),
        ("and makes everyday", L9 + "OSCS_Nurse_Vacuuming the carpet.mov", 1.0, {}),
        ("So here is", MX("doctor-with-a-patient-taking-notes-21973"), 2.0, {"fx": 0.45}),
        ("You do not", RW + "weighing self.MOV", 0.8, {}),
        ("before your comfort", L9 + "Larissa_Mom_Sitting on couch 02.MOV", 6.0, {}),
        ("You deserve to", N1 + "Nurse talking to patient.MOV", 5.0, {}),
        ("and we need", T9 + "plus_confident/caseygracie_7702300555871309086.mp4", 1.0, {}),
        ("Starting with what", L7 + "OSCS_Montage 10.MOV", 3.0, {})],
 # P10 offer build: cost of waiting -> the product -> sale -> free shipping -> HSA/FSA -> guarantee -> full refund -> the couch -> CTA
 "P10": [(0, N1 + "Nurse_Counting money.MOV", 1.0, {}),
         ("on trendy logos", N1 + "Female_Throwing away old shoe 01.mov", 0.5, {"dt": 0.15}),
         ("take a serious", OT + "opening comfortwear shoebox.MOV", 5.0, {}),
         ("Right now, during", L7 + "OSCS_Montage 02.mov", 1.0, {}),
         ("sitewide plus free", M10 + "OSCS_Package Delivery.mp4", 0.8, {}),
         ("That means you", NU + "nurse happily showing CW shoes.MOV", 1.0, {}),
         ("at 60% off.", N2 + "OSCS_Showing Shoes 02.MOV", 0.3, {}),
         ("They are even", M10 + "OSCS_Nurse_Checking Website 01.mov", 1.0, {"keep_text": True}),
         ("Plus, every pair", N1 + "OSCS_Female_Receiving CW shoes.MOV", 1.0, {}),
         ("try them on", L9 + "OSCS_Walking inside home.MOV", 1.0, {}),
         ("and feel the", M10 + "Larissa_Mom_Happy feet 01.MOV", 1.0, {}),
         ("If your feet", L9 + "OSCS_Mom_Sitting down happy.mov", 1.0, {}),
         ("send them back", OT + "putting box in counter.MOV", 2.5, {}),
         ("Stop letting the", SE + "Broll senior in pain while sitting in a couch.mov", 3.5, {}),
         ("Tap the link", N1 + "OSCS_Female_Showing shoes 01.MOV", 4.0, {}),
         ("and find your", L7 + "Larissa_Mom_Holding shoes 06.MOV", 5.0, {"end": True})],
}
# StefanBrain's v4 end card (2026-12-01)
END_CARD = (("HOLIDAY SALE:", "60% OFF + FREE SHIPPING"), ("30-DAY MONEY-BACK GUARANTEE", "HSA/FSA ELIGIBLE", "TAP BELOW TO CLAIM 60% OFF 👇"))

# Skechers logos (user rule 2026-11-29: blur ONLY the logo). SKX_PRESS: seeds measured in v3 for lr_podiatry @42.0 (../v3/edl369_v3.py P5_05).
_sp = importlib.util.spec_from_file_location("edl369_v3", P / "v3" / "edl369_v3.py")
def _v3_logo():
    src = (P / "v3" / "edl369_v3.py").read_text(); i = src.index("LOGO = {"); j = src.index("SUPER_MAX", i)
    ns = {}; exec(src[i:j], ns); return ns["LOGO"]
_V3 = _v3_logo()
LOGO = {"SKX_PRESS": _V3["P5_05"], "SKX_LIFT": _V3["P5_01"], "SKX_TAG": _V3["P5_04"], "SKX_OWN": {}}
LOGO_FILE = E / "logo_seeds_v4.json"
if LOGO_FILE.exists(): LOGO.update(json.load(open(LOGO_FILE)))

def anchor(sec, phrase, cur):
    ws = WORDS[sec]; toks = [t for t in (norm(t) for t in phrase.split()) if t][:3]
    for i in range(cur, len(ws) - len(toks) + 1):
        if [norm(w["w"]) for w in ws[i:i + len(toks)]] == toks:
            n = sum(1 for k in range(i) if [norm(w["w"]) for w in ws[k:k + len(toks)]] == toks) + 1
            return i, (" ".join(w["w"] for w in ws[i:i + len(toks)]) + (f"#{n}" if n > 1 else ""))
    raise KeyError(f"{sec}: {phrase} after {cur}")

SECS = [f"P{i}" for i in range(1, 11)]
def build_shots(hook):
    out = []
    for sec in [hook] + SECS:
        cur = 0
        for k, (ph, src, ss, ex) in enumerate(SHOTS[sec]):
            if ph == 0: i, w = 0, 0
            else: i, w = anchor(sec, ph, cur)
            cur = i + 1
            fx = {"zoom": (1.04, 1.09)}
            for key in ("crop", "fx", "fy", "speed"):
                if key in ex: fx[key] = ex[key]
            if "z" in ex: fx["zoom"] = (ex["z"], ex["z"] + 0.04)
            s = {"sec": sec, "w": w, "sb": f"{sec}_{k + 1:02d}", "src": src, "ss": ss, "fx": fx}
            for key in ("keep", "keep_text", "logo_ocr", "dt", "rm_boxes", "cap_y"):
                if key in ex: s[key] = ex[key]
            if ex.get("super"): s["super"] = ex["super"]
            if ex.get("logo") and LOGO.get(ex["logo"]): s["logo_blur"] = LOGO[ex["logo"]]
            if ex.get("logo"): s["logo_ocr"] = True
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
    base = P.parent / "sciatica_v1"
    for h in ("H1", "H2", "H3"):
        sh = build_shots(h); c = collections.Counter(s["src"] for s in sh)
        print(h, len(sh), "shots; clips used more than once:", {k.split("/")[-1][:40]: v for k, v in c.items() if v > 1} or 0)
    allsrc = {s["src"] for h in ("H1", "H2", "H3") for s in build_shots(h)}
    miss = [s for s in sorted(allsrc) if not ((P / s).exists() or (base / s).exists())]
    print("missing files:", miss or 0)
