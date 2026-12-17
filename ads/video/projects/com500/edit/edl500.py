"""COM500 shot list. Each shot: (anchor, src, in-point seconds, options).
anchor = "<section>|<first words of the line the cut lands on>" (the cut lands just before that word).
src: DOC:<seg> = the base ad's podiatrist (DISNEY4 kling avatar renders of her, clean, gen/docsrc/) re-mouthed to our VO with
Kie volcengine video-to-video lip-sync; ANIM:<t> = the base ad's 2D foot animation from reference/SOURCE.mp4 at t (top 60 %),
o["doc"] keys a presenter segment under it (green); reference/SOURCE.mp4 = base ad frames (z 1.34 from the top pushes its burned
caption out of frame); lib/ = owned Drive library (Larissa = the base ad's creator); tiktok/ = creator clips (sources.tsv);
stock/ = Mixkit free licence; gen/stills = live-site product photos (2026-12-17).
Options: cap_y / cap="top", fx/fy/z, spd, gray, mark, burst, flash, zoomblur, cards=[{text, at}], arrow=y."""
L, T, S, R = "lib/", "tiktok/", "gen/stills/", "reference/SOURCE.mp4"
ANIM_SRC = R
SRCZ = dict(z=1.34, fy=0.0)          # base-ad frames: punch in from the top so the old caption leaves the frame

DOC = {
 "dP1a": dict(secs=["P1"], until="P1|For plus-size", src="gen/docsrc/D_hook.mp4", src_ss=0.0, green=1),
 "dP1b": dict(secs=["P1"], frm="P1|every step lands", src="gen/docsrc/D_hook.mp4", src_ss=8.0, green=1),
 "dP2": dict(secs=["P2"], frm="P2|causing that sharp,", src="gen/docsrc/D_d.mp4", src_ss=0.2),
 "dP3": dict(secs=["P3"], frm="P3|But there's a", src="gen/docsrc/D_f.mp4", src_ss=0.2),
 "dP6": dict(secs=["P6"], until="P6|The shoes are", src="gen/docsrc/D_f.mp4", src_ss=2.6),
}
# (dP4 "Your Hokas, Brooks, or On Clouds" and dP5 "This is ComfortWear." were planned and dropped for the 300-credit cap: b-roll shows the shoes instead)

# hook supers (brief, StefanBrain claims pass): base-ad label look (white caps on navy), 0-3 s, top safe area; no captions while up
HEADLINE = {
 "H1": dict(text="STOP LISTENING TO RUNNING SHOE HYPE AFTER HOLIDAY SHOPPING", red=["HYPE"], until=3.0, y=300),
 "H2": dict(text="STOP BLAMING YOUR BODY FOR HOLIDAY FOOT PAIN", red=["BODY"], until=3.0, y=300),
 "H3": dict(text="STUCK ON THE MALL BENCH? YOUR SHOES BETRAYED YOU", red=["BETRAYED"], until=3.0, y=300),
}
LOWER3 = {}
RED, BLUE = (200, 16, 30), (24, 60, 150)
CAP_COLORS = {**{w: RED for w in ["thousands", "extra", "flat", "swell", "2", "sizes", "3", "dead", "sharp", "stabbing", "sore", "throbbing",
                                  "collapse", "hurt", "betrayed", "wrecked", "flattens", "drops", "beating", "heavier", "60%", "100%", "30"]},
              **{w: BLUE for w in ["podiatrist", "ComfortWear", "arch", "stretch-knit", "sole"]}}
X = lambda at=0.0, x=540, y=760, r=170: dict(kind="x", at=at, x=x, y=y, r=r)
TICK = lambda at=0.0, x=540, y=760, r=150: dict(kind="tick", at=at, x=x, y=y, r=r)

HOOKS = {
 "H1": [("H1|If you're heavier", L + "IMG_0380.MOV", 2.0, {}),
        ("H1|and holiday shopping", T + "mallwide/attractions_7181215748910583086.mp4", 6.0, {}),
        ("H1|stop listening to", T + "mallshoe/jdofficial_7547274063752875286.mp4", 0.0, dict(spd=0.85, z=1.3, fy=0.0)),
        ("H1|I'm a podiatrist,", T + "foam/paulthepodiatrist_7389162967029304608.mp4", 6.5, dict(z=1.55, fy=0.0)),
        ("H1|are what let", L + "Broll_overweight_lady_giving_thumbs_down_while_holding_non-CW_shoes.MOV", 2.0, dict(mark=X(0.3, y=1000)))],
 "H2": [("H2|If holiday shopping", L + "Broll_overweight_lady_going_to_bed_and_getting_up_in_foot_pain.MOV", 15.0, {}),
        ("H2|stop blaming your", L + "IMG_3582.MOV", 1.5, {}),
        ("H2|For women carrying", T + "mallwide/meganmauk_7442839187289656622.mp4", 12.0, {}),
        ("H2|soft running sneakers", T + "foam/alexfilitti_7372496374090173729.mp4", 15.9, dict(cap="top")),
        ("H2|I'm a podiatrist,", L + "IMG_0380.MOV", 8.0, {})],
 "H3": [("H3|Stuck on a", L + "rubbing_heel.MOV", 7.0, {}),
        ("H3|else kept shopping?", T + "mallwide/attractions_7181215748910583086.mp4", 9.0, {}),
        ("H3|When you carry", T + "foam/cchungy__7214168808423050538.mp4", 6.6, dict(cap="top", z=1.3, fy=1.0)),
        ("H3|squishy running sneakers", T + "foam/alexfilitti_7311649747239030049.mp4", 16.9, dict(cap="top", spd=0.66)),
        ("H3|I'm a podiatrist,", L + "IMG_0381.MOV", 1.0, {})],
}

BODY = [
 # P1 the mall reality: animation + podiatrist keyed under it (base ad 0:23-0:36), b-roll inserts
 ("P1|Here's what nobody", "ANIM:23.0", 0, dict(doc="dP1a", alen=1.6)),
 ("P1|A day of", "stock/mix_25516.mp4", 0.5, dict(fx=0.5)),
 ("P1|on hard concrete", "ANIM:31.0", 0, dict(doc="dP1a", alen=4.5)),
 ("P1|For plus-size women", L + "IMG_3590.MOV", 0.5, {}),
 ("P1|every step lands", "ANIM:27.5", 0, dict(doc="dP1b", alen=2.4)),
 # P2 timeline of failure
 ("P2|Hour 1, your", T + "foam/alexfilitti_7311649747239030049.mp4", 18.6, dict(cap="top")),
 ("P2|By hour 3,", L + "IMG_6411.MOV", 0.8, {}),
 ("P2|That soft sneaker", "ANIM:79.0", 0, dict(alen=0.8)),
 ("P2|and as your", R, 43.1, dict(SRCZ)),
 ("P2|your shoes feel", L + "Broll_female_showing_thumbs_down_on_a_non-CW_.MOV", 1.0, {}),
 ("P2|With the foam", L + "rubbing_feet.mov", 5.0, {}),
 ("P2|causing that sharp,", "DOC:dP2", 0, {}),
 # P3 the bench and the failed recovery
 ("P3|By afternoon, you're", R, 55.4, dict(SRCZ)),
 ("P3|while everyone else", "stock/mix_9060.mp4", 1.0, dict(fx=0.48)),
 ("P3|You limp home", L + "IMG_0386.MOV", 2.0, dict(burst=1)),
 ("P3|ice your heels,", L + "IMG_6410.MOV", 1.0, dict(burst=1)),
 ("P3|but you still", L + "Broll_female_in_pain_while_massaging_foot.MOV", 4.0, {}),
 ("P3|But there's a", "DOC:dP3", 0, {}),
 # P4 the villain
 ("P4|Your Hokas, Brooks,", L + "hoka.mp4", 1.0, dict(cap="top", burst=1)),
 ("P4|or On Clouds", T + "shoewall/lasvegasnorthpo_7507686918214208811.mp4", 0.0, dict(spd=0.88)),
 ("P4|not real support.", L + "BROLL_showing_expensive_runners_in_the_closet_going_unused.MOV", 0.3, dict(burst=1)),
 ("P4|They feel great", T + "mallshoe/annadani_7358872736745196842.mp4", 30.4, dict(cap="top", z=1.32, fy=0.0)),
 ("P4|but under weight", R, 40.7, dict(SRCZ, cap="top")),
 ("P4|that foam flattens", T + "foam/cchungy__7214168808423050538.mp4", 11.35, dict(cap="top", z=1.3, fy=1.0, spd=0.66)),
 ("P4|your arch drops,", "ANIM:79.85", 0, dict(alen=0.95, burst=1)),
 ("P4|heels take the", L + "Broll_massaging_foot.MOV", 2.0, {}),
 # P5 the solution
 ("P5|This is ComfortWear.", L + "showing_shoe_features.MOV", 2.5, dict(flash=1)),
 ("P5|The sole absorbs", L + "IMG_6849(1).MOV", 1.0, {}),
 ("P5|before it reaches", L + "Broll_showing_stride_cushion.mp4", 2.0, dict(cap="top")),
 ("P5|while structured arch", L + "scene_2_render.mp4", 0.0, dict(zoomblur=1)),
 ("P5|built directly into", L + "IMG_6848.MOV", 1.0, {}),
 ("P5|so it doesn't", L + "arch_support(1).MOV", 0.8, {}),
 ("P5|And the stretch-knit", L + "Body_2-stretching_knit_upper.mov", 1.0, dict(zoomblur=1)),
 ("P5|so they don't", L + "IMG_0632.MOV", 2.5, {}),
 # P6 reframing the blame
 ("P6|Most women I", "DOC:dP6", 0, {}),
 ("P6|The shoes are", L + "Broll_overweight_lady_giving_thumbs_down_while_holding_non-CW_shoes.MOV", 9.0, {}),
 ("P6|and that's the", L + "IMG_0392.MOV", 2.0, {}),
 ("P6|before your next", L + "Broll_overweight_female_putting_on_CW_shoes_(side_view).MOV", 3.0, {}),
 # P7 offer, guarantee, CTA (brief's graphic cards; StefanBrain claims pass)
 ("P7|Right now for", L + "OSCS_on_christmas_tree.MOV", 0.0, {}),
 ("P7|ComfortWear is 60%", S + "colorways.mp4", 0, dict(cards=[dict(text="CHRISTMAS SALE: / 60% OFF", at=0.15, navy_first=1, size=72, size2=130)])),
 ("P7|with free shipping,", L + "IMG_5087.MOV", 1.0, dict(cards=[dict(text="FREE SHIPPING / HSA/FSA ELIGIBLE", at=0.1, navy_first=0)])),
 ("P7|If you don't", L + "Broll_overweight_lady_putting_ON_CW_shoes.MOV", 30.0, dict(cards=[dict(text="30-DAY MONEY-BACK / GUARANTEE / 100% RISK-FREE", at=0.15, nred=2, size=84, size2=84)])),
 ("P7|get 100% of", L + "IMG_0389.MOV", 1.0, dict(cards=[dict(text="30-DAY MONEY-BACK / GUARANTEE / 100% RISK-FREE", at=0.0, nred=2, size=84, size2=84, nopop=1)])),
 ("P7|Order today while", L + "Broll_overweight_lady_walking_outside_in_CW_shoes.MOV", 7.5, {}),
 ("P7|and be the", L + "IMG_7244.MOV", 0.5, dict(cards=[dict(text="TAP BELOW TO SHOP / 60% OFF CHRISTMAS SALE", at=0.2, size=84, size2=64)], arrow=1480)),
]

STICKER = dict(bg=L + "IMG_5087.MOV", bg_ss=1.0, head="CHRISTMAS SALE", big="60% OFF", ribbon="+ FREE SHIPPING")
END_CARD = None
MUSIC_DB = 0   # base ad music stem (Demucs no_vocals) sits ~15 dB under our VO at 0 dB
SITE_CROP = {}
SITE_PAINT = {}
