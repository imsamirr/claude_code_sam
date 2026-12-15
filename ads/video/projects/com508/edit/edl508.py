"""COM508 shot list: one shot per row of scenes508.S, cut on the first words of its line (edit/vo_script.json = the brief's script). Three hooks share the body.
Hard cuts inside a place; a 5-frame soft dissolve where the place changes (cartoon-ads gate 7). End card: the two shoes with StefanBrain's offer line."""
import importlib.util, json, os, re
from pathlib import Path
import numpy as np
E = Path(__file__).resolve().parent; P = E.parent
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
_sp = importlib.util.spec_from_file_location("scenes508", E / "scenes508.py"); _sc = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_sc)
KIND = {s[1]: "veo" for s in _sc.S}; CAMS = {s[1]: s[6] for s in _sc.S}
LEN = {"veo": 7.6, "still": 60.0}
MUSIC_DB, SUPER_MAX = -15.0, 3.2
F = 0.9
PUSH = (1.0, 1.07)
SET = {x[1]: x[0] for x in _sc.S}; LINE = {x[1]: x[2] for x in _sc.S}
CAP_LOW = {"h2_hoka": 1500, "h2_ours": 1500, "h3_icefoot": 1500, "b01_bucket": 1500, "b03_pair": 1500, "b04_tie": 1500, "b04_slip": 1500, "b05_feet": 1500, "b06_cut": 1500, "b07_top": 1520, "b07_cut": 1500,
           "b08_pov": 1480, "b09_flat": 1500, "b10_insole": 1500, "b11_heel": 1500, "b12_cush": 1500, "b12_roll": 1500, "b16_tag": 1560, "b16_ship": 1560, "b16_seal": 1300, "b16_card": 1620}
EXTRA = {"b16_seal": {"zoom": (1.0, 1.08)}, "h1_bench": {"end": 3.0}, "h3_ice": {"end": 3.5}, "b01_fire": {"end": 1.8}, "b03_pair": {"end": 3.0}, "b04_tie": {"end": 2.6}, "b06_cut": {"end": 2.6}, "b09_flat": {"ss": 0.2}, "b01_bucket": {"end": 5.5}, "b12_roll": {"end": 6.5}, "b09_arch": {"end": 5.0}, "b11_walk": {"end": 3.4}, "b11_heel": {"ss": 3.0, "end": 4.8}, "b04_lace": {"end": 6.0}, "b06_jen": {"end": 6.0}, "b11_knee": {"ss": 1.25, "end": 6.0}, "b11_sit": {"ss": 0.0, "end": 5.0, "fit": 1}, "h2_ask": {"end": 4.8}, "h2_mic": {"end": 4.8}, "b10_insole": {"end": 2.6}, "b12_cush": {"ss": 2.2, "end": 4.5}, "b16_tag": {"end": 2.6}, "b16_ship": {"end": 2.6}, "b16_card": {"end": 2.6}}          # per clip: in-point "ss", "end", "xf", "dt" (filled from the clip scan, edit/takes.md)
SPLIT = {"h1_walk": ("did three", 3.0, {}), "b16_card": ("HSA/FSA eligible.", 2.85, {})}   # v2: h2_ask (repeat note), b06_cut, b10_insole (Kling punch-in too tight), b12_cush (re-made) no longer split
def _plan():
    H, PL, prev_set = {}, {}, None
    for st, sid, line in [(x[0], x[1], x[2]) for x in _sc.S]:
        sec, _, words = line.partition(" "); ex = dict(EXTRA.get(sid, {})); ss = ex.pop("ss", 0.3)
        tgt = H if sec.startswith("H") else PL; first = sec not in tgt
        if sid == "end": PL["L17"].append(("below.", "end", 0.2, {"card": True, "dt": 0.75, "xf": 6})); continue
        if prev_set is not None and st != prev_set and not (first and sec.startswith("H")): ex.setdefault("xf", 5)   # a change of place is a short soft dissolve, never a bare hard cut (COM485 round 1)
        tgt.setdefault(sec, []).append((None if first else " ".join(words.split()[:2]), sid, ss, ex)); prev_set = st
        if sid in SPLIT: ph2, ss2, ex2 = SPLIT[sid]; tgt[sec].append((ph2, sid, ss2, {**dict(ex2), "end": 99}))     # a second window of the same clip as its own angle (the clip cuts to a new framing mid-way)
    return H, PL
HOOKS, PLAN = _plan()
END_LINES = (("HOLIDAY SALE:", 104, (255, 255, 255), "b"), ("60% OFF SITEWIDE", 84, (255, 255, 255), "b"))     # StefanBrain's offer line (COM508 chat), split over two rows
END_BUTTON = ""

_DUR = {}
def clip_len(clip, kind):
    """usable length of a clip: its real duration minus a 0.25 s tail (Veo clips are 8 s, Kling clips 5 s)"""
    if kind == "still": return 60.0
    if clip not in _DUR:
        import subprocess
        _DUR[clip] = float(subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration", "-of", "csv=p=0", str(P / "gen" / f"V_{clip}.mp4")], capture_output=True, text=True).stdout or 8) - 0.25
    return _DUR[clip]

def link(): pass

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
                s["stickers"] = [{"img": T.endcard507(END_LINES), "x": 540, "y": 430, "fade": s["_t"] + 0.25}]; s["nocap"] = True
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
    last = max(w["e"] for ws in words.values() for w in ws)
    return [(0, -17), (last, -17), (last + 0.6, -9), (total, -9)]

def sfx(words, total): return []

if __name__ == "__main__":
    import statistics as st, sys
    for h in sys.argv[1:] or ["H1", "H2", "H3"]:
        sh = shots(h); d = [s["_d"] for s in sh[:-1]]
        print(h, len(sh), "shots; median", st.median(d), "<1s", sum(x < 1 for x in d), ">4s", [(s["sec"], s["_clip"], s["_d"]) for s in sh[:-1] if s["_d"] > 4], "first cuts", [round(s["_t"], 2) for s in sh[1:5]])
        print("  slowed:", [(s["sec"], s["_clip"], s["fx"]["speed"]) for s in sh if "speed" in s["fx"]]); print("  short:", [(s["sec"], s["_clip"], s["_d"]) for s in sh if s["_d"] < 0.8])
        print("  long:", [(s["sec"], s["_clip"], s["_d"]) for s in sh if s["_d"] > 2.6])
    use = set(c for h in HOOKS for sec in plan(h).values() for _, c, _, _ in sec); print("unused:", [c for c in KIND if c not in use])
