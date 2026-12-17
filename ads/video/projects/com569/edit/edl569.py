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
DOCSEG = json.load(open(os.path.join(os.path.dirname(__file__), "..", "gen", "avatar", "segments.json")))
# corner cut-outs (gen/pip569.py): bottom-left as the base ad; hooks H1/H2 for the whole hook, the close for P13-P14
PIP = {"dH1": dict(x=-40), "dH2": dict(x=-40), "dC1": dict(x=-60), "dC2": dict(x=-60)}
PIPCAP = 880                                             # captions above the corner presenter while she is up
HEADLINE = {}                                            # brief: captions only, no supers (exception: the name card)
LOWER3 = {"H1": dict(t0=0.3, t1=3.2), "H2": dict(t0=0.3, t1=3.2), "H3": dict(at="H3b", d=2.6)}
X = lambda at=0.0, x=540, y=760, r=170: dict(kind="x", at=at, x=x, y=y, r=r)
TICK = lambda at=0.0, x=540, y=760, r=150: dict(kind="tick", at=at, x=x, y=y, r=r)

HOOKS = {
 "H1": [("H1|We asked", C(13), 0.5, dict(cap_y=PIPCAP)),
        ("H1|whose New Year's", C(30), 0.1, dict(cap_y=PIPCAP)),
        ("H1|one simple question:", C(8), 0.3, dict(cap_y=PIPCAP)),
        ("H1|what shoes are", C(38), 3.0, dict(cap_y=PIPCAP)),
        ("H1|to hit your", C(17), 0.5, dict(cap_y=PIPCAP)),
        ("H1|And the answers", C(12), 0.3, dict(cap_y=PIPCAP))],
 "H2": [("H2|Thick running shoes", C(59), 8.0, dict(cap_y=PIPCAP)),
        ("H2|are the worst", C(48), 0.3, dict(cap_y=PIPCAP)),
        ("H2|a heavier woman", C(28), 0.0, dict(cap_y=PIPCAP)),
        ("H2|for a 10,000-step", C(17), 0.5, dict(cap_y=PIPCAP)),
        ("H2|As a podiatrist,", C(11), 0.3, dict(cap_y=PIPCAP)),
        ("H2|I know that", C(49), 4.0, dict(cap_y=PIPCAP)),
        ("H2|but running shoes", C(12), 0.3, dict(cap_y=PIPCAP)),
        ("H2|for daily walking", C(13), 0.5, dict(cap_y=PIPCAP)),
        ("H2|on hard concrete.", C(30), 0.1, dict(cap_y=PIPCAP))],
 "H3": [("H3a|$165 for Hokas,", C(48), 0.2, dict(cap="top")),
        ("H3a|$180 for On", C(46), 7.0, dict(cap_y=1500, z=1.3, fy=1.0)),
        ("H3a|$140 for New", NB, 1.0, dict(cap="top")),
        ("H3a|plus Skechers,", C(41), 2.0, dict(cap="top")),
        ("H3a|all sitting in", C(0), 0.0, {}),
        ("H3a|Four pairs bought", C(63), 1.0, {}),
        ("H3a|for a 10,000-step", C(17), 0.5, {}),
        ("H3a|useless by step", NONCW_WALK, 12.0, {}),
        ("H3b|So we asked", "DOC:dH3", 0, dict(cap_y=1500))],
}

BODY = [
 # P1 Skechers
 ("P1|Most people start", "DOC:d1", 0, dict(cap_y=1500)),
 ("P1|They are affordable,", C(16), 0.3, dict(cap="top")),
 ("P1|and that memory", C(33), 0.3, dict(cap="top")),
 ("P1|amazing when you", PAIN_AFTER, 2.0, {}),
 # P2 memory foam goes flat
 ("P2|But that is", C(10), 0.5, {}),
 ("P2|before setting a", STREET, 0.5, {}),
 ("P2|Memory foam compresses", C(44), 0.3, dict(cap="top", zoomblur=1)),
 ("P2|under your weight", C(11), 0.5, {}),
 ("P2|and by step", C(9), 2.0, {}),
 ("P2|you are standing", C(60), 0.3, dict(cap="top")),
 ("P2|which is actually", C(50), 0.2, dict(cap="top")),
 # P3 Hoka
 ("P3|Next, they tried", "DOC:d3", 0, dict(cap_y=1500)),
 ("P3|because that massive", C(52), 3.0, dict(cap="top", dt=-0.7)),
 ("P3|looks impressive.", C(42), 5.0, dict(cap="top")),
 # P4 rocker
 ("P4|Those thick rocker", C(35), 44.5, dict(cap_y=1500, z=1.15, fy=0.8)),
 ("P4|change the way", C(45), 0.3, dict(cap="top")),
 ("P4|and that different", C(39), 2.0, {}),
 ("P4|puts more pressure", C(1), 18.5, dict(cap="top")),
 # P5 bulky, knees
 ("P5|On top of", C(35), 30.0, dict(cap="top")),
 ("P5|That high stack", KAYLA, 17.5, dict(cap="top")),
 ("P5|and by step", C(40), 0.0, {}),
 ("P5|your legs have", C(31), 12.0, {}),
 ("P5|A lot of", C(24), 0.0, dict(cap="top")),
 ("P5|more than their", C(29), 0.0, {}),
 # P6 New Balance
 ("P6|Then you have", "DOC:d6", 0, dict(cap_y=1500)),
 ("P6|Probably the most", NB, 6.0, dict(cap="top", dt=-0.45)),
 ("P6|They feel great", NB, 12.0, dict(cap="top", z=1.2, fy=0.7)),
 ("P6|but they are", C(58), 1.0, dict(cap="top")),
 # P7 swelling
 ("P7|And after miles", NONCW_WALK, 8.0, {}),
 ("P7|that standard fit", LACE, 1.0, dict(cap="top")),
 ("P7|as your feet", C(56), 0.3, {}),
 ("P7|What felt perfectly", C(65), 12.0, {}),
 ("P7|can feel a", PAIN_AFTER, 12.0, {}),
 # P8 On Clouds
 ("P8|Next, On Clouds.", "DOC:d8", 0, dict(cap_y=1500)),
 ("P8|Expensive at", "DOC:d8", 0, dict(cap_y=1500, z=1.2, fy=0.3, dt=-0.35)),
 ("P8|They are lightweight,", C(43), 4.0, dict(cap="top", dt=-0.6)),
 ("P8|and honestly,", C(46), 1.5, {}),
 # P9 narrow toe box
 ("P9|But trying to", C(14), 0.3, {}),
 ("P9|and that is", C(61), 7.0, dict(cap="top", z=1.35, fy=1.0)),
 ("P9|For a heavier", HARD_TIME, 1.5, {}),
 ("P9|you need a", HARD_TIME, 9.0, {}),
 # P10 the turn and the reveal
 ("P10|So what actually", C(55), 3.0, {}),
 ("P10|After we asked", C(4), 1.0, {}),
 ("P10|the same answer", C(3), 2.0, dict(dim=0.5, title="THE SAME ANSWER KEPT COMING UP", nosplit=1)),
 ("P10|ComfortWear. Not the", "DOC:d10", 0, dict(cap_y=1500, flash=1)),
 ("P10|but it solves", C(7), 0.3, {}),
 ("P10|that actually matter", C(6), 12.0, {}),
 ("P10|trying to walk", C(15), 0.3, {}),
 # P11 toe box + cushioning
 ("P11|The toe box", C(22), 0.5, dict(cap="top", zoomblur=1)),
 ("P11|so your toes", C(26), 1.0, dict(cap="top")),
 ("P11|The cushioning is", C(20), 0.5, dict(cap="top")),
 ("P11|without making the", C(2), 0.5, dict(cap="top")),
 # P12 stretch upper
 ("P12|And the stretch", C(21), 1.0, dict(cap="top", zoomblur=1)),
 ("P12|more room as", C(18), 2.0, dict(cap="top")),
 # P13 the difference (doctor full frame, then in the corner over b-roll for the close, as the base ad)
 ("P13|That is the", "DOC:d13", 0, dict(cap_y=1500)),
 ("P13|ComfortWear is designed", SEN_CW_WALK, 1.0, dict(cap_y=PIPCAP)),
 ("P13|who have to", C(23), 0.5, dict(cap_y=PIPCAP)),
 ("P13|And when you", C(65), 2.0, dict(cap_y=PIPCAP)),
 ("P13|you need real", C(32), 0.0, dict(cap_y=PIPCAP)),
 # P14 offer (brief: no stickers; the doctor delivers it, product shots)
 ("P14|Right now for", C(3), 10.0, dict(cap_y=PIPCAP)),
 ("P14|ComfortWear is 60%", C(25), 2.0, dict(cap_y=PIPCAP)),
 ("P14|and they are", UPSTAIRS, 1.0, dict(cap_y=PIPCAP)),
 # P15 30 days + close
 ("P15|You get 30", C(19), 1.0, {}),
 ("P15|send them back", C(5), 60.0, {}),
 ("P15|More than enough", C(6), 20.0, {}),
 ("P15|on your daily", UPSTAIRS, 6.0, {}),
 ("P15|If your resolution", "DOC:dE", 0, dict(cap_y=1500)),
 ("P15|Tap the link", "END", 0, {}),
]

END_CARD = dict(video="gen/endcard/CW_Endcard_2.mp4", dur=9.93, user=True)
MUSIC_DB = -2           # base ad: music stem ~18 LU under the voice; the stem sits at -32 LUFS
SITE_CROP = {}
SITE_PAINT = {}
