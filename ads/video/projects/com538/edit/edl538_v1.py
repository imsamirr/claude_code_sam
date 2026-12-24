"""COM538 EDL: podcast clip (host + Dr. Paul) over literal b-roll. Anchors are "SEC|first words"."""
# presenter segments (lip-synced with kling/ai-avatar-pro from gen/keys): secs, optional frm (first words) / until (first words of the next phrase)
DOC = {
 "hH1": dict(secs=["H1"], key="K_host", act="asking a skeptical, doubtful question, eyebrows raised, small open-hand gestures"),
 "hH2": dict(secs=["H2"], key="K_host", act="asking a surprised, doubtful question, leaning in a little, small open-hand gestures"),
 "hH3a": dict(secs=["H3"], until="H3|and planning", key="K_host", act="introducing the topic warmly and seriously to the audience, small hand gestures"),
 "hH3b": dict(secs=["H3"], frm="H3|Dr. Paul will", until="H3|running shoes", key="K_host", act="introducing her guest, a small gesture toward him"),
 "hH3c": dict(secs=["H3"], frm="H3|are not the", key="K_host", act="finishing her introduction with a firm, serious look, small hand gesture"),
 "dP1a": dict(secs=["P1"], until="P1|Thick running", key="K_doc", act="answering calmly with a small understanding nod, friendly"),
 "dP1b": dict(secs=["P1"], frm="P1|it comes down", until="P1|Soft running", key="K_doc", act="making one clear point, raising one finger slightly on the last word"),
 "hP2": dict(secs=["P2"], key="K_host", act="asking a follow-up question, surprised, small open-hand gestures"),
 "dP3a": dict(secs=["P3"], until="P3|When soft", key="K_doc", act="confirming with a firm nod"),
 "dP3c": dict(secs=["P3"], frm="P3|That's why so", key="K_doc", act="explaining seriously, a small open-hand gesture"),
 "hP4": dict(secs=["P4"], key="K_host", act="asking a direct, curious question, small hand gesture"),
 "dP5a": dict(secs=["P5"], until="P5|First, you", key="K_doc", act="explaining with confidence, holding up two fingers briefly"),
 "hP6": dict(secs=["P6"], key="K_host", act="nodding, then asking a friendly question"),
 "dP7a": dict(secs=["P7"], until="P7|It has a", key="K_shoe", act="recommending warmly, holding the shoe steady in one hand above the table and glancing down at it once"),
 "hP8": dict(secs=["P8"], key="K_host", act="doubtful and amused, a small laugh in her expression, shaking her head a little"),
 "dP9a": dict(secs=["P9"], until="P9|But the difference", key="K_doc", act="smiling and nodding, relaxed"),
 "dP9c": dict(secs=["P9"], frm="P9|That's why ComfortWear", until="P9|You can wear", key="K_doc", act="reassuring and confident, small open-hand gesture"),
 "hP10": dict(secs=["P10"], key="K_host", act="asking a quick friendly question with a smile"),
 "dP11": dict(secs=["P11"], key="K_doc", act="answering with a smile and a nod, upbeat"),
}
HOOKS = {"H1": [], "H2": [], "H3": []}; BODY = []

T, L = "tiktok/", "lib/"
PP = T + "plussizeparkhoppers_"; MAY = T + "mayganhi_7364889571093417262.mp4"; ALA = T + "alastair.running_7651573330285317389.mp4"
PZ = dict(z=1.18, fy=0.22)                      # in-format punch-in on the presenter (podcast jump zoom)
HOOKS = {
 "H1": [("H1|Honestly,", "DOC:hH1", 0, {}), ("H1|Every plus-size", "DOC:hH1", 0, PZ), ("H1|and now", "DOC:hH1", 0, {}), ("H1|How is", "DOC:hH1", 0, PZ)],
 "H2": [("H2|So you're", "DOC:hH2", 0, {}), ("H2|are wearing", "DOC:hH2", 0, PZ),
        ("H2|Hokas,", L + "hoka.mp4", 3.0, dict(burst=1, z=1.15, fy=1.0)), ("H2|Brooks,", ALA, 8.9, dict(burst=1, z=1.15, fy=1.0)), ("H2|or On", T + "christinemillana4_7585391779633974541.mp4", 11.8, dict(z=1.22, fy=1.0, burst=1))],
 "H3": [("H3|If you're", "DOC:hH3a", 0, {}), ("H3|and planning", T + "disneyforfoodies_7354121301021314346.mp4", 52.2, {}), ("H3|with your", T + "disneyforfoodies_7354121301021314346.mp4", 6.4, {}),
        ("H3|Dr. Paul will", "DOC:hH3b", 0, {}), ("H3|running shoes", L + "hoka.mp4", 2.0, dict(nosplit=1, burst=1, z=1.15, fy=1.0)), ("H3|Nike,", L + "nike.mp4", 5.0, dict(z=1.45, fy=1.0, burst=1)),
        ("H3|Brooks are", T + "thefashionjogger_7423487753364458784.mp4", 14.0, dict(burst=1)), ("H3|not the", "DOC:hH3c", 0, {})],
}
BODY = [
 ("P1|Look,", "DOC:dP1a", 0, {}),
 ("P1|Thick running", MAY, 11.8, {}),
 ("P1|But for", PP + "7634338191922728206.mp4", 44.3, dict(z=1.25, fy=0.0)),
 ("P1|walking eight", L + "Larissa_Mom_Foot_pain_02.MOV", 5.2, {}),
 ("P1|it comes down", "DOC:dP1b", 0, {}),
 ("P1|Soft running", T + "kayxct__7350978595533098241.mp4", 21.15, dict(spd=0.78, z=1.12, fy=1.0, nosplit=1)), ("P1|for a quick", T + "kayxct__7350978595533098241.mp4", 22.95, dict(spd=0.78, z=1.3, fy=1.0, fx=0.6, burst=1)),
 ("P1|not to hold", MAY, 27.2, dict(z=1.3, fy=1.0)),
 ("P1|for twelve", T + "disneyforfoodies_7480703209653161247.mp4", 19.5, {}),
 ("P2|So you're", "DOC:hP2", 0, {}),
 ("P2|standing in", T + "brewsandqueues_7523651987225857310.mp4", 50.1, {}),
 ("P2|all that", "DOC:hP2", 0, PZ),
 ("P3|That's exactly", "DOC:dP3a", 0, {}),
 ("P3|When soft", MAY, 34.2, dict(z=1.25, fy=1.0)),
 ("P3|your arch", L + "BROKEN_INSOLES_5.mov", 0.2, {}),
 ("P3|The sole", T + "juicyjuicingj_7334841983632182574.mp4", 22.3, dict(z=1.18, fy=1.0)),
 ("P3|your ankles", MAY, 41.6, dict(z=1.2, fy=1.0)),
 ("P3|and your heel", PP + "7391997795810463006.mp4", 25.0, dict(z=1.38, fy=1.0)),
 ("P3|directly on", PP + "7391997795810463006.mp4", 28.3, dict(z=1.25, fy=1.0)),
 ("P3|That's why so", "DOC:dP3c", 0, {}),
 ("P3|benched at", "gen/broll/pool30.mp4", 1.0, {}),
 ("P4|So what", "DOC:hP4", 0, {}), ("P4|actually need", "DOC:hP4", 0, PZ),
 ("P5|It comes", "DOC:dP5a", 0, {}), ("P5|when you're", "DOC:dP5a", 0, PZ),
 ("P5|First, you", L + "Broll_close_up_of_CW_shoes_insole.MOV", 0.3, {}),
 ("P5|that stays", L + "OSCS_Arch_Support_04.MOV", 6.0, {}),
 ("P5|so your arch", L + "scene_2_render.mp4", 0.1, {}),
 ("P5|Second, you", L + "OSCS_Fabric_01.MOV", 5.5, {}),
 ("P5|that moves", L + "OSCS_Montage_12.MOV", 0.5, {}),
 ("P5|instead of", L + "Wide_toe_box_toes_wiggling-2.mov", 1.0, {}),
 ("P5|as your feet", PP + "7391997795810463006.mp4", 0.2, {}),
 ("P5|in the heat.", PP + "7665146272474533134.mp4", 42.2, dict(z=1.3, fy=0.0)),
 ("P5|And you want", L + "SLIP-RESISTANT_1.MOV", 4.3, {}),
 ("P5|for wet", L + "SLIP-RESISTANT_3.mov", 0.3, dict(z=1.2, fy=1.0)),
 ("P6|All right,", "DOC:hP6", 0, {}), ("P6|Is there", "DOC:hP6", 0, PZ),
 ("P7|Yes,", "DOC:dP7a", 0, {}),
 ("P7|It's the shoe", "DOC:dP7a", 0, dict(z=1.15, fy=0.45)),
 ("P7|packing for", L + "Broll_packing_ortho_stretch_in_carryon.mp4", 5.5, {}),
 ("P7|It has a", L + "Pulling_out_insole.MOV", 1.0, {}),
 ("P7|a cushioned", L + "B-Roll_-_Outside_4.MOV", 0.65, {}),
 ("P7|and a stretch-knit", L + "OSCS_Walking_07.MOV", 0.5, {}),
 ("P8|A shoe", "DOC:hP8", 0, {}),
 ("P8|Honestly,", "DOC:hP8", 0, PZ),
 ("P8|By lunch,", PP + "7391997795810463006.mp4", 41.65, dict(z=1.15, nosplit=1, spd=0.78)),
 ("P9|I get", "DOC:dP9a", 0, {}),
 ("P9|But the", L + "OSCS_Walking_05.MOV", 4.2, {}),
 ("P9|is finally", L + "B-Roll_-_Walking_on_Concrete.MOV", 0.5, {}),
 ("P9|instead of", ALA, 17.6, {}),
 ("P9|that goes", L + "BROKEN_INSOLES_1.mov", 1.0, {}),
 ("P9|That's why ComfortWear", "DOC:dP9c", 0, {}), ("P9|with a full", "DOC:dP9c", 0, PZ),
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

# kling drew a sliver of a second person at the frame edge in these clips: crop that edge away (z 1.16 removes ~150 source px)
EDGE = {"hP6": 1.0, "hP8": 1.0, "hH3a": 1.0, "hP10": 1.0, "dP11": 0.0}
def _edge(rows):
    out = []
    for a, src, ss, o in rows:
        seg = src[4:] if src.startswith("DOC:") else None
        if seg in EDGE: o = dict(o, fx=EDGE[seg], z=1.32 if o.get("z") else 1.16, fy=o.get("fy", 0.22))
        out.append((a, src, ss, o))
    return out
BODY = _edge(BODY); HOOKS = {k: _edge(v) for k, v in HOOKS.items()}
