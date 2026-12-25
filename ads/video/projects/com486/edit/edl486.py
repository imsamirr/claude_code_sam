"""COM486 shot list: one shot per row of scenes486.S, cut on the first words of its line (edit/vo_script.json = StefanBrain's script). Three hooks share the body.
Lip-synced Archie clips (kind "sync") start 0.08 s before their first word, exactly where their audio was cut (gen/sync_plan.json), and are never slowed.
Hard cuts inside a place (as the reference); a 5-frame soft dissolve where the place changes (cartoon-ads gate 7). No end card (the reference has none): Archie carries the CTA with the lower third."""
import importlib.util, json, re, subprocess
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
_sp = importlib.util.spec_from_file_location("scenes486", E / "scenes486.py"); _sc = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_sc)
KIND = {s[1]: ("sync" if s[6] == "a" else "veo") for s in _sc.S}
MUSIC_DB, SUPER_MAX = -19.0, 3.2          # reference: a light music bed under the mascot's voice
SET = {x[1]: x[0] for x in _sc.S}; LINE = {x[1]: x[2] for x in _sc.S}
# clean windows per clip (edit/takes.md) and reframing so the caption (y 1500) never sits on the shoe or the thing the line names
EXTRA = {"b01_hop": {"ss": 0.5}, "b03_arch": {"ss": 1.2, "end": 4.8}, "b04_knit": {"ss": 0.8}, "b07_shelf": {"ss": 0.2}, "b08_gift": {"ss": 0.3, "end": 4.2, "z": 1.12, "fy": 0.0, "cap_y": 600},
         "c01_sit": {"ss": 0.3, "end": 6.2}, "d02_pair": {"ss": 0.3}, "d04_sixty": {"z": 1.42, "fx": 1.0, "fy": 0.25}, "e01_board": {"ss": 0.2, "end": 6.8}, "e02_nurse": {"ss": 1.3, "end": 4.6, "z": 1.3, "fy": 0.12},
         "e03_floor": {"ss": 0.3}, "f01_tired": {"ss": 2.4}, "f02_feet": {"ss": 0.1, "end": 3.8}, "g02_foam": {"ss": 0.3, "end": 5.5}, "g03_firm": {"ss": 0.2, "end": 4.4}, "g04_tall": {"ss": 0.3, "end": 4.6},
         "h02_compare": {"ss": 1.5, "end": 5.2}, "h03_evening": {"ss": 0.2, "end": 5.2}, "h04_caf": {"ss": 0.0, "end": 1.75}, "h05_aisle": {"ss": 3.9}, "h06_kitchen": {"ss": 2.2, "end": 4.8},
         "i01_tread": {"ss": 0.1, "end": 2.3}, "i02_wet": {"ss": 1.0}, "j01_walk": {"ss": 0.3, "end": 5.0}, "j02_travel": {"ss": 0.2, "end": 2.3, "dt": -0.45}, "j03_heels": {"ss": 4.4}, "j04_free": {"ss": 2.0},
         "l02_month": {"ss": 0.3, "end": 3.95},
         "b02_toebox": {"ss": 0.3}, "c02_swell": {"ss": 0.2}, "c04_kick": {"ss": 0.2, "end": 5.9}, "i03_laces": {"ss": 0.1, "end": 2.8}, "i04_pull": {"ss": 0.1, "end": 2.5}, "h01_toes": {"ss": 0.5},          # re-rolled clips (edit/takes.md)
         # Kling's lip-sync model burned a line of garbled subtitle text into two clips at about 78 % of the height: both are cropped above it (checked by OCR on the master)
         "h1_care": {"z": 1.36, "fy": 0.0}, "k02_live": {"z": 1.15, "fy": 0.6},
         "f03_archie": {"ss": 4.4, "end": 6.35, "dt": 0.75}, "h1_read": {"zoom": (1.0, 1.14), "zc": (300, 1050)}, "h3_lean": {"z": 1.22, "fx": 0.42, "fy": 0.55}, "k01_gifts": {"z": 1.25, "fy": 1.0}}
# the caption never sits on the shoe or the thing the line names: reframe the picture or move the caption (preview sheets build/shots_H1_*.jpg)
for _c, _e in {"b02_toebox": {"z": 1.2, "fy": 1.0}, "b03_arch": {"z": 1.2, "fy": 1.0}, "c02_swell": {"cap_y": 560}, "c04_kick": {"z": 1.2, "fy": 1.0}, "h01_toes": {"z": 1.15, "fy": 1.0, "cap_y": 1540},
               "h02_compare": {"cap_y": 560}, "h03_evening": {"z": 1.15, "fy": 1.0}, "i01_tread": {"z": 1.2, "fy": 1.0, "cap_y": 1550}, "i03_laces": {"cap_y": 560}, "i04_pull": {"cap_y": 1160},
               "i02_wet": {"cap_y": 1290}, "l02_month": {"cap_y": 1290}, "j01_walk": {"cap_y": 1290}, "j02_travel": {"cap_y": 1290}, "h06_kitchen": {"cap_y": 1290}}.items(): EXTRA.setdefault(_c, {}).update(_e)
STICK = {"b06_sale": ("burst", "holiday", {"x": 540, "y": 465}), "k02_live": ("badge", "60%", {"x": 540, "y": 440})}
SPLIT = {"c02_swell": ("Tight shoes squeeze", {"z": 1.3, "fy": 0.85, "cap_y": 560}), "b06_sale": ("60% off sitewide.", {"z": 1.28, "fy": 0.3}), "d03_colors": ("one for walks", {"z": 1.3, "fy": 0.22}), "k01_gifts": ("for your mom,", {"z": 1.55, "fy": 0.75}),
         "k02_live": ("60% off sitewide", {"z": 1.38, "fy": 0.55}), "l04_tap": ("before the holiday", {"z": 1.3, "fy": 0.15}),
         "i04_pull": ("heel tab without", {"z": 1.7, "fy": 0.18, "ss2": 5.0})}          # i04: a later, clean window of the clip at a closer framing (her sock toe shows through the shoe at 2.6-3.4 s; from 4.3 s a third shoe stands on the floor, so this half is framed on her upper body with the floor out of the picture)          # the same take continues at a closer framing
DROP = ("c03_squeeze",)          # the mom's flats became pointed pumps in that clip (master scan): the line is carried by a closer framing of c02, same shoes
LOWER = ("l01_box", "l03_refund", "l04_tap")          # the closing lower third stays up on Archie's three closing shots
def _plan():
    H, PL, prev_set = {}, {}, None
    for st, sid, line in [(x[0], x[1], x[2]) for x in _sc.S if x[1] not in DROP]:
        sec, _, words = line.partition(" "); ex = dict(EXTRA.get(sid, {})); ss = ex.pop("ss", 0.0 if KIND[sid] == "sync" else 0.3)
        tgt = H if sec.startswith("H") else PL; first = sec not in tgt
        if prev_set is not None and st != prev_set and not (first and sec.startswith("H")): ex.setdefault("xf", 5)   # a change of place is a short soft dissolve, never a bare hard cut (COM485 round 1)
        if KIND[sid] == "sync": ex["dt"] = ex.get("dt", 0) - 0.04
        tgt.setdefault(sec, []).append((None if (first and sec.startswith("H")) else " ".join(words.split()[:3]), sid, ss, ex)); prev_set = st
        if sid in SPLIT: ph2, ex2 = SPLIT[sid]; tgt[sec].append((ph2, sid, None, {**{k: v for k, v in ex.items() if k == "dt"}, **ex2, "cont": True}))
    return H, PL
HOOKS, PLAN = _plan()
_DUR = {}
def clip_len(clip, kind):
    if clip not in _DUR:
        _DUR[clip] = float(subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration", "-of", "csv=p=0", str(P / "gen" / f"V_{clip}.mp4")], capture_output=True, text=True).stdout or 8) - (0.0 if kind == "sync" else 0.25)
    return _DUR[clip]
def plan(hook): return {hook: HOOKS[hook], **PLAN}
def shots(hook="H1"):
    import gfx486 as G
    W = json.load(open(P / "tl" / f"{hook}_words.json")); out = []; PL = plan(hook)
    last = max(w["e"] for ws in W.values() for w in ws); low_t = None
    for sec, ws in W.items():
        cur = 0
        for ph, clip, ss, ex in PL[sec]:
            i = 0
            if ph:
                toks = [norm(t) for t in ph.split()]
                i = next(k for k in range(cur, len(ws)) if [norm(w["w"]) for w in ws[k:k + len(toks)]] == toks)
            cur = i + 1; kind = KIND[clip]
            fx = {"zoom": ex.get("zoom", (1.0, 1.0)), **{k: v for k, v in ex.items() if k in ("zc", "fy", "fx", "crop", "z")}}
            s = {"sec": sec, "w": i, "src": f"gen/V_{clip}.mp4", "ss": ss, "_t": (ws[i]["s"] + ex.get("dt", 0)) if (ph or out) else 0.0, "_k": kind, "keep": True, "fx": fx, "_clip": clip, "dt": ex.get("dt", 0)}
            if ex.get("cont"): p = out[-1]; s["ss"] = ex.get("ss2", round(p["ss"] + s["_t"] - p["_t"], 3)); s["_cont"] = True
            s["_len"] = min(clip_len(clip, kind), ex.get("end", 99))
            if ex.get("cap_y"): s["cap_y"] = ex["cap_y"]
            if ex.get("xf"): s["xf"] = ex["xf"]
            if clip in STICK:
                name, word, pos = STICK[clip]; k = next((j for j in range(i, len(ws)) if norm(ws[j]["w"]).startswith(norm(word))), i)
                s["stickers"] = [{"img": getattr(G, name)(), "fade": 0.01, **pos}] if ex.get("cont") else [{"img": getattr(G, name)(), "t0": max(0.0, ws[k]["s"] - s["_t"] - 0.1), **pos}]
            if clip in LOWER:
                if low_t is None: low_t = ws[next(j for j in range(i, len(ws)) if norm(ws[j]["w"]).startswith("30day"))]["s"] - 0.1
                s["stickers"] = [{"img": G.lower(), "x": 540, "y": 1285, "fade": low_t}]
            out.append(s)
    total = last + 0.7
    for a, b in zip(out, out[1:] + [None]):
        d = (b["_t"] if b else total) - a["_t"]; avail = a["_len"] - a["ss"]
        if a["_k"] == "sync":
            if d > avail + 0.02: a["fx"]["speed"] = round(avail / d, 3); assert a["fx"]["speed"] > 0.96, (a["_clip"], d, avail)      # only the two style-test clips (made without the tail) can be a frame short
        elif d + 0.1 > avail: a["fx"]["speed"] = round(max(0.75, avail / (d + 0.1)), 3)
        a["_d"] = round(d, 2)
    return out
def sections(): return []
def music_env(words, total): return [(0, MUSIC_DB), (total, MUSIC_DB)]
def sfx(words, total): return []
if __name__ == "__main__":
    import statistics as st, sys
    for h in sys.argv[1:] or ["H1", "H2", "H3"]:
        sh = shots(h); d = [s["_d"] for s in sh]
        print(h, len(sh), "shots; median", st.median(d), "<1.2s", [(s["_clip"], s["_d"]) for s in sh if s["_d"] < 1.2], ">5s", [(s["_clip"], s["_d"]) for s in sh if s["_d"] > 5])
        print("  slowed:", [(s["_clip"], s["fx"]["speed"]) for s in sh if "speed" in s["fx"]])
