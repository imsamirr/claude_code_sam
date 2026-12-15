"""COM511 shot list. Each shot: (anchor, src, in-point seconds, options).
anchor = "<section>|<first words of the line the cut lands on>" (cut lands just before that word).
src: DOC:<seg> = presenter lip-sync clip (in-point from the timeline); lib/ = owned Drive library + creator clips;
gen/clips = generated b-roll (Revana minimax-h3-lite, Kie veo3_lite); gen/stills = keyframe stills and live-site cards;
STICK = offer sticker; END = end card.
Options: cap_y (caption centre), fx/fy/z framing, spd, label (score label on presenter), super (numbered feature),
flash (reveal accent), zoomblur (new feature accent; v2: not on the rival score shots, so their logos stay sharp), burst (list burst, allowed < 1.2 s), even (share span equally)."""
L, G, S = "lib/", "gen/clips/", "gen/stills/"

# presenter segments: which sections (cut before `until`), which keyframe she holds
DOC = {
 "dH1": dict(secs=["H1"], until="H1|here's how", key="K0_doc"),
 "dH2": dict(secs=["H2"], until="H2|and I'm seeing", key="K0_doc"),
 "dH3": dict(secs=["H3"], until="H3|and getting up", key="K0_doc"),
 "d1": dict(secs=["P1"], key="K1_hoka"),
 "d3": dict(secs=["P3"], key="K2_skechers"),
 "d6": dict(secs=["P6", "P7"], until="P7|If you wear", key="K3_nb"),
 "d8": dict(secs=["P8"], key="K4_crocs"),
 "d11": dict(secs=["P11"], key="K5_ours"),
 "d12": dict(secs=["P12"], until="P12|Now think about", key="K5_ours"),
 "d15": dict(secs=["P15"], until="P15|The goal isn't", key="K0_doc"),
 "d16": dict(secs=["P16"], key="K5_ours"),
}

# words: StefanBrain (edit/sb/COM511_script.md)
HEADLINE = {
 "H1": dict(text="PODIATRIST RATES WALKING SHOES FOR HEAVIER WOMEN WITH KNEE PAIN", red=["HEAVIER", "WOMEN", "KNEE", "PAIN"], until=3.0, y=1130),
 "H2": dict(text="DOCTOR RATES WORST TO BEST SHOES FOR WOMEN WITH KNEE PAIN", red=["WORST", "BEST", "KNEE", "PAIN"], until=2.45, y=1130),
}
LOWER3 = {
 "H2": dict(text=("Dr. Sara Adams", "Podiatrist, DPM"), t0=0.5, t1=2.45, y=290),   # v2: the bigger 4-line headline fills y 1130-1610, so the name tag sits top-left above her head
 "H3": dict(text=("Dr. Sara Adams", "Podiatrist, DPM"), t0=0.2, t1=3.0, y=1400),
}
LAB = lambda name, score, **k: dict(name=name, score=score, y=1262, caps=True, **k)   # v2: bigger label (94/180 px), under the shoe so its logo shows, bottom at 1635 (4:5 safe)
DOCCAP = 420           # v2: captions on the score shots sit above her head, so the bigger text never covers the shoe or its logo

HOOKS = {
 "H1": [("H1|I'm a podiatrist", "DOC:dH1", 0, {}),
        ("H1|dealing with daily", L + "Broll_overweight_lady_going_to_bed_and_getting_up_in_pain.MOV", 14.0, {}),
        ("H1|here's how the", G + "k16_shoe_wall.mp4", 0.3, {}),
        ("H1|walking shoes actually", S + "K1_hoka.mp4", 0.2, dict(even=1, burst=1)),
        ("H1|walking shoes actually", S + "K2_skechers.mp4", 0.2, dict(even=1, burst=1)),
        ("H1|walking shoes actually", S + "K3_nb.mp4", 0.2, dict(even=1, burst=1)),
        ("H1|walking shoes actually", S + "K4_crocs.mp4", 0.2, dict(even=1, burst=1))],
 "H2": [("H2|Hi", "DOC:dH2", 0, dict(cap_y=1230)),
        ("H2|and I'm seeing", L + "Broll_overweight_lady_going_to_bed_and_getting_up_in_pain.MOV", 14.0, {}),
        ("H2|wear the wrong", G + "k16_shoe_wall.mp4", 0.3, {}),
        ("H2|Today I'll be", S + "K1_hoka.mp4", 0.2, dict(even=1, burst=1)),
        ("H2|Today I'll be", S + "K2_skechers.mp4", 0.2, dict(even=1, burst=1)),
        ("H2|Today I'll be", S + "K3_nb.mp4", 0.2, dict(even=1, burst=1)),
        ("H2|Today I'll be", S + "K4_crocs.mp4", 0.2, dict(even=1, burst=1)),
        ("H2|from worst to", L + "Broll_overweight_lady_giving_thumbs_down_while_holding_non-CW_shoes.MOV", 3.0, {})],
 "H3": [("H3|If your knees", "DOC:dH3", 0, dict(cap_y=1230)),
        ("H3|and getting up", L + "Broll_overweight_lady_going_to_bed_and_getting_up_in_pain.MOV", 14.0, {}),
        ("H3|your sneakers might", G + "k16_shoe_wall.mp4", 0.3, {}),
        ("H3|Let's rate the", S + "K1_hoka.mp4", 0.2, dict(even=1, burst=1)),
        ("H3|Let's rate the", S + "K2_skechers.mp4", 0.2, dict(even=1, burst=1)),
        ("H3|Let's rate the", S + "K3_nb.mp4", 0.2, dict(even=1, burst=1)),
        ("H3|Let's rate the", S + "K4_crocs.mp4", 0.2, dict(even=1, burst=1))],
}

BODY = [
 # 1 Hoka Bondi 4/10
 ("P1|Number one", "DOC:d1", 0, dict(label=LAB("HOKA BONDI", "4"), cap_y=DOCCAP)),
 ("P1|I know so", L + "hoka.mp4", 2.0, {}),
 ("P1|That thick cushion", "DOC:d1", 0, {}),
 ("P1|but here's what", "DOC:d1", 0, dict(z=1.22, fy=0.3)),
 ("P1|more foam doesn't", G + "g2_foam_squish.mp4", 0.2, {}),
 ("P2|It's a max-cushion", S + "K1_sole.mp4", 0.0, {}),
 ("P2|For heavier women", L + "stairs_struggling.mov", 3.0, {}),
 ("P2|that soft foam", L + "Broll_senior_walking_in_pain.mov", 1.0, {}),
 ("P2|As it squishes", L + "Broll_senior_with_foot_pain.mov", 0.3, {}),
 ("P2|it loses the", L + "Pressing_on_curb-2.mov", 1.0, {}),
 ("P2|and that shock", G + "g1_knee_shock.mp4", 0.3, {}),
 ("P2|By the end", G + "g4_swollen_evening.mp4", 0.2, {}),
 # 2 Skechers memory foam 2/10
 ("P3|Number two", "DOC:d3", 0, dict(label=LAB("SKECHERS MEMORY FOAM", "2"), cap_y=DOCCAP)),
 ("P3|If you think", "DOC:d3", 0, dict(z=1.22, fy=0.3)),
 ("P3|look at these", L + "sketchers.mp4", 0.7, dict(spd=0.6)),
 ("P3|They feel incredible", L + "sketchers.mp4", 4.5, dict(spd=0.95)),
 ("P3|but watch this", "DOC:d3", 0, {}),
 ("P4|Now imagine thousands", L + "_a_non-CW_shoes_on.mov", 4.0, {}),
 ("P4|with extra weight", L + "Broll_senior_walking_in_pain_outside.mov", 0.5, {}),
 ("P4|Standard memory foam", G + "g3_memfoam.mp4", 0.2, {}),
 ("P4|Under repeated pressure", L + "Broll_nurse_dismayed_taking_off_the_insole_of_a_non-CW_shoes._.MOV", 2.0, dict(z=1.3, fy=0.65)),
 ("P4|right where you", L + "foot_pain.mov", 3.0, {}),
 ("P4|losing whatever support", L + "Showing_inside_of_old_shoes.MOV", 1.0, {}),
 ("P5|First it's morning", L + "B-Roll_-_Morning_Alarm_Feet_Touching_Floor_Grimacing.MOV", 5.0, {}),
 ("P5|then that grinding", L + "Broll_going_upstairs_slowly.mov", 3.0, {}),
 ("P5|then swelling every", G + "g11_swollen_feet.mp4", 0.1, dict(spd=0.8)),
 ("P5|Your knees don't", L + "Broll_female_going_down_in_stairs_in_pain.MOV", 1.0, {}),
 ("P5|they need real", L + "B-Roll_-_Slow_Painful_Walk_to_Bathroom_Holding_Walls.MOV", 2.0, {}),
 ("P5|that doesn't collapse", L + "3D_FX_2.mp4", 0.3, {}),
 # 3 New Balance 5/10
 ("P6|Number three", "DOC:d6", 0, dict(label=LAB("NEW BALANCE WALKING", "5"), cap_y=DOCCAP)),
 ("P7|They're sturdy and", L + "new_balance.mp4", 1.0, {}),
 ("P7|but watch the", "DOC:d6", 0, {}),
 ("P7|If you wear", L + "Bunion_Animation.mp4", 0.3, {}),
 ("P7|You notice it", G + "g5_grocery_toe.mp4", 0.2, {}),
 ("P7|your little toe", L + "Marks_on_foot.MOV", 2.0, {}),
 ("P7|and you've still", G + "g8_grocery_knee.mp4", 0.0, dict(z=1.3, fy=0.0)),
 ("P7|When your knees", L + "knee_pain.mov", 2.0, {}),
 ("P7|the last thing", L + "rubbing_feet.mov", 3.0, {}),
 # 4 Crocs 3/10
 ("P8|Number four", "DOC:d8", 0, dict(label=LAB("CROCS CLASSIC", "3"), cap_y=DOCCAP)),
 ("P8|So what about", L + "Female_Throwing_crocs_01.MOV", 0.2, {}),
 ("P8|I get why", "DOC:d8", 0, {}),
 ("P8|but watch what", "DOC:d8", 0, dict(z=1.22, fy=0.3)),
 ("P9|Your foot slides", L + "Crocs_walking.MOV", 0.3, dict(cap_y=520)),
 ("P9|Because your heel", G + "k13_clog_slip.mp4", 0.3, dict(cap_y=520)),
 ("P9|every step feels", G + "k14_clog_wobble.mp4", 0.2, dict(spd=0.6)),
 ("P10|In the morning", G + "g7_morning_kitchen.mp4", 0.1, {}),
 ("P10|By evening getting", G + "g12_couch_getup.mp4", 0.2, {}),
 ("P10|feels like a", L + "Broll_WalkingPain.mov", 3.0, {}),
 # top pick: ours 8.7/10
 ("P11|So what's my", "DOC:d11", 0, {}),
 ("P11|A shoe that's", L + "Stepping_into_shoe_for_first_time.MOV", 2.0, {}),
 ("P11|gives your toes", L + "Bending_showing_show_and_sole.MOV", 1.0, {}),
 ("P11|and stays supportive", L + "Walking_on_tile_2.MOV", 1.0, dict(cap_y=520)),
 ("P11|ComfortWear Ortho Stretch", "DOC:d11", 0, dict(label=LAB("TOP PICK: COMFORTWEAR ORTHO STRETCH", "8.7", ours=True), cap_y=DOCCAP, flash=1)),
 ("P12|First it's got", "DOC:d12", 0, dict(super="1. SUPPORTIVE ARCH INSOLE", zoomblur=1)),
 ("P12|This is podiatrist-recommended", L + "arch_support_with_fingers.mov", 6.0, {}),
 ("P12|Feel that firm", "DOC:d12", 0, {}),
 ("P12|Now think about", G + "g9_stand_ours.mp4", 0.0, {}),
 ("P12|Your knees are", L + "Senior_massaging_knees.mov", 0.0, {}),
 ("P12|and you want", L + "Walking_on_Wood.MOV", 0.5, dict(cap_y=520)),
 ("P12|That's what I", L + "Pulling_out_insole.MOV", 3.0, {}),
 ("P12|You can feel", L + "OSCS_Arch_Support_02.mov", 0.5, {}),
 ("P12|as you shift", L + "B-Roll_-_Top_View_Walking_in_Shoes.MOV", 1.0, dict(cap_y=520)),
 ("P13|Second the cushioned", L + "Broll_close_up_heel_counter_of_gray_CW_shoes.MOV", 0.0, dict(super="2. TARGETED HEEL CUSHIONING", zoomblur=1)),
 ("P13|When you're carrying", L + "Broll_overweight_lady_walking_outside_in_CW_shoes.MOV", 6.0, {}),
 ("P13|your heel takes", L + "Walking_on_concrete.MOV", 0.3, dict(cap_y=520)),
 ("P13|ComfortWear built targeted", L + "Squeezing_sole.MOV", 3.0, {}),
 ("P13|that softens every", L + "Shoe_FX_animation_3D_revised_3.mp4", 0.0, {}),
 ("P13|before that harsh", L + "OSCS_Cushion_01.MOV", 2.0, {}),
 ("P13|Standing at the", G + "g10_kitchen_ours.mp4", 0.0, {}),
 ("P13|feels softer and", L + "Broll_senior_going_upstairs_happily_in_CW_shoes.mov", 0.3, {}),
 ("P14|Third the roomy", L + "OSCS_Wide_Toe_Box_01.mov", 1.0, dict(super="3. ROOMY TOE BOX & STRETCH UPPER", zoomblur=1, cap_y=1450)),
 ("P14|This one really", L + "Broll_overweight_female_putting_on_CW_shoes_side_view_.MOV", 2.0, {}),
 ("P14|When you're on", L + "B-Roll_-_Foot_Pain_on_Couch.MOV", 3.0, {}),
 ("P14|A narrow shoe", L + "Old_shoe_toe_box.mov", 2.0, dict(cap_y=520)),
 ("P14|and alters your", G + "k15_curb.mp4", 0.3, {}),
 ("P14|ComfortWear gives your", L + "Wide_toe_box_toes_wiggling-1.mov", 2.0, dict(cap_y=520)),
 ("P14|to spread out", L + "Walking_on_grass.MOV", 0.5, dict(cap_y=520)),
 # empathy, disclaimer, offer
 ("P15|Here's what I", "DOC:d15", 0, {}),
 ("P15|you've probably been", L + "walking_outside_with_shoes.mov", 4.0, {}),
 ("P15|But I know", "DOC:d15", 0, {}),
 ("P15|around the grocery", "DOC:d15", 0, dict(z=1.22, fy=0.3)),
 ("P15|The goal isn't", L + "Walking_up_deck_steps.MOV", 0.5, dict(cap_y=520)),
 ("P15|it's to make", L + "Broll_WalkingHappyDance.mov", 1.0, {}),
 ("P15|And that can", L + "OSCS_Female_Buying_groceries_01.mov", 1.0, {}),
 ("P16|ComfortWear isn't an", "DOC:d16", 0, {}),
 ("P16|and no shoe", "DOC:d16", 0, dict(z=1.22, fy=0.3)),
 ("P16|If you have", "DOC:d16", 0, {}),
 ("P17|Right now ComfortWear", S + "card_home.mp4", 0.0, dict(cap_y=1480)),
 ("P17|with free shipping", "STICK", 0, {}),
 ("P17|They're also HSA", S + "card_price_hsa.mp4", 0.0, {}),
 ("P17|so you can", L + "Larissa_Mom_Sitting_on_couch_01.MOV", 1.0, {}),
 ("P17|Try them with", S + "card_guarantee.mp4", 0.0, {}),
 ("P17|If they don't", L + "B-Roll_Close-up_Arch_Support_and_Heel_Area.MOV", 2.0, dict(z=1.7, fy=0.62)),
 ("P17|get a full", L + "holding_shoes_happily.mov", 4.0, {}),
 ("P17|Tap the link", "END", 0, {}),
]

STICKER = dict(bg=L + "OSCS_Cushion_01.MOV", bg_ss=8.0, head="HOLIDAY SALE", big="60% OFF", ribbon="+ FREE SHIPPING")
# v2 (user, 2026-12-15): "Use this endcard instead" -> the user's CW_Endcard_2.mp4 (Christmas sale, 60% off, HSA/FSA, 30-day guarantee,
# free shipping), played whole with nothing drawn over it. The v1 drawn card (HOLIDAY SALE rows over b-roll) is retired.
END_CARD = dict(video="gen/endcard/CW_Endcard_2.mp4", dur=9.95)
MUSIC_DB = -20
SITE_CROP = {}
SITE_PAINT = {}
