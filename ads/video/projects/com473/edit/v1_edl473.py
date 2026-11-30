"""COM473 Pixar Plus-Sized Disney ("Theme Park Heartbreak"). Copy: StefanBrain (pixar3/PIXAR_FINAL_COPY.md). Persona: Clara, 49, plus-size mom.
No Disney IP in frames (generic theme park). Real footage carries the second half."""
import sys, json
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent
sys.path.insert(0, str(P.parent / "pixar3")); import pixar_edl as X
MUSIC_DB, SUPER_MAX = -15.0, 3.0
WORDS = X.load_words(E)
L, M, N, O = "lib/", "misc/", "misc/Nurses/", "misc/Others/"
G = lambda i: f"gen/{i}.mp4"
HOOKS = {
 "H1": [("This plus-size mom", G("V473_c01"), 0.0, {}), ("dream vacation, only", G("V473_h2"), 0.0, {}), ("trapped on a", G("V473_h1"), 0.0, {"zoom": (1.04, 1.14)})],
 "H2": [("Running shoe brands", G("V473_h2"), 0.0, {}), ("but ultra-soft cloud", G("V473_h2"), 3.0, {}), ("to carry a", G("V473_c01"), 3.0, {})],
 "H3": [("There is nothing", G("V473_h3"), 0.0, {}), ("to go on", G("V473_h3"), 2.5, {}), ("because your walking", G("V473_h3"), 5.0, {"zoom": (1.08, 1.16)})],
}
BODY = {
 "P1": [("Theme park asphalt", G("V473_h2"), 4.5, {}), ("And when a", G("V473_c01"), 3.0, {"zoom": (1.06, 1.14)}), ("trendy marshmallow sneakers", G("V473_c01"), 5.2, {})],
 "P2": [("Those pillowy running", G("V473_c03"), 0.0, {}), ("straight out of", G("V473_c03"), 3.8, {}),
        ("But they are", G("V473_c02"), 0.0, {}), ("Under continuous adult", G("V_foam"), 0.0, {}), ("soft foam pancakes", G("V_foam"), 3.0, {}),
        ("before lunch", G("V_foam"), 5.6, {})],
 "P3": [("Once that cushion", G("V_foam"), 5.5, {"zoom": (1.06, 1.14)}), ("The heel bone", G("V_heel"), 0.0, {}), ("into hard asphalt", G("V_heel"), 1.8, {"zoom": (1.06, 1.14)}),
        ("and the plantar", G("V_perry"), 0.0, {}), ("like an over-pulled", G("V_perry"), 4.0, {}),
        ("That is why", G("V473_c02"), 5.0, {}), ("while her family", G("V473_h3"), 5.5, {})],
 "P4": [("The answer is", G("V_weight"), 0.0, {}), ("that quits by", G("V_weight"), 1.8, {}), ("Curvy walkers need", G("V_weight"), 4.6, {})],
 "P5": [("This is ComfortWear", G("V473_c08"), 0.0, {})],
 "P6": [("Built with robust", M + "Ortho shoe 3D VFX full animation revised final.mp4", 15.0, {}), ("engineered to hold", M + "Ortho shoe 3D VFX full animation revised final.mp4", 20.0, {}),
        ("keeping arches elevated", O + "Broll close up view of the gray shoes outdoor while holding it .px.mp4", 1.0, {}),
        ("Underneath, the rocker", G("V_rocker"), 4.0, {}), ("cushioning the pounding", O + "Broll showing arch on shoe heel to toe .MOV", 1.0, {}),
        ("tired knees and", M + "Ortho shoe 3D VFX full animation revised final.mp4", 15.0, {})],
 "P7": [("And the seamless", L + "03_Adaptive Stretch Fabric/OSCS_Fabric 02.MOV", 1.0, {}), ("gently expands over", L + "03_Adaptive Stretch Fabric/Larissa_Mom_Fabric 02.MOV", 1.5, {}),
        ("easing pressure without", L + "09_Lifestyle/Larissa_Mom_Wearing shoes 01.px.mp4", 1.0, {})],
 "P8": [("Doctor-recommended, podiatrist-recommended,", "S:S_doc", 0.0, {"keep": True}), ("podiatrist-recommended, and trusted", "S:S_pod", 0.0, {"keep": True}),
        ("and trusted by", M + "5 star reviews.px.mp4", 3.0, {"keep_text": True}), ("They are even", "S:S_hsa", 0.0, {})],
 "P9": [("Right now, our", G("V473_c10"), 0.0, {}), ("get sixty percent", G("V473_c10"), 4.0, {}),
        ("plus free shipping", L + "09_Lifestyle/Larissa_Mom_Playing with kids at park 01.mov", 1.0, {}),
        ("Every pair is", "S:S_guar", 0.0, {}), ("If you do", L + "09_Lifestyle/OSCS_Wearing Shoes 01.px.mp4", 1.0, {}),
        ("send them back", L + "07_Montage/Larissa_Mom_Holding shoes 05.MOV", 1.0, {})],
 "P10": [("Tap the link", L + "07_Montage/OSCS_Montage 01.mov", 0.5, {})],
}
SUPERS = {("P2", "Those pillowy running"): ("FEELS HEAVENLY", "OUT OF THE BOX"), ("P2", "Under continuous adult"): ("SOFT FOAM COLLAPSES", "UNDER BODY WEIGHT"),
          ("P3", "The heel bone"): ("HEEL TAKES EVERY IMPACT",), ("P4", "Curvy walkers need"): ("YOU NEED", "STRUCTURAL SUPPORT"),
          ("P5", "This is ComfortWear"): ("MEET COMFORTWEAR ORTHO",),
          ("P8", "Doctor-recommended, podiatrist-recommended,"): ("DOCTOR-RECOMMENDED",), ("P8", "podiatrist-recommended, and trusted"): ("PODIATRIST-RECOMMENDED",),
          ("P8", "and trusted by"): ("500,000+ CUSTOMERS",), ("P8", "They are even"): ("HSA & FSA ELIGIBLE",),
          ("P9", "Right now, our"): ("BLACK FRIDAY SALE", "60% OFF + FREE SHIPPING"), ("P9", "Every pair is"): ("30-DAY", "MONEY-BACK GUARANTEE")}
SC = {r["id"]: r for r in json.load(open(E / "vo_script.json"))}
HOOK_TEXT = {h: X.card(SC[h]["card_red"], SC[h]["card_black"]) for h in ("H1", "H2", "H3")}
END_CARD = (("60% OFF SITEWIDE", "+ FREE SHIPPING"), ("30-DAY MONEY-BACK GUARANTEE", "ENDS DEC 5 · TAP BELOW 👇"))
build_shots, sections = X.make(P, WORDS, HOOKS, BODY, SUPERS, HOOK_TEXT, END_CARD)
if __name__ == "__main__":
    for h in ("H1", "H2", "H3"): print(h, len(build_shots(h)), "shots")
    print(HOOK_TEXT)
