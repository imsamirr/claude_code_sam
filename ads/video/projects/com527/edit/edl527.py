"""COM527 shot list. Each shot: (anchor, src, in-point seconds, options).
anchor = "<section>|<first words of the line the cut lands on>" (the cut lands just before that word).
src: DOC:<seg> = presenter (real actor "Debra", Drive New Content/2025/Female Actor #6) re-mouthed to our VO with Kie
volcengine video-to-video lip-sync; lib/ = owned Drive library; gen/stills = Kie stills, live-site cards (2026-12-16),
drawn calendar; STICK = offer sticker; END = the user's end card CW_Endcard_2.mp4 (whole, nothing drawn on it).
Options: cap_y, fx/fy/z, spd, gray, mark (red X / green tick on footage), burst (list item, may be < 1.2 s), dt (shift)."""
L, S = "lib/", "gen/stills/"

# presenter segments (sections, optional from/until anchors) and the in-point in the actor's take used as the lip-sync source
DOC = {
 "dH1": dict(secs=["H1"], src_ss=6.0),
 "dH2": dict(secs=["H2"], src_ss=20.0),
 "dH3": dict(secs=["H3"], src_ss=34.0),
 "d7": dict(secs=["P7"], until="P7|after stiff", src_ss=50.0),
 "d8": dict(secs=["P8"], frm="P8|Ours don't.", until="P8|without the markup,", src_ss=64.0),
 "d10": dict(secs=["P10"], src_ss=80.0),
}
DOC_SRC = "gen/actors/debra_pf.mov"

# words on screen: StefanBrain (edit/sb/COM527_script.md); H1 headline = the brief's in-scene headline (StefanBrain's brief)
HEADLINE = {
 "H1": dict(text="AS THE PODIATRIST AT COMFORTWEAR", red=["PODIATRIST"], until=2.3, y=900)   # chest band, under her chin (v1 QA: y 300 covered her eyes),
}
LOWER3 = {
 "H2": dict(text=("Podiatrist", "ComfortWear"), t0=2.15, t1=3.4, y=1400),   # after the caption that says the same words
 "H3": dict(text=("Podiatrist", "ComfortWear"), t0=0.3, t1=1.7, y=1400),
}
X = lambda at=0.0, x=540, y=760, r=170: dict(kind="x", at=at, x=x, y=y, r=r)
TICK = lambda at=0.0, x=540, y=760, r=150: dict(kind="tick", at=at, x=x, y=y, r=r)

HOOKS = {
 "H1": [("H1|As the podiatrist", "DOC:dH1", 0, {}),
        ("H1|I'm going to", "DOC:dH1", 0, dict(z=1.3, fy=0.18))],
 "H2": [("H2|As a podiatrist", "DOC:dH2", 0, dict(cap_y=1250)),
        ("H2|I wanted to", "DOC:dH2", 0, dict(z=1.3, fy=0.18)),
        ("H2|if you have", L + "Nurse_Counting_money.MOV", 1.0, {}),
        ("H2|many plans expire", "DOC:dH2", 0, dict(z=1.12, fy=0.3))],
 "H3": [("H3|If you have", "DOC:dH3", 0, dict(cap_y=1250)),
        ("H3|left in your", L + "Nurse_Counting_money.MOV", 1.0, {}),
        ("H3|I hate to", "DOC:dH3", 0, dict(z=1.3, fy=0.18)),
        ("H3|but many plans", "DOC:dH3", 0, dict(z=1.12, fy=0.3))],
}

BODY = [
 # P1 sale + FSA
 ("P1|Our holiday sale", S + "home_sale.mp4", 0, {}),
 ("P1|and so does", L + "Brianna_Nurse_Using_phone_01.mov", 0.3, {}),
 ("P1|This shoe is", S + "product_hsa.mp4", 0, dict(cap_y=1560)),
 ("P1|so you can", L + "OSCS_Nurse_Checking_Website_01.mov", 3.0, {}),
 # P2
 ("P2|Because this was", L + "Brianna_Nurse_Walking_inside_hospital.MOV", 0.0, {}),
 ("P2|your feet face", L + "Female_Foot_pain_01.mov", 0.0, {}),
 # P3 pain list
 ("P3|If your heels", L + "Larissa_Mom_Standing_showing_heels_02.MOV", 2.0, dict(burst=1, cap="top")),
 ("P3|your arches are", L + "Broll_female_tracing_foot_in_a_paper.MOV", 3.0, dict(burst=1, cap="top")),
 ("P3|or your feet", L + "Broll_female_in_pain_while_massaging_foot.MOV", 4.0, {}),
 ("P3|and you're tired", L + "OSCS_Old_shoes_01.MOV", 0.5, {}),
 ("P3|that squeeze your", L + "Pain_point_Putting_rubberband_on_toes.MOV", 9.0, dict(cap="top")),
 ("P3|then you already", L + "Larissa_Mom_Foot_pain_01.MOV", 3.0, {}),
 ("P3|can ruin your", L + "Senior_Foot_Pain.MOV", 8.0, {}),
 # P4 toe box
 ("P4|That's exactly why", L + "OSCS_Wide_Toe_Box_05.MOV", 1.0, dict(cap="top")),
 ("P4|toe box extra", L + "Larissa_Mom_Wide_Toe_Box_02.MOV", 0.5, dict(cap="top", mark=TICK(0.3, y=1250))),
 ("P4|with a stretch-knit", L + "OSCS_Fabric_01.MOV", 6.0, {}),
 ("P4|So your toes", L + "top_POV_shot_wiggling_toes_in_CW_shoes", 0.5, dict(cap="top")),
 ("P4|instead of being", L + "Old_shoe_toe_box.mov", 2.0, dict(gray=1, cap="top", mark=X(0.25, y=1150))),
 # P5 arch + heel
 ("P5|Our anatomical arch", L + "Broll_close_up_of_CW_shoes_insole.MOV", 0.5, {}),
 ("P5|stays firm under", L + "OSCS_Arch_Support_04.MOV", 2.0, {}),
 ("P5|so your arches", L + "OSCS_Nurse_Arch_Support_03.mp4", 4.0, {}),
 ("P5|And the cushioned", L + "OSCS_Cushion_01.MOV", 3.0, {}),
 ("P5|of every step", L + "_CW_shoes.MOV", 1.0, {}),
 # P6
 ("P6|So you can", L + "OSCS_Female_Happily_walking_01.MOV", 1.0, {}),
 ("P6|stay on your", L + "OSCS_Female_Buying_groceries_01.mov", 1.0, {}),
 ("P6|and still feel", L + "OSCS_Female_Mirror_selfie.MOV", 0.0, {}),
 ("P6|without wearing something", S + "hosp.mp4", 0, dict(mark=X(1.6, y=900))),
 # P7 clinic
 ("P7|Every week,", "DOC:d7", 0, {}),
 ("P7|after stiff clogs", L + "Crocs_walking.MOV", 1.0, dict(cap="top")),
 ("P7|and flat slip-on", L + "Old_shoe_Broll_01.mov", 0.5, dict(cap="top")),
 ("P7|gave out by", L + "Nurse_Pain_point_Fatigue.mp4", 2.0, {}),
 ("P7|With ComfortWear,", L + "_a_relief.mov", 1.0, {}),
 ("P7|get the room", L + "Larissa_Mom_Happy_feet_01.MOV", 0.0, dict(cap="top")),
 # P8 price
 ("P8|Most comfort shoes", S + "run.mp4", 0, {}),
 ("P8|Popular running shoes", S + "run_tag.mp4", 0, {}),
 ("P8|and still look", L + "broll_lighting_hoka_shoes.mp4", 0.0, dict(cap="top", spd=0.78, z=1.2, fy=0.15)),   # ends before the lighter flame at 2.1 s
 ("P8|Ours don't.", "DOC:d8", 0, {}),
 ("P8|without the markup,", L + "Broll_showing_shoes_while_holding_it.MOV", 0.3, {}),
 ("P8|without the look.", L + "_CW_shoes_on.mov", 0.5, {}),
 # P9 offer
 ("P9|And because it's", L + "OSCS_on_christmas_tree.MOV", 0.5, {}),
 ("P9|you get 60%", "STICK", 0, {}),
 ("P9|and it's fully", L + "Larissa_Mom_Holding_and_rotating_shoes_02.MOV", 1.0, {}),
 ("P9|But everything ends", S + "calendar.mp4", 0, dict(cap_y=1560)),
 ("P9|So if your", L + "walking_confidently_down_stairs_in_CW_shoes", 0.5, {}),
 # P10 CTA + end card
 ("P10|Tap below to", "DOC:d10", 0, {}),
 ("P10|guarantee.", "END", 0, dict(dt=0.95)),
]

STICKER = dict(bg=L + "OSCS_Cushion_01.MOV", bg_ss=9.0, head="HOLIDAY SALE", big="60% OFF", ribbon="+ FREE SHIPPING")
END_CARD = dict(video="gen/endcard/CW_Endcard_2.mp4", dur=9.93)
MUSIC_DB = -20
SITE_CROP = {}
SITE_PAINT = {}
