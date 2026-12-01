"""COM369 "I owe every patient an apology" (overweight angle). One EDL shot per StefanBrain shot (edit/sb_shots.json),
anchored on the first VO words it covers. Footage rule (strategist): real people only, NO AI.
Sources: owned ComfortWear library (../sciatica_v1/assets), TikTok UGC (edit/sourcing_{DOC,PLUS,COMP}.json, licence before launch),
Mixkit free-licence stock actors (stock/). Real, named doctors from TikTok appear only FACELESS (hands / exam / foot model):
our VO is a scripted confession, so a recognisable real doctor's face under it would read as her endorsement.
Pacing: research/scene_pacing_top_ads.md (~5 VO words per shot, continuous takes, min 1.2 s)."""
import json, re
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent
MUSIC_DB = -17.0           # soft piano bed under a confession: quieter than COM376's -13 dB
norm = lambda x: re.sub(r"[^a-z0-9']", "", x.lower())
SB = json.load(open(E / "sb_shots.json"))
for _x in SB:                                              # v3: the offer line changed (Holiday Sale); re-anchor that shot on the new words
    if _x["shot"] == "P10_05": _x["vo"] = "a Holiday Sale and"
SRC = {}
for g in ("DOC", "PLUS", "COMP"):
    for x in json.load(open(E / f"sourcing_{g}.json")):
        if x.get("file"): SRC[x["shot"]] = (x["file"], float(x.get("in") or 0))
WORDS = {}
for take in ("H1", "H2", "H3", "bodyA", "bodyB"):
    for sec, ws in json.load(open(E / "vo3" / f"{take}_final.json"))["sections"].items(): WORDS[sec] = ws

A = "assets/"; LIB, MIS = A + "lib/", A + "misc/"
OLGA = lambda i: f"tiktok/doc_olga/thegentlefootdoc_{i}.mp4"
FACELESS = {"crop": (0.10, 0.54, 0.46, 0.46)}          # lower part of Olga's clinic frame: gloved hands + patient's foot; no face, name or ID badge
MX = lambda s: f"stock/{s}.mp4"
DOC_F = MX("doctor-working-in-her-office-6434")         # licensed stock actress, female doctor at her desk (narrator stand-in)
JESSE_DESK, JESSE_BED = MIS + "Dr. Jesse BROLL/Examinating the women in the desk .px.mp4", MIS + "Dr. Jesse BROLL/Examinating the women in the bed .px.mp4"
PLUS_FOOT = MIS + "Retail Workers/Broll overweight lady going to bed and getting up in foot pain.MOV"
PLUS_PAIN = MIS + "Retail Workers/Broll overweight lady going to bed and getting up in pain.MOV"
LIP1, LIP2, LIP3 = "tiktok/plus_lipedema/lipedemama_7645451758545816846.mp4", "tiktok/plus_lipedema/lipedemama_7645414127619296526.mp4", "tiktok/plus_lipedema/lipedemama_7647263027103862029.mp4"
SCALE = "tiktok/plus_walk/over50weightloss2022_7132484582443814190.mp4"
LAR = lambda n: LIB + f"06_Pain Points/Larissa_Mom_Foot pain 0{n}" + (".px.mp4" if n == 1 else ".MOV")
TOP = MIS + "Retail Workers/"
CAPTOP = {"crop": (0.0, 0.0, 0.7, 0.7)}                 # keep the top 70 %: creator captions sit low in the frame
# shot -> (src, in-point, extra fx).  Everything StefanBrain assigned to the library / stock, plus re-assignments.
OWN = {
 # hooks: plus-size women struggling first (strategist), then the dismissive doctor
 "H1_01": (PLUS_FOOT, 19.3, {}), "H1_02": (JESSE_DESK, 31.0, {"fx": 0.33}),
 "H2_01": (SCALE, 7.4, {"crop": (0.0, 0.25, 0.75, 0.75)}), "H2_02": (MX("doctor-writing-prescription-17540"), 3.0, {}),
 "H3_01": (LIP1, 37.0, CAPTOP), "H3_02": (JESSE_BED, 62.0, {"fx": 0.68}),
 # P1 confession + symptoms
 "P1_01": (DOC_F, 1.0, {"fx": 0.52}), "P1_02": (OLGA("7056738016395758895"), 2.0, FACELESS), "P1_03": (DOC_F, 8.0, {"fx": 0.52, "z": 1.25}),
 "P1_04": (LAR(3), 4.0, {}), "P1_05": (LIB + "NEW CLIPS 02/Female_Getting up from bed.MOV", 17.5, {}),
 "P1_06": (LAR(1), 2.0, {}), "P1_07": (LIP1, 41.0, CAPTOP), "P1_08": (LIB + "NEW CLIPS 02/Female_Back pain 02.MOV", 3.0, {}),
 "P1_09": (JESSE_DESK, 120.0, {"fx": 0.33}), "P1_10": (PLUS_PAIN, 17.5, {}), "P1_11": (MX("doctor-writing-a-prescription-17475"), 2.0, {}),
 "P1_12": (MX("doctor-talking-with-a-sick-man-5959"), 3.0, {"fx": 0.38}), "P1_13": (JESSE_BED, 150.0, {"fx": 0.68}),
 "P1_14": (LIB + "NEW CLIPS 02/Senior_Unhappy with old shoe 01.mov", 3.0, {}),
 # P2 absolution
 "P2_02": (LAR(2), 1.0, {}), "P2_03": (LIB + "NEW CLIPS 02/Female_Back and foot pain 01.MOV", 6.0, {}), "P2_04": (LAR(3), 9.5, {}),
 "P2_05": (MIS + "Nurses/Broll female in pain while sitting in a chair.px.mp4", 3.0, {}),
 "P2_06": (LIB + "NEW CLIPS 02/Female_Back Pain 01.MOV", 4.0, {}), "P2_07": (MX("woman-standing-on-bathroom-scales-24849"), 2.0, {"fx": 0.45}),
 "P2_08": (DOC_F, 12.0, {"fx": 0.52}), "P2_09": (OLGA("7155578351837629739"), 23.0, {"crop": (0.0, 0.5, 0.5, 0.5)}),
 "P2_10": (MX("physician-checks-womans-spine-in-office-12926"), 1.0, {"fx": 0.6}), "P2_11": (MX("woman-standing-on-bathroom-scales-24849"), 9.0, {"fx": 0.45}),
 "P2_12": (LIB + "09_Lifestyle/Larissa_Mom_Sitting on couch 01.MOV", 2.0, {}), "P2_13": (OLGA("7371888124948925738"), 15.0, FACELESS),
 # P3 Hoka (UGC from sourcing; gaps -> owned)
 "P3_01": (OLGA("7034195595355016494"), 11.5, FACELESS), "P3_02": (MIS + "BROLL showing expensive runners in the closet going unused.MOV", 0.3, {}),
 "P3_09": ("../com458/tiktok/hoka/shoptoday_7591977597106490638.mp4", 46.5, {}), "P3_14": (LIB + "NEW CLIPS 02/Senior_Unhappy with old shoe 01.mov", 10.0, {}),
 "P3_10": ("tiktok/comp_hoka/flamingo_foot_7203553343057448238.mp4", 23.0, {"crop": (0.15, 0.35, 0.65, 0.65)}),
 "P3_12": (LIP3, 1.5, CAPTOP),
 # P4 New Balance
 "P4_05": (MIS + "Nurses/Broll nurse furiously taking off the insole of a non-CW shoes. .MOV", 5.0, {}), "P4_06": (PLUS_PAIN, 21.5, {}),
 "P4_07": (LIB + "NEW CLIPS 02/Female_Back and foot pain 01.MOV", 15.0, {}), "P4_11": (LAR(1), 10.0, {}),
 "P4_12": (LIB + "NEW CLIPS 02/Female_Back and foot pain 01.MOV", 20.0, {}),
 # P5 Skechers
 "P5_02": (OLGA("7057854486777204014"), 2.0, FACELESS), "P5_08": (LIB + "NEW CLIPS 02/OSCS_Comparison 01.px.mp4", 2.0, {}),
 "P5_12": (LIB + "NEW CLIPS 02/Senior_Foot Pain 01.mov", 3.0, {}), "P5_13": (LAR(1), 15.0, {}),
 "P5_14": (MIS + "Nurses/Broll female in pain while sitting in a chair.px.mp4", 30.0, {}),
 # P6 what feet need
 "P6_01": (OLGA("7057854486777204014"), 12.0, FACELESS), "P6_02": (MIS + "Seniors/Broll Throwing Away BadShoes.mov", 0.6, {}),
 "P6_03": (MX("doctor-writing-on-a-medical-record-17469"), 3.0, {}), "P6_04": (PLUS_PAIN, 7.0, {}),
 "P6_05": (TOP + "Broll topview outdoor walk w_ CW shoes on.MOV", 1.0, {}), "P6_06": (MX("doctor-writes-patient-records-48385"), 2.0, {}),
 "P6_07": (LIB + "02_Wide Toe Box/OSCS_Wide Toe Box 02.mov", 6.0, {}), "P6_08": (LIB + "NEW CLIPS 02/OSCS_Comparison 02.MOV", 0.2, {}),
 "P6_09": (LIB + "01_Cushion and Arch Support/OSCS_Cushion 01.MOV", 1.0, {}), "P6_10": (TOP + "Broll topview walking inside the house in CW shoes .MOV", 0.5, {}),
 "P6_11": (LIB + "01_Cushion and Arch Support/OSCS_Arch Support 04.MOV", 1.0, {}), "P6_12": (MIS + "Others/Broll showing arch on shoe heel to toe .MOV", 1.0, {}),
 "P6_13": (LIB + "03_Adaptive Stretch Fabric/OSCS_Fabric 02.MOV", 1.0, {}), "P6_14": (LIB + "05_Slip On/OSCS_Slip on 02.MOV", 3.0, {}),
 "P6_15": (OLGA("7056738016395758895"), 82.5, FACELESS), "P6_16": (DOC_F, 5.0, {"fx": 0.52, "z": 1.15}),
 # P7 ComfortWear Ortho Stretch
 "P7_01": (LIB + "07_Montage/Larissa_Mom_Holding shoes 02.MOV", 1.0, {}), "P7_02": (LIB + "07_Montage/Larissa_Mom_Showing 3 OSCS.MOV", 0.5, {}),
 "P7_03": (LIB + "NEW CLIPS 02/OSCS_Senior_Happy with shoes 01.mov", 7.5, {}), "P7_04": (LIB + "02_Wide Toe Box/OSCS_Nurse_Wide Toe Box 01.px.mp4", 4.0, {}),
 "P7_05": (LIB + "02_Wide Toe Box/OSCS_Wide Toe Box 03.mov", 10.0, {}), "P7_06": (LIB + "03_Adaptive Stretch Fabric/Brianna_Nurse_Showing fabric 01.mov", 9.0, {}),
 "P7_07": (LIB + "01_Cushion and Arch Support/OSCS_Nurse_Arch Support 01.MOV", 8.0, {}), "P7_08": (MIS + "Others/Broll showing arch on shoe heel to toe .MOV", 3.5, {}),
 "P7_09": (LIB + "01_Cushion and Arch Support/OSCS_Arch Support 05.MOV", 6.0, {}), "P7_10": (LIB + "02_Wide Toe Box/OSCS_Wide Toe Box 05.MOV", 1.0, {}),
 "P7_11": (LIB + "01_Cushion and Arch Support/OSCS_Cushion 01.MOV", 7.0, {}), "P7_12": (LIB + "NEW CLIPS 01/OSCS_Female_Buying groceries 01.mov", 1.0, {}),
 "P7_13": (LIB + "07_Montage/OSCS_Montage 11.MOV", 1.0, {}), "P7_14": (LIB + "03_Adaptive Stretch Fabric/OSCS_Fabric 01.MOV", 6.5, {}),
 "P7_15": (LIB + "05_Slip On/OSCS_Slip on 01.MOV", 2.0, {}), "P7_16": (LIB + "03_Adaptive Stretch Fabric/Larissa_Mom_Fabric 02.MOV", 1.5, {}),
 # P8 timeline
 "P8_01": (OLGA("7034195595355016494"), 0.5, FACELESS), "P8_02": (LIB + "05_Slip On/OSCS_Female_Slip on 05.px.mp4", 5.0, {}),
 "P8_03": (LIB + "07_Montage/OSCS_Montage 01.mov", 0.5, {}), "P8_04": (LIB + "07_Montage/OSCS_Montage 05.MOV", 1.0, {}),
 "P8_05": (LAR(1), 6.0, {}), "P8_06": (LIB + "NEW CLIPS 02/OSCS_Senior_Happy wearing new shoes 01.mov", 3.0, {}),
 "P8_07": (MIS + "Others/Broll showing arch on shoe heel to toe .MOV", 5.0, {}), "P8_08": (MIS + "5 star reviews.px.mp4", 3.0, {"keep_text": True}),
 "P8_09": (LIB + "07_Montage/OSCS_Montage 06.MOV", 12.0, {}), "P8_10": (LIB + "07_Montage/OSCS_Montage 07.MOV", 0.5, {}),
 "P8_11": (LIB + "01_Cushion and Arch Support/OSCS_Nurse_Arch Support 02.mov", 2.0, {}), "P8_13": (LIB + "07_Montage/OSCS_Montage 12.MOV", 0.5, {}),
 "P8_14": (LIB + "NEW CLIPS 02/OSCS_Walking downstairs 01.mov", 0.4, {}), "P8_15": (LIB + "NEW CLIPS 02/OSCS_Comparison 01.px.mp4", 7.0, {}),
 "P8_16": (TOP + "Broll topview walking outside then hop.MOV", 0.4, {}), "P8_17": (LIB + "NEW CLIPS 02/OSCS_Walking dpstairs 01.MOV", 1.0, {}),
 "P8_18": (LIB + "NEW CLIPS 02/OSCS_Senior_Jogging in place.mov", 2.0, {"fx": 0.45}), "P8_19": (LIB + "07_Montage/OSCS_Montage 02.mov", 1.0, {}),
 "P8_20": (LIB + "09_Lifestyle/Larissa_Mom_Washing dishes.px.mp4", 2.0, {}), "P8_21": (LIB + "09_Lifestyle/Larissa_Mom_Washing dishes.px.mp4", 9.0, {}),
 "P8_22": (LIB + "09_Lifestyle/Larissa_Mom_Washing dishes.px.mp4", 14.0, {}), "P8_23": (LIB + "NEW CLIPS 01/OSCS_Female_Buying groceries 02.mov", 0.5, {}),
 "P8_24": (MIS + "Nurses/Broll while walking in the grocery with the CW shoes ON.mov", 1.0, {}), "P8_25": (MIS + "5 star reviews.px.mp4", 19.0, {"keep_text": True}),
 "P8_26": (MIS + "Nurses/Broll while walking in the grocery with the CW shoes ON.mov", 4.0, {}),
 "P8_27": (LIB + "NEW CLIPS 02/OSCS_Senior_Walking with dog 02.px.mp4", 3.0, {}), "P8_28": (LIB + "NEW CLIPS 02/OSCS_Senior_Walking with dog 01.px.mp4", 2.0, {}),
 "P8_29": (LIB + "NEW CLIPS 02/OSCS_Senior_Happy wearing new shoes 01.mov", 12.0, {}),
 # P9 identity close
 "P9_02": (OLGA("7034195595355016494"), 18.0, FACELESS), "P9_03": (LIB + "05_Slip On/OSCS_Slip on 01.MOV", 14.0, {}),
 "P9_04": (LIB + "07_Montage/OSCS_Montage 10.MOV", 3.0, {}), "P9_05": (LIB + "09_Lifestyle/Larissa_Mom_Washing dishes.px.mp4", 18.0, {}),
 "P9_06": (DOC_F, 14.0, {"fx": 0.52, "z": 1.25}), "P9_07": (MX("doctor-measuring-the-blood-pressure-of-a-patient-28149"), 13.0, {"fx": 0.55}),
 "P9_08": (OLGA("7034195595355016494"), 9.0, FACELESS), "P9_09": (MX("physician-checks-womans-spine-in-office-12926"), 3.5, {"fx": 0.6}),
 "P9_10": (LIB + "07_Montage/OSCS_Montage 08.MOV", 1.0, {}),
 # P10 offer
 "P10_01": (MIS + "BROLL showing expensive runners in the closet going unused.MOV", 2.0, {}), "P10_02": (MIS + "Seniors/Broll Throwing Away BadShoes.mov", 4.0, {}),
 "P10_03": (LIB + "07_Montage/Larissa_Mom_Showing 3 OSCS.MOV", 3.0, {}), "P10_04": (MIS + "40_ off on website.MOV", 1.0, {"keep_text": True}),
 "P10_05": (MIS + "Broll upto 40% off sign.MOV", 1.0, {"keep_text": True}), "P10_06": (MIS + "40_ off on website.MOV", 5.0, {"keep_text": True}),
 "P10_07": (LIB + "07_Montage/Larissa_Mom_Holding shoes 06.MOV", 5.0, {}), "P10_08": (LIB + "07_Montage/Larissa_Mom_Holding shoes 05.MOV", 6.0, {}),
 "P10_10": (LIB + "07_Montage/OSCS_Montage 04.MOV", 0.3, {}), "P10_11": (TOP + "Broll topview walking inside the house in CW shoes .MOV", 2.0, {}),
 "P10_12": (MIS + "40_ off on website.MOV", 8.0, {"keep_text": True}), "P10_13": (LIB + "07_Montage/OSCS_Montage 08.MOV", 2.5, {}),
}
# StefanBrain QA v1 fixes (literal B-roll, no product before the reveal, no Skechers in the NB section, hold the doctor on the apology)
OWN.update({
 "H1_01": (JESSE_DESK, 31.0, {"fx": 0.33}), "H1_02": (PLUS_FOOT, 19.3, {}),           # H1 opens on the consultation (StefanBrain); H2/H3 open on her
 "P1_06": (LIB + "NEW CLIPS 02/Female_Back pain 02.MOV", 3.0, {}),
 "P1_08": (LIB + "NEW CLIPS 01/OSCS_Female_Buying groceries 02.mov", 1.5, {"crop": (0.0, 0.0, 0.72, 0.72)}),
 "P1_10": (LIB + "NEW CLIPS 02/Female_Back Pain 01.MOV", 9.0, {}), "P1_12": (JESSE_DESK, 200.0, {"fx": 0.33}),
 "P2_06": (MX("woman-sitting-on-the-couch-with-lower-back-pain-47607"), 3.0, {"fx": 0.35}),
 "P3_11": ("tiktok/comp_hoka/paulthepodiatrist_7579989488890383638.mp4", 0.0, {}),
 "P3_12": (LIB + "NEW CLIPS 02/Senior_Foot Pain 02.mov", 4.0, {"fx": 0.6}),
 "P4_04": ("../com429/tiktok/newbalance/paulthepodiatrist_7701355007144152342.mp4", 41.1, {}),
 "P5_03": (DOC_F, 15.0, {"fx": 0.52}), "P5_06": (LIB + "NEW CLIPS 02/Senior_Unhappy with old shoe 01.mov", 13.0, {}),
 "P6_04": (PLUS_FOOT, 23.0, {}), "P6_05": (LIB + "NEW CLIPS 02/Female_Back and foot pain 01.MOV", 2.0, {}),
 "P8_05": (LIB + "05_Slip On/OSCS_Female_Slip on 05.px.mp4", 12.0, {}), "P8_20": (LIB + "NEW CLIPS 02/OSCS_Senior_Happy with shoes 01.mov", 2.5, {}),
 "P10_09": (TOP + "Broll topview walking inside the house in CW shoes .MOV", 0.5, {}), "P10_11": (LIB + "07_Montage/OSCS_Montage 09.MOV", 1.0, {}),
})
KEEP = {"P8_21"}
OWN["P4_10"] = ("tiktok/comp_pron/anatomiabiegania_7343868134157241633.mp4", 12.2, {"crop": (0.15, 0.3, 0.7, 0.7)})
SKIP = {"P1_02", "P1_03", "P9_07", "P9_08", "P1_07", "P2_07"}     # v2: P2_07 (scale) flashed by too fast (review note 0:37)     # hold the stock doctor through the apology and "You deserve to be heard"
SOURCED_OK = {"P2_01", "P8_12", "P9_01"} | {s for s in SRC if s.startswith(("P3_", "P4_", "P5_"))}   # TikTok windows we use
SRC_FX = {"P2_01": {"crop": (0.0, 0.2, 0.8, 0.8)}, "P9_01": {"crop": (0.1, 0.2, 0.8, 0.8)}, "P8_12": {"crop": (0.1, 0.15, 0.85, 0.85)}}

# top-third headline supers (COM376 section style): curated from StefanBrain's list, claim-safe, ~1 per beat
SUPERS = {   # user rule 2026-11-30: top text ONLY for competitor brand names and the numbered feature list; everything else lives in the subtitle
 "P3_05": ("#1 HOKA",), "P4_01": ("#2 NEW BALANCE",), "P5_01": ("#3 SKECHERS",),
 "P6_07": ("1. ROOM FOR", "YOUR TOES"), "P6_09": ("2. CUSHIONING", "UNDERFOOT"), "P6_11": ("3. FIRM ARCH", "SUPPORT"), "P6_13": ("4. AN UPPER THAT", "DOESN'T PRESS IN"),
}

# v3: offer is now the Holiday Sale (60% off): the library clips that show "40% off" on screen are replaced by product shots
OWN.update({"P10_04": (LIB + "07_Montage/OSCS_Montage 05.MOV", 1.0, {}), "P10_05": (LIB + "07_Montage/OSCS_Montage 01.mov", 0.5, {}),
            "P10_06": (LIB + "07_Montage/Larissa_Mom_Holding shoes 03.MOV", 1.0, {}), "P10_12": (LIB + "07_Montage/OSCS_Montage 11.MOV", 1.0, {})})
# ---- review round 1 (2026-11-30, notes on COM369-H1-v1 / H3-v1)
STAIRS = MIS + "Nurses/Broll female going down in stairs in pain.MOV"
PRON = "tiktok/comp_pron/anatomiabiegania_7343868134157241633.mp4"
OWN.update({
 "H3_01": (STAIRS, 4.0, {}),                                                   # "Hook scene needs to improve": plus-size woman struggling down the stairs (knees), then the doctor
 "P4_04": ("../com429/tiktok/newbalance/paulthepodiatrist_7701355007144152342.mp4", 41.3, {"crop": (0.2, 0.43, 0.6, 0.57)}),   # 1:18 creator's "WIDER FOOT" label cropped out
 "P4_11": (PRON, 15.0, {"crop": (0.15, 0.3, 0.7, 0.7)}),                       # 1:29 "continue to show that the foot is rolling inward"
 # 1:40-1:50 "show skechers foam insole completely flatten" (no real clip found on TikTok: generated, photoreal). z/fy lift the insoles above the subtitle.
 "P5_06": ("gen/V_insole_cmp.mp4", 0.3, {"z": 1.12, "fy": 1.0}), "P5_07": ("gen/V_insole_cmp.mp4", 2.6, {"z": 1.12, "fy": 1.0}), "P5_08": ("gen/V_insole_cmp.mp4", 4.8, {"z": 1.12, "fy": 1.0}),
 "P5_09": ("gen/V_insole_pinch.mp4", 0.3, {"z": 1.12, "fy": 1.0}), "P5_10": ("gen/V_insole_pinch.mp4", 2.5, {"z": 1.12, "fy": 1.0}), "P5_11": ("gen/V_insole_pinch.mp4", 5.4, {"z": 1.12, "fy": 1.0}),
})
for k in ("P5_06", "P5_07", "P5_08", "P5_09", "P5_10", "P5_11"): SRC.pop(k, None)

# Skechers logos to blur (user rule 2026-11-29: patch ONLY the logo, never hide the shoe). Seeds in base-clip coords
# [t, x0, y0, x1, y1], read off edit/logo_sheet.py sheets; the engine tracks them by optical flow between seeds,
# and dense OCR adds every printed "SKECHERS" (tags, shelf labels) automatically.
LOGO = {
 "P5_01": {"S": [[0, 390, 560, 590, 760], [0.33, 390, 560, 570, 760], [0.66, 285, 540, 435, 765], [0.99, 300, 480, 420, 720], [1.32, 285, 465, 435, 705],
                 [1.65, 420, 290, 710, 510], [1.83, 280, 450, 540, 670], [1.98, 290, 560, 600, 810], [2.17, 270, 610, 560, 810], [2.31, 270, 600, 510, 780], [2.64, 240, 630, 480, 780]],
           "collar": [[0, 730, 190, 840, 420], [0.33, 710, 190, 810, 430], [0.66, 620, 380, 690, 555], [0.99, 620, 410, 690, 585], [1.32, 620, 335, 700, 495], [1.5]],
           "heel": [[0.5], [0.66, 335, 290, 460, 520], [0.99, 455, 0, 595, 430], [1.17, 330, 0, 490, 430], [1.32, 300, 0, 450, 340], [1.55]],
           "tag": [[0, 815, 785, 1000, 970], [0.33, 770, 785, 970, 970], [0.66, 566, 890, 775, 1045], [0.99, 560, 815, 760, 970], [1.32, 560, 815, 760, 970],
                   [1.5, 820, 550, 1075, 710], [1.65, 880, 470, 1080, 640], [1.83, 830, 560, 990, 740], [2.0, 700, 670, 880, 880], [2.17, 630, 740, 780, 910], [2.31, 695, 695, 805, 880], [2.64, 650, 725, 745, 895]],
           "shelf": [[0, 10, 1670, 320, 1765], [1.65, 10, 1640, 290, 1735], [1.98, 10, 1610, 290, 1690], [2.64, 10, 1610, 290, 1690]]},
 "P5_04": {"S": [[0, 510, 820, 660, 980], [0.3]],
           "tagword": [[0.2], [0.33, 410, 1180, 610, 1290], [0.66, 455, 1240, 670, 1335], [0.99, 485, 1180, 740, 1335], [1.17, 330, 1160, 580, 1330], [1.32, 245, 1150, 520, 1310]],
           "card": [[0.5], [0.66, 350, 1095, 460, 1275], [0.99, 425, 1140, 520, 1275], [1.32, 200, 1125, 310, 1305]],
           "shelf": [[0, 0, 1640, 130, 1720], [0.33], [0.6], [0.66, 0, 1685, 220, 1765], [0.99, 0, 1685, 220, 1765], [1.2]]},
 "P5_05": {"S": [[0, 120, 750, 240, 930], [0.33, 120, 810, 270, 1000], [0.5, 300, 860, 480, 1050], [0.67, 490, 950, 690, 1120], [0.83, 545, 1000, 760, 1210], [1.0, 600, 1060, 810, 1220], [1.17, 605, 1060, 815, 1220], [1.33, 630, 1120, 800, 1285], [1.5, 570, 1135, 810, 1295]],
           "boxes": [[0, 860, 1620, 1080, 1920], [0.66, 920, 1660, 1080, 1920], [1.32, 950, 1690, 1080, 1920]]},
}
SUPER_MAX = 3.6
# hook cards (COM376 white card: red quote, black confession) on the opening shots
HOOK_TEXT = {"H1": (("THE WORST ADVICE I EVER", "GAVE MY PATIENTS:"), ('"YOU DON\'T HAVE A FOOT PROBLEM,', 'DARLING... IT\'S A WEIGHT PROBLEM."')),
             "H2": (("THE WORST ADVICE I EVER", "GAVE MY PATIENTS:"), ('"COME BACK AND SEE ME', 'WHEN YOU LOSE 30 POUNDS."')),
             "H3": (("THE WORST ADVICE I EVER", "GAVE MY PATIENTS:"), ('"AT THIS WEIGHT, YOUR KNEES ARE', 'DOING THE WORK OF TWO PEOPLE."'))}
END_CARD = (("HOLIDAY SALE:", "60% OFF + FREE SHIPPING"), ("30-DAY MONEY-BACK GUARANTEE", "TAP BELOW 👇"))     # v3: StefanBrain end card for the Holiday Sale (user 2026-11-30)

def anchor(sec, phrase, cur):
    ws = WORDS[sec]; toks = [t for t in (norm(t) for t in phrase.split()) if t][:3]
    for i in range(cur, len(ws) - len(toks) + 1):
        if [norm(w["w"]) for w in ws[i:i + len(toks)]] == toks:
            n = sum(1 for k in range(i) if [norm(w["w"]) for w in ws[k:k + len(toks)]] == toks) + 1
            return i, (" ".join(w["w"] for w in ws[i:i + len(toks)]) + (f"#{n}" if n > 1 else ""))
    raise KeyError(f"{sec}: {phrase} after {cur}")

def fxs(extra):
    fx = {"zoom": (1.04, 1.09)}
    if "fx" in extra: fx["fx"] = extra["fx"]
    if "crop" in extra: fx["crop"] = extra["crop"]
    if "fy" in extra: fx["fy"] = extra["fy"]
    if "z" in extra: fx["zoom"] = (extra["z"], extra["z"] + 0.05)
    return fx

def build_shots(hook):
    out, cur = [], {}
    for sb in SB:
        sid, sec = sb["shot"], sb["sec"]
        if sec.startswith("H") and sec != hook: continue
        if sid in SKIP:
            cur[sec] = anchor(sec, sb["vo"], cur.get(sec, 0))[0] + 1; continue
        i, w = anchor(sec, sb["vo"], cur.get(sec, 0)); cur[sec] = i + 1
        s = {"sec": sec, "w": 0 if i == 0 else w, "sb": sid}
        if sid in OWN:
            f, ss, ex = OWN[sid]; s.update(src=f, ss=ss, fx=fxs(ex))
            if ex.get("keep_text"): s["keep_text"] = True
        elif sid in SRC and sid in SOURCED_OK:
            f, ss = SRC[sid]; s.update(src=f, ss=ss, fx=fxs(SRC_FX.get(sid, {})))
        else:
            continue                                         # no footage: previous shot holds (also slows the pace)
        if sid in SUPERS: s["super"] = SUPERS[sid]
        if sid in KEEP: s["keep"] = True
        if sid in LOGO: s["logo_blur"] = LOGO[sid]
        out.append(s)
    # v2: no hook card (the reference has none; user: "you are hiding the important scene with a massive hook caption"); subtitles carry the quote
    out[-1].update(hook=END_CARD, hook_y=900, nocap=True, stickers=[{"img": "ARROW", "x": 540, "y": 1330, "t0": 0.4, "sc": 1.0}])
    return out

def sections():
    """(sec, from word, until word, lines) for each super; held until the next super, max SUPER_MAX s (engine caps)"""
    sh = build_shots("H1"); sup = [s for s in sh if s.get("super") and s["sec"].startswith("P")]
    out = []
    for a, b in zip(sup, sup[1:] + [None]):
        end = b["w"] if b and b["sec"] == a["sec"] else None
        out.append((a["sec"], a["w"], end, a["super"]))
    return out

if __name__ == "__main__":
    for h in ("H1", "H2", "H3"):
        sh = build_shots(h); print(h, len(sh), "shots")
    used = {s["sb"] for s in build_shots("H1")}
    print("dropped:", [x["shot"] for x in SB if x["sec"].startswith("P") and x["shot"] not in used])
