"""COM485 "COM434 warehouse overstock mistake, as a cartoon". Copy = the brief's script, word for word (edit/vo_script.json); three hooks share one body.
Scene direction: Claude (scenes485.py). Cutting follows the brief's reference (Resilia, Atria m1054536687606292: 55 shots in 78 s, median 1.27 s, hard cuts,
white caption pills of 1-4 words) and animation_kie.md "Hook scene and transitions (study 2026-12-02)": frame 1 is the mistake happening, cuts on the noun
or verb inside the phrase, every cut changes size or subject, coverage sets with a returning master, one white flash (the "before" couch memory), no dissolves.
PLAN[section] = [(anchor words or None for the section's first cut, clip id, in-point s, extra)]
extra: end (last clean second of the clip), z (punch-in), fx/fy (crop position), zoom (z0, z1 push), zc, flash, bw, dt, cap_y, card."""
import importlib.util, json, os, re
from pathlib import Path
import numpy as np
E = Path(__file__).resolve().parent; P = E.parent
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
_sp = importlib.util.spec_from_file_location("scenes485", E / "scenes485.py"); _sc = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_sc)
KIND = {s[1]: s[2] for s in _sc.S}; CAMS = {s[1]: s[6] for s in _sc.S}
LEN = {"veo": 7.8, "still": 60.0}
MUSIC_DB, SUPER_MAX = -15.0, 3.2
F = 0.9
PUSH = (1.0, 1.07)
HOOKS = {
 "H1": [(None, "h1_master", 0.0, {}), ("massive", "h1_face", 0.3, {}), ("Thousands", "h1_sea", 0, {"zoom": PUSH}), ("are completely", "h1_fork", 0, {}),
        ("So for", "h1_master", 4.6, {}), ("slashed", "h1_tag", 0.2, {}), ("sitewide", "h1_shoe", 0.4, {})],
 "H2": [(None, "h2_master", 0.0, {}), ("last week", "h2_dana", 0.3, {}), ("get these", "h2_rafters", 0, {"zoom": PUSH}), ("before", "h2_cal", 0, {"zoom": PUSH}),
        ("or pay", "h2_gus", 0.3, {}), ("So instead", "h2_truck", 0, {}), ("we're clearing", "h1_tag", 0.2, {}), ("with free", "h1_shoe", 0.4, {})],
 "H3": [(None, "h3_nurse", 0.0, {}), ("a teacher", "h3_teacher", 0, {}), ("or on", "h3_waitress", 0, {}), ("dealing", "h3_nurse", 3.0, {"z": 1.3, "fy": 0.2}), ("burning", "h3_heel", 0.2, {}),
        ("our warehouse", "h1_sea", 0, {"zoom": PUSH}), ("is your", "h3_boxes", 0, {"zoom": PUSH}), ("holiday sale", "h1_tag", 0.2, {})],
}
PLAN = {
 "R02": [(None, "r2_clip", 0.0, {}), ("badly", "r2_top", 0, {"zoom": PUSH}), ("We ordered", "r2_trucks", 0, {"zoom": PUSH}), ("expecting", "r2_xmas", 0, {"zoom": PUSH}),
         ("and now", "r2_clip", 4.2, {}), ("floor", "r2_floor", 0, {"zoom": PUSH})],
 "R03": [(None, "r3_call", 0.0, {}), ("and said", "r3_gus", 0.3, {}), ("before", "r3_cal", 0, {"zoom": PUSH}), ("31st", "r3_clock", 0, {}),
         ("he is", "r3_gus", 4.3, {}), ("for storage", "r3_dana", 2.6, {})],
 "R04": [(None, "r4_two", 0, {}), ("pay", "r4_bills", 0, {}), ("to ship", "r4_truck", 0.5, {}), ("or option", "r4_two", 0, {"zoom": (1.45, 1.45), "zc": (540, 620)}),
         ("pass", "r4_chute", 0.3, {}), ("directly", "r4_gift", 0, {"zoom": PUSH}), ("with our", "r4_chute", 4.2, {})],
 "R05": [(None, "r5_dana", 0.0, {}), ("factory", "r5_no1", 0, {}), ("defective", "r5_no2", 0, {}), ("or customer", "r5_no3", 0, {}), ("They are", "r5_unbox", 0.3, {}),
         ("but selling", "r5_new", 0, {"zoom": PUSH}), ("60%", "r5_price", 0, {"zoom": PUSH}), ("with free", "r5_unbox", 4.6, {})],
 "R06": [(None, "m_pod", 0, {"zoom": PUSH, "on": 0}), ("design", "m_dive", 0.4, {}), ("anatomical", "m_arch", 0.2, {}), ("supports", "m_arch", 3.8, {"z": 1.3, "fy": 0.65}),
         ("a deep", "m_heel", 0.2, {}), ("absorbs", "m_heel", 3.8, {"z": 1.25, "fy": 0.7}), ("and a wide", "m_toes2", 0.2, {}), ("so your", "m_toes2", 3.8, {"z": 1.3, "fy": 0.4}),
         ("without", "m_toes", 0, {})],
 "R07": [(None, "n_knit", 0.2, {}), ("and stretches", "n_knit", 4.2, {"z": 1.3, "fy": 0.3}), ("during", "n_clock", 0, {}), ("12-hour", "n_hall", 0.3, {}),
         ("Plus", "n_grip", 0.2, {}), ("to keep", "n_hall", 4.2, {}), ("in case", "n_wet", 0, {}), ("slippery", "n_sole", 0, {})],
 "R08": [(None, "v_break", 0.2, {"on": 0}), ("I have", "v_face", 0.3, {}), ("energy", "v_work", 0.3, {}), ("and even", "v_home", 0, {"zoom": PUSH}), ("I don't", "v_couch", 0, {"zoom": PUSH, "bw": 1, "flash": F}),
         ("I am able", "v_errands", 0, {"zoom": PUSH, "flash": F}), ("get things", "v_feet", 0, {}), ("If you're", "v_face", 4.2, {}), ("or if", "v_team", 0, {}), ("you need", "v_point", 3.4, {})],
 "R09": [(None, "c_jack", 0.2, {"on": 0}), ("sitting", "c_belt", 0.3, {}), ("This is not", "c_jack", 3.8, {}), ("this is us", "c_floor", 0, {"zoom": PUSH}), ("before", "r3_cal", 0, {"zoom": (1.5, 1.6), "zc": (540, 700)})],
 "R10": [(None, "e_last", 0.3, {}), ("this 60%", "e_empty", 0, {"zoom": PUSH}), ("gone", "e_last", 4.6, {}), ("You are", "e_guar", 0, {"zoom": PUSH}), ("so test", "e_hard", 0, {"zoom": PUSH}),
         ("Tap", "e_tap", 0.4, {}), ("before", "e_gus", 0.3, {}), ("loses", "e_gus", 4.2, {"z": 1.25, "fy": 0.3}), ("mind.", "e_card", 0, {"zoom": (1.0, 1.04), "card": True, "dt": 0.55})],
}
# End card: the brief's lines as written (StefanBrain's shorter alternates are in the README; the brief's wording stands)
END_LINES = (("ComfortWear Ortho Stretch Cushion Shoe", 40, (40, 40, 46), "s"), ("Holiday Clearance:", 54, (24, 24, 28), "b"), ("60% Off Sitewide + Free Shipping", 62, (122, 47, 224), "b"),
             ("30-Day Money-Back Guarantee (Full Refund)", 38, (40, 40, 46), "s"), ("HSA and FSA Eligible", 38, (40, 40, 46), "s"))
END_BUTTON = "Shop Holiday Sale →"

def link():
    (P / "gen").mkdir(exist_ok=True)
    for f in list((P / "gen2").glob("V_*.mp4")) + list((P / "gen2").glob("S_*.mp4")):
        d = P / "gen" / f.name
        if not d.exists(): os.symlink(os.path.relpath(f, d.parent), d)

def plan(hook): return {hook: HOOKS[hook], **PLAN}

def shots(hook="H1"):
    link(); W = json.load(open(P / "tl" / f"{hook}_words.json")); out = []; PL = plan(hook)
    last = max(w["e"] for ws in W.values() for w in ws)
    for sec, ws in W.items():
        cur = 0
        for ph, clip, ss, ex in PL[sec]:
            i = 0 if (sec == hook or ex.get("flash") or ex.get("on") == 0 or len(ws) < 4) else 1
            if ph:
                toks = [norm(t) for t in ph.split()]
                i = next(k for k in range(cur, len(ws)) if [norm(w["w"]) for w in ws[k:k + len(toks)]] == toks)
            cur = i + 1; kind = KIND[clip]
            fx = {"zoom": ex.get("zoom", (1.0, 1.0) if CAMS[clip] != "P" or kind == "still" else (1.0, 1.03)), **{k: v for k, v in ex.items() if k in ("zc", "fy", "fx", "crop", "z", "bw", "flash", "dream")}}
            s = {"sec": sec, "w": i if not ph else " ".join(w["w"] for w in ws[i:i + len(ph.split())]), "src": f"gen/{'S' if kind == 'still' else 'V'}_{clip}.mp4", "ss": ss, "_t": ws[i]["s"] + ex.get("dt", 0), "_k": kind, "keep": True, "fx": fx, "_clip": clip, "dt": ex.get("dt", 0)}
            s["_len"] = min(LEN[kind], ex.get("end", 99))
            if ex.get("cap_y"): s["cap_y"] = ex["cap_y"]
            if ex.get("card"):
                import text376 as T
                s["stickers"] = [{"img": T.endcard485(END_LINES, END_BUTTON), "x": 540, "y": 520, "fade": s["_t"] + 0.1}]; s["nocap"] = True
            out.append(s)
    total = last + 3.6
    for a, b in zip(out, out[1:] + [None]):
        d = (b["_t"] if b else total) - a["_t"] + 0.1; avail = a["_len"] - a["ss"]
        if d > avail and a["_k"] != "still": a["fx"]["speed"] = round(max(0.55, avail / d), 3)
        a["_d"] = round(d - 0.1, 2)
        z = a["fx"]["zoom"]
        if a["_k"] == "still" and a["_d"] < 1.7 and z[0] == 1.0 and "stickers" not in a: a["fx"]["zoom"] = (1.0, 1.0)   # short inserts are locked off (study rule 18)
    return out

def sections(): return []

def music_env(words, total):
    """music rides the story (study rule 20): up in the hook, down under the foot explanation and the nurse, up for the close and the end card"""
    t = lambda sec, i=0: words[sec][i]["s"]; last = max(w["e"] for ws in words.values() for w in ws)
    return [(0, -13), (t("R02") - 0.3, -13), (t("R02") + 0.5, -16), (t("R06") - 0.5, -16), (t("R06") + 0.5, -21), (t("R08") - 0.3, -21), (t("R08") + 0.5, -18),
            (t("R09") - 0.3, -18), (t("R09") + 0.5, -15), (t("R10") + 0.5, -13), (last, -12), (last + 0.6, -5), (total, -5)]

def sfx(words, total):
    """one cash-register style ding on 'Tap below' (the brief's sound note); synthesised, no sample"""
    SR = 48000; n = int(0.9 * SR); x = np.arange(n) / SR
    ding = (np.sin(2 * np.pi * 2093 * x) * np.exp(-x * 7) + 0.6 * np.sin(2 * np.pi * 3136 * x) * np.exp(-x * 9) + 0.3 * np.sin(2 * np.pi * 4186 * x) * np.exp(-x * 12)) * 0.05
    i = next(k for k, w in enumerate(words["R10"]) if norm(w["w"]) == "tap")
    return [(words["R10"][i]["s"] - 0.05, ding)]

if __name__ == "__main__":
    import statistics as st, sys
    for h in sys.argv[1:] or ["H1", "H2", "H3"]:
        sh = shots(h); d = [s["_d"] for s in sh[:-1]]
        print(h, len(sh), "shots; median", st.median(d), "<1s", sum(x < 1 for x in d), ">4s", [(s["sec"], s["_clip"], s["_d"]) for s in sh[:-1] if s["_d"] > 4], "first cuts", [round(s["_t"], 2) for s in sh[1:5]])
        print("  slowed:", [(s["sec"], s["_clip"], s["fx"]["speed"]) for s in sh if "speed" in s["fx"]]); print("  short:", [(s["sec"], s["_clip"], s["_d"]) for s in sh if s["_d"] < 0.8])
        print("  long:", [(s["sec"], s["_clip"], s["_d"]) for s in sh if s["_d"] > 2.6])
    use = set(c for h in HOOKS for sec in plan(h).values() for _, c, _, _ in sec); print("unused:", [c for c in KIND if c not in use])
