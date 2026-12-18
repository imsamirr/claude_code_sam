"""COM572 "STOP packing Brooks, New Balance, On Clouds for Disney": iteration of our COM483 (one variable: the rivals Hokas -> Brooks,
Skechers -> New Balance; On Cloud stays). Built from COM483's own edit (this file started as edl483.py). Words: StefanBrain (sb/).
COM483 notes kept below:
Kept from the original: the same AI avatar podiatrist (cut-out over B-roll in the hook, full frame at each "we tested" turn, holding our
shoe at the reveal and the CTA), the shoe-test structure, real shoe UGC then the shoe on a tester in the place, hard cuts, white subtitles,
yellow brand + price labels, numbered features. Script: the brief's, word for word. Top text only for rival names and numbered features.
Each tuple: (anchor = first words of the VO phrase the shot starts on, source, in-point, extra)."""
import json, re
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent
MUSIC_DB = -15.0                 # reference: bed sits 10-15 dB under the voice
SUPER_MAX = 3.6
norm = lambda x: re.sub(r"[^a-z0-9']", "", x.lower())
WORDS = {}
for take in ("H1", "H2", "H3", "mA", "P4", "P5", "mB", "P7b", "P8", "P9", "mC", "P10x"):
    for sec, ws in json.load(open(P / "build" / "takes" / f"{take}.json"))["sections"].items(): WORDS[sec] = ws

A = "assets/"; Y = A + "new/Youtube/Tiktok Content/"
S = lambda i, d="": f"{Y}snaptik_{i}_v3{d}.mp4"
G = lambda k: f"gen/scenes/V_{k}.mp4"
D = lambda n: f"gen/doc/{n}.mp4"
TT = "tiktok/"
L1, L2, L3, L4, L7, L8 = (A + "lib/" + d + "/" for d in ("01_Cushion and Arch Support", "02_Wide Toe Box", "03_Adaptive Stretch Fabric", "04_Slip-resistant", "07_Montage", "08_Walking"))
N1, N2 = A + "lib/NEW CLIPS 01/", A + "lib/NEW CLIPS 02/"
OT = A + "misc/Others/"; PUR = A + "new/2025/Larissa content /Purple shoes /"
INS = A + "new/2026/Olivia/951_Aubrey_New UGC_Ortho_Stretch_Shoe_ShoesFor12HourShifts_@Samir Patel/951/ShoesFor12HourShifts/BROLL/"
PSP = TT + "tired/plussizeparkhoppers_7391997795810463006.mp4"
MAY = TT + "hoka/mayganhi_7364889571093417262.mp4"
WDW = TT + "queue/waltdisneyworldparks_7337815084124605739.mp4"
CROWD = S("7588976094355721527")

TB, TN, TO = TT + "brooks/", TT + "nb/", TT + "oncloud/"
BR, NBD = Y + "brooks.mp4", Y + "new balance.mp4"           # Drive library: Brooks Ghost Max unboxing / NB 530 on feet
RAIL = S("7469118292393938222")                               # people slumped on queue railings ("doing anything to get off our feet")
HEATHER = A + "new/2026/Heather/B roll/"
CUTS = {k: None for k in ("New Balance", "On Clouds", "Brooks")}
def trio(names):                                              # H2: the three shoes lined up above the doctor as he names them (brief)
    import text483 as T4
    xs = {"New Balance": 230, "On Clouds": 540, "Brooks": 850}
    return [{"img": T4.shoe_cut(n, 330), "x": xs[n], "y": 740, "t0": 0.0 if i < len(names) - 1 else 0.05, "sc": 1.0} for i, n in enumerate(names)]

LABEL = {"H1": ("THEME PARK MISTAKE", "3 POPULAR SNEAKERS", "TO LEAVE AT HOME"),        # StefanBrain, sb/r1_answer.md
         "H2": ("DOCTOR WARNING", "OVERRATED PAIRS", "FAILING AT PARKS"),               # sb/r3_answer.md (fits 78 px)
         "H3": ("THEME PARK ALERT", "POPULAR SNEAKERS", "QUIT AFTER NOON")}
LOGO = {}                        # no Skechers anywhere in COM572 (logo seeds only if one turns up in QA)

SHOTS = {
 "H1": [(0, TT + "tired/plussizeparkhoppers_7243945406613228842.mp4", 43.8, {"keep": True}),           # two plus-size women walking toward camera, wide plaza (hook text sits over the palms)
        ("Brooks,", BR, 3.0, {"keep": True}),                                                   # BROOKS box
        ("New Balance,", TN + "holleygabrielle_7213758646914927915.mp4", 18.3, {"keep": True}),   # NB Fresh Foam on her feet (no face under the hook text)
        ("or On Clouds", S("7492152354947583278"), 7.0, {"keep": True, "dt": 0.1}),              # On Cloud out of the box
        ("STOP.", TT + "park/disneyforfoodies_7354121301021314346.mp4", 5.0, {}),                 # packed park street
        ("those are the", PSP, 0.05, {}),                                                        # sore red shin, sitting
        ("ruin dream vacations", RAIL, 5.0, {})],
 "H2": [(0, TT + "park/disneyforfoodies_7354121301021314346.mp4", 5.0, {"keep": True}),      # packed park street under open sky
        ("to my plus-sized", TT + "tired/plussizeparkhoppers_7243945406613228842.mp4", 43.8, {"keep": True}),
        ("New Balance,", TN + "xannnne13_7416339152041528592.mp4", 17.0, {"keep": True, "stickers": ["New Balance"]}),
        ("On Clouds,", TO + "christinemillana4_7585391779633974541.mp4", 11.5, {"keep": True, "stickers": ["New Balance", "On Clouds"]}),
        ("and Brooks.", BR, 12.0, {"keep": True, "stickers": ["New Balance", "On Clouds", "Brooks"]}),
        ("As a podiatrist,", WDW, 15.5, {}),
        ("these are the", PSP, 0.05, {}),
        ("ruin dream vacations", RAIL, 5.0, {})],
 "H3": [(0, TT + "park/disneyforfoodies_7354121301021314346.mp4", 6.0, {"keep": True}),
        ("plus-sized women", TT + "tired/plussizeparkhoppers_7243945406613228842.mp4", 43.8, {"keep": True}),
        ("the Brooks,", BR, 3.0, {"keep": True}),                                                 # BROOKS box
        ("New Balance,", TN + "holleygabrielle_7213758646914927915.mp4", 18.3, {"keep": True}),   # NB walking indoors
        ("and On Clouds", TO + "christinemillana4_7585391779633974541.mp4", 36.7, {"keep": True}),
        ("were engineered for", TB + "kayxct__7350978595533098241.mp4", 21.1, {}),               # slim runner on a sidewalk
        ("not 12 hours", TT + "park/plussizeparkhoppers_7634338191922728206.mp4", 47.8, {}),     # plus-size woman walking the hot park path
        ("As a podiatrist,", CROWD, 2.0, {}),
        ("those are the", PSP, 0.05, {}),
        ("ruin dream vacations", RAIL, 5.0, {})],
 "P1": [(0, D("D_P1"), 0, {"doc": "D_P1"}),
        ("You're on cobblestone", S("7380370386992516384"), 5.6, {}),
        ("standing in line", WDW, 27.2, {}),
        ("and zig-zagging eight", TT + "park/disneyforfoodies_7480703209653161247.mp4", 19.4, {}),
        ("while pushing strollers", TT + "park/disneyforfoodies_7354121301021314346.mp4", 52.2, {}),
        ("and keeping up", A + "lib/09_Lifestyle/Larissa_Mom_Playing with kids at park 01.mov", 2.0, {}),   # replaces COM483's couple in a Minnie-print shirt (no Disney characters)
        ("from morning rope", TT + "queue/jerendelle_7465488428730404142.mp4", 45.2, {"keep": True, "dt": -0.2}),
        ("to the evening", TT + "night/emilyyyrosess_7673278261719338271.mp4", 130.75, {"keep": True, "dt": 0.1}),
        ("with your feet", TT + "tired/plussizeparkhoppers_7243945406613228842.mp4", 4.9, {"crop": (0.16, 0.0, 0.66, 0.66)}),
        ("for twelve hours", TT + "park/disneyforfoodies_7354121301021314346.mp4", 36.0, {})],   # replaces the ears-silhouette sunset shot
 "P2": [(0, S("7651370283030383903"), 14.0, {}),
        ("to see what", S("7525309732953820447", " (1)"), 0.2, {})],
 "P3": [(0, D("D_P3"), 0, {"doc": "D_P3", "super": ("On Clouds", "($150)")}),
        ("They look sleek", TT + "oncloud/stylewitheugenia_7511469708109958443.mp4", 48.1, {}),
        ("but they're built", TT + "oncloud/thevalley.ph_7484547053314395399.mp4", 7.8, {}),
        ("and open hollow", TT + "oncloud/allthingsdapper_7438194666291481874.mp4", 26.05, {"speed": 0.85}),
        ("not standing on", WDW, 37.5, {"speed": 0.78}),
        ("When you're walking", TT + "park/plussizeparkhoppers_7665146272474533134.mp4", 42.2, {"crop": (0.1, 0.0, 0.76, 0.76)}),
        ("your feet naturally", S("7661801701602610463"), 0.7, {"speed": 0.8}),
        ("In these,", S("7601554564529114399"), 2.88, {"speed": 0.86}),
        ("with every single", G("on1"), 0.3, {}),
        ("crushing them against", TT + "oncloud/melissajadestyle_7481488524512906497.mp4", 113.2, {}),
        ("and leaving the", G("on2"), 0.3, {}),
        ("By hour five,", RAIL, 0.5, {}),                                                         # feet in white sneakers on park pavement (COM483's shot had a Stitch backpack)
        ("and hunting for", Y + "generated_video (10).mp4", 0.0, {"speed": 0.84})],
 "P4": [(0, D("N_P4"), 0, {"doc": "N_P4", "super": ("Brooks", "($140)")}),                     # labels: StefanBrain, sb/r2_answer.md
        ("They're a massive", TB + "thisiowamom_7376474708532858158.mp4", 0.3, {}),                # feet in Brooks Ghost
        ("but they're engineered", TB + "katstickler_7486614993840934187.mp4", 13.1, {}),          # runner up a sunny street
        ("not standing stationary", TT + "park/disneyforfoodies_7417554300882144542.mp4", 36.4, {}),
        ("They're built with", TB + "thefashionjogger_7423487753364458784.mp4", 13.3, {}),        # Brooks Glycerin on her foot, side view (heel)
        ("When you're standing", S("7511803351269395754"), 8.0, {}),                               # long queue between rock walls
        ("that steep angle", BR, 13.5, {}),                                                         # standing in Brooks
        ("and your knees.", A + "misc/Seniors/Senior massaging knees.mov", 0.0, {"keep": True}),
        ("On crowded walkways,", WDW, 8.1, {}),
        ("and stepping off", G("hk1"), 0.2, {}),
        ("that stiff running", TB + "alastair.running_7651573330285317389.mp4", 14.7, {"keep": True}),   # bending the sole
        ("Under hours of", Y + "hf_20261004_065408_0ba31b27-899a-44dc-a76d-2f9cff3f4b05.mp4", 0.0, {"speed": 0.8}),
        ("the running foam", TB + "alastair.running_7651573330285317389.mp4", 17.5, {"keep": True}),     # fingers pressing the Brooks sole
        ("and sends the", G("hk2"), 0.2, {}),
        ("By hour six,", G("hk3"), 0.3, {}),
        ("ached worse than", HEATHER + "back pain.mov", 3.5, {})],
 "P5": [(0, D("N_P5"), 0, {"doc": "N_P5", "super": ("New Balance", "($120)")}),
        ("They feel soft", NBD, 1.5, {}),
        ("when you slip", TN + "mishagrimes1_7244487670829813018.mp4", 24.5, {}),                 # pulling NB on, living room
        ("But soft foam", TN + "holleygabrielle_7213758646914927915.mp4", 7.0, {"keep": True, "super": ("SOFT FOAM COMPRESSES FLAT",)}),
        ("when it comes", Y + "generated_video (6).mp4", 0.1, {}),
        ("Under continuous body", TN + "mishagrimes1_7244487670829813018.mp4", 47.3, {}),
        ("completely flat within", INS + "BROKEN INSOLES_1.mov", 1.0, {}),
        ("It doesn't rebound", INS + "BROKEN INSOLES_3.mov", 0.5, {}),
        ("So by early", G("sk2"), 0.3, {}),
        ("or walking across", WDW, 20.0, {}),                                                      # crowd walking toward camera in the sun
        ("you're basically standing", INS + "BROKEN INSOLES_5.mov", 0.2, {}),
        ("Zero structural arch", S("7601578512855715094", " (1)"), 0.2, {}),
        ("and your heels", G("sk3"), 0.3, {})],
 "P6": [(0, D("D_P6"), 0, {"doc": "D_P6"}),
        ("ComfortWear isn't designed", OT + "Broll on tiptoe while wearing CW shoes.mov", 0.7, {"super": ("ENGINEERED FOR 20,000+ STEPS",)}),
        ("or sprinting tracks.", L7 + "OSCS_Montage 06.MOV", 9.8, {}),
        ("It's engineered from", L7 + "OSCS_Montage 04.MOV", 0.2, {}),
        ("for women who", N2 + "OSCS_Walking 14.MOV", 0.3, {}),
        ("on hard concrete", L8 + "OSCS_Walking 07.mov", 0.2, {}),
        ("nurses,", L2 + "OSCS_Wide Toe Box 05.MOV", 1.0, {}),
        ("and travelers walking", Y + "generated_video (4).mp4", 2.3, {})],
 "P7a": [(0, L1 + "OSCS_Nurse_Arch Support 01.MOV", 4.8, {"super": ("1. ARCH SUPPORT",)}),
        ("not squishy foam.", L1 + "OSCS_Arch Support 02.mov", 2.2, {"keep": True}),
        ("It's podiatrist-recommended to", A + "misc/Seniors/Broll senior twisting insole.mov", 1.2, {}),
        ("in proper alignment", A + "misc/Retail Workers/Broll close up of CW shoes insole.MOV", 0.3, {}),
        ("from the 8:00", G("cw1"), 0.3, {}),
        ("to the late-night", G("cw2"), 0.3, {})],
 "P7b": [(0, L2 + "OSCS_Wide Toe Box 01.mov", 1.5, {"super": ("2. WIDE TOE-BOX",)}),
        ("and the stretch-knit", L3 + "OSCS_Fabric 01.MOV", 7.2, {}),
        ("as your feet", L3 + "Larissa_Mom_Fabric 02.MOV", 2.2, {}),
        ("Your toes can", N2 + "OSCS_Comparison 02.MOV", 0.1, {}),
        ("instead of being", L2 + "OSCS_Wide Toe Box 06.MOV", 4.6, {}),
        ("Third,", L1 + "OSCS_Arch Support 04.MOV", 7.6, {}),
        ("the constant pounding", N2 + "OSCS_Walking 05.MOV", 5.3, {}),                           # COM483's rocker-sole animation is gone with the rocker claim
        ("while the slip-resistant", L4 + "OSCS_Slip Resistant 03.MOV", 1.9, {"super": ("3. NON-SLIP GRIP",)}),
        ("completely secure around", G("cw3"), 0.3, {}),
        ("water ride exits,", N1 + "Nurse_Stepping on wet ground.MOV", 0.7, {})],
 "P8": [(0, G("cw4"), 0.2, {}),
        ("our testers weren't", Y + "generated_video (5).mp4", 0.0, {"speed": 0.93}),
        ("They were ready", N2 + "OSCS_Walking 06.MOV", 3.5, {"keep": True}),
        ("That means you're", Y + "hf_20261004_060355_087cf813-ed13-4e70-8819-0945f9aee0ce.mp4", 0.0, {"speed": 0.76}),   # grandma alone on a park bench
        ("You're not missing", G("h3"), 0.3, {}),                                                  # grandma, mom and child walking the park
        ("You're in every", G("cw5"), 0.3, {}),
        ("walking every mile,", G("cw6"), 0.3, {}),
        ("when everyone else", S("7711751793688055070"), 0.4, {})],
 "P9": [(0, D("N_P9"), 0, {"doc": "N_P9"}),
        ("60% off sitewide", L7 + "Larissa_Mom_Showing 3 OSCS.MOV", 0.4, {}),
        ("They're also HSA", G("hsa"), 0.3, {}),
        ("to grab your", OT + "Broll opening comfortwear shoebox.MOV", 8.6, {})],
 "P10a": [(0, L7 + "OSCS_Montage 05.MOV", 4.6, {}),
         ("Wear them for", N2 + "OSCS_Walking 13.MOV", 0.3, {}),
         ("or pack them", OT + "Broll packing ortho stretch in carryon.mp4", 7.1, {}),
         ("If they don't", L1 + "OSCS_Nurse_Arch Support 02.mov", 3.0, {}),
         ("and all-day comfort", L3 + "Larissa_Mom_Thighten shoes 01.MOV", 4.0, {}),
         ("send them back", PUR + "IMG_0936.MOV", 4.2, {})],
 "P10x": [(0, D("N_P10"), 0, {"doc": "N_P10"}),
         ("claim your 60%", L7 + "OSCS_Montage 12.MOV", 1.66, {"speed": 0.9, "end": True, "keep": True, "dt": 1.0})],
}
# end card: the brief's own words (visual column of the last two rows)
END_CARD = (("CHRISTMAS SALE:", "60% OFF SITEWIDE + FREE SHIPPING"), ("30-DAY MONEY-BACK GUARANTEE", "HSA/FSA ELIGIBLE"))   # StefanBrain, sb/r2_answer.md
BODY_SECS = ["P1", "P2", "P3", "P4", "P5", "P6", "P7a", "P7b", "P8", "P9", "P10a", "P10x"]

def anchor(sec, phrase, cur):
    ws = WORDS[sec]; toks = [t for t in (norm(t) for t in phrase.split()) if t][:3]
    for i in range(cur, len(ws) - len(toks) + 1):
        if [norm(w["w"]) for w in ws[i:i + len(toks)]] == toks:
            n = sum(1 for k in range(i) if [norm(w["w"]) for w in ws[k:k + len(toks)]] == toks) + 1
            return i, (" ".join(w["w"] for w in ws[i:i + len(toks)]) + (f"#{n}" if n > 1 else ""))
    raise KeyError(f"{sec}: {phrase} after {cur}")

def build_shots(hook):
    out = []
    for sec in [hook] + BODY_SECS:
        cur = 0
        for k, (ph, src, ss, ex) in enumerate(SHOTS[sec]):
            if ph == 0: i, w = 0, 0
            else: i, w = anchor(sec, ph, cur)
            cur = i + 1
            gen = src.startswith("gen/")
            fx = {} if gen else {"zoom": (1.03, 1.07)}
            for kk in ("crop", "speed", "fy", "z"):
                if kk in ex: fx[kk] = ex[kk]
            s = {"sec": sec, "w": w, "sb": f"{sec}_{k + 1:02d}", "src": src, "ss": ss, "fx": fx}
            if "dt" in ex: s["dt"] = ex["dt"]
            if src.startswith((TB, TN, TO, BR, NBD)): s["keep_text"] = True          # rival shoes keep their own printing (no inpaint patch on a logo)
            if ex.get("keep") or ex.get("doc"): s["keep"] = True
            if ex.get("doc"): s["doc"] = ex["doc"]
            if ex.get("doc") in ("D_P6", "N_P9", "N_P10"): s["cap_y"] = 1520
            if ex.get("doc") in ("D_P3", "N_P4", "N_P5"): s["cap_y"] = 1500      # subtitle sits under the competitor shoe image     # he holds our shoe at chest height: subtitle sits below it
            if ex.get("super"): s["super"] = ex["super"]
            if ex.get("logo"): s["logo_blur"] = LOGO.get(ex["logo"], {}); s["logo_ocr"] = True; s["logo_id"] = ex["logo"]
            if sec == hook: s.update(pip="N_" + hook, label=LABEL[hook], cap_y=1520)
            if ex.get("stickers"): s["stickers"] = trio(ex["stickers"])
            if ex.get("end"): s.update(hook=END_CARD, hook_y=560, nocap=True, stickers=[{"img": "ARROW", "x": 540, "y": 900, "t0": 0.4, "sc": 1.0}])
            out.append(s)
    return out

def sections():
    sup = [s for s in build_shots("H1") if s.get("super")]
    return [(a["sec"], a["w"], None, a["super"]) for a in sup]

if __name__ == "__main__":
    import collections, os
    for h in ("H1", "H2", "H3"):
        sh = build_shots(h); c2 = collections.Counter(s["src"] for s in sh)
        print(h, len(sh), "shots; files used more than once:", {k.split("/")[-1][:34]: v for k, v in c2.items() if v > 1})
    miss = sorted({s["src"] for h in ("H1", "H2", "H3") for s in build_shots(h) if not (P / s["src"]).exists() and not (P.parent / "sciatica_v1" / s["src"]).exists()})
    print("missing files:", miss)
