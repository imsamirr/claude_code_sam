"""COM555 shot list ("We asked 500 nurses with bunions", iteration of COM284_HO1). Each shot: (anchor, src, in-point s, options).
anchor = "<section>|<first words of the line the cut lands on>". Words: StefanBrain (edit/sb/COM555_script.md).
src: DOC:<seg> = Dr. Sara Adams (the brand's AI podiatrist character from COM514, not a real doctor), her COM514 clips
re-mouthed to our VO with Kie volcengine video-to-video lip-sync; PIP = the same, cut out (rembg) in the corner over b-roll.
lib/ = owned Drive library; STICK = offer sticker; END = end card."""
import os
L, D = "lib/", "gen/docsrc/"
HAVE = lambda seg: any(os.path.exists(os.path.join(os.path.dirname(__file__), "..", "gen", d, seg + ".mp4")) for d in ("doc", "doc2"))   # doc2 = Kling avatar fallback
# v1 fallback while Kie's lip-sync model answers "server busy": a closed-mouth freeze of her COM514 clip holding the shoe (real logo), slow push-in
DOCS = lambda seg, still: ("DOC:" + seg) if HAVE(seg) else ("gen/stills/" + still + ".mp4")

# presenter segments: sections, optional from/until anchors, the COM514 clip used as the lip-sync source and its in-point
DOC = {
 "dH1": dict(secs=["H1"], until="H1|which shoe", src=D + "dH1.mp4", src_ss=0.3),
 "dH2": dict(secs=["H2"], until="H2|just to", src=D + "dH2.mp4", src_ss=0.3),
 "dH3": dict(secs=["H3"], until="H3|and that bump", src=D + "dH3.mp4", src_ss=0.3),
 "d2": dict(secs=["P2"], until="P2|They're affordable", src=D + "kie_d3.mp4", src_ss=1.0),
 "d3": dict(secs=["P3"], until="P3|Nurses buy", src=D + "kie_d1.mp4", src_ss=1.0),
 "d4": dict(secs=["P4"], until="P4|A hospital", src=D + "d15.mp4", src_ss=1.0),
 "d5": dict(secs=["P5"], until="P5|They feel", src=D + "kie_d6.mp4", src_ss=0.5),
 "d6": dict(secs=["P6"], frm="P6|The clear", until="P6|It wasn't", src=D + "kie_d11.mp4", src_ss=1.0),
}

# corner cut-out spans (gen/pip.py makes the matte frames): bottom-left, as the reference hook (and the Brooks intro, which has no shoe in her hands)
PIP = {k: dict(x=-70) for k in ("dH1", "dH2", "dH3", "d4") if HAVE(k)}

# words on screen: StefanBrain (edit/sb/COM555_script.md)
HEADLINE = {
 "H1": dict(text="WE ASKED 500 NURSES/WITH BUNIONS/ONE SIMPLE QUESTION", red=["500", "NURSES", "WITH", "BUNIONS"], until=3.0, y=290),
 "H2": dict(text="STOP SIZING UP/YOUR WORK SHOES/FOR BUNIONS", red=["BUNIONS"], until=3.0, y=290),
 "H3": dict(text="8 HOURS INTO A SHIFT/AND YOUR BIG TOE/FEELS ON FIRE?", red=["BIG", "TOE", "FIRE?"], until=3.0, y=290),
}
LOWER3 = {h: dict(text=("DR. SARA ADAMS", "PODIATRIST (DPM)"), t0=0.3, t1=3.0, x=330, y=1250) for h in ("H1", "H2", "H3") if HAVE("d" + h)}
X = lambda at=0.0, x=540, y=760, r=170: dict(kind="x", at=at, x=x, y=y, r=r)
TICK = lambda at=0.0, x=540, y=760, r=150: dict(kind="tick", at=at, x=x, y=y, r=r)
T, TT = "tiktok/HOOK_A/", "tiktok/"
NURSES = L + "walking_nurses.mp4"                       # Drive "Youtube/Tiktok Content/walking nurses.mp4": nurses in scrubs walk toward camera in a hospital corridor
PINK = T + "scrubsgonewild_7608937897940618526.mp4"     # TikTok @scrubsgonewild: nurse walks toward camera down a bright corridor
HALL = T + "itscori_7099849057606241582.mp4"            # TikTok @itscori: nurses speed-walk down a hospital hallway (16.0 / 30.6 s windows)
PIPCAP = 860                                            # captions above the corner presenter while she is up

HOOKS = {
 "H1": [("H1|We asked", NURSES, 0.0, dict(cap_y=PIPCAP)),
        ("H1|one simple question:", PINK, 0.0, dict(cap_y=PIPCAP)),
        ("H1|which shoe actually", HALL, 16.0, dict(cap_y=PIPCAP)),
        ("H1|gets you through", HALL, 30.6, {}),
        ("H1|without that burning", L + "Broll_putting_rubberbands_on_toes.MOV", 12.0, dict(cap="top"))],
 "H2": [("H2|If you're a", NURSES, 0.0, dict(cap_y=PIPCAP)),
        ("H2|who keeps buying", L + "Brianna_Nurse_Dissatisfied_old_shoe_01.mov", 0.5, dict(cap_y=PIPCAP)),
        ("H2|just to stop", L + "Broll_putting_rubberbands_on_toes.MOV", 12.0, dict(cap="top")),
        ("H2|listen to this.", L + "Broll_nurse_talking_to_a_patient.MOV", 2.0, {}),
        ("H2|We surveyed five", PINK, 0.0, {}),
        ("H2|to see what", HALL, 16.0, {}),
        ("H2|on twelve-hour shifts.", HALL, 30.6, {})],
 "H3": [("H3|When you're eight", NURSES, 0.0, dict(cap_y=PIPCAP)),
        ("H3|and that bump", L + "Broll_putting_rubberbands_on_toes.MOV", 12.0, dict(cap="top")),
        ("H3|feels like it's", L + "Broll_nurse_in_pain_while_massaging_foot.MOV", 3.0, {}),
        ("H3|your shoes failed", L + "Broll_nurse_in_pain_while_taking_off_non-CW_shoes.MOV", 2.0, {}),
        ("H3|So we asked", PINK, 0.0, {}),
        ("H3|which shoe actually", HALL, 16.0, {}),
        ("H3|through the shift.", HALL, 30.6, {})],
}

BODY = [
 # P1 the four favourites
 ("P1|The answers came", L + "Broll_nurse_holding_non-CW_shoes_giving_no_gesture_.mp4", 0.5, {}),
 ("P1|and why every", L + "Brianna_Nurse_Dissatisfied_old_shoe_02.MOV", 0.5, {}),
 # P2 Skechers
 ("P2|Coming in fourth", "DOC:d2", 0, dict(cap_y=1500)),
 ("P2|They're affordable and", L + "Broll_showing_180_degrees_of_Skechers_shoes.mov", 0.3, dict(cap="top")),
 ("P2|but the toe", L + "Old_shoe_toe_box.mov", 1.0, dict(cap="top", mark=X(0.9, y=1250))),
 ("P2|That narrow slant", L + "Bunion_Animation.mp4", 2.2, dict(cap_y=1500)),
 ("P2|rubbing the inflamed", L + "Broll_nurse_walking_in_pain.MOV", 4.0, {}),
 # P3 Hoka
 ("P3|Taking spot number", DOCS("d3", "S_hoka"), 0, dict(cap_y=1500)),
 ("P3|around one hundred", DOCS("d3", "S_hoka"), 0, dict(cap_y=1500, z=1.18, fy=0.25)),
 ("P3|Nurses buy them", L + "hoka.mp4", 0.0, dict(cap="top")),
 ("P3|But the front", L + "hoka.mp4", 7.0, dict(cap="top", z=1.45, fx=0.3, fy=0.55, mark=X(0.5, y=1150))),
 ("P3|After hours on", L + "Taking_shoe_off_in_car", 1.0, {}),
 ("P3|the side presses", L + "Female_Foot_pain_03.mov", 10.0, {}),
 # P4 Brooks (no shoe in her hands: she is the corner cut-out over the Brooks box)
 ("P4|Number two was", L + "brooks.mp4", 3.0, dict(cap_y=PIPCAP)),
 ("P4|A hospital favorite", L + "brooks.mp4", 13.6, dict(cap="top")),
 ("P4|but the toe", L + "brooks.mp4", 12.0, dict(cap="top", z=1.15, mark=X(0.7, y=1200))),
 ("P4|Sizing up doesn't", L + "Taking_off_shoes_rubbing_heel.MOV", 0.5, {}),
 ("P4|while keeping the", L + "OSCS_Old_shoes_01.MOV", 0.5, dict(cap="top")),
 # P5 New Balance
 ("P5|And the top", DOCS("d5", "S_nb"), 0, dict(cap_y=1500)),
 ("P5|They feel great", L + "new_balance.mp4", 0.5, dict(cap="top")),
 ("P5|But after standing", L + "Broll_nurse_walking_slowly_in_pain_.mp4", 0.0, {}),
 ("P5|With no room", L + "new_balance.mp4", 6.0, dict(cap="top", z=1.4, fy=0.7, mark=X(0.6, y=1250))),
 ("P5|that morning fit", L + "Larissa_Mom_Foot_pain_01.MOV", 3.0, {}),
 # P6 reveal
 ("P6|So which shoe", L + "Broll_nurse_pushing_an_elderly_in_a_wheelchair_while_wearing_CW_shoes.MOV", 30.0, dict(dim=0.5, title="THE NURSES' TOP CHOICE")),
 ("P6|The clear favorite", DOCS("d6", "S_ours"), 0, dict(cap_y=1500, flash=1)),
 ("P6|It wasn't the", L + "Broll_nurse_holding_and_showing_off_CW_shoes.MOV", 0.5, {}),
 ("P6|but it's the", L + "Broll_nurse_happily_showing_CW_shoes.MOV", 0.5, {}),
 # P7 toe box
 ("P7|Here's why it", L + "Brianna_Nurse_Wearing_on_the_shoe_03.MOV", 4.0, {}),
 ("P7|First, the toe", L + "OSCS_Wide_Toe_Box_01.mov", 0.5, dict(cap="top", zoomblur=1)),
 ("P7|It's shaped to", L + "OSCS_Wide_Toe_Box_05.MOV", 0.5, dict(cap="top")),
 ("P7|so your big", L + "Wide_toe_box_toes_wiggling-1.mov", 1.0, dict(cap="top")),
 ("P7|without being shoved", L + "Larissa_Mom_Wide_Toe_Box_02.MOV", 0.5, dict(cap="top", mark=TICK(0.4, y=1250))),
 # P8 stretch-knit
 ("P8|Second, the upper", L + "OSCS_Fabric_01.MOV", 1.0, dict(zoomblur=1)),
 ("P8|Instead of a", L + "Broll_Angled__Bunion_revise_2.mp4", 0.0, dict(fit=1, fit_z=1.75, cap="top")),
 ("P8|As your feet", L + "Brianna_Nurse_Showing_fabric_01.mov", 2.0, {}),
 ("P8|the shoe stretches", L + "Larissa_Mom_Fabric_02.MOV", 0.3, {}),
 # P9 arch support
 ("P9|And third, the", L + "OSCS_Nurse_Arch_Support_01.MOV", 1.0, dict(zoomblur=1)),
 ("P9|balances your weight", L + "OSCS_Arch_Support_04.MOV", 2.0, {}),
 ("P9|Instead of your", L + "OSCS_Nurse_Arch_Support_02.mov", 1.0, {}),
 ("P9|onto that tender", L + "Sticky_notes_Bunion.MOV", 21.0, dict(cap="top")),
 ("P9|it keeps your", L + "Broll_nurse_in_CW_shoes_doing_tiptoe,_hop,_walk_in_place_.MOV", 3.0, dict(cap="top")),
 # P10 the shift
 ("P10|For nurses walking", L + "Broll_nurse_showing_10,000_steps_counter.MOV", 1.0, {}),
 ("P10|on hard hospital", TT + "HOOK_A/kleyrdlee_7701490123375906078.mp4", 0.3, {}),
 ("P10|that means you", L + "Broll_nurse_going_in_and_out_of_the_house_with_the_CW_shoes_on.MOV", 4.0, {}),
 ("P10|clock out, and", L + "Brianna_Nurse_Getting_inside_car_01.MOV", 1.0, {}),
 ("P10|without that throbbing", L + "OSCS_Nurse_Walking_out_happy.MOV", 1.5, {}),
 ("P10|Plus, they're HSA", L + "Larissa_Mom_Holding_and_rotating_shoes_02.MOV", 1.0, {}),
 # P11 offer
 ("P11|Right now for", L + "OSCS_on_christmas_tree.MOV", 0.5, {}),
 ("P11|ComfortWear is running", "STICK", 0, {}),
 ("P11|You also get", L + "_thumbs_up.MOV", 2.0, dict(zoomblur=1)),
 ("P11|to test them", L + "OSCS_Nurse_Walking_03.MOV", 1.0, dict(cap="top")),
 ("P11|If they don't", L + "Brianna_Nurse_Walking_happily_01.MOV", 1.0, {}),
 ("P11|send them back", L + "OSCS_Wide_Toe_Box_06.MOV", 0.5, dict(cap="top")),
 # P12 CTA + end card
 ("P12|Click the link", "END", 0, {}),
]

STICKER = dict(bg=L + "OSCS_Fabric_02.MOV", bg_ss=1.0, head="HOLIDAY SALE", big="60% OFF", ribbon="+ FREE SHIPPING")
END_CARD = dict(video=L + "OSCS_Cushion_01.MOV", ss=2.0, dur=0.0, y=300, arrow_y=1390,
                lines=["HOLIDAY SALE", "60% OFF SITEWIDE", "+ FREE SHIPPING", "30-DAY MONEY-BACK", "GUARANTEE", "HSA / FSA ELIGIBLE"])   # StefanBrain's end-card lines, broken for size
MUSIC_DB = -20
SITE_CROP = {}
SITE_PAINT = {}
