"""COM458 v2 "Hokas and On Clouds are the worst shoes for NYC" (revision round 1, strategist notes of 2026-11-30).
Notes: uneven pace with mixed cuts and flash frames, visuals that do not match the voiceover, robotic voiceover, an AI podiatrist
that does not carry authority, and the old 40% offer.
What changed against v1 (same structure, same NYC UGC):
- ONE transition style: clean cuts in the breath before the word (DISSOLVE = 0); every shot is one continuous take (engine
  clean_inpoint), minimum 1.5 s. v1 had 4-frame ghost dissolves between shots plus the creators' own jump cuts inside shots.
- No AI presenter. The four lip-synced doctor shots are real footage of the thing the line names.
- Every shot shows the noun in its own words (v1 mismatches replaced: step counter that read 8,934 under "20,000 steps",
  a deli counter under "concrete standing", a Dumbo postcard under "shifts your balance", a hotel bed under "squeeze your toes").
- No b-roll scene twice (user rule 2026-12-01). `python edit/edl458.py` lists every clip that gives more than one shot: each of
  those is a different place or a different action from a long vlog or review, never the same scene again.
- Offer: Holiday Sale, 60% off sitewide + free shipping, 30-day money-back guarantee (StefanBrain copy). No price, no date.
  The COM376 "40% off" stickers, the 40%-off website clip and the COM376 end card are gone; the offer text is on the end card only.
- Hook card on screen 0:00-0:03 only, no subtitle under it.
Each tuple: (anchor = first words of the VO phrase the shot starts on, source, in-point, extra)."""
import json, re
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent
MUSIC_DB = -14.0                  # bed generated to the COM376 reference profile (107.7 BPM shuffle, D-flat family), see edit/music_profile.py
SUPER_MAX = 3.6
DISSOLVE = 0                      # one transition style: clean cut
HOOK_UNTIL = 3.0
norm = lambda x: re.sub(r"[^a-z0-9']", "", x.lower())
WORDS = {}
for take in ("H1", "H2", "H3", "bodyA", "bodyB"):
    for sec, ws in json.load(open(E / "vo3" / f"{take}_final.json"))["sections"].items(): WORDS[sec] = ws

T = "tiktok/"; A = "assets/"
L1, L2, L3, L4, L7, L8, L9 = (A + "lib/" + d + "/" for d in ("01_Cushion and Arch Support", "02_Wide Toe Box", "03_Adaptive Stretch Fabric", "04_Slip-resistant", "07_Montage", "08_Walking", "09_Lifestyle"))
N1, N2 = A + "lib/NEW CLIPS 01/", A + "lib/NEW CLIPS 02/"
OT = A + "misc/Others/Broll "; SN = A + "misc/Seniors/"
# Hoka
NICHOS = T + "hoka/nichos.home_7551553313515261198.mp4"; TOM = T + "hoka/tom.r.black_7272761633645038891.mp4"
PSA = T + "hoka/psaprockyxoxo11_7518821487051148574.mp4"; RSW = T + "hoka/runningshoesworld_7483517265959390487.mp4"
KRISTA = T + "hoka/krista_detulio_7259436047388445995.mp4"; SHOPT = T + "hoka/shoptoday_7591977597106490638.mp4"
ALEX = T + "hoka/alexfilitti_7450848268331928854.mp4"; JAMIES = T + "hoka/jamies.running_7421826772121013537.mp4"
# On
CCH = T + "oncloud/cchungy__7214168808423050538.mp4"; TFF = T + "oncloud/thatfitfriend_7483260646092475694.mp4"
VALLEY = T + "oncloud/thevalley.ph_7484547053314395399.mp4"; SQUAT = T + "oncloud/squatuniversity_7538274138738167070.mp4"   # a real, named expert: top of the frame only, his face inset is never shown
SQ = (0.0, 0.0, 1.0, 0.56)
TOEBOX = T + "toebox/barefootshoeguide_7515486466978434350.mp4"
# New York
SHAYLA = T + "nyc_walk/shayla.quinn_7429698760479051054.mp4"; KATE = T + "nyc_walk/katekozuch_7290558973634268458.mp4"
LONELY = T + "nyc_hoods/lonelyplanet_7489594060038999302.mp4"; DUMBO = T + "nyc_hoods/nyclovesnyc_7322839897486855470.mp4"
DIMSUM = T + "nyc_hoods/hungryartistny_7116933626977062190.mp4"
ELISE = T + "nyc_steps/elisempham_7320854731876764974.mp4"; NATIVE = T + "nyc_street/nativeshoes_7427202270573481222.mp4"
GCT = T + "nyc_gct/sh4untan_7316546166672346399.mp4"; BAGEL = T + "nyc_lines/carrie.ln_7332181066465250603.mp4"
MET = T + "nyc_museum/nickgraynews_7483221752932470062.mp4"; HOTEL = T + "nyc_hotel/mr.harry.white_7305911589192895777.mp4"
CAB = T + "nyc_cab/aquisandrax_7211145647460781355.mp4"; BRIDGE = T + "nyc_bridge/nyc_kb_7186816798610885934.mp4"
THEATRE = T + "nyc_broadway/sassenach449_7492198798740131118.mp4"; MARQUEE = T + "nyc_payoff/timessquare.nyc_7155533745733258538.mp4"
BENCH = T + "nyc_pain/brooklynbridg_7053909892108799279.mp4"; HEMALI = T + "nyc_pain/hemali.mistry_7091420320992595206.mp4"
SPRAY = T + "nyc_pain/lifeonthewknd_7103879472721743150.mp4"
SUB_KB = T + "nyc_subway/nyc_kb_7444624897701104938.mp4"; SUB_AWAY = T + "nyc_subway/away_7292063761010134318.mp4"
SUB_SLOW = T + "nyc_subway/carterrodney_6990015792951676165.mp4"; SUB_FLOOD = T + "nyc_subway/foxweather_7122076954790219054.mp4"
GRATE = T + "nyc_winter/anastasiagerrans_7469157535799545134.mp4"; GRATE2 = T + "nyc_grates/johnnymurtaugh_7446400430873120043.mp4"
SLUSH = T + "nyc_winter/bethany_woodcock1_7610234818588052750.mp4"; SLIP = T + "nyc_winter/bigwezza_7013433132334451973.mp4"
SNOWDAY = T + "nyc_winter/ethanbarber.co_7431570426720947502.mp4"; NBC = T + "nyc_winter/nbcnewyork_7610088436187286798.mp4"
NYTO = T + "nyc_winter/nytoanywhere_7050610086867340590.mp4"; RTL = T + "nyc_winter/rtlaktuell_7610126598804688150.mp4"
RAIN = T + "nyc_rain/dylanwaalker_7053400436900121903.mp4"
PACK1 = T + "nyc_packing/cloiey_7291882864730213639.mp4"; PACK2 = T + "nyc_packing/maxieelise_7332662870708145450.mp4"
NURSE = T + "nyc_nurse/scrubsgonewild_7598626018449984799.mp4"

HOOK_TEXT = {"H1": (("HOKAS &", "ON CLOUDS"), ("ARE THE WORST SHOES", "FOR NEW YORK CITY")),
             "H2": (("YOU'LL REGRET", "PACKING"), ("HOKAS OR ON CLOUDS", "FOR YOUR NYC TRIP")),
             "H3": (("WHY NYC", "TOURISTS"), ("TAP OUT BY 2 PM",))}
END_CARD = (("HOLIDAY SALE", "60% OFF + FREE SHIPPING"), ("30-DAY MONEY-BACK GUARANTEE", "TAP BELOW TO SHOP 👟"))   # StefanBrain, 2026-12-01

SHOTS = {
 "H1": [(0, NICHOS, 67.0, {"keep": True}),                                 # a Hoka in one hand, an On in the other
        ("are the worst", TOM, 31.3, {"keep": True}),                      # Hokas on his feet, on concrete
        ("for New York", LONELY, 66.15, {"keep": True, "sp": 0.9}),        # the Empire State Building from the street
        ("I know that'll", PSA, 8.0, {}),                                  # a happy Hoka buyer with the box (was the AI doctor)
        ("but it is", KRISTA, 6.55, {}),                                   # the HOKA box: the brand
        ("It is the", RSW, 4.6, {"keep": True})],                          # the tall foam stack from behind: the design
 "H2": [(0, PSA, 20.0, {"keep": True}),                                    # new Hokas coming out of the box
        ("on Hokas or", PACK2, 37.25, {"keep": True}),                     # packing for the trip
        ("specifically for your", PACK2, 43.4, {}),                        # the bag filling up
        ("do not put", PACK2, 58.2, {"rev": True, "keep": True}),          # taking things back out of the suitcase (reverse)
        ("Those plush gym", ALEX, 9.02, {}),                               # a thick-soled Hoka rocking on its heel (was the AI doctor)
        ("forty minutes on", JAMIES, 23.4, {}),                            # treadmill
        ("not 20,000 steps", TOM, 31.3, {}),                               # Hokas on city concrete
        ("unforgiving city concrete.", NATIVE, 4.62, {"sp": 0.9})],                 # feet on a Manhattan crosswalk
 "H3": [(0, KATE, 48.15, {"keep": True}),                                  # a crowd of visitors on the crossing
        ("wearing Hokas or", NICHOS, 62.0, {"keep": True}),                # a Hoka and an On, right after the New York opener (v1 note)
        ("around two in", SHAYLA, 50.35, {"sp": 0.92}),                    # midday sun on the towers
        ("They'll be either", SPRAY, 0.3, {"crop": (0.13, 0.26, 0.74, 0.74)}),   # cooling spray on a sore foot, hotel floor
        ("or paying 40", CAB, 65.45, {}),                                  # back seat of a yellow cab, the meter
        ("because their feet", A + "lib/06_Pain Points/Female_Foot pain 02.MOV", 0.3, {})],   # rubbing a sore foot
 "P1": [(0, TOM, 18.85, {"sp": 0.93}),                                     # a runner in Hokas
        ("not for someone", KATE, 51.6, {}),                               # sightseeing: the Statue of Liberty from the water's edge
        ("When you are", SNOWDAY, 7.75, {"sp": 0.9}),                      # a Manhattan avenue
        ("you are not", GCT, 10.3, {}),                                    # Grand Central
        ("You are pounding", NATIVE, 6.95, {}),                            # feet on the crossing
        ("climbing three flights", SUB_KB, 105.0, {}),                     # up the subway stairs
        ("navigating cracked pavement", SHAYLA, 7.02, {"sp": 0.75}),        # cracked sidewalk under her sneakers
        ("standing in lines", BAGEL, 0.02, {"sp": 0.7}),                  # the line outside the bagel shop
        ("and doing it", SHAYLA, 59.5, {"sp": 0.8}),                      # still going, two friends mid-walk
        ("nine, sometimes ten", LONELY, 50.42, {"sp": 0.78}),              # sitting down, worn out
        ("Three things people", PACK2, 32.2, {}),                          # what you decide while packing (was the AI doctor)
        ("already in the", KATE, 46.35, {"sp": 0.9})],                              # already in the city: the crowd at the Bull
 "P2": [(0, KRISTA, 19.32, {"sp": 0.8, "super": ("#1 - SOFT FOAM", "PACKS FLAT")}),   # a new Hoka in the hand, all foam
        ("and those bouncy", SQUAT, 14.9, {"crop": SQ}),                    # the On pods, close
        ("With Hokas, that", SHOPT, 38.7, {}),                             # Hoka Clifton, the thick midsole
        ("is made to", SHOPT, 75.75, {"sp": 0.85}),                         # running in Hokas
        ("But New York", KATE, 14.14, {"sp": 0.75}),                         # block after block of row houses
        ("standing in line", BAGEL, 4.8, {}),                              # the bagel counter
        ("waiting on a", SUB_SLOW, 21.5, {}),                              # waiting on the platform
        ("and standing through", MET, 21.0, {}),                           # the Met
        ("because the line", MET, 24.05, {}),                              # the crowd in the hall
        ("when your feet", "gen/anim_foam.mp4", 0.3, {"z": 1.0}),          # 3D: foam packs flat under the foot
        ("And with On", CCH, 6.7, {"keep_text": True}),                    # On Cloudsurfer on foot (creator's brand label kept)
        ("compress down under", TFF, 82.4, {"crop": (0.16, 0.0, 0.68, 0.68)}),   # pods squeezed flat
        ("leaving your arch", A + "lib/06_Pain Points/Pain point_Pointing foot.mov", 1.0, {}),   # holding the arch
        ("right when you", A + "lib/06_Pain Points/Pain point_Pointing foot.mov", 11.0, {})],     # the same arch, on her toes
 "P3": [(0, NICHOS, 4.0, {"super": ("#2 - WOBBLE &", "SLIPPERY OUTSOLES")}),   # the Hoka pair next to the On pair
        ("were not built", SHAYLA, 35.5, {}),                              # a busy city street
        ("and winter hazards.", RTL, 5.5, {}),                             # the same streets in a snowstorm
        ("In New York,", KATE, 30.95, {}),                                 # Midtown towers
        ("walking across cracked", KATE, 26.5, {"sp": 0.9}),                       # feet on the sidewalk
        ("stepping off icy", SLUSH, 2.0, {"crop": (0.12, 0.3, 0.7, 0.7)}), # slush puddle at the curb
        ("and hurrying down", SUB_KB, 131.5, {}),                          # subway stairs
        ("You want to", GCT, 4.9, {}),                                     # step after step, from above
        ("With Hokas, that", RSW, 9.2, {}),                                # the tall stack on foot
        ("shifts your balance,", RSW, 14.82, {"sp": 0.78}),                # heel-to-toe on that stack
        ("wobble over frozen", NBC, 8.5, {}),                              # unsteady feet in the slush, Times Square
        ("and putting extra", SN + "Broll massaging leg back view.mov", 1.0, {}),   # strain: calves and ankles
        ("on your knees", SN + "Senior massaging knees.mov", 0.3, {}),     # knees
        ("Plus, all that", KRISTA, 23.5, {}),                               # lifting those thick soles
        ("over twenty thousand", LONELY, 91.15, {}),                        # the step counter at the end of the day
        ("And with On", NICHOS, 46.0, {}),                                 # the pod outsole, turned to the camera
        ("turn into literal", SLIP, 0.5, {}),                              # slipping on an icy sidewalk
        ("the second winter", T + "nyc_winter/michaelrapaport_7601933146485034253.mp4", 30.0, {"crop": (0.0, 0.22, 0.78, 0.78)}),   # grey slush piled on the street
        ("or freezing rain", RAIN, 3.4, {}),                               # rain on the street at night
        ("polished station tile", SUB_FLOOD, 6.0, {"crop": (0.2, 0.0, 0.6, 0.6)}),   # water on the platform tile
        ("metal subway grates.", GRATE, 3.0, {}),                          # walking over the grates
        ("That is where", L4 + "OSCS_Slip Resistant 03.MOV", 2.2, {}),     # a slip-resistant outsole (was the AI doctor)
        ("You want a", SN + "Broll showing outsole of the shoes while being worn.mov", 0.5, {}),
        ("not an unstable", SLIP, 14.5, {}),                               # slipping on icy steps
        ("on freezing streets.", RTL, 20.55, {"sp": 0.88})],               # a frozen street corner
 "P4": [(0, TOEBOX, 10.0, {"super": ("#3 - NARROW TOE BOX", "& BLISTERS")}),   # foot wider than the insole
        ("and it does", SQUAT, 39.0, {"crop": SQ, "fx": 0.3}),             # a finger on the On toe box: no give
        ("On Clouds are", VALLEY, 6.6, {}),                                # lacing an On tight
        ("and Hokas taper", TOM, 2.75, {"sp": 0.72}),                      # the Hoka toe from above, being laced
        ("If they squeeze", TOEBOX, 32.5, {}),                             # toes squeezed together
        ("before you have", HOTEL, 0.0, {}),                               # the hotel room, morning
        ("that is not", HOTEL, 3.15, {}),                                  # still in the room
        ("After hours of", SHAYLA, 1.7, {"keep_text": True, "sp": 0.75}), # the walk tracker: 15.69 miles of Manhattan
        ("eight to ten", LONELY, 55.7, {}),                                # between the towers
        ("your feet naturally", "gen/anim_toes.mp4", 0.3, {"z": 1.0}),     # 3D: toes swell inside the shoe
        ("the only thing", HEMALI, 2.5, {}),                               # it is all she can think about
        ("Your toes feel", A + "lib/12_Animations/Bunion Animation.mp4", 0.6, {}),   # pressure on the toes (owned animation)
        ("rubbing blisters with", HEMALI, 27.3, {}),                       # the blister
        ("You are loosening", SHOPT, 61.8, {}),                            # hands on the laces, on a park bench
        ("and you have", DIMSUM, 3.0, {}),                                 # dinner
        ("and a Broadway", MARQUEE, 0.0, {})],                             # Broadway marquees
 "P5": [(0, L7 + "OSCS_Montage 02.mov", 0.5, {}),                          # the reveal: our shoe in hand
        ("opposite of a", L9 + "OSCS_Wearing Shoes 01.mov", 8.0, {}),
        ("made for people", L9 + "Larissa_Mom_Wearing shoes 01.MOV", 3.0, {}),
        ("nurses,", NURSE, 0.0, {}),                                       # nurse on the ward
        ("and travelers who", OT + "female traveller walking in the airport with holding the luggage.MOV", 1.2, {}),
        ("the trip they", OT + "female traveller showing off shoes on top of a luggage.MOV", 0.3, {}),
        ("A roomy toe", L2 + "OSCS_Wide Toe Box 04.mov", 1.0, {}),
        ("instead of getting", L2 + "OSCS_Wide Toe Box 01.mov", 3.0, {}),
        ("A flexible stretch", L3 + "Brianna_Nurse_Showing fabric 01.mov", 8.0, {}),
        ("as they swell", L3 + "OSCS_Fabric 01.MOV", 5.0, {}),
        ("Comfortable cushioning and", L1 + "OSCS_Cushion 01.MOV", 1.0, {}),           # cushioned insole with the arch
        ("work together underfoot", A + "misc/sole new final.mp4", 0.6, {"z": 1.0}),   # owned animation of the sole
        ("so the support", L1 + "OSCS_Arch Support 04.MOV", 5.0, {}),
        ("paired with a", L4 + "OSCS_Nurse_Slip Resistant 01.MOV", 8.0, {}),
        ("for added traction", N1 + "Nurse_Stepping on wet ground.MOV", 0.3, {}),      # our shoe on wet pavement
        ("subway stairs, and", N2 + "OSCS_Walking downstairs 01.mov", 0.3, {})],        # our shoe going down outdoor steps
 "P6": [(0, SUB_SLOW, 24.32, {"sp": 0.85}),                                # done for the day, hands on her head on the platform
        ("person cutting the", KATE, 3.55, {}),                               # heading down into the subway while it is still light
        ("sitting on a", KATE, 41.95, {"sp": 0.78}),                        # SoHo, everyone on the move
        ("everyone else explore,", SHAYLA, 39.42, {"sp": 0.78}),            # everyone else out exploring
        ("or tapping out", CAB, 59.5, {}),                                 # getting into the cab
        ("back to the", HOTEL, 6.5, {}),                                   # back on the hotel bed
        ("You want to", BRIDGE, 19.0, {}),                                 # walking the Brooklyn Bridge
        ("exploring every neighborhood,", DUMBO, 0.3, {}),                 # Dumbo
        ("and there when", THEATRE, 2.0, {"keep_text": True})],            # in the seat before the curtain
 "P7": [(0, L7 + "Larissa_Mom_Showing 3 OSCS.MOV", 0.8, {}),               # the range
        ("Comfortwear is 60%", L7 + "OSCS_Montage 01.mov", 0.5, {}),
        ("sitewide with free", A + "lib/10_Miscellaneous/OSCS_Package Delivery.mp4", 1.85, {}),  # the box at the door
        ("and they are", A + "misc/Dr. Jesse BROLL/Just smiling to the camera 2.MP4", 2.0, {}),   # the brand's own doctor creator
        ("You get thirty", N1 + "OSCS_Female_Receiving CW shoes.MOV", 0.2, {}),
        ("with a full", L7 + "Larissa_Mom_Holding shoes 03.MOV", 0.2, {}),
        ("Put them through", L8 + "OSCS_Female_Walking outdoor.MOV", 14.0, {}),
        ("If they are", OT + "opening comfortwear shoebox.MOV", 11.5, {}),
        ("Tap below and", OT + "topview of the shoes.MOV", 2.0, {}),
        ("before you pack", OT + "packing ortho stretch in carryon.mp4", 3.6, {}),              # our shoes going into the carry-on
        ("York.", L7 + "OSCS_Montage 11.MOV", 1.0, {"end": True, "dt": 0.7})],
}

def anchor(sec, phrase, cur):
    ws = WORDS[sec]; toks = [t for t in (norm(t) for t in phrase.split()) if t][:3]
    for i in range(cur, len(ws) - len(toks) + 1):
        if [norm(w["w"]) for w in ws[i:i + len(toks)]] == toks:
            n = sum(1 for k in range(i) if [norm(w["w"]) for w in ws[k:k + len(toks)]] == toks) + 1
            return i, (" ".join(w["w"] for w in ws[i:i + len(toks)]) + (f"#{n}" if n > 1 else ""))
    raise KeyError(f"{sec}: {phrase} after {cur}")

def build_shots(hook):
    out = []
    for sec in [hook] + [f"P{i}" for i in range(1, 8)]:
        cur = 0
        for k, (ph, src, ss, ex) in enumerate(SHOTS[sec]):
            if ph == 0: i, w = 0, 0
            else: i, w = anchor(sec, ph, cur)
            cur = i + 1
            fx = {"zoom": (1.04, 1.09)}
            if "crop" in ex: fx["crop"] = ex["crop"]
            if "z" in ex: fx["zoom"] = (ex["z"], ex["z"] + 0.04)
            for kk in ("fy", "fx", "rev"):
                if kk in ex: fx[kk] = ex[kk]
            if "sp" in ex: fx["speed"] = ex["sp"]           # mild slow motion (0.75-0.95) so a short take holds the full shot
            s = {"sec": sec, "w": w, "sb": f"{sec}_{k + 1:02d}", "src": src, "ss": ss, "fx": fx}
            for kk in ("keep", "keep_text", "super", "dt"):
                if ex.get(kk): s[kk] = ex[kk]
            if sec == hook: s.update(hook=HOOK_TEXT[hook], hook_until=HOOK_UNTIL, hook_y=ex.get("hook_y", 1450))
            if ex.get("end"): s.update(hook=END_CARD, hook_y=900, nocap=True, keep=True, stickers=[{"img": "ARROW", "x": 540, "y": 1330, "t0": 0.4, "sc": 1.0}])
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
        sh = build_shots(h)
        c = collections.Counter((s["src"], round(s["ss"])) for s in sh); c2 = collections.Counter(s["src"] for s in sh)
        print(h, len(sh), "shots; same in-point twice:", [k for k, v in c.items() if v > 1], "| clips with several scenes:", {k.split("/")[-1][:22]: v for k, v in c2.items() if v > 1})
