"""COM569 shot list ("Steps as the New Year's resolution", net new on the structure of our COM284_HO1). Each shot: (anchor, src, in-point s, options).
anchor = "<section>|<first words of the line the cut lands on>". Words: StefanBrain (edit/sb/COM569_script.md).
src: DOC:<seg> = Dr. Rodriguez, DPM (the base ad's podiatrist character, named by the brief) as an AI avatar: clean keyframes edited from the
base ad's own frames (gen/keys), lip-synced to our VO with Kie kling/ai-avatar-pro (gen/avatar). PIP = the same clip cut out in the corner.
lib/ = owned Drive library; tiktok/ + stock/ = sourced (edit/sourcing_tt.json); END = the user's Christmas end card CW_Endcard_2."""
import json, os
_I = json.load(open(os.path.join(os.path.dirname(__file__), "..", "build", "lib_info.json")))
C = lambda i: "lib/" + _I[str(i)][0]
NB, NONCW_WALK = "lib/new_balance.mp4", "lib/_a_non-CW_shoes_on.mov"
PAIN_AFTER = "lib/Broll_senior_in_pain_after_putting_on_a_non-CW_shoes.mov"
HARD_TIME = "lib/Broll_senior_having_a_hard_time_putting_on_non-CW_shoes_and_walked_in_pain_after_.mov"
SEN_CW_WALK, UPSTAIRS = "lib/Broll_senior_happily_walking_outside_in_CW_shoes.mov", "lib/Broll_senior_going_upstairs_happily_in_CW_shoes.mov"
KAYLA = "tiktok/P4_rocker/kayladrobles_7119191449366793514.mp4"      # @kayladrobles: thick-soled Hoka walking on asphalt, POV
COURT = "tiktok/H2_bg/courtneylynea_7234205332367592750.mp4"         # @courtneylynea: heavier woman's POV in Hoka Bondi 8 on concrete
LACE, STREET = "stock/mix_14766.mp4", "stock/mix_21358.mp4"          # Mixkit (free licence): laces on a path; woman walking toward camera

# presenter segments (gen/avatar/segments.json: take, ss = take time of the clip's first frame, dur)
DOCSEG = json.load(open(os.path.join(os.path.dirname(__file__), "..", "gen", "avatar", "segments_v2.json")))
# corner cut-outs (gen/pip569.py): bottom-left as the base ad; hooks H1/H2 for the whole hook, the close for P13-P14
PIP = {"dH1": dict(x=-40), "dH2": dict(x=-40), "dC1": dict(x=-60), "dC2": dict(x=-60)}
PIPCAP = 880                                             # captions above the corner presenter while she is up
HEADLINE = {}                                            # brief: captions only, no supers (exception: the name card)
LOWER3 = {"H1": dict(t0=0.3, t1=3.2), "H2": dict(t0=0.3, t1=3.2), "H3": dict(at="H3b", d=2.6)}
X = lambda at=0.0, x=540, y=760, r=170: dict(kind="x", at=at, x=x, y=y, r=r)
TICK = lambda at=0.0, x=540, y=760, r=150: dict(kind="tick", at=at, x=x, y=y, r=r)

# v2 (Mica's review 2026-12-17): StefanBrain's trimmed body (one failure per rival; ComfortWear by ~1:09-1:14), clips once per ad,
# no woods walk twice, ComfortWear shown only in the black/purple colourway the doctor holds, strong H1 first frame.
PU = lambda f: "lib/" + f
HOLD06, IMG6405, IMG6404 = PU("Larissa_Mom_Holding_shoes_06.MOV"), PU("IMG_6405.MOV"), PU("IMG_6404.MOV")
COUCH, OKG, NURSE = PU("Larissa_Mom_Sitting_on_couch_03.MOV"), PU("_OK_gesture.mov"), PU("OSCS_Nurse_Showing_shoes_02.MOV")
WALKF, FEETMIR, OUT6210 = PU("OSCS_Walking_01.mov"), PU("copy_258652DB-7608-4A78-8292-47CFF6A795DD.mov"), PU("IMG_6210.MOV")
SHOW04, TIPTOE, IMG5091 = PU("OSCS_Female_Showing_shoes_04.mov"), PU("Broll_on_tiptoe_while_wearing_CW_shoes.mov"), PU("IMG_5091.MOV")
LARWALK, PURPOUT, FEET6369 = PU("IMG_3574.MOV"), PU("Broll_close_up_view_of_the_purple_shoes_outdoor_while_holding_it.MOV"), PU("IMG_6369.MOV")
NS = dict(nosplit=1)

HOOKS = {
 "H1": [("H1|We asked", C(8), 0.3, dict(cap_y=PIPCAP)),
        ("H1|whose New Year's", C(30), 0.1, dict(cap_y=PIPCAP)),
        ("H1|one simple question:", C(13), 4.0, dict(cap_y=PIPCAP)),
        ("H1|what shoes are", C(38), 3.0, dict(cap_y=PIPCAP)),
        ("H1|to hit your", C(17), 0.5, dict(cap_y=PIPCAP, **NS)),
        ("H1|And the answers", C(65), 12.0, dict(cap_y=PIPCAP))],
 "H2": [("H2|Thick running shoes", C(59), 8.0, dict(cap_y=PIPCAP)),
        ("H2|are the worst", C(48), 0.3, dict(cap_y=PIPCAP)),
        ("H2|a heavier woman", C(35), 80.0, dict(cap_y=PIPCAP, z=1.25, fy=1.0)),
        ("H2|for a 10,000-step", C(17), 0.5, dict(cap_y=PIPCAP, **NS)),
        ("H2|As a podiatrist,", C(49), 4.0, dict(cap_y=PIPCAP)),
        ("H2|I know that", C(10), 0.5, dict(cap_y=PIPCAP)),
        ("H2|but running shoes", C(58), 1.0, dict(cap_y=PIPCAP)),
        ("H2|for daily walking", C(13), 0.5, dict(cap_y=PIPCAP)),
        ("H2|on hard concrete.", C(30), 0.1, dict(cap_y=PIPCAP))],
 "H3": [("H3a|$165 for Hokas,", C(48), 0.2, dict(cap="top")),
        ("H3a|$180 for On", C(46), 7.0, dict(cap_y=1500, z=1.3, fy=1.0)),
        ("H3a|$140 for New", NB, 1.0, dict(cap="top")),
        ("H3a|plus Skechers,", C(41), 2.0, dict(cap="top")),
        ("H3a|all sitting in", C(0), 0.0, {}),
        ("H3a|Four pairs bought", C(63), 1.0, {}),
        ("H3a|for a 10,000-step", C(17), 0.5, NS),
        ("H3a|useless by step", C(29), 0.0, {}),
        ("H3b|So we asked", "DOC:dH3", 0, dict(cap_y=1500))],
}

BODY = [
 # Skechers: intro + the foam failure
 ("P1|Most people start", "DOC:d1", 0, dict(cap_y=1500)),
 ("P2|Memory foam compresses", C(33), 0.3, dict(cap="top")),
 ("P2|goes flat under", C(11), 0.5, {}),
 ("P2|and by step", C(9), 2.0, {}),
 ("P2|you are standing", C(44), 7.0, dict(cap="top", nosplit=1)),   # continuous 6.77-12.7 s (scene scan)
 ("P2|which is actually", C(50), 0.2, dict(cap="top")),
 # Hoka: intro + stack height
 ("P3|Next, they tried", "DOC:d3", 0, dict(cap_y=1500)),
 ("P3|because that massive", C(52), 3.0, dict(cap="top", dt=-0.7)),
 ("P3|looks impressive.", C(42), 5.0, dict(cap="top")),
 ("P5|That high stack", KAYLA, 17.5, dict(cap="top")),
 ("P5|and by step", C(40), 0.0, {}),
 ("P5|your legs have", C(31), 12.0, {}),
 # New Balance: intro + swelling
 ("P6|Then you have", "DOC:d6", 0, dict(cap_y=1500)),
 ("P7|And after miles", NONCW_WALK, 8.0, {}),
 ("P7|that standard fit", LACE, 1.0, dict(cap="top")),
 ("P7|as your feet", C(56), 0.3, {}),
 # On Cloud: intro + narrow toe box
 ("P8|Next, On Clouds.", "DOC:d8", 0, dict(cap_y=1500)),
 ("P9|But trying to", C(14), 0.3, {}),
 ("P9|and that is", C(61), 7.0, dict(cap="top", z=1.35, fy=1.0)),
 ("P9|how narrow the", C(43), 7.0, dict(cap="top")),
 # the turn and the reveal
 ("P10|So what actually", C(55), 3.0, {}),
 ("P10|After we asked", STREET, 0.5, {}),
 ("P10|the same answer", C(3), 2.0, dict(dim=0.5, title="THE SAME ANSWER KEPT COMING UP", nosplit=1)),
 ("P10|ComfortWear. Not the", "DOC:d10", 0, dict(cap_y=1500, flash=1)),
 ("P10|but it solves", NURSE, 0.5, {}),
 ("P10|that actually matter", TIPTOE, 2.0, {}),
 ("P10|when you are", LARWALK, 1.0, dict(nosplit=1)),
 # features (black/purple only, as the doctor holds)
 ("P11|The toe box", IMG6404, 5.0, dict(cap="top", zoomblur=1)),
 ("P11|so your toes", FEETMIR, 10.0, dict(cap="top")),
 ("P11|The cushioning is", HOLD06, 3.5, dict(cap="top")),
 ("P11|without making the", OKG, 0.3, dict(cap="top")),
 ("P12|And the stretch", C(18), 2.0, dict(cap="top", zoomblur=1)),
 ("P12|more room as", PU("IMG_5087.MOV"), 18.0, dict(cap="top")),
 # the close: doctor in the corner holding our shoe, calm b-roll behind her
 ("P13|ComfortWear is designed", OUT6210, 1.0, dict(cap_y=PIPCAP)),
 ("P13|who have to", FEET6369, 0.3, dict(cap_y=PIPCAP)),
 ("P13|And when you", LARWALK, 9.0, dict(cap_y=PIPCAP)),
 ("P13|you need real", COUCH, 11.0, dict(cap_y=PIPCAP)),
 ("P14|Right now for", C(3), 10.0, dict(cap_y=PIPCAP)),
 ("P14|ComfortWear is 60%", IMG6405, 4.0, dict(cap_y=PIPCAP)),
 ("P14|and they are", PURPOUT, 2.0, dict(cap_y=PIPCAP)),
 ("P15|You get 30", SHOW04, 0.4, {}),
 ("P15|send them back", IMG5091, 2.0, {}),
 ("P15|More than enough", C(6), 20.0, {}),
 ("P15|on your daily", WALKF, 10.0, {}),
 ("P15|If your resolution", "DOC:dE", 0, dict(cap_y=1500)),
 ("P15|Tap the link", "END", 0, {}),
]

END_CARD = dict(video="gen/endcard/CW_Endcard_2.mp4", dur=9.93, user=True)
MUSIC_DB = -2           # base ad: music stem ~18 LU under the voice; the stem sits at -32 LUFS
SITE_CROP = {}
SITE_PAINT = {}
