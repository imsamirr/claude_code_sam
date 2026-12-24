"""COM467 shot list: one shot per row of scenes467.S, cut on the first words of its line (edit/vo_script.json = StefanBrain's script). Three hooks share the body.
Hard cuts inside a place (as the reference); a 5-frame soft dissolve where the place changes (cartoon-ads gate 7). No end card (the reference has none): the last scene carries the CTA."""
import importlib.util, json, os, re
from pathlib import Path
import numpy as np
E = Path(__file__).resolve().parent; P = E.parent
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
_sp = importlib.util.spec_from_file_location("scenes467", E / "scenes467.py"); _sc = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_sc)
KIND = {s[1]: "veo" for s in _sc.S}; CAMS = {s[1]: s[6] for s in _sc.S}
LEN = {"veo": 7.6, "still": 60.0}
MUSIC_DB, SUPER_MAX = -99.0, 3.2          # reference: voice only (gaps at -43 dB against a -20 dB voice)
SET = {x[1]: x[0] for x in _sc.S}; LINE = {x[1]: x[2] for x in _sc.S}
CAP_LOW = {}
EXTRA = {"h1_shuffle": {"zoom": (1.0, 1.08)}, "h1_steady": {"end": 6.3}, "h2_heel": {"end": 5.5}, "b01_brenda": {"end": 4.2}, "b06_ots": {"ss": 0.0, "end": 4.6}, "b08_notice": {"ss": 0.0, "end": 1.9, "z": 1.35, "fy": 0.42},
         "b09_pink": {"end": 6.2}, "b16_bunion": {"end": 3.6}, "b18_doc": {"ss": 2.5}, "b28_insole": {"end": 5.8}, "b29_heel": {"ss": 3.5, "end": 6.7},
         "b32_puton": {"ss": 2.6}, "b38_tag": {"ss": 2.9}, "b38_ship": {"ss": 0.2, "end": 4.4}, "b21_pod": {"ss": 0.1, "end": 2.6}, "b26_reveal": {"ss": 0.1, "end": 2.95}}
EXTRA.update({"b23_foam": {"ss": 2.3, "end": 7.6, "z": 1.0}, "b24_model": {"ss": 0.2, "z": 1.2, "fx": 0.0, "fy": 0.6}, "b25_narrow": {"ss": 0.2, "end": 6.0, "z": 1.0}, "b27_hand": {"ss": 0.1, "end": 1.9, "z": 1.0}, "b31_order": {"ss": 0.1, "z": 1.0}})          # v2 clips (Frame.io notes): windows from build/scan_v2*.jpg
SHOE = ("h3_feet", "h3_rivals", "b07_navy", "b09_pink", "b29_heel", "b30_toes", "b38_tag", "b19_three", "b34_pov", "b33_front", "b32_puton")          # the caption never sits on the shoe: picture shifted up, caption in the low band
for _c in SHOE: EXTRA.setdefault(_c, {}).update({"z": 1.18, "fy": 1.0, "cap_y": 1510})
EXTRA["b30_toes"].update({"z": 1.32})
for _c in ("b01_brenda", "h1_porch", "b05_think", "b10_real", "b14_shake", "h2_wonder", "b23_foam", "b26_reveal", "b11_caught", "b13_talk", "b22_look", "b18_doc", "b27_hand", "h3_watch", "b08_notice", "b06_ots", "h2_pass", "b31_order", "b28_insole", "b24_model", "b25_narrow"): EXTRA.setdefault(_c, {}).setdefault("z", 1.0)          # heads high in frame or waist-up framing: no shift (4:5 top edge is y 285)
for _c in KIND:          # every other shot: picture up 96 px so feet and shoes clear the low caption band (side-by-side gate: caption over the subject must be no)
    if _c not in SHOE and "z" not in EXTRA.get(_c, {}): EXTRA.setdefault(_c, {}).update({"z": 1.1, "fy": 1.0})          # clean windows from the clip scan (edit/takes.md)
SPLIT = {"b26_reveal": ("Stretch Cushion", 3.3, {}), "b27_hand": ("suggests to", 2.3, {"z": 1.0})}          # Kling cut to a closer framing at ~3.0 s: the two halves are two angles of the line, never used across the jump
TAG = {"b01_brenda": {"x": 760, "y": 560, "t0": 0.35}}          # the hand-lettered name tag (reference: FRANK, 10.5-12.8 s)
def _plan():
    H, PL, prev_set = {}, {}, None
    for st, sid, line in [(x[0], x[1], x[2]) for x in _sc.S]:
        sec, _, words = line.partition(" "); ex = dict(EXTRA.get(sid, {})); ss = ex.pop("ss", 0.3)
        tgt = H if sec.startswith("H") else PL; first = sec not in tgt
        if prev_set is not None and st != prev_set and not (first and sec.startswith("H")): ex.setdefault("xf", 5)   # a change of place is a short soft dissolve, never a bare hard cut (COM485 round 1)
        tgt.setdefault(sec, []).append((None if first else " ".join(words.split()[:2]), sid, ss, ex)); prev_set = st
        if sid in SPLIT: ph2, ss2, ex2 = SPLIT[sid]; tgt[sec].append((ph2, sid, ss2, {**dict(ex2), "end": 99}))     # a second window of the same clip as its own angle (the clip cuts to a new framing mid-way)
    return H, PL
HOOKS, PLAN = _plan()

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
            if clip in TAG:
                import text376 as T
                s["stickers"] = [{"img": T.nametag467(), **TAG[clip]}]
            out.append(s)
    total = last + 1.4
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
    return [(0, -99), (total, -99)]

def sfx(words, total): return []

if __name__ == "__main__":
    import statistics as st, sys
    for h in sys.argv[1:] or ["H1", "H2", "H3"]:
        sh = shots(h); d = [s["_d"] for s in sh[:-1]]
        print(h, len(sh), "shots; median", st.median(d), "<1s", sum(x < 1 for x in d), ">4s", [(s["sec"], s["_clip"], s["_d"]) for s in sh[:-1] if s["_d"] > 4], "first cuts", [round(s["_t"], 2) for s in sh[1:5]])
        print("  slowed:", [(s["sec"], s["_clip"], s["fx"]["speed"]) for s in sh if "speed" in s["fx"]]); print("  short:", [(s["sec"], s["_clip"], s["_d"]) for s in sh if s["_d"] < 0.8])
        print("  long:", [(s["sec"], s["_clip"], s["_d"]) for s in sh if s["_d"] > 2.6])
    use = set(c for h in HOOKS for sec in plan(h).values() for _, c, _, _ in sec); print("unused:", [c for c in KIND if c not in use])
