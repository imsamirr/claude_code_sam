"""COM480 "Plus-size woman kept from moving by foot pain" (sung story, Pixar-style 3D). Lyric = the brief's script, sung word for word (edit/lyrics.json).
Scene direction: Claude (scenes480.py). Cutting follows the reference (Atria m2199408547322926: 92 shots in 167 s, median 1.57 s, hard cuts, captions of 1-4 words)
and animation_kie.md "Hook scene and transitions (study 2026-12-02)": cuts on the noun/verb inside the sung line, every cut changes size or subject,
coverage sets per beat with a returning master, white flash only on jumps in time, grey grade only for flashbacks.
PLAN[line] = [(anchor words or None for the line's first word, clip id, in-point s, extra)]
extra: end (last clean second of the clip), z (punch-in), fx/fy (crop position), zoom (z0, z1 push), zc, flash, bw, dream, tag, dt."""
import importlib.util, json, os, re
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
_sp = importlib.util.spec_from_file_location("scenes480", E / "scenes480.py"); _sc = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_sc)
KIND = {s[1]: s[2] for s in _sc.S}; CAMS = {s[1]: s[6] for s in _sc.S}
LEN = {"veo": 7.8, "still": 60.0}
MUSIC_DB, SUPER_MAX = -99.0, 3.2
F = 0.9   # white flash strength (time jumps only)
PLAN = {
 # ---- hook / verse 1: the park
 "L01": [(None, "p_master", 0.0, {}), ("Mama", "p_girl", 0.3, {}), ("sittin", "p_feet", 0, {"zoom": (1.0, 1.08), "cap_y": 1590})],
 "L02": [(None, "p_family", 0, {"zoom": (1.0, 1.07)}), ("I want", "p_girl", 4.6, {})],
 "L03": [(None, "p_lou", 0.0, {}), ("like I", "p_master", 4.2, {})],
 "L04": [(None, "p_husb", 0.0, {}), ("Somehow", "p_lou", 5.0, {})],
 "L05": [(None, "p_hands", 0, {"zoom": (1.0, 1.08)}), ("I leaned", "p_husb", 4.6, {})],
 "L06": [(None, "p_cry", 0.2, {}), ("while", "p_cry", 3.0, {"z": 1.3, "fy": 0.25})],
 "L07": [(None, "p_master", 2.0, {}), ("I’ll sit", "p_lou", 2.6, {})],
 "L08": [(None, "p_kiss", 0.0, {"z": 1.35, "fy": 0.35}), ("till the", "p_kiss", 4.6, {})],
 "L09": [(None, "p_cal", 0, {"zoom": (1.0, 1.10)}), ("I wanted", "r_dance", 1.0, {"flash": F, "dream": 1})],
 "L10": [(None, "p_cry", 4.6, {}), ("I wanted", "p_kiss", 5.4, {})],
 # ---- verse 2: thick foam, two blocks
 "L11": [(None, "v2_box", 0.0, {"flash": F}), ("Hokas", "v2_box", 2.4, {"z": 1.3, "fy": 0.45}), ("thick", "v2_foam", 0, {"zoom": (1.0, 1.09)})],
 "L12": [(None, "v2_clock", 0, {"zoom": (1.0, 1.10)}), ("Two blocks", "v2_street", 0.0, {})],
 "L13": [(None, "v2_heel", 0.0, {}), ("that old", "v2_street", 3.6, {})],
 "L14": [(None, "v2_fence", 0.0, {}), ("on the long", "v2_fence", 5.0, {"z": 1.3, "fy": 0.3})],
 "L15": [(None, "v2_tub", 0.0, {}), ("shoes", "v2_cloth", 0, {"zoom": (1.0, 1.08)})],
 "L16": [(None, "v2_tub", 2.4, {}), ("and Lord", "v2_face", 0.0, {})],
 "L17": [(None, "v2_door", 0, {"zoom": (1.0, 1.08)}), ("Mama", "v2_face", 4.2, {})],
 "L18": [(None, "v2_alarm", 0, {"zoom": (1.0, 1.10)}), ("if I", "v2_tub", 4.2, {})],
 # ---- verse 3: the cousin
 "L19": [(None, "c_plane", 0, {"zoom": (1.0, 1.08), "flash": F}), ("on a Friday", "c_arrive", 0.0, {})],
 "L20": [(None, "c_steps", 0, {"zoom": (1.0, 1.10), "cap_y": 1620}), ("like she’d", "c_arrive", 4.2, {})],
 "L21": [(None, "c_soak", 0, {"zoom": (1.0, 1.05), "bw": 1, "flash": F}), ("soaked", "c_soak", 0, {"zoom": (1.45, 1.52), "zc": (540, 1250), "bw": 1})],
 "L22": [(None, "c_suit", 0.0, {"flash": F}), ("kept right", "c_suit", 2.6, {"z": 1.3, "fx": 0.4, "fy": 0.4, "end": 5.2})],
 "L23": [(None, "c_ask", 0.0, {"on": 0}), ("Hokas", "c_hokas", 0, {"zoom": (1.0, 1.08)})],
 "L24": [(None, "c_ask", 0.0, {"z": 1.35, "fx": 0.3, "fy": 0.22, "end": 2.2}), ("heels", "c_hokas", 0, {"zoom": (1.35, 1.45), "zc": (540, 700)})],
 "L25": [(None, "c_two", 0, {"zoom": (1.0, 1.06)}), ("She pulled", "c_ask", 2.0, {})],
 "L26": [(None, "c_table", 0.0, {}), ("Lemme", "c_table", 3.6, {"z": 1.25, "fx": 0.3, "fy": 0.6, "end": 5.6})],
 # ---- verse 4: the swap
 "L27": [(None, "s_thumb", 0.0, {}), ("See how", "s_thumb", 4.0, {"z": 1.3, "fy": 0.4})],
 "L28": [(None, "s_cousin", 0.0, {"end": 3.6}), ("by the time", "s_cousin", 1.4, {"z": 1.4, "fx": 0.15, "fy": 0.45, "end": 3.6})],
 "L29": [(None, "s_lou", 0.0, {}), ("sore", "v2_heel", 4.4, {})],
 "L30": [(None, "s_lou", 5.4, {}), ("toes", "s_toes", 0, {"zoom": (1.0, 1.10)})],
 "L31": [(None, "s_curves", 0.0, {}), ("Here’s", "s_curves", 5.6, {"z": 1.2, "fy": 0.4})],
 "L32": [(None, "s_slip", 0.0, {"end": 3.3}), ("Then she", "s_hand", 0, {"zoom": (1.0, 1.08)})],
 "L33": [(None, "f_toes", 0, {"zoom": (1.0, 1.07)}), ("Stand up", "s_stand", 0.0, {})],
 "L34": [(None, "f_arch", 0, {"zoom": (1.0, 1.08), "tag": "1. ARCH SUPPORT", "cap_y": 1600}), ("That’s what", "s_stand", 5.4, {"z": 1.3, "fx": 0.75, "fy": 0.15})],
 "L35": [(None, "f_heel", 0.0, {"end": 3.6, "cap_y": 1560})],
 "L36": [(None, "f_toes", 0, {"zoom": (1.3, 1.38), "zc": (540, 500), "tag": "2. WIDE TOE-BOX"}), ("when your", "s_slip", 1.0, {"end": 3.3})],
 "L37": [(None, "f_tread", 0, {"zoom": (1.0, 1.06), "tag": "3. NON-SLIP GRIP"}), ("She tipped", "f_tread", 0, {"zoom": (1.35, 1.42), "zc": (540, 700), "tag": "3. NON-SLIP GRIP"})],
 "L38": [(None, "s_curves", 0.6, {"z": 1.35, "fy": 0.12}), ("when the floor", "f_wet", 0, {"zoom": (1.0, 1.10), "cap_y": 1560})],
 # ---- verse 5: four blocks, then six
 "L39": [(None, "v2_clock", 0, {"zoom": (1.12, 1.0), "flash": F}), ("same crack", "w1_crack", 0, {"zoom": (1.0, 1.08)})],
 "L40": [(None, "w1_look", 0.4, {})],
 "L41": [(None, "w1_blocks", 0.5, {"end": 4.0})],
 "L42": [(None, "w1_eggs", 0, {"zoom": (1.0, 1.08)})],
 "L43": [(None, "w2_long", 0, {"zoom": (1.0, 1.08), "flash": F})],
 "L44": [(None, "w2_man", 0.6, {})],
 "L45": [("came out", "w2_feet", 0, {"zoom": (1.0, 1.10)})],
 "L46": [(None, "w2_shoe", 0.3, {}), ("Look", "w2_lou", 0, {"zoom": (1.0, 1.08)})],
 # ---- verse 6: Sunday dinner, the park walk
 "L47": [(None, "d_cook", 0.0, {"flash": F, "end": 5.0}), ("twelve", "d_plates", 0, {"zoom": (1.0, 1.08)})],
 "L48": [(None, "d_food", 0, {"zoom": (1.0, 1.10)})],
 "L49": [(None, "d_chair", 0.0, {"end": 2.5})],
 "L50": [(None, "d_mac", 0, {"zoom": (1.0, 1.10)}), ("There’s", "d_chair", 2.5, {"z": 1.25, "fy": 0.25, "end": 4.0})],
 "L51": [(None, "k_walk", 0.0, {"flash": F}), ("took my hand", "k_hands", 0, {"zoom": (1.0, 1.08)})],
 "L52": [(None, "k_walk", 3.6, {"on": 0}), ("till it", "k_far", 0, {"zoom": (1.0, 1.08)})],
 "L53": [(None, "k_oak", 0.0, {})],
 "L54": [(None, "k_lou", 0, {"zoom": (1.0, 1.06)}), ("like this", "k_oak", 4.6, {})],
 # ---- verse 7: the reunion
 "L55": [(None, "r_wide", 0, {"zoom": (1.0, 1.08), "flash": F}), ("smoke", "r_smoke", 0, {"zoom": (1.0, 1.10)})],
 "L56": [(None, "r_chair", 0.0, {})],
 "L57": [(None, "r_run", 0.0, {})],
 "L58": [(None, "r_run", 4.4, {"z": 1.2, "fy": 0.3, "on": 0}), ("They’re", "r_speaker", 0, {"zoom": (1.0, 1.10)})],
 "L59": [(None, "p_lou", 0.0, {"bw": 1, "flash": F}), ("I’ll sit", "p_master", 5.0, {"bw": 1})],
 "L60": [(None, "r_take", 0.0, {"flash": F}), ("Which foot", "r_feet", 0.0, {})],
 "L61": [(None, "r_laugh", 0.0, {}), ("I stepped", "r_feet", 1.6, {"z": 1.25, "fy": 0.4})],
 "L62": [(None, "r_dance", 0.0, {}), ("following", "r_laugh", 4.6, {})],
 "L63": [(None, "r_husb", 0.0, {})],
 "L64": [(None, "r_husb", 3.6, {"z": 1.3, "fy": 0.2}), ("when y’all", "r_dance", 3.6, {})],
 "L65": [(None, "r_feet", 5.0, {}), ("Mama", "r_more", 0, {"zoom": (1.0, 1.07)})],
 "L66": [(None, "r_lou", 0.0, {}), ("That’s what", "r_take", 4.6, {})],
 "L67": [(None, "r_empty", 0, {"zoom": (1.0, 1.10)}), ("when you", "r_lou", 5.8, {})],
 "L68": [(None, "cta_tap", 4.4, {}), ("ComfortWears", "cta_tap", 0.2, {"z": 1.25, "fy": 0.4})],
 "L69": [(None, "cta_toes", 0, {"zoom": (1.0, 1.06), "cap_y": 1500}), ("support", "cta_toes", 0, {"zoom": (1.35, 1.42), "zc": (540, 900), "cap_y": 1500})],
 "L70": [(None, "r_feet", 6.2, {"z": 1.15, "fy": 0.4}), ("when you step", "r_dance", 3.9, {"end": 5.8})],
 "L71": [(None, "r_dance", 5.8, {"z": 1.2, "fy": 0.3, "card": True, "on": 0}), ("sitewide", "cta_gift", 0, {"zoom": (1.0, 1.04), "card": True, "arrow": True})],
 "L72": [(None, "cta_gift", 0, {"zoom": (1.28, 1.34), "zc": (540, 1350), "card": True, "arrow": True}), ("Free shipping", "cta_gift", 0, {"zoom": (1.0, 1.06), "card": True, "arrow": True})],
}
# end-card words: StefanBrain (chat_713744b59333428f8e6128a98397135c), offer as the brief states it
END_CARD = (("CHRISTMAS SALE", "60% OFF SITEWIDE"), ("FREE SHIPPING THROUGH DEC 31", "30-DAY MONEY-BACK GUARANTEE", "HSA/FSA ELIGIBLE"))

def link():
    (P / "gen").mkdir(exist_ok=True)
    for f in list((P / "gen2").glob("V_*.mp4")) + list((P / "gen2").glob("S_*.mp4")):
        d = P / "gen" / f.name
        if not d.exists(): os.symlink(os.path.relpath(f, d.parent), d)

def shots(hook="H1"):
    link(); W = json.load(open(P / "song" / f"{hook}_words.json")); out = []
    last = max(w["e"] for ws in W.values() for w in ws)
    for sec, ws in W.items():
        cur = 0
        for ph, clip, ss, ex in PLAN[sec]:
            i = 0 if (sec == "L01" or ex.get("flash") or ex.get("on") == 0 or len(ws) < 4) else 1
            if ph:
                toks = [norm(t) for t in ph.split()]
                i = next(k for k in range(cur, len(ws)) if [norm(w["w"]) for w in ws[k:k + len(toks)]] == toks)
            cur = i + 1; kind = KIND[clip]
            fx = {"zoom": ex.get("zoom", (1.0, 1.0) if CAMS[clip] != "P" or kind == "still" else (1.0, 1.03)), **{k: v for k, v in ex.items() if k in ("zc", "fy", "fx", "crop", "z", "bw", "flash", "dream")}}
            s = {"sec": sec, "w": i if not ph else " ".join(w["w"] for w in ws[i:i + len(ph.split())]), "src": f"gen/{'S' if kind == 'still' else 'V'}_{clip}.mp4", "ss": ss, "_t": ws[i]["s"], "_k": kind, "keep": True, "fx": fx, "_clip": clip, "dt": ex.get("dt", 0)}
            if not ph and i == 0 and sec != "L01" and not out[-1:] == []: pass
            s["_len"] = min(LEN[kind], ex.get("end", 99))
            if ex.get("tag"): s["tag"] = ex["tag"]
            if ex.get("cap_y"): s["cap_y"] = ex["cap_y"]
            if ex.get("card"): s.update(hook=END_CARD, hook_y=560, hook_from=W["L71"][0]["s"] + 0.1)
            if ex.get("arrow"): s["stickers"] = [{"img": "ARROW", "x": 540, "y": 1640, "t0": 0.0, "sc": 1.0}]
            out.append(s)
    total = last + 4.5
    for a, b in zip(out, out[1:] + [None]):
        d = (b["_t"] if b else total) - a["_t"] + 0.1; avail = a["_len"] - a["ss"]
        if d > avail and a["_k"] != "still": a["fx"]["speed"] = round(max(0.55, avail / d), 3)
        a["_d"] = round(d - 0.1, 2)
        z = a["fx"]["zoom"]
        if a["_k"] == "still" and a["_d"] < 1.7 and z[0] == 1.0 and "card" not in a: a["fx"]["zoom"] = (1.0, 1.0)   # short inserts are locked off (study rule 18)
    return out

def sections(): return []

if __name__ == "__main__":
    sh = shots(); import statistics as st
    d = [s["_d"] for s in sh[:-1]]
    print(len(sh), "shots; median", st.median(d), "<1s", sum(x < 1 for x in d), ">4s", [(s["sec"], s["_clip"], s["_d"]) for s in sh[:-1] if s["_d"] > 4], "first cuts", [round(s["_t"], 2) for s in sh[1:4]])
    print("slowed:", [(s["sec"], s["_clip"], s["fx"]["speed"]) for s in sh if "speed" in s["fx"]])
    print("short:", [(s["sec"], s["_clip"], s["_d"]) for s in sh if s["_d"] < 0.9])
    use = {}
    for s in sh: use.setdefault(s["_clip"], []).append(s["sec"])
    print("unused:", [c for c in KIND if c not in use])
