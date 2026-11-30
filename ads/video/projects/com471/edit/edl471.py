"""COM471 Pixar Europe Travel ("The Cobblestone Betrayal"). Copy: StefanBrain (pixar3/PIXAR_FINAL_COPY.md).
Shot plan: StefanBrain production table (pixar3/PIXAR_PRODUCTION_v2.md) adapted to the clips we generated; real footage
carries the second half (Hybrid Bridge). Persona: Margaret, 61, bucket-list traveller."""
import sys, json
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent
sys.path.insert(0, str(P.parent / "pixar3")); import pixar_edl as X
MUSIC_DB, SUPER_MAX = -15.0, 3.0
WORDS = X.load_words(E)
L, M, N, O = "lib/", "misc/", "misc/Nurses/", "misc/Others/"
G = lambda i: f"gen/{i}.mp4"
HOOKS = {
 "H1": [("This woman spent", G("V471_h1"), 0.0, {}), ("only to spend", G("V471_c02"), 3.0, {}), ("steps of the", G("V471_h1"), 4.5, {"zoom": (1.08, 1.16)})],
 "H2": [("Travel blogs told", G("V471_h2"), 0.0, {}), ("to pack thick", G("V471_h2"), 3.0, {}), ("Here is the", G("V471_c01"), 4.0, {})],
 "H3": [("Nothing tests a", G("V471_h3"), 0.0, {}), ("walk three blocks", G("V471_h3"), 3.5, {}), ("because your walking", G("V471_c02"), 4.5, {})],
}
VFX = M + "Ortho shoe 3D VFX full animation revised final.mp4"
BODY = {
 "P1": [("Those ancient cobblestones", G("V471_c01"), 0.0, {}), ("charming in photos,", G("V471_c01"), 1.6, {}), ("but under a", G("V471_c01"), 2.8, {"zoom": (1.1, 1.18)}),
        ("they are an", G("V471_c01"), 5.2, {}), ("And that two-hundred-dollar", G("V471_h2"), 1.5, {}), ("trendy cloud sneakers", G("V471_h2"), 4.0, {}),
        ("It was secretly", G("V471_c02"), 0.5, {})],
 "P2": [("Soft memory foam", G("V471_c03"), 0.0, {}), ("running stacks feel", G("V471_c03"), 2.0, {}), ("in the boutique", G("V471_c03"), 4.5, {}),
        ("But after three", G("V471_h3"), 4.5, {}), ("soft foam collapses", G("V_foam"), 0.0, {}), ("continuous body weight", G("V_foam"), 2.6, {}),
        ("It pancakes down", G("V_foam"), 4.2, {}), ("thin, dead wafer", G("V_foam"), 6.2, {"zoom": (1.1, 1.2)})],
 "P3": [("Once that foam", G("V_heel"), 0.0, {}), ("every uneven stone", G("V_heel"), 1.8, {}), ("straight into the", G("V_foam"), 6.2, {"zoom": (1.1, 1.2)}),
        ("while the arch", G("V_perry"), 0.0, {}), ("like a frayed", G("V_perry"), 2.5, {}), ("trying to maintain", G("V_perry"), 5.0, {}),
        ("That is why", G("V471_c02"), 4.8, {}), ("felt like fire", G("V471_h1"), 2.0, {}), ("before lunch", G("V471_h1"), 5.5, {"zoom": (1.1, 1.2)})],
 "P4": [("The mistake is", G("V_weight"), 0.0, {}), ("Soft foam always", G("V_weight"), 2.0, {}), ("Mature feet need", G("V_weight"), 4.6, {})],
 "P5": [("This is ComfortWear", G("V471_c08"), 0.0, {})],
 "P6": [("Engineered with built-in", G("V_rocker"), 0.0, {}), ("designed to hold", VFX, 20.0, {}), ("all day long", VFX, 22.5, {}),
        ("providing solid stability", VFX, 15.0, {}), ("ancient, uneven cobblestones", N + "Broll topview walking with CW shoes on.MOV", 2.0, {}),
        ("Underneath, the rocker", G("V_rocker"), 4.0, {}), ("rolls each step", G("V_rocker"), 6.0, {}),
        ("taking the pounding", O + "Broll showing arch on shoe heel to toe .MOV", 1.0, {}),
        ("with every stride", N + "Broll topview of the shoes walking outside.MOV", 1.0, {})],
 "P7": [("And the breathable", L + "03_Adaptive Stretch Fabric/OSCS_Fabric 02.MOV", 1.0, {}), ("gently relaxes over", L + "03_Adaptive Stretch Fabric/OSCS_Fabric 01.MOV", 6.5, {}),
        ("and swollen afternoon", O + "Broll female traveller showing off shoes while sitting on an airport bench.MOV", 1.0, {}),
        ("without pinching", O + "Broll close up view of the shoes while on top of a luggage.MOV", 0.5, {})],
 "P8": [("Doctor-recommended, podiatrist-recommended,", "S:S_doc", 0.0, {"keep": True}), ("podiatrist-recommended, and trusted", "S:S_pod", 0.0, {"keep": True}),
        ("and trusted by", M + "5 star reviews.px.mp4", 3.0, {"keep_text": True}),
        ("They are even", "S:S_hsa", 0.0, {})],
 "P9": [("Right now, our", G("V471_c10"), 0.0, {}), ("get sixty percent", G("V471_c10"), 4.0, {}),
        ("plus free shipping", O + "Broll close up view of the purple shoes outdoor while holding it.px.mp4", 1.0, {}),
        ("Every pair is", "S:S_guar", 0.0, {}), ("If you do", L + "NEW CLIPS 02/Senior_Walking 01.mov", 1.0, {}),
        ("send them back", L + "07_Montage/Larissa_Mom_Holding shoes 02.MOV", 1.0, {})],
 "P10": [("Tap the link", L + "07_Montage/OSCS_Montage 01.mov", 0.5, {})],
}
# supers: StefanBrain's own super text, only on real beats (house style)
SUPERS = {("P2", "Soft memory foam"): ("FEELS GREAT IN THE STORE",), ("P2", "soft foam collapses"): ("FOAM COLLAPSES", "UNDER WEIGHT"),
          ("P3", "Once that foam"): ("HEEL TAKES EVERY IMPACT",), ("P4", "Mature feet need"): ("YOU NEED", "STRUCTURAL SUPPORT"),
          ("P5", "This is ComfortWear"): ("MEET COMFORTWEAR ORTHO",),
          ("P8", "Doctor-recommended, podiatrist-recommended,"): ("DOCTOR-RECOMMENDED",), ("P8", "podiatrist-recommended, and trusted"): ("PODIATRIST-RECOMMENDED",),
          ("P8", "and trusted by"): ("500,000+ CUSTOMERS",), ("P8", "They are even"): ("HSA & FSA ELIGIBLE",),
          ("P9", "Right now, our"): ("BLACK FRIDAY SALE:", "60% OFF + FREE SHIPPING"), ("P9", "Every pair is"): ("30-DAY", "MONEY-BACK GUARANTEE")}
SC = {r["id"]: r for r in json.load(open(E / "vo_script.json"))}
HOOK_TEXT = {h: X.card(SC[h]["card_red"], SC[h]["card_black"]) for h in ("H1", "H2", "H3")}
END_CARD = (("60% OFF SITEWIDE", "+ FREE SHIPPING"), ("30-DAY MONEY-BACK GUARANTEE", "ENDS DEC 5 · TAP BELOW 👇"))
build_shots, sections = X.make(P, WORDS, HOOKS, BODY, SUPERS, HOOK_TEXT, END_CARD)
if __name__ == "__main__":
    for h in ("H1", "H2", "H3"): print(h, len(build_shots(h)), "shots")
    print(HOOK_TEXT)
