"""COM472 Pixar Nurse ("The 12-Hour Shift"). Copy: StefanBrain (pixar3/PIXAR_FINAL_COPY.md). Persona: Evelyn, 53, ICU charge nurse.
Shot plan: StefanBrain production table adapted to the generated clips; real nurse footage carries the second half."""
import sys, json
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent
sys.path.insert(0, str(P.parent / "pixar3")); import pixar_edl as X
MUSIC_DB, SUPER_MAX = -15.0, 3.0
WORDS = X.load_words(E)
L, M, N, O = "lib/", "misc/", "misc/Nurses/", "misc/Others/"
G = lambda i: f"gen/{i}.mp4"
HOOKS = {
 "H1": [("Hospitals never tell", G("V472_h1"), 0.0, {}), ("twelve hours on", G("V472_c01"), 3.0, {}), ("actually does inside", G("V472_h1"), 4.0, {"zoom": (1.08, 1.16)})],
 "H2": [("The most expensive", G("V472_c02"), 0.0, {}), ("are the exact", G("V472_c02"), 2.5, {}), ("so many nurses", G("V472_c02"), 4.5, {}), ("by hour six", G("V472_h1"), 3.0, {})],
 "H3": [("She spent twelve", G("V472_h3"), 0.0, {}), ("but had to", G("V472_h3"), 3.0, {}), ("because her shoes", G("V472_h3"), 5.0, {"zoom": (1.1, 1.2)})],
}
BODY = {
 "P1": [("That vinyl hospital", G("V472_c01"), 0.0, {}), ("three inches of", G("V472_c01"), 2.8, {"zoom": (1.1, 1.18)}),
        ("And when someone", G("V472_c02"), 0.0, {}),
        ("standard footwear is", G("V472_c01"), 5.2, {})],
 "P2": [("Trendy running sneakers", G("V472_c03"), 0.0, {}), ("for the first", G("V472_c03"), 3.5, {}),
        ("But under continuous", G("V_foam"), 0.0, {}), ("open-cell foam flattens", G("V_foam"), 3.0, {}),
        ("By hour four,", G("V_foam"), 3.2, {}), ("collapse into a", G("V_foam"), 5.6, {})],
 "P3": [("Once that cushion", G("V_heel"), 0.0, {}), ("strikes straight down", G("V_heel"), 1.3, {}), ("with minimal shock", G("V_heel"), 2.2, {"zoom": (1.06, 1.14)}),
        ("and the plantar", G("V_perry"), 0.0, {}), ("with every room", G("V_perry"), 4.0, {}),
        ("That is why", G("V472_h1"), 4.5, {}), ("before her shift", N + "Broll nurse in pain, massaging foot while sitting in a couch.mp4", 1.0, {})],
 "P4": [("The solution is", N + "Broll nurse furiously taking off the insole of a non-CW shoes. .MOV", 2.0, {}), ("that gives up", G("V_weight"), 1.8, {}),
        ("Healthcare workers need", G("V_weight"), 4.6, {})],
 "P5": [("This is ComfortWear", G("V472_c08"), 0.0, {})],
 "P6": [("Engineered with a", M + "Ortho shoe 3D VFX full animation revised final.mp4", 15.0, {}), ("built directly into", M + "Ortho shoe 3D VFX full animation revised final.mp4", 20.0, {}),
        ("maintaining its contour", N + "Broll nurse in CW shoes doing tiptoe, hop, walk in place .px.mp4", 5.0, {}),
        ("and cart-pushing", N + "Broll nurse pushing an elderly in a wheelchair while wearing CW shoes.px.mp4", 4.0, {}),
        ("Underneath, the rocker", G("V_rocker"), 4.0, {}), ("taking the jarring", O + "Broll showing arch on shoe heel to toe .MOV", 1.0, {}),
        ("with every step", N + "Broll nurse in CW shoes doing tiptoe, hop, walk in place .px.mp4", 12.0, {})],
 "P7": [("And the flexible,", L + "03_Adaptive Stretch Fabric/Brianna_Nurse_Showing fabric 01.mov", 9.0, {}), ("eases pressure over", L + "03_Adaptive Stretch Fabric/OSCS_Fabric 02.MOV", 1.0, {}),
        ("minimizing rubbing and", L + "05_Slip On/Brianna_Nurse_Slip on 01.MOV", 1.0, {})],
 "P8": [("Doctor-recommended, podiatrist-recommended,", "S:S_doc", 0.0, {"keep": True}), ("podiatrist-recommended, and trusted", "S:S_pod", 0.0, {"keep": True}),
        ("and trusted by", M + "5 star reviews.px.mp4", 3.0, {"keep_text": True}), ("They are even", "S:S_hsa", 0.0, {})],
 "P9": [("Right now, our", G("V472_c10"), 0.0, {}), ("get sixty percent", G("V472_c10"), 4.0, {}),
        ("plus free shipping", O + "Broll close up view of the shoes.MOV", 1.0, {}),
        ("Every pair is", "S:S_guar", 0.0, {}), ("If they do", L + "05_Slip On/OSCS_Nurse_Slip on 01.px.mp4", 1.0, {}),
        ("send them back", L + "05_Slip On/Brianna_Nurse_Wearing on the shoe 02.MOV", 1.0, {})],
 "P10": [("Click the link", L + "07_Montage/OSCS_Montage 01.mov", 0.5, {})],
}
SUPERS = {("P1", "That vinyl hospital"): ("VINYL FLOORS HIDE", "SOLID CONCRETE"), ("P2", "But under continuous"): ("SOFT FOAM COLLAPSES", "UNDER BODY WEIGHT"),
          ("P3", "Once that cushion"): ("HEEL TAKES EVERY IMPACT",), ("P4", "Healthcare workers need"): ("YOU NEED", "STRUCTURAL SUPPORT"),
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
