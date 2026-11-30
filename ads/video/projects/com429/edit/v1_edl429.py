"""COM429 "If you want to avoid assisted living" — shot list built from StefanBrain's director package
(edit/sb_shots.json, parsed from STEFANBRAIN_DIRECTION_COM429.md + P5 addendum). One EDL shot per StefanBrain shot,
anchored on the first VO words it covers. Footage: AI nurse (Kling 4.0, synced to our VO: gen/pres), AI scenes/anims
(Atria Kling 4.0 Flash: gen/ai), TikTok UGC + competitor clips (edit/sourcing_{UGC,COMP}.json), Drive library (../sciatica_v1),
text cards (rendered in the engine on a blurred, dimmed related clip). Pacing: research/scene_pacing_top_ads.md."""
import json, re
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent
MUSIC_DB = -99.0                     # Hike-style: voice only, no music bed (StefanBrain: "sonic dignity")
R376 = "reference/none"
norm = lambda x: re.sub(r"[^a-z0-9%']", "", x.lower())
SB = json.load(open(E / "sb_shots.json"))
WORDS = {}
for take in ("H1", "H2", "H3", "bodyA", "bodyB"):
    for sec, ws in json.load(open(E / "vo3" / f"{take}_final.json"))["sections"].items(): WORDS[sec] = ws
SYNC = json.load(open(P / "gen" / "pres" / "sync.json"))
SRC = {}
for g in ("UGC", "COMP"):
    for x in json.load(open(E / f"sourcing_{g}.json")):
        if x.get("file"): SRC[x["shot"]] = (x["file"], float(x.get("in") or 0))

L = lambda p: "assets/" + p
LIB = {"P6_02": (L("misc/Others/Broll topview of the shoes.MOV"), 2.0), "P6_03": (L("misc/Seniors/Broll senior walking outside with CW shoes on.mov"), 1.0),
       "P6_11": (L("misc/Nurses/Broll nurse showing insole the shoes.MOV"), 15.0), "P6_14": (L("lib/01_Cushion and Arch Support/OSCS_Arch Support 02.mov"), 1.0),
       "P6_22": (L("misc/sole new final.mp4"), 1.0), "P6_23": (L("lib/09_Lifestyle/OSCS_Wearing Shoes 01.mov"), 8.0),
       "P6_31": (L("lib/02_Wide Toe Box/OSCS_Nurse_Wide Toe Box 01.MOV"), 10.0), "P6_33": (L("lib/03_Adaptive Stretch Fabric/OSCS_Fabric 01.MOV"), 1.0),
       "P6_41": (L("lib/05_Slip On/OSCS_Nurse_Slip on 01.MOV"), 3.0), "P6_43": (L("lib/05_Slip On/Brianna_Nurse_Slip on 01.MOV"), 2.0),
       "P6_44": (L("misc/Seniors/Broll topview walking outside in black CW shoes.MOV"), 1.0), "P6_46": (L("lib/04_Slip-resistant/OSCS_Slip Resistant 03.MOV"), 3.0),
       "P7_01": (L("lib/07_Montage/Larissa_Mom_Holding shoes 03.MOV"), 1.0), "P8_05": (L("lib/07_Montage/Larissa_Mom_Showing 3 OSCS.MOV"), 1.0),
       "P8_14": (L("lib/01_Cushion and Arch Support/OSCS_Nurse_Arch Support 01.MOV"), 3.0), "P6_09": (L("lib/07_Montage/Larissa_Mom_Showing 3 OSCS.MOV"), 6.0),
       "P6_20": (L("misc/sole new final.mp4"), 4.0), "P6_35": (L("lib/03_Adaptive Stretch Fabric/OSCS_Fabric 02.MOV"), 1.0),
       "P8_11": (L("lib/09_Lifestyle/OSCS_Wearing Shoes 01.mov"), 3.0), "P9_11": (L("misc/Others/Broll topview of the shoes.MOV"), 5.0),
       "P6_10": (L("misc/Nurses/Broll nurse showing insole the shoes.MOV"), 12.0), "P9_12": (L("misc/website showing 40_ off and products .MOV"), 2.0)}
AI = lambda k, ss=0.2: (f"gen/ai/{k}.mp4", ss)
FALLBACK = {   # sourcing / presenter gaps -> AI scene, library or competitor alt
 "H1_08": AI("SCENE_07", 2.0), "H2_07": AI("SCENE_07", 0.2), "P1_09": AI("SCENE_09", 0.2), "P1_10": AI("SCENE_05", 2.0),
 "P1_14": AI("ANIM_01", 2.5), "P2_09": AI("ANIM_03", 2.5), "P3_10": AI("SCENE_11", 1.5), "P4_05": AI("SCENE_10", 2.0),
 "P4_12": AI("ANIM_06", 1.0), "P5_06": AI("SCENE_11", 3.0), "P5_11": AI("SCENE_13", 2.0), "P6_26": AI("ANIM_02", 1.0),
 "P7_09": AI("SCENE_19", 0.2), "P8_13": AI("SCENE_17", 1.0), "P4_10": ("../com458/tiktok/hoka/runningshoesworld_7483517265959390487.mp4", 13.3),
 "P5_02": AI("SCENE_13", 0.2), "P4_06": AI("ANIM_06", 2.5), "P5_03": AI("ANIM_07", 1.0), "P5_16": AI("SCENE_29", 1.0),
 "P6_19": AI("ANIM_10", 0.5), "P6_30": AI("ANIM_11", 0.5), "P6_40": AI("SCENE_14", 0.5), "P8_17": AI("SCENE_15", 2.0),
 "P6_01": (L("lib/07_Montage/Larissa_Mom_Showing 3 OSCS.MOV"), 1.0), "P7_16": AI("SCENE_19", 1.5), "P9_01": AI("SCENE_24", 0.2),
 "P8_06": AI("SCENE_21", 0.5), "P9_12": (L("misc/Others/Broll topview of the shoes.MOV"), 4.0), "H1_05": ("tiktok/sr_chair/jessandnorma_7259495504218770714.mp4", 1.0),
 "P6_26": (L("lib/09_Lifestyle/OSCS_Wearing Shoes 01.mov"), 4.0), "P7_09": AI("SCENE_21", 1.2), "P4_12": AI("SCENE_10", 2.8),
 "P8_01": AI("SCENE_13", 1.0), "P8_03": ("../com458/tiktok/hoka/runningshoesworld_7483517265959390487.mp4", 3.0),
 "P8_12": (L("lib/01_Cushion and Arch Support/OSCS_Nurse_Arch Support 01.MOV"), 8.0), "P5_13": AI("SCENE_03", 3.0), "P2_10": AI("ANIM_03", 1.5),
 "P3_02": ("tiktok/newbalance/paulthepodiatrist_7701355007144152342.mp4", 37.0), "P3_04": ("tiktok/newbalance/paulthepodiatrist_7701355007144152342.mp4", 31.0), "P3_08": AI("ANIM_05", 2.5), "P6_08": AI("ANIM_08", 0.3), "P6_18": AI("ANIM_10", 2.0),
 "P6_29": AI("ANIM_11", 2.0), "P6_36": AI("SCENE_25", 0.3), "P6_45": AI("ANIM_12", 0.3),
}
# text cards (on a blurred, dimmed related clip): shot -> (lines, background)
CARDS = {
 "H2_04": (('"WHEN DID YOU REALIZE YOU', 'WERE LOSING YOUR', '*INDEPENDENCE*?"'), AI("SCENE_22", 1.0)),
 "H2_06": (("*OVER 80%*", "SAID THE EXACT", "SAME THING"), AI("SCENE_22", 3.0)),
 "H3_04": (("*65%* OF WOMEN", "OVER 72 💔"), AI("SCENE_23", 1.0)),
 "P1_08": (("YOUR SHOES ARE THE", "*MOST DANGEROUS*", "THING IN YOUR HOUSE ⚠️"), AI("SCENE_04", 2.5)),
 "P1_26": (("THE *4 SHOES*", "KEEPING YOU", "TRAPPED ⬇️"), AI("SCENE_03", 2.5)),
 "P2_14": (("*2:00 PM*",), AI("SCENE_04", 3.0)),
 "P3_14": (("BENDING OVER =", "*DIZZY & PAINFUL* ❌"), AI("SCENE_11", 2.5)),
 "P4_04": (("NEARLY *$200*", "FOR ONE PAIR"), AI("SCENE_10", 0.5)),
 "P4_17": (("*$180*", "FOR WOBBLY STILTS? ❌"), AI("ANIM_06", 3.0)),
 "P5_05": (("DAY 1 ❌", "DAY 2 ❌", "DAY 3 ❌"), AI("SCENE_13", 3.0)),
 "P5_17": (("YOUR MOBILITY DID NOT", "LEAVE BECAUSE", "YOU *GOT OLD*"), AI("SCENE_29", 2.5)),
 "P7_07": (('"THEIR FEET', "*DIDN'T HURT*.", 'NOT HURT LESS.', "DIDN'T HURT.\""), AI("SCENE_07", 0.2)),
 "P7_10": (("*WEEK 2*:", "NO MORE GRIPPING", "THE COUNTER ✨"), AI("SCENE_21", 2.0)),
 # "P8_01": (("CUSTOM ORTHOTICS", "*$300* ❌"), AI("SCENE_13", 1.0)),
 # "P8_03": (("CUSHION RUNNERS", "*$180* ❌"), AI("SCENE_10", 3.0)),
 "P8_04": (("COMFORTWEAR", "*A FRACTION* OF THAT ✅"), AI("SCENE_14", 2.0)),
 "P8_07": (("*BLACK FRIDAY*", "SITEWIDE SALE"), AI("SCENE_16", 1.0)),
 "P8_08": (("*60% OFF*", "+ FREE SHIPPING"), AI("SCENE_16", 2.5)),
 "P8_10": (("*30-DAY*", "MONEY-BACK", "GUARANTEE 🛡️"), AI("SCENE_20", 0.5)),
 # "P8_12": (("FULL REFUND", "WITHIN *30 DAYS*"), AI("SCENE_20", 2.5)),
 "P8_16": (("*30-DAY* MONEY-BACK", "GUARANTEE 🛡️"), AI("SCENE_26", 1.0)),
 "P9_13": (("CLAIM *60% OFF*", "BLACK FRIDAY 👟"), AI("SCENE_15", 1.0)),
 "P9_14": (("*60% OFF* + FREE SHIPPING", "30-DAY MONEY-BACK GUARANTEE", "ENDS DEC 5"), AI("SCENE_24", 2.0)),
}
SUPERS = {   # section: [(from words, lines)], each held until the next one / section end
 "H1": [(0, ("IF YOU WANT TO AVOID", "*ASSISTED LIVING*... 🛑"))],
 "H2": [(0, ("WE ASKED 500 WOMEN OVER 65:", '"WHAT *STARTED* IT?"'))],
 "H3": [(0, ("*65%* OF WOMEN OVER 72 ARE TOLD", "THEY NEED ASSISTED LIVING 💔"))],
 "P1": [(0, ("IT STARTS WITH", "*SEVERE FOOT PAIN*")), ("When plantar fasciitis", ("THE *CHAIR TRAP* ⚠️",)),
        ("Let me show", ("*4 SHOES* MAKING", "FOOT PAIN WORSE ⬇️"))],
 "P2": [(0, ("#1: SKECHERS MEMORY FOAM", "*(~$65)*")), ("But memory foam", ("COMPRESSES *FLAT* ❌",))],
 "P3": [(0, ("#2: HEAVY WALKING SHOES", "*(~$130)*")), ("Look at this", ("CRUSHES *BUNIONS* ❌",)), ("And do not", ("TIGHT *LACES* +", "ARTHRITIC HANDS ❌"))],
 "P4": [(0, ("#3: MAX-CUSHION RUNNERS", "*(~$180)*")), ("That sole is", ("WALKING ON", "*WOBBLY STILTS* ❌"))],
 "P5": [(0, ("$300 CUSTOM ORTHOTICS", "IN A *DRAWER* ❌")), ("Stop taking", ("IT IS NOT", "YOUR *AGE* ✨")),
        ("Your mobility left", ("IT IS NOT YOUR AGE.", "IT IS YOUR *SHOES*."))],
 "P6": [(0, ("ORTHO STRETCH", "*CUSHION SHOE* 👟")), ("First: the", ("1. ANATOMICAL", "*ARCH SUPPORT*")),
        ("Second: the", ("2. *ROCKER* CUSHIONING",)), ("Third: the", ("3. ROOMY *TOE BOX*",)),
        ("Fourth: the", ("4. *HANDS-FREE* NO-TIE LACES",)), ("And fifth:", ("5. *ANTI-SLIP* GRIP",))],
 "P7": [(0, ("THE *FIRST MORNING*", "IN ORTHO STRETCH ✨")), ("By week two,", ("*WEEK 2*:", "NO MORE GRIPPING COUNTERS")),
        ("One 74", ("WALKING UNASSISTED", "DOWN THE *STEPS* ✨"))],
 "P8": [(0, ("WHAT YOU'VE *ALREADY* PAID",)), ("But right now,", ("*BLACK FRIDAY*: 60% OFF", "ENDS DEC 5")), ("And you take", ("*30-DAY* MONEY-BACK", "GUARANTEE"))],
 "P9": [(0, ("KEEP YOUR", "*INDEPENDENCE* 👟")), ("Click the link", ("CLICK BELOW:", "*60% OFF* THROUGH DEC 5"))],
}

def anchor(sec, phrase, cur):
    ws = WORDS[sec]; toks = [t for t in (norm(x) for x in phrase.split()) if t][:3]
    for i in range(cur, len(ws) - len(toks) + 1):
        if [norm(w["w"]) for w in ws[i:i + len(toks)]] == toks: return i
    raise KeyError(f"{sec}: {phrase!r} after {cur}")

def wref(sec, i):
    """engine word reference for index i: 'w1 w2 w3#n' unique phrase"""
    ws = WORDS[sec]; ph = [ws[k]["w"] for k in range(i, min(i + 3, len(ws)))]; toks = [norm(x) for x in ph]
    n = sum(1 for k in range(i) if [norm(w["w"]) for w in ws[k:k + len(toks)]] == toks) + 1
    return " ".join(ph) + (f"#{n}" if n > 1 else "")

USE = {}
def ai_src(ref, sid):
    m = re.search(r"(SCENE_\d+|ANIM_\d+)", ref)
    if not m: return None
    k = m.group(1); k = {"SCENE_27": "ANIM_02"}.get(k, k)
    n = USE.get(k, 0); USE[k] = n + 1
    return (f"gen/ai/{k}.mp4", [0.2, 2.3, 1.2, 3.2][n % 4])

def shot_for(sb, cur):
    sid = sb["shot"]; sec = sid.split("_")[0]; tier = sb["tier"]
    s = {"sec": sec, "sb": sid, "fx": {"zoom": (1.06, 1.11)}}
    if "PRESENTER" in tier and sid in SYNC:
        i = SYNC[sid]["word"]; s.update(src=f"gen/pres/{sid}.mp4", ss=0.0, keep=True, fx={"zoom": (1.0, 1.03)}, dt=-0.09); return s, i
    i = anchor(sec, sb["vo"], cur)
    if sid in CARDS:
        lines, (src, ss) = CARDS[sid]; s.update(src=src, ss=ss, card=lines, nocap=True, fx={"zoom": (1.12, 1.16), "blur": 14, "dim": 0.22}); return s, i
    if sid in FALLBACK and ("PRESENTER" in tier or sid not in SRC or "GRAPHIC" in tier): f, ss = FALLBACK[sid]
    elif sid in SRC: f, ss = SRC[sid]
    elif sid in LIB: f, ss = LIB[sid]
    elif "AI_" in tier: f, ss = ai_src(sb["ref"], sid) or AI("SCENE_02")
    else: f, ss = FALLBACK.get(sid, AI("SCENE_02"))
    s.update(src=f, ss=ss)
    return s, i

OPEN = {"H1": ("H1_01", "assisted living,"), "H3": ("H3_01", "assisted living,")}
def build_shots(hook):
    out, cur = [], {}
    if hook in OPEN:
        sid, ph = OPEN[hook]; k = anchor(hook, ph, 0); ws = WORDS[hook]; sy = SYNC[sid]
        out.append({"sec": hook, "sb": hook + "_00", "w": 0, "src": "gen/ai/SCENE_01.mp4", "ss": 0.2, "keep": True, "fx": {"zoom": (1.0, 1.08)}})
        out.append({"sec": hook, "sb": sid, "w": wref(hook, k), "src": f"gen/pres/{sid}.mp4", "ss": round(ws[k]["s"] - sy["vo_start"] + 0.12 - 0.06, 3),
                    "keep": True, "fx": {"zoom": (1.0, 1.03)}})
        cur[hook] = k + 1
    for sb in SB:
        sec = sb["shot"].split("_")[0]
        if sec.startswith("H") and sec != hook: continue
        if hook in OPEN and sb["shot"] == OPEN[hook][0]: continue
        s, i = shot_for(sb, cur.get(sec, 0))
        if out and out[-1]["sec"] == sec and i < cur.get(sec, 0): continue        # never go backwards in the VO
        cur[sec] = i + 1; s["w"] = wref(sec, i) if i else 0; out.append(s)
    k = len(WORDS["P9"]) - 2
    out.append({"sec": "P9", "sb": "P9_15", "w": wref("P9", k), "dt": 0.9, "src": "gen/ai/SCENE_15.mp4", "ss": 0.6, "keep": True, "fx": {"zoom": (1.04, 1.1)}})
    for s_ in out:
        if s_["sb"] in NOTES: s_["note"] = NOTES[s_["sb"]]
    return out

NOTES = {"H2_06": "*Survey figure to be verified before launch", "H3_04": "*Statistic to be verified before launch",
         "P7_16": "*Customer story dramatized. Individual results may vary.", "P7_17": "*Dramatization. Individual results may vary.",
         "P7_18": "*Dramatization. Individual results may vary.", "P7_19": "*Dramatization. Individual results may vary.",
         "P7_20": "*Dramatization. Individual results may vary.", "P7_07": "*Individual results may vary."}

def sections():
    out = []
    for sec, items in SUPERS.items():
        for k, (frm, lines) in enumerate(items):
            if lines is None: continue
            a = 0 if frm == 0 else wref(sec, anchor(sec, frm, 0))
            b = wref(sec, anchor(sec, items[k + 1][0], 0)) if k + 1 < len(items) else wref(sec, len(WORDS[sec]) - 1)
            out.append((sec, a, b, lines))
    return out

if __name__ == "__main__":
    import collections
    for h in ("H1", "H2", "H3"):
        sh = build_shots(h); c = collections.Counter(s["src"].split("/")[0] + "/" + s["src"].split("/")[1] for s in sh)
        print(h, len(sh), "shots", dict(c))
