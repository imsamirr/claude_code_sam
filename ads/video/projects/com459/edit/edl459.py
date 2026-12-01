"""COM459 v2 "Hokas and On Clouds are the worst shoes for Japan" (2026-12-01): offer update + the polish asked for on its sister ad COM458.
Same structure and Japan UGC as v1 (the user: "the Japan was really good"). What changed:
 - Offer: Holiday Sale 60% off sitewide + free shipping, 30-day money-back guarantee (StefanBrain P7 + end card). No price, no 40% stickers, no COM376 end card.
 - No AI podiatrist: her seven lines are covered with real footage (review: the avatar "doesn't carry authority"; house lesson from COM429 v2).
 - One transition style (the engine's 4-frame dissolve on every cut), minimum shot 1.5 s, every shot one continuous take (edit/cutcheck.py on the render).
 - No recognisable shot twice in one cut; every shot shows the thing its words name.
 - Hook text: small label in the top safe area, 0:00-0:03 only. Top text otherwise only for the three numbered points.
Each tuple: (anchor = first words of the VO phrase the shot starts on, source, in-point, extra)."""
import json, re
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent
MUSIC_DB = -17.0                 # quiet bed under a calmer read
SUPER_MAX = 3.6
LABEL_NOCAP = {"H1"}             # H1's label is the spoken line itself: no subtitle under it (never the same words twice on screen)
norm = lambda x: re.sub(r"[^a-z0-9']", "", x.lower())
WORDS = {}
for take in ("H1", "H2", "H3", "bodyA", "bodyB"):
    for sec, ws in json.load(open(E / "vo3" / f"{take}_final.json"))["sections"].items(): WORDS[sec] = ws

A = "assets/"
OT = A + "misc/Others/Broll "; NU = A + "misc/Nurses/Broll "
L1, L2, L3, L4, L5, L7, L9 = (A + "lib/" + d + "/" for d in ("01_Cushion and Arch Support", "02_Wide Toe Box", "03_Adaptive Stretch Fabric",
                                                              "04_Slip-resistant", "05_Slip On", "07_Montage", "09_Lifestyle"))
T = "tiktok/"; C8 = "../com458/tiktok/"
RAE = T + "hoka/raechelmariephoto_7339875170321976606.mp4"          # packing for 6 weeks in Japan: white Hokas by the suitcase
KK = T + "oncloud/kristinakaylaa_7354530743063792939.mp4"            # creator showing off her new On Clouds
NIC = C8 + "hoka/nichos.home_7551553313515261198.mp4"                # Hoka + On Cloud side by side
SHT = C8 + "hoka/shoptoday_7591977597106490638.mp4"                  # mint Hoka Clifton
RSW = C8 + "hoka/runningshoesworld_7483517265959390487.mp4"          # Hoka Bondi stack, dark set
ALX = C8 + "hoka/alexfilitti_7450848268331928854.mp4"
KRI = C8 + "hoka/krista_detulio_7259436047388445995.mp4"
TFF = C8 + "oncloud/thatfitfriend_7483260646092475694.mp4"           # On Cloud on foot / outsole pods
TVA = C8 + "oncloud/thevalley.ph_7484547053314395399.mp4"
CCH = C8 + "oncloud/cchungy__7214168808423050538.mp4"
MIK = C8 + "oncloud/mikey.mitch_7315517795066826027.mp4"
BFG = C8 + "toebox/barefootshoeguide_7515486466978434350.mp4"
PPK = T + "jp_fushimi/permanentlypacked_7560344188500315414.mp4"     # Fushimi Inari walk
KAA = T + "jp_winter/kaaatastrophe_7368524673115589893.mp4"          # Tokyo in snow
LBT = T + "jp_tiles/littlebigtokyo_7195925655643639045.mp4"          # rainy Shinjuku
JIN = T + "jp_steps/jin1495__7474470941687418119.mp4"
FRM = T + "jp_tiles/framessbynia_7284198025424063776.mp4"
MVS = T + "jp_pain/mvshelle_7528084781142166814.mp4"
TAY = T + "jp_pain/taylortakesprague_7364318564121087275.mp4"
RIL = T + "jp_pack/rileejsmith_7564913888785960222.mp4"
RSWC = (0.0, 0.22, 0.78, 0.78)        # keeps the reviewer's sticker (top right) out of frame
BFGC = (0.0, 0.52, 0.54, 0.48)        # toes and insoles only: the New Balance pairs above them stay out of a Hoka / On section

HOOK_LABEL = {"H1": "Hokas & On Clouds are the worst shoes for Japan", "H2": "Stop packing Hokas and On Clouds for Japan",
              "H3": "The #1 footwear mistake travelers make in Japan"}                       # v1 hook lines (StefanBrain), now as a small 3 s label
N1 = ("#1 - SOFT FOAM PACKS FLAT", "WHILE STANDING 📉"); N2 = ("#2 - DANGEROUS ON SLICK", "TILES, ICE & SNOW ❄️"); N3 = ("#3 - NARROW TOE BOXES", "CRUSH SWELLING FEET 🦶")
END_CARD = (("HOLIDAY SALE: 60% OFF", "SITEWIDE + FREE SHIPPING"), ("30-DAY MONEY-BACK GUARANTEE", "PODIATRIST-RECOMMENDED"))   # StefanBrain, chat 7158c9f2 (2026-12-01)

SHOTS = {
 "H1": [(0, RAE, 5.0, {"keep": True}),                                                     # a white Hoka lifted next to the Japan suitcase
        ("you can pack", T + "jp_travel/lifeofjazz___7501236044692540694.mp4", 3.0, {}),   # Shibuya crossing
        ("I know that'll", KK, 35.5, {}),                                                  # a fan holding up her On Clouds (was the AI doctor)
        ("but it is", NIC, 20.5, {}),
        ("It is the", KRI, 19.4, {})],                                                     # the Hoka itself: "the design",                                                     # both shoes held up, soles to camera: "the design"
 "H2": [(0, RAE, 14.0, {"keep": True}),                                                    # row of white sneakers by the suitcase
        ("for Japan because", T + "jp_travel/lifeofjazz___7501236044692540694.mp4", 3.0, {}),
        ("the best walking", KK, 35.5, {}),
        ("take them out", RAE, 31.5, {})],                                                 # hand lifts the Hoka away from the suitcase (was the AI doctor)
 "H3": [(0, T + "jp_travel/theglobaladventurist_7488853366542568746.mp4", 3.6, {"keep": True}),   # Haneda arrivals
        ("before flying to", RAE, 14.0, {}),
        ("$160 running shoes", KRI, 6.6, {}),                                              # Hoka unboxing
        ("like Hokas or", NIC, 63.0, {}),
        ("You think you", KK, 35.5, {}),                                                   # (was the AI doctor)
        ("but you're setting", C8 + "nyc_pain/lifeonthewknd_7103879472721743150.mp4", 0.3, {})],  # sore foot being sprayed
 "P1": [(0, ALX, 9.0, {"keep": True}),                                                    # a Hoka on foot, heel view
        ("forward for forty", C8 + "nyc_run/velljko_7269622580766854446.mp4", 9.2, {"crop": (0.2, 0.46, 0.54, 0.54)}),     # runner heading out
        ("not for someone", T + "jp_kyoto/kayg.fit_7498855915282615582.mp4", 0.0, {}),     # walker under the torii
        ("steps across Japan.", T + "jp_train/ciramissa_7369605178770689288.mp4", 0.0, {}),  # Shinkansen arriving
        ("When you are", T + "jp_travel/dylannmahoney_7460633481379450130.mp4", 10.0, {}),  # Tokyo: Shibuya scramble
        ("Kyoto, or Osaka,", T + "jp_kyoto/wheresarya_7159522589449178369.mp4", 0.0, {}),   # Kyoto: Yasaka pagoda
        ("you are not", T + "jp_travel/fassounds.music_7374998795144269061.mp4", 9.0, {}),  # Osaka street from above
        ("You are climbing", T + "jp_steps/akumaru0415_7592550587808402706.mp4", 12.0, {}),  # the long station staircase
        ("walking miles across", T + "jp_station/ashleyinjapan_7110948439164276011.mp4", 3.5, {}),
        ("standing on packed", T + "jp_train/fkndeliciousness_7272289305257659691.mp4", 3.0, {}),
        ("and navigating hard", LBT, 4.0, {}),                                            # travellers dragging suitcases over pavement
        ("sometimes ten hours", T + "jp_night/djangel23_7390499459597192454.mp4", 10.7, {}),  # still out at night
        ("Three things people", T + "jp_travel/rileejsmith_7564913888785960222.mp4", 138.5, {}),  # packing (was the AI doctor)
        ("they are already", T + "jp_hotel_c/wasinee1985_7486411382355758343.mp4", 141.3, {})],   # Shinjuku from the hotel window
 "P2": [(0, CCH, 6.5, {"super": N1}),                                                      # On Cloudsurfer tried on in the store
        ("does not tell", TVA, 0.6, {}),                                                  # new Hokas in the box (was the AI doctor)
        ("Hokas use thick,", SHT, 35.5, {}),
        ("bounce a runner", SHT, 43.4, {}),
        ("But in Japan,", T + "jp_train/fkndeliciousness_7272289305257659691.mp4", 12.5, {}),
        ("waiting in line", T + "jp_lines/tomatojen_7503892099700444424.mp4", 1.5, {}),
        ("and standing on", T + "jp_travel/rjportales_7317055552327126315.mp4", 0.0, {}),
        ("That soft foam", "gen/anim_foam.mp4", 0.2, {"z": 1.0}),
        ("And On Clouds", TFF, 66.6, {}),
        ("that compress under", TFF, 79.0, {}),
        ("Once that cushioning", RSW, 3.0, {"crop": RSWC}),                                            # heel loading the Hoka foam
        ("your arches sink,", "gen/anim_foam.mp4", 2.4, {"z": 1.22, "fy": 0.75}),          # close on the arch
        ("right when your", T + "jp_kyoto/permanentlypacked_7560344188500315414.mp4", 17.7, {})],
 "P3": [(0, NIC, 4.0, {"super": N2}),                                                      # the two shoes side by side
        ("were not built", T + "jp_winter/_fairydiaries__7323537852472511751.mp4", 3.8, {}),   # Shibuya in snowfall
        ("In Japan, you", FRM, 3.0, {}),                                                   # metro platform tiles
        ("across polished subway", T + "jp_tiles/weareticker_7405755458952121608.mp4", 5.0, {}),
        ("metal train grates,", T + "jp_walk/tokyocheapo_7545810819833941256.mp4", 7.5, {}),  # station ticket gates
        ("stone temple steps.", PPK, 55.9, {}),                                            # stone steps under the torii
        ("And with winter", T + "jp_winter/lovemari.japan_7483482820078243080.mp4", 3.2, {}),
        ("surfaces get wet,", LBT, 10.2, {}),
        ("and covered in", KAA, 38.0, {}),                                                 # slush-covered sidewalk
        ("The massive soles", RSW, 15.5, {"crop": RSWC}),
        ("make your feet", RAE, 43.0, {}),                                                # the thick Hoka sole held up
        ("wobbling over every", JIN, 3.0, {}),                                             # traveller lurching down the station stairs
        ("and putting strain", NU + "female going down in stairs in pain.MOV", 1.0, {}),   # (was the AI doctor)
        ("And the smooth,", TFF, 20.5, {}),
        ("hollow pods on", TFF, 86.3, {}),
        ("almost no grip", MIK, 11.4, {}),                                                # On Clouds stepping into snow
        ("One slip on", KAA, 48.0, {}),                                                    # staff scraping ice off the platform edge
        ("or wet tile", C8 + "nyc_winter/bigwezza_7013433132334451973.mp4", 0.2, {}),      # a real slip
        ("That is where", OT + "showing outsole of the shoes.MOV", 1.0, {}),
        ("You need real", L4 + "OSCS_Slip resistant 01.mp4", 3.0, {}),
        ("not an unstable", RSW, 9.0, {"crop": RSWC})],
 "P4": [(0, KRI, 23.5, {"super": N3}),
        ("and the upper", TFF, 14.0, {}),
        ("Both Hokas and", NIC, 44.0, {}),
        ("with rigid, tapered", BFG, 9.2, {"crop": BFGC}),
        ("meant to lock", SHT, 62.0, {}),                                                  # lacing the Hoka down tight
        ("But after walking", C8 + "nyc_hoods/lonelyplanet_7489594060038999302.mp4", 91.3, {"z": 1.0}),   # the step counter
        ("steps on hard", T + "jp_tiles/kwinnhome_7340682184409320746.mp4", 8.0, {}),
        ("your feet naturally", "gen/anim_toes.mp4", 0.2, {"z": 1.0}),
        ("When your toes", A + "lib/06_Pain Points/Pain point_Putting rubberband on toes.MOV", 6.0, {}),                                                 # toes squeezed over the narrow insole
        ("that friction leads", "gen/anim_toes.mp4", 1.7, {"z": 1.15}),                    # (was the AI doctor)
        ("and throbbing nerve", NU + "nurse in pain while massaging foot.MOV", 1.0, {}),
        ("If your shoes", TVA, 33.6, {}),                                                  # pulling the laces loose
        ("on a bench", T + "jp_shrine/japan_walker__7427028538974375186.mp4", 2.4, {}),
        ("when you still", T + "jp_shrine/permanentlypacked_7560344188500315414.mp4", 14.7, {})],
 "P5": [(0, L7 + "Larissa_Mom_Showing 3 OSCS.MOV", 1.0, {"keep": True}),                         # the reveal starts on our shoes
        ("of an athletic", L9 + "OSCS_Wearing Shoes 01.mov", 8.0, {}),
        ("They did not", C8 + "nyc_run/velljko_7269622580766854446.mp4", 23.4, {}),
        ("They built it", OT + "female walking outside.mov", 25.0, {}),
        ("nurses, healthcare workers,", NU + "nurse pushing an elderly in a wheelchair while wearing CW shoes.MOV", 5.0, {}),
        ("and travelers who", OT + "female traveller walking in the airport with holding the luggage.MOV", 1.0, {}),
        ("the trip they", T + "jp_walk/japanlikealocal_7378570945432128810.mp4", 7.0, {}),
        ("A roomy, wide", L2 + "OSCS_Nurse_Wide Toe Box 01.MOV", 10.0, {}),
        ("toes spread out", L2 + "OSCS_Wide Toe Box 04.mov", 1.0, {}),
        ("so you stay", T + "jp_walk/cassakating_7218502496266833153.mp4", 16.95, {}),
        ("A flexible stretch", L3 + "OSCS_Fabric 01.MOV", 1.0, {}),
        ("gives your feet", L3 + "OSCS_Fabric 02.MOV", 1.0, {}),
        ("And built-in structural", NU + "nurse showing insole the shoes.MOV", 15.0, {}),
        ("holds your feet", L1 + "OSCS_Arch Support 04.MOV", 2.0, {}),
        ("paired with a", L4 + "OSCS_Nurse_Slip Resistant 01.MOV", 6.0, {}),
        ("wet pavement, and", T + "jp_walk/urfavlatte___7372597980332969221.mp4", 38.0, {})],
 "P6": [(0, T + "jp_payoff/itchban_7339478823727009032.mp4", 8.1, {}),                     # Mt Fuji from the plane
        ("Japan to make", T + "jp_payoff/celinelinarte_7322560044573248799.mp4", 19.35, {}),
        ("not to sit", MVS, 0.0, {}),                                                      # hotel bed, bandaged feet
        ("You do not", TAY, 3.6, {}),                                                      # hobbling, gripping the rail
        ("telling everyone else", T + "jp_kyoto/permanentlypacked_7560344188500315414.mp4", 1.0, {}),   # the group walking on ahead
        ("while you look", T + "jp_train/erynkrouse_7129975694724959530.mp4", 10.5, {}),
        ("You want to", T + "jp_fushimi/twinsauce_7291673642289630507.mp4", 0.5, {}),
        ("exploring the night", T + "jp_night/tokyo_aesthetic.jp_7269454690574683394.mp4", 0.2, {}),
        ("and still feeling", T + "jp_night/nom_life_7167559927089728814.mp4", 3.85, {}),   # couple strolling the lantern alley at night
        ("the last train", T + "jp_night/ogu_from_japan_7464584650128837906.mp4", 0.0, {})],
 "P7": [(0, L7 + "OSCS_Montage 02.mov", 1.0, {"keep": True}),                                    # the offer starts on the product
        ("sixty percent off", L7 + "OSCS_Montage 01.mov", 0.5, {}),
        ("plus free shipping.", OT + "picking up packed CW shoes outdoor.mp4", 5.0, {}),   # the delivered package
        ("They are podiatrist-recommended,", A + "misc/Dr. Jesse BROLL/Just smiling to the camera 2.MP4", 1.0, {"hx": 0.38}),   # our own doctor b-roll, no name shown
        ("and every pair", OT + "opening comfortwear shoebox.MOV", 4.0, {}),               # the Comfort Wear bag in the box
        ("thirty-day money-back guarantee.", L9 + "Larissa_Mom_Wearing shoes 01.MOV", 3.0, {}),
        ("Order a pair", OT + "female traveller putting on shoes.MOV", 1.0, {}),
        ("your longest walking", OT + "top view walking outside while the shoes on.mov", 1.0, {}),
        ("at home before", OT + "packing ortho stretch in carryon.mp4", 0.5, {}),          # our shoes going into the carry-on
        ("If they do", OT + "female traveller showing off shoes on an airport bench.MOV", 1.0, {}),
        ("send them back", OT + "putting box in counter.MOV", 0.5, {}),
        ("Tap below to", OT + "female traveller showing off shoes at the airport.MOV", 0.5, {}),
        ("before you pack", OT + "close up view of the shoes while on top of a luggage.MOV", 1.0, {"end": True})],
}
BODY = [f"P{i}" for i in range(1, 8)]

def anchor(sec, phrase, cur):
    ws = WORDS[sec]; toks = [t for t in (norm(t) for t in phrase.split()) if t][:3]
    for i in range(cur, len(ws) - len(toks) + 1):
        if [norm(w["w"]) for w in ws[i:i + len(toks)]] == toks:
            n = sum(1 for k in range(i) if [norm(w["w"]) for w in ws[k:k + len(toks)]] == toks) + 1
            return i, (" ".join(w["w"] for w in ws[i:i + len(toks)]) + (f"#{n}" if n > 1 else ""))
    raise KeyError(f"{sec}: {phrase} after {cur}")

def build_shots(hook):
    out = []
    for sec in [hook] + BODY:
        cur = 0
        for k, (ph, src, ss, ex) in enumerate(SHOTS[sec]):
            if ph == 0: i, w = 0, 0
            else: i, w = anchor(sec, ph, cur)
            cur = i + 1
            fx = {"zoom": (1.04, 1.09)}
            if "crop" in ex: fx["crop"] = ex["crop"]
            if "z" in ex: fx["zoom"] = (ex["z"], ex["z"] + 0.04)
            if "fy" in ex: fx["zc"] = (540, 1920 * ex["fy"])
            if "hx" in ex: fx["fx"] = ex["hx"]                      # horizontal window on a 16:9 source (keeps a book title on the shelf out of frame)
            s = {"sec": sec, "w": w, "sb": f"{sec}_{k + 1:02d}", "src": src, "ss": ss, "fx": fx}
            if ex.get("keep"): s["keep"] = True
            if ex.get("super"): s["super"] = ex["super"]
            if sec == hook: s.update(label=HOOK_LABEL[hook], label_until=3.0, lnocap=hook in LABEL_NOCAP)
            if ex.get("end"): s.update(hook=END_CARD, hook_y=900, nocap=True, stickers=[{"img": "ARROW", "x": 540, "y": 1330, "t0": 0.4, "sc": 1.0}])
            out.append(s)
    return out

def sections():
    return [(s["sec"], s["w"], None, s["super"]) for s in build_shots("H1") if s.get("super")]

if __name__ == "__main__":
    import collections, os
    for h in ("H1", "H2", "H3"):
        sh = build_shots(h); c2 = collections.Counter(s["src"] for s in sh)
        miss = sorted({s["src"] for s in sh if not any((b / s["src"]).exists() for b in (P, P.parent / "sciatica_v1", P.parent / "com458"))})
        print(h, len(sh), "shots; clips used more than once:", {k.split("/")[-1][:28]: v for k, v in c2.items() if v > 1}, "\n  MISSING:", miss)
