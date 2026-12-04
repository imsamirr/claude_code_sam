"""COM471 v3 shot list: one animated clip per shot, straight from edit/scenes471v3.py (section, anchor words, clip). Hard cuts on the word, inside the phrase.
OV[shot id] = per-shot settings found by watching each clip: ss (in-point), end (last clean second of the clip), cap_y (caption moved off the subject), flash, dt.
Hooks: H1 = h1a-d; H2 = h2a, h2b, then the sting (h1b, h1c, h1d); H3 = h3a-c, then the memory of David leaving (h1d, white flash). One shared body."""
import importlib.util, json, os, re
from pathlib import Path
import numpy as np
E = Path(__file__).resolve().parent; P = E.parent
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
_sp = importlib.util.spec_from_file_location("scenes471v3", E / "scenes471v3.py"); SC = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(SC)
MUSIC_DB, SUPER_MAX = -15.0, 3.2
GEN = "gen3"; F = 0.85
HOOKPLAN = {
 "H1": [(None, "h1a"), ("David said", "h1b"), ("wait at", "h1c"), ("send you", "h1d")],
 "H2": [(None, "h2a"), ("listen", "h2b"), ("says,", "h1b"), ("wait at", "h1c"), ("send you", "h1d")],
 "H3": [(None, "h3a"), ("crying", "h3b"), ("scrolling", "h3c"), ("after telling", "h1d")],
}
OV = {"p7c": {"flash": F}, "p5c": {"dt": 0.3}, "p5g": {"dt": -0.1}}                      # the one special transition: the jump in time ("Four months later")
OVH = {"H3": {"h1d": {"flash": F}}}              # hook 3 cuts back to the Colosseum memory
OVF = E / "ov471v3.json"
if OVF.exists():
    for k, v in json.load(open(OVF)).items(): OV.setdefault(k, {}).update(v)
END_CARD = ("Holiday Sale: 60% Off Sitewide", "Free Shipping + 30-Day Guarantee")     # StefanBrain's end card (pixar3/v2/PIXAR_V2_COPY.md), as written

def link():
    (P / "gen").mkdir(exist_ok=True)
    for f in (P / GEN).glob("V_*.mp4"):
        d = P / "gen" / f.name
        if not d.exists(): os.symlink(os.path.relpath(f, d.parent), d)

def shots(hook="H1"):
    import text376 as T
    link(); W = json.load(open(P / "tl" / f"{hook}_words.json")); out = []
    last = max(w["e"] for ws in W.values() for w in ws); total = last + 3.6
    rows = [(hook, a, c) for a, c in HOOKPLAN[hook]] + [(s[0], s[1], s[2]) for s in SC.S if s[0].startswith("P")]
    cur = {}
    for sec, anchor, sid in rows:
        ws = W[sec]; ex = {**OV.get(sid, {}), **OVH.get(hook, {}).get(sid, {})}; i = 0
        if anchor:
            toks = [norm(t) for t in anchor.split()]
            i = next(q for q in range(cur.get(sec, 0), len(ws)) if [norm(w["w"]) for w in ws[q:q + len(toks)]] == toks)
        cur[sec] = i + 1
        s = {"sec": sec, "w": i if not anchor else " ".join(w["w"] for w in ws[i:i + len(anchor.split())]), "src": f"gen/V_{sid}.mp4", "ss": ex.get("ss", 0.3), "_t": ws[i]["s"] + ex.get("dt", 0), "keep": True, "_clip": sid, "dt": ex.get("dt", 0),
             "fx": {"zoom": (1.0, 1.0), **{q: v for q, v in ex.items() if q in ("flash", "fy", "fx", "z", "zc")}}, "_len": ex.get("end", 7.8)}
        if "z" in ex: s["fx"]["zoom"] = (ex["z"], ex["z"])
        if ex.get("cap_y"): s["cap_y"] = ex["cap_y"]
        st = []
        if sid in ("p6g", "p9g"): st.append({"img": T.badge471(), "x": ex.get("bx", 800), "y": ex.get("by", 760), "fade": s["_t"] + 0.25})
        if sid in ("p9f", "p9g", "p9h"): st.append({"img": T.offer471(*END_CARD), "x": 540, "y": 420, "fade": next(w["s"] for w in W["P9"] if norm(w["w"]) == "sixty") + 0.05})
        if sid == "p9h": st.append({"img": "ARROW", "x": 540, "y": 1600, "t0": 0.0, "sc": 1.0})
        if st: s["stickers"] = st
        out.append(s)
    for a, b in zip(out, out[1:] + [None]):
        d = (b["_t"] if b else total) - a["_t"] + 0.1; avail = a["_len"] - a["ss"]
        if d > avail: a["fx"]["speed"] = round(max(0.5, avail / d), 3)
        a["_d"] = round(d - 0.1, 2)
    return out

def sections(): return []

def music_env(words, total):
    """the music rides the story: present in the hook, down under the low point, lower under Ruth's product talk, up for Florence, up again for the close"""
    t = lambda sec, i=0: words[sec][i]["s"]; last = max(w["e"] for ws in words.values() for w in ws)
    return [(0, -14), (t("P3") - 0.3, -14), (t("P4"), -19), (t("P5") - 0.3, -19), (t("P5") + 0.5, -21), (t("P6") - 0.3, -21), (t("P6") + 0.5, -18), (t("P7") - 0.3, -17), (t("P7") + 2.0, -13),
            (t("P9") - 0.3, -13), (t("P9") + 0.5, -16), (last, -14), (last + 0.6, -6), (total, -6)]

def sfx(words, total): return []

if __name__ == "__main__":
    import statistics as st, sys
    for h in sys.argv[1:] or ["H1", "H2", "H3"]:
        sh = shots(h); d = [s["_d"] for s in sh[:-1]]
        print(h, len(sh), "shots; total", round(sh[-1]["_t"] + sh[-1]["_d"], 1), "median", round(st.median(d), 2), "<0.8s", [(s["_clip"], s["_d"]) for s in sh if s["_d"] < 0.8], ">4s", [(s["_clip"], s["_d"]) for s in sh if s["_d"] > 4.0], "first cuts", [round(s["_t"], 2) for s in sh[1:5]])
        print("  slowed:", [(s["_clip"], s["fx"]["speed"], s["_d"]) for s in sh if "speed" in s["fx"]])
        if h == "H1": print("  ", [(s["_clip"], round(s["_t"], 1), s["_d"]) for s in sh])
