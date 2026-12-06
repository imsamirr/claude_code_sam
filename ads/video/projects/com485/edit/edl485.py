"""COM485 "COM434 warehouse overstock mistake, as a cartoon". Copy = the brief's script, word for word (edit/vo_script.json); three hooks share one body.
Scene direction: Claude (scenes485.py). Cutting follows the brief's reference (Resilia, Atria m1054536687606292: 55 shots in 78 s, median 1.27 s, hard cuts,
white caption pills of 1-4 words) and animation_kie.md "Hook scene and transitions (study 2026-12-02)": frame 1 is the mistake happening, cuts on the noun
or verb inside the phrase, every cut changes size or subject, coverage sets with a returning master, one white flash (the "before" couch memory), no dissolves.
PLAN[section] = [(anchor words or None for the section's first cut, clip id, in-point s, extra)]
extra: end (last clean second of the clip), flash, bw, dt, cap_y, card. After the user's Loom review (2026-12-03) every shot is an animated clip:
no stills, no punch-ins standing in for an angle. The only static frames are the 0.6 s calendar insert and the end card."""
import importlib.util, json, os, re
from pathlib import Path
import numpy as np
E = Path(__file__).resolve().parent; P = E.parent
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
_sp = importlib.util.spec_from_file_location("scenes485", E / "scenes485.py"); _sc = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_sc)
KIND = {s[1]: s[2] for s in _sc.S}; CAMS = {s[1]: s[6] for s in _sc.S}
for _c in _sc.CHAIN: KIND[_c[0]] = "veo"; CAMS[_c[0]] = "T"      # v2 camera-move clips (first frame to last frame)
LEN = {"veo": 7.6, "still": 60.0}
MUSIC_DB, SUPER_MAX = -15.0, 3.2
F = 0.9
PUSH = (1.0, 1.07)
HOOKS = {
 "H1": [(None, "h1_master", 0.0, {}), ("mistake", "h1_face", 0.3, {}), ("Thousands", "h1_sea", 0.3, {"end": 2.6}), ("are completely", "h1_fork", 0.3, {}),
        ("So for", "h1_master", 5.6, {}), ("slashed", "h1_tag", 0.2, {}), ("sitewide", "h1_shoe", 0.4, {})],
 "H2": [(None, "h2_master", 0.0, {}), ("last week", "h2_dana", 0.3, {"end": 4.6}), ("get these", "h2_rafters", 0.3, {}), ("before", "h2_cal", 0.2, {}),
        ("or pay", "h2_gus", 0.3, {}), ("So instead", "h2_truck", 0.2, {"z": 1.18, "fy": 0.0, "end": 2.4}), ("we're clearing", "h1_tag", 0.2, {}), ("with free", "h1_shoe", 0.4, {})],
 "H3": [(None, "h3_nurse", 0.0, {"end": 3.4}), ("a teacher", "h3_teacher", 0.3, {}), ("or on", "h3_waitress", 0.3, {}), ("burning", "h3_heel", 0.2, {"end": 5.0}),
        ("our warehouse", "h1_sea", 0.3, {"end": 2.6}), ("is your", "h3_boxes", 0.3, {}), ("holiday sale", "h1_tag", 0.2, {})],
}
PLAN = {
 "R02": [(None, "r2_clip", 0.0, {}), ("badly", "r2_top", 0.3, {"end": 2.8}), ("We ordered", "r2_trucks", 0.3, {"end": 2.8}), ("expecting", "r2_xmas", 0.3, {}),
         ("and now", "r2_clip", 4.2, {"end": 6.2}), ("floor", "r2_floor", 0.3, {})],
 "R03": [(None, "r3_call", 0.0, {}), ("and said", "r3_gus", 0.3, {}), ("before", "r3_cal", 0, {}), ("31st", "r3_clock", 0.3, {}),
         ("he is", "r3_gus", 3.0, {}), ("for storage", "r3_dana", 3.1, {})],
 "R04": [(None, "r4_two", 0.3, {}), ("pay", "r4_bills", 0.3, {"xf": 5}), ("to ship", "r4_truck", 0.5, {}), ("or option", "r4_opt", 0.3, {}),
         ("pass", "r4_up", 0.3, {"xf": 5}), ("directly", "r4_gift", 0.3, {}), ("with our", "r4_up", 3.6, {})],
 "R05": [(None, "r5_dana", 0.0, {}), ("factory", "r5_no1", 0.2, {"xf": 5}), ("defective", "r5_no2", 0.2, {"end": 4.0}), ("or customer", "r5_no3", 0.2, {}), ("They are", "r5_unbox", 0.3, {"xf": 5}),
         ("but selling", "r5_new", 0.3, {}), ("60%", "r5_price", 0.3, {}), ("with free", "r5_unbox", 4.6, {})],
 "R06": [(None, "c_dive", 0.0, {"on": 0, "fit": 1, "xf": 6}), ("arch", "c_arch", 0.0, {"fit": 1}),
         ("a deep", "c_heel", 0.0, {"fit": 1, "xf": 7}), ("and a wide", "m_toes2", 0.2, {"end": 5.0, "xf": 7}), ("so your", "m_spread", 0.3, {"xf": 7}),
         ("without", "m_toes", 0.3, {"xf": 5})],
 "R07": [(None, "c_knit", 0.0, {"fit": 1, "xf": 6}), ("during", "n_shift", 0.4, {"fit": 1, "xf": 6}), ("Plus", "n_talk", 0.2, {"xf": 6}), ("slippery", "n_sole", 0.3, {})],
 "R08": [(None, "v_break", 0.2, {"on": 0, "xf": 6}), ("I have", "v_face", 0.3, {}), ("energy", "v_work", 2.9, {"xf": 5}), ("and even", "v_home", 0.3, {"xf": 5}),
         ("I don't", "v_couch", 0.3, {"bw": 1, "flash": F}), ("I am able", "v_errands", 0.3, {"flash": F}), ("If you're", "v_face", 2.6, {}), ("or if", "v_team", 0.3, {"end": 3.2, "xf": 5}), ("on your feet", "v_feet", 0.3, {}), ("you need", "v_point", 1.9, {})],
 "R09": [(None, "c_jack", 0.2, {"on": 0, "xf": 6}), ("This is not", "c_trick", 0.3, {}), ("this is us", "c_belt", 0.3, {}), ("floor space", "c_floor", 0.5, {}), ("before", "r3_call", 4.4, {})],
 "R10": [(None, "e_last", 0.3, {}), ("this 60%", "e_empty", 0.3, {}), ("is gone", "e_last", 4.6, {}), ("You are", "e_guar", 4.3, {"xf": 6}), ("so test", "e_hard", 0.3, {"xf": 6}),
         ("Tap", "e_tap2", 0.2, {"xf": 6}), ("loses", "e_gus", 2.4, {"end": 6.2}), ("mind.", "e_cloud", 0.2, {"card": True, "dt": 0.55, "xf": 6})],
}
CAP_LOW = {"c_dive": 1500, "c_arch": 1500, "c_heel": 1530, "c_knit": 1540, "m_dive": 1500, "m_arch": 1500, "m_band": 1480, "m_heel": 1520, "m_shock": 1540, "m_toes2": 1500, "m_spread": 1520, "m_toes": 1500, "n_swell": 1540, "e_guar": 1580, "r5_price": 1420, "h1_shoe": 1420}
# End card: the brief's lines as written (StefanBrain's shorter alternates are in the README; the brief's wording stands)
# End card (v2): the user's wording from the review note at 2:04: "60% OFF Holiday Sale with Free Shipping", over the White Blue and Black Purple pair on a cloud
END_LINES = (("60% OFF", 170, (122, 47, 224), "b"), ("Holiday Sale", 112, (24, 24, 28), "b"), ("with Free Shipping", 78, (24, 24, 28), "b"))
END_BUTTON = ""

_DUR = {}
def clip_len(clip, kind):
    """usable length of a clip: its real duration minus a 0.25 s tail (Veo clips are 8 s, Kling clips 5 s)"""
    if kind == "still": return 60.0
    if clip not in _DUR:
        import subprocess
        _DUR[clip] = float(subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration", "-of", "csv=p=0", str(P / "gen2" / f"V_{clip}.mp4")], capture_output=True, text=True).stdout or 8) - 0.25
    return _DUR[clip]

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
            s["_len"] = min(clip_len(clip, kind), ex.get("end", 99))
            if ex.get("cap_y") or clip in CAP_LOW: s["cap_y"] = ex.get("cap_y") or CAP_LOW[clip]      # the caption never sits on the shoe or the thing the line names
            if ex.get("xf"): s["xf"] = ex["xf"]
            if ex.get("fit"): s["_fit"] = 1
            if ex.get("card"):
                import text376 as T
                s["stickers"] = [{"img": T.endcard485(END_LINES, END_BUTTON), "x": 540, "y": 430, "fade": s["_t"] + 0.25}]; s["nocap"] = True
            out.append(s)
    total = last + 3.6
    for a, b in zip(out, out[1:] + [None]):
        d = (b["_t"] if b else total) - a["_t"] + 0.1; avail = a["_len"] - a["ss"]
        if a.get("_fit"): a["fx"]["speed"] = round(avail / d, 3)          # play the whole camera move across the line
        elif d > avail and a["_k"] != "still": a["fx"]["speed"] = round(max(0.55, avail / d), 3)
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
