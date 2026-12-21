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
# AUTOSPLIT: build.py splits any b-roll shot longer than this at the word nearest its middle (same take, punch-in), so the
# median matches the reference's density (usage_budget.md side-by-side: within 25 % of the reference's 1.27 s)
AUTOSPLIT = 2.0
# v2 format gate (mini-VSL reference, house_style.md Precedence): no headline, no lower third, no sticker, no badge, no accents;
# captions low (cap_place.py picks 1360 / 1460 / 1560 per shot), subjects reframed above them (z / fy)
HEADLINE = {}
LOWER3 = {}
X = lambda at=0.0, x=540, y=760, r=170: dict(kind="x", at=at, x=x, y=y, r=r)
TICK = lambda at=0.0, x=540, y=760, r=150: dict(kind="tick", at=at, x=x, y=y, r=r)

HOOKS = {
 "H1": [("H1|As the podiatrist", "DOC:dH1", 0, {}),
        ("H1|I'm going to", "DOC:dH1", 0, dict(z=1.3, fy=0.18))],
 "H2": [("H2|As a podiatrist", "DOC:dH2", 0, {}),
        ("H2|I wanted to", "DOC:dH2", 0, dict(z=1.3, fy=0.18)),
        ("H2|if you have", L + "Brianna_Nurse_Using_phone_01.mov", 0.3, {}),
        ("H2|left in your", L + "Brianna_Nurse_Using_phone_01.mov", 2.9, dict(z=1.35, fy=0.25)),
        ("H2|many plans expire", "DOC:dH2", 0, dict(z=1.12, fy=0.3))],
 "H3": [("H3|If you have", "DOC:dH3", 0, {}),
        ("H3|left in your", L + "Brianna_Nurse_Using_phone_01.mov", 0.3, {}),
        ("H3|I hate to", "DOC:dH3", 0, dict(z=1.3, fy=0.18)),
        ("H3|but many plans", "DOC:dH3", 0, dict(z=1.12, fy=0.3))],
}

# v2 (user notes 2026-12-21): every shot is b-roll or the presenter (no full-screen cards), ~1.2-1.8 s per shot like the reference,
# flat feet on "your arches are flat", Hokas on "popular running shoes", captions placed off the subject (edit/cap_place.py)
BODY = [
 # P1 sale + FSA
 ("P1|Our holiday sale", L + "OSCS_Out_of_Packaging_02.mp4", 0.2, {}),
 ("P1|ends December 31st,", L + "Broll_female_happily_receiving_CW_shoes.MOV", 0.0, {}),
 ("P1|and so does", L + "Nurse_Counting_money.MOV", 1.0, dict(cap_y=1560)),
 ("P1|This shoe is", L + "Broll_close_up_of_the_CW_shoes_while_holding_it_.MOV", 0.3, {}),
 ("P1|and FSA eligible,", L + "Broll_showing_180_degrees_of_the_shoes_while_holding_it.mov", 1.0, {}),
 ("P1|so you can", L + "OSCS_Nurse_Checking_Website_01.mov", 3.0, {}),
 ("P1|before they're gone.", L + "ORTHO_STRETCH_NURSE_BROLL_PACKAGE_AT_DOOR.MOV", 1.5, {}),
 # P2
 ("P2|Because this was", L + "Brianna_Nurse_Walking_inside_hospital.MOV", 0.0, {}),
 ("P2|the very real", L + "Broll_nurse_walking_slowly_in_pain_.mp4", 0.2, {}),
 ("P2|every single day.", L + "Standing_all_day_forgot_wearing.MOV", 0.5, {}),
 # P3 pain list
 ("P3|If your heels", L + "Larissa_Mom_Standing_showing_heels_02.MOV", 2.0, dict(cap_y=520)),
 ("P3|your arches are", "gen/clips/flat_push.mp4", 0.0, dict(cap_y=1560, nosplit=1)),   # flat foot, side view (Kie nano-banana-2 still + push-in; the library has no side view of a fallen arch)
 ("P3|or your feet", L + "Body_3_Visual_grabbing_foot_arch.mp4", 1.0, dict(z=1.25, fy=1.0, cap_y=1560)),
 ("P3|by the end", L + "Broll_female_in_pain_massaging_foot_.MOV", 1.5, dict(burst=1)),
 ("P3|and you're tired", L + "OSCS_Old_shoes_01.MOV", 0.5, {}),
 ("P3|that squeeze your", L + "Pain_point_Putting_rubberband_on_toes.MOV", 9.0, dict(cap_y=1560)),
 ("P3|then you already", L + "Larissa_Mom_Foot_pain_01.MOV", 3.0, {}),
 ("P3|how much your", L + "Broll_2.0", 3.0, {}),
 ("P3|can ruin your", L + "Senior_Foot_Pain.MOV", 8.0, dict(cap_y=1560)),
 # P4 toe box
 ("P4|That's exactly why", L + "OSCS_Wide_Toe_Box_05.MOV", 1.0, {}),
 ("P4|made the toe", L + "Larissa_Mom_Wide_Toe_Box_02.MOV", 0.5, dict(mark=TICK(0.3, x=860, y=980))),
 ("P4|with a stretch-knit", L + "OSCS_Fabric_01.MOV", 6.0, {}),
 ("P4|So your toes", L + "top_POV_shot_wiggling_toes_in_CW_shoes", 0.5, {}),
 ("P4|finally spread out", L + "Wide_toe_box_toes_wiggling-2.mov", 1.0, {}),
 ("P4|instead of being", L + "Old_shoe_toe_box.mov", 2.0, dict(gray=1, cap_y=1560, nosplit=1, mark=X(0.25, y=1000))),
 # P5 arch + heel
 ("P5|Our anatomical arch", L + "Broll_close_up_of_CW_shoes_insole.MOV", 0.5, {}),
 ("P5|stays firm under", L + "OSCS_Arch_Support_04.MOV", 2.0, {}),
 ("P5|so your arches", L + "Broll_showing_shoe_arch_while_holding_it.mov", 0.3, {}),
 ("P5|And the cushioned", L + "OSCS_Cushion_01.MOV", 3.0, {}),
 ("P5|absorbs the impact", L + "Broll_close_up_heel_counter_of_gray_CW_shoes.MOV", 0.2, {}),
 ("P5|of every step", L + "_CW_shoes.MOV", 1.0, {}),
 # P6
 ("P6|So you can", L + "OSCS_Female_Happily_walking_01.MOV", 1.0, {}),
 ("P6|stay on your", L + "OSCS_Female_Buying_groceries_01.mov", 1.0, {}),
 ("P6|and still feel", L + "OSCS_Female_Mirror_selfie.MOV", 0.0, {}),
 ("P6|without wearing something", "gen/clips/v_hosp1.mp4", 3.0, dict(z=1.25, fy=1.0, cap_y=1560)),
 ("P6|that looks like", "gen/clips/v_hosp2.mp4", 3.0, dict(z=1.25, fy=1.0, cap_y=1560, nosplit=1, mark=X(0.6, y=760))),
 # P7 clinic
 ("P7|Every week,", "DOC:d7", 0, {}),
 ("P7|after stiff clogs", L + "Crocs_walking.MOV", 1.0, dict(cap_y=520)),
 ("P7|and flat slip-on", L + "Old_shoe_Broll_01.mov", 0.5, dict(z=1.2, fy=1.0, cap_y=1560)),
 ("P7|gave out by", L + "Nurse_Pain_point_Fatigue.mp4", 2.0, {}),
 ("P7|With ComfortWear,", L + "Broll_woman_received_comfortwear_shoes.mp4", 8.0, {}),
 ("P7|their feet finally", L + "_a_relief.mov", 1.0, {}),
 ("P7|and support they've", L + "Larissa_Mom_Happy_feet_01.MOV", 0.0, {}),
 ("P7|been begging for.", L + "Larissa_Mom_Holding_and_rotating_shoes_02.MOV", 3.0, {}),
 # P8 price (Hokas on the running-shoe line, user note 2026-12-21)
 ("P8|Most comfort shoes", L + "hoka.mp4", 0.5, dict(cap_y=1560)),
 ("P8|Popular running shoes", L + "alexfilitti_7450848268331928854.mp4", 2.4, dict(cap_y=520, nosplit=1, tag=dict(text="$140-$165", at=1.2, x=600, y=1000))),
 ("P8|and still look", L + "broll_lighting_hoka_shoes.mp4", 0.0, dict(spd=0.78, z=1.3, fy=0.45, nosplit=1)),   # ends before the lighter flame at 2.1 s
 ("P8|Ours don't.", "DOC:d8", 0, {}),
 ("P8|You get real", "DOC:d8", 0, dict(z=1.25, fy=0.2)),
 ("P8|without the markup,", L + "Broll_showing_shoes_while_holding_it.MOV", 0.3, {}),
 ("P8|without the look.", L + "_CW_shoes_on.mov", 0.5, {}),
 # P9 offer (b-roll only: the reference has no offer sticker)
 ("P9|And because it's", L + "ORTHO_STRETCH_NURSE_BROLL_UNBOXING.MOV", 22.0, {}),
 ("P9|you get 60%", L + "Broll_close_up_view_of_the_gray_shoes_outdoor_while_holding_it_.MOV", 5.0, {}),
 ("P9|and it's fully", L + "Broll_senior_happily_holding_CW_shoes.mov", 0.5, {}),
 ("P9|FSA eligible.", L + "Broll_nurse_happily_giving_thumps_up_while_holding_CW_shoes.MOV", 1.0, {}),
 ("P9|But everything ends", L + "OSCS_on_christmas_tree.MOV", 0.5, {}),
 ("P9|So if your", L + "Nurse_Home_from_work_happy.mov", 6.0, {}),
 ("P9|asking for relief,", L + "Broll_senior_happily_receiving_CW_shoes.mov", 1.0, {}),
 # P10 CTA + end card
 ("P10|Tap below to", "DOC:d10", 0, {}),
 ("P10|with our 30-day", "DOC:d10", 0, dict(z=1.22, fy=0.2)),
 ("P10|guarantee.", "END", 0, dict(dt=0.95)),
]

STICKER = dict(bg=L + "OSCS_Cushion_01.MOV", bg_ss=9.0, head="HOLIDAY SALE", big="60% OFF", ribbon="+ FREE SHIPPING")
END_CARD = dict(video="gen/endcard/CW_Endcard_2.mp4", dur=9.93)
MUSIC_DB = -20
SITE_CROP = {}
SITE_PAINT = {}
