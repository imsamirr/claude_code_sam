"""COM509 shot list. Words: StefanBrain chat_68cd57d324794ac5b53a2d0b989bb784 (project Comfortorthowear Launch), 2026-12-09.
Persona: European / Cobblestone Traveler (women 55-65+). Reference: Oobend KyotoStep (reference/REF_breakdown.md)."""
A = "../sciatica_v1/assets/"
O, E, L = A + "misc/Others/", A + "misc/Others/Europe B-Roll/", A + "lib/"
SUB = ["Here's what I wish every woman", "over 60 knew before walking", "on European cobblestone."]
HOOK_TEXT = {
    "H1": ["THIS 1 THING", "RESTORES YOUR BALANCE", "IN EUROPE"],
    "H2": ["THIS SHOE", "STEADIES YOUR BALANCE", "ON COBBLESTONE"],
    "H3": ["HOKAS & BROOKS", "MAKE YOUR BALANCE WORSE", "ON COBBLESTONE"],
}
# silent opener: (id, src, in, dur, opts). text = lines held for the whole shot (black on white box), ty = centre y of the text block
SILENT = [
    # v2 (user, 2026-12-09: "the hook does not seem extreme enough ... woman falling and its a CCTV"): the hook is a CCTV-style fall, as in the reference
    ("S1", "gen/V_cctv1.mp4", 0.4, 3.0, dict(amb=1, cctv="CAM 03  VIA DEL CORSO")),
    ("S2", "gen/V_bench.mp4", 0.3, 1.2, dict(amb=1)),
    ("F1", "gen/V_flat.mp4", 0.0, 3.7, dict(amb=1, ty=560, text=["Flat fashion sneakers have no support,", "making you feel every stone by noon."])),
    ("F2", "gen/V_ortho.mp4", 0.4, 3.6, dict(amb=1, ty=430, text=["$300+ custom orthotics are stiff", "and leave you just as unsteady."])),
    ("F3a", "gen/V_cctv2.mp4", 1.9, 2.7, dict(amb=1, ty=520, cctv="DOOR CAM", text=["Thick foam from Hoka, Brooks, or Skech*rs", "squishes on uneven cobblestones,", "tipping your ankle inward", "and throwing you off balance."])),
    ("F3b", "gen/V_foam.mp4", 0.0, 2.3, dict(amb=1, ty=520, redx=0.5, text=["Thick foam from Hoka, Brooks, or Skech*rs", "squishes on uneven cobblestones,", "tipping your ankle inward", "and throwing you off balance."])),
    ("CARD", "BLACK", 0, 1.2, dict(card="THERE'S A BETTER WAY.")),
]
HOOK_SUB_UNTIL = 4.2          # the sentence under the hook stays through S2; the red block leaves at 3.0
# voiceover part: (anchor "SEC|first words", src, in, opts). cy = caption centre y (default 1340; 520 when the subject is low)
BODY = [
    ("P1|These are", O + "Broll close up view of the shoes while on top of a luggage.MOV", 0.1, dict()),
    ("P1|podiatrist-recommended", A + "misc/Dr. Jesse BROLL/Just smiling to the camera 2.MP4", 2.0, dict(fx=0.5, badge=1)),
    ("P2|Inside,", L + "01_Cushion and Arch Support/OSCS_Arch Support 02.mov", 0.4, dict()),
    ("P2|won't collapse", L + "01_Cushion and Arch Support/OSCS_Arch Support 04.MOV", 3.0, dict()),
    ("P2|with a cushioned", L + "01_Cushion and Arch Support/OSCS_Cushion 01.MOV", 5.0, dict()),
    ("P3|A slip-resistant", L + "04_Slip-resistant/OSCS_Slip Resistant 03.MOV", 2.4, dict()),
    ("P3|to keep", O + "walking confidently down stairs in CW shoes.mov", 3.0, dict()),
    ("P4|When your", L + "03_Adaptive Stretch Fabric/Larissa_Mom_Fabric 01.MOV", 1.0, dict()),
    ("P4|while the", L + "02_Wide Toe Box/OSCS_Wide Toe Box 03.mov", 8.0, dict()),
    ("P4|lets your", O + "top POV shot wiggling toes in CW shoes.mov", 1.0, dict(cy=520, dt=0.25)),
    ("P5|They're an", E + "IMG_4888.MOV", 4.2, dict()),
    ("P5|just like", O + "Broll packing ortho stretch in carryon.mp4", 6.0, dict()),
    ("P6|With zero", O + "Broll taking out the shoes from the pack.MOV", 10.5, dict()),
    ("P6|you just", O + "Broll showing easy slip on of the shoes.MOV", 1.0, dict()),
    ("P7|Every pair", L + "10_Miscellaneous/OSCS_Out of Packaging 01.mov", 0.8, dict(label="FREE SHIPPING INCLUDED")),
    ("P7|and a full", O + "Broll female traveller doing thumbs up.MOV", 0.1, dict(z=1.3, fy=0.0, label="FULL 30-DAY MONEY-BACK GUARANTEE")),
    ("P8|Right now,", O + "Broll close up view of the shoes while on top of a luggage__2.MOV", 0.4, dict(blur=1, site="home")),
    ("P8|plus HSA", O + "Broll close up view of the shoes while on top of a luggage__2.MOV", 2.6, dict(blur=1, label="HOLIDAY SALE: 60% OFF ($59.95)", site="hsa")),
    ("P9|Tap below", O + "Broll female traveller showing off shoes on top of a luggage.MOV", 0.3, dict(end=1)),
]
END_LINES = ["HOLIDAY SALE: 60% OFF", "Now $59.95 (Reg. $150)", "Full 30-Day Money-Back Guarantee", "Free Shipping", "HSA / FSA Eligible", "ORDER BEFORE YOU FLY", "Tap \"Shop Now\" Below"]
END_HOLD = 3.6
# caption line breaks by word count where the automatic split reads badly; SKIP = words shown by a badge instead of a caption
CAPS = {"P1": [4, 3, 1, 3], "P4": [4, 4, 5, 5], "P5": [3, 2, 3, 4], "P6": [4, 3, 4], "P7": [3, 3, 3, 3]}
SKIP = {"podiatrist-recommended"}
