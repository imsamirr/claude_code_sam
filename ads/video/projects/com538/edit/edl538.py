"""COM538 v2 EDL: podcast clip (host + Dr. Paul, one studio) over literal b-roll. Anchors are "SEC|first words".
v2 (user's Frame.io notes 2026-12-24): one studio for both presenters, dialogue-mode voice, no presenter zooms, Hoka with its logo at "thick running shoes",
insole going flat, overpronation walk, insole arch support (real + animation), cushioned-heel animation, H3 brand list as cut-outs over the host."""
DOC = {
 "hH1": dict(secs=["H1"], key="K_host", act="asking a skeptical, doubtful question, eyebrows raised, small open-hand gestures"),
 "hH2": dict(secs=["H2"], key="K_host", act="asking a surprised, doubtful question, leaning in a little, small open-hand gestures"),
 "hH3a": dict(secs=["H3"], until="H3|and planning", key="K_host", act="introducing the topic warmly and seriously, small hand gestures"),
 "hH3b": dict(secs=["H3"], frm="H3|Dr. Paul will", key="K_host", act="introducing her guest and listing three things calmly, hands low on the table, then a firm, serious look"),
 "dP1a": dict(secs=["P1"], until="P1|Thick running", key="K_doc", act="answering calmly with a small understanding nod, friendly"),
 "dP1b": dict(secs=["P1"], frm="P1|it comes down", until="P1|Soft running", key="K_doc", act="making one clear point, raising one finger slightly on the last word"),
 "hP2": dict(secs=["P2"], key="K_host", act="asking a follow-up question, surprised, small open-hand gestures"),
 "dP3a": dict(secs=["P3"], until="P3|When soft", key="K_doc", act="confirming with a firm nod"),
 "dP3c": dict(secs=["P3"], frm="P3|That's why so", until="P3|benched at", key="K_doc", act="explaining seriously, a small open-hand gesture"),
 "hP4": dict(secs=["P4"], key="K_host", act="asking a direct, curious question, small hand gesture"),
 "dP5a": dict(secs=["P5"], until="P5|First, you", key="K_doc", act="explaining with confidence, holding up two fingers briefly"),
 "hP6": dict(secs=["P6"], key="K_host", act="nodding, then asking a friendly question"),
 "dP7a": dict(secs=["P7"], until="P7|packing for", key="K_shoe2", act="recommending warmly, holding the shoe steady in both hands in front of his chest and glancing down at it once"),
 "hP8": dict(secs=["P8"], until="P8|By lunch,", key="K_host", act="doubtful and amused, shaking her head a little"),
 "dP9a": dict(secs=["P9"], until="P9|But the difference", key="K_doc", act="smiling and nodding, relaxed"),
 "dP9c": dict(secs=["P9"], frm="P9|That's why ComfortWear", until="P9|You can wear", key="K_doc", act="reassuring and confident, small open-hand gesture"),
}
T, L = "tiktok/", "lib/"
PP = T + "plussizeparkhoppers_"; MAY = T + "mayganhi_7364889571093417262.mp4"; ALA = T + "alastair.running_7651573330285317389.mp4"
HOOKS = {
 "H1": [("H1|Honestly,", "DOC:hH1", 0, {}), ("H1|Every plus-size", PP + "7665146272474533134.mp4", 45.0, dict(z=1.3, fy=0.0, nosplit=1)), ("H1|swears by", "DOC:hH1", 0, {}),
        ("H1|heading to", T + "disneyforfoodies_7354121301021314346.mp4", 6.4, dict(nosplit=1)), ("H1|How is", "DOC:hH1", 0, {})],
 "H2": [("H2|So you're", "DOC:hH2", 0, {}), ("H2|plus-size women", PP + "7634338191922728206.mp4", 47.0, dict(z=1.25, fy=0.0, nosplit=1)), ("H2|the wrong", "DOC:hH2", 0, {})],
 "H3": [("H3|If you're", "DOC:hH3a", 0, {}), ("H3|and planning", T + "disneyforfoodies_7354121301021314346.mp4", 52.2, {}), ("H3|with your", T + "disneyforfoodies_7354121301021314346.mp4", 6.4, {}),
        ("H3|Dr. Paul will", "DOC:hH3b", 0, {})],
}
# note 9 (H3): the host stays on screen and each named rival appears as a whole-shoe cut-out (real product frame, keyed), from its word to the next
OVERLAYS = {"H1": [("H1|Hokas,", "H1|you're telling", "gen/keys2/cut_hoka.png")],
            "H2": [("H2|Hokas,", "H2|Brooks,", "gen/keys2/cut_hoka.png"), ("H2|Brooks,", "H2|or On", "gen/keys2/cut_brooks.png"), ("H2|or On", None, "gen/keys2/cut_on.png")],
            "H3": [("H3|Hokas,", "H3|Nike,", "gen/keys2/cut_hoka.png"), ("H3|Nike,", "H3|Brooks are", "gen/keys2/cut_nike.png"), ("H3|Brooks are", "H3|the shoes", "gen/keys2/cut_brooks.png")]}
OVERLAY_BOX = dict(cx=540, cy=1140, w=660)
BODY = [
 ("P1|Look,", "DOC:dP1a", 0, {}),
 ("P1|Thick running", L + "hoka.mp4", 4.6, dict(z=1.15, fy=1.0, nosplit=1, rival="HOKA")),      # note 3: a Hoka with its logo readable
 ("P1|But for", PP + "7634338191922728206.mp4", 44.3, dict(z=1.25, fy=0.0)),
 ("P1|on concrete,", L + "Larissa_Mom_Foot_pain_02.MOV", 5.2, dict(dt=-0.25)),
 ("P1|it comes down", "DOC:dP1b", 0, {}),
 ("P1|Soft running", T + "kayxct__7350978595533098241.mp4", 21.15, dict(spd=0.78, z=1.12, fy=1.0, nosplit=1)), ("P1|for a quick", T + "kayxct__7350978595533098241.mp4", 22.95, dict(spd=0.78, z=1.3, fy=1.0, fx=0.6, burst=1, nosplit=1)),
 ("P1|not to hold", PP + "7383816165354736927.mp4", 37.4, dict(nosplit=1)),
 ("P1|for twelve", T + "disneyforfoodies_7480703209653161247.mp4", 19.5, {}),
 ("P2|So you're", "DOC:hP2", 0, {}),
 ("P2|standing in", T + "brewsandqueues_7523651987225857310.mp4", 50.1, {}),
 ("P2|all that", "DOC:hP2", 0, {}),
 ("P3|That's exactly", "DOC:dP3a", 0, {}),
 ("P3|When soft", L + "BROKEN_INSOLES_1.mov", 1.0, {}),                                                       # note 4: an insole going flat
 ("P3|your arch", L + "BROKEN_INSOLES_5.mov", 0.2, {}),
 ("P3|The sole", T + "juicyjuicingj_7334841983632182574.mp4", 22.3, dict(z=1.18, fy=1.0, nosplit=1, rival="HOKA")),
 ("P3|your ankles", L + "Broll_4.0", 6.6, dict(z=1.2, fy=0.8, nosplit=1)),                                   # note 5: a woman walking with overpronation, from behind
 ("P3|and your heel", PP + "7391997795810463006.mp4", 25.0, dict(z=1.38, fy=1.0)),
 ("P3|directly on", PP + "7391997795810463006.mp4", 28.3, dict(z=1.25, fy=1.0)),
 ("P3|That's why so", "DOC:dP3c", 0, {}),
 ("P3|benched at", "gen/broll/pool30.mp4", 1.0, {}),
 ("P4|So what", "DOC:hP4", 0, {}),
 ("P5|It comes", "DOC:dP5a", 0, {}),
 ("P5|First, you", L + "OSCS_Cushion_01.MOV", 0.4, {}),                                                       # note 6: the insole arch support
 ("P5|that stays", L + "CUSHION_AND_ARCH_SUPPORT_1.mov", 2.6, {}),
 ("P5|so your arch", L + "scene_revise_4_(1).mp4", 0.2, dict(fx=0.62, nosplit=1)),
 ("P5|Second, you", L + "OSCS_Fabric_01.MOV", 5.5, {}),
 ("P5|that moves", L + "OSCS_Montage_12.MOV", 0.5, {}),
 ("P5|instead of", L + "Wide_toe_box_toes_wiggling-2.mov", 1.0, {}),
 ("P5|as your feet", PP + "7391997795810463006.mp4", 0.2, {}),
 ("P5|in the heat.", PP + "7665146272474533134.mp4", 42.2, dict(z=1.3, fy=0.0)),
 ("P5|And you want", L + "SLIP-RESISTANT_1.MOV", 4.3, {}),
 ("P5|for wet", L + "SLIP-RESISTANT_3.mov", 0.3, dict(z=1.2, fy=1.0)),
 ("P6|All right,", "DOC:hP6", 0, {}),
 ("P7|Yes,", "DOC:dP7a", 0, {}),
 ("P7|packing for", L + "Broll_packing_ortho_stretch_in_carryon.mp4", 5.5, {}),
 ("P7|It has a", L + "Pulling_out_insole.MOV", 1.0, {}),
 ("P7|a cushioned", L + "Broll_Anim_1_render_revise_5.mp4", 1.0, dict(fx=0.78, nosplit=1, dt=-0.2)),              # note 8: the cushioned heel
 ("P7|and a stretch-knit", L + "OSCS_Walking_07.MOV", 0.5, {}),
 ("P8|A shoe", "DOC:hP8", 0, {}),
 ("P8|By lunch,", PP + "7391997795810463006.mp4", 33.8, dict(z=1.15, nosplit=1)),
 ("P9|I get", "DOC:dP9a", 0, {}),
 ("P9|But the", L + "OSCS_Walking_05.MOV", 4.2, {}),
 ("P9|is finally", L + "B-Roll_-_Walking_on_Concrete.MOV", 0.5, {}),
 ("P9|instead of", ALA, 17.6, dict(rival="BROOKS")),
 ("P9|that goes", L + "broll_bad_insole2.MOV", 1.2, dict(z=1.14, fy=0.0)),
 ("P9|That's why ComfortWear", "DOC:dP9c", 0, {}),
 ("P9|You can wear", L + "B-Roll_-_Outside_5.MOV", 0.6, {}),
 ("P9|and if you", L + "Broll_opening_comfortwear_shoebox.MOV", 8.5, {}),
 # the end card starts on the host's sale question; Dr. Paul's offer answer plays over it (its own audio is COM514's CTA voice, so it is muted)
 ("P10|And they're", "END", 0, dict(dt=-0.05)),
]
AUTOSPLIT = 2.6
HEADLINE = {}; LOWER3 = {}
STICKER = dict(bg="", bg_ss=0, head="", big="", ribbon="")
END_CARD = dict(video="gen/endcard/CW_Endcard_2.mp4", dur=9.93)
MUSIC_DB = -20
SITE_CROP = {}; SITE_PAINT = {}
CAPTION_FIX = {"arch-support": "arch support"}        # user, note 6: "arch support insole" not "arch-support insole" (on-screen text)
