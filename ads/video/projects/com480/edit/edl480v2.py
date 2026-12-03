"""COM480 v2 shot list: one animated clip per shot, straight from edit/scenes480v2.py (line, anchor word, clip).
OV[shot id] = per-shot settings found by watching each clip: ss (in-point), end (last clean second), cap_y (caption moved off the subject), flash, bw, dt."""
import importlib.util, json, os, re
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
_sp = importlib.util.spec_from_file_location("scenes480v2", E / "scenes480v2.py"); SC = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(SC)
MUSIC_DB, SUPER_MAX = -99.0, 3.2
GEN = "gen3"
F = 0.85
OV = {
 "11a": {"flash": F}, "19a": {"flash": F}, "21a": {"bw": 1, "flash": F}, "21b": {"bw": 1}, "22a": {"flash": F}, "39a": {"flash": F}, "43a": {"flash": F}, "47a": {"flash": F}, "51a": {"flash": F}, "55a": {"flash": F},
 "59a": {"bw": 1, "flash": F}, "59b": {"bw": 1}, "60a": {"flash": F},
}
OVF = E / "ov480v2.json"
if OVF.exists():
    for k, v in json.load(open(OVF)).items(): OV.setdefault(k, {}).update(v)
END_CARD = (("CHRISTMAS SALE", "60% OFF SITEWIDE"), ("FREE SHIPPING THROUGH DEC 31",))   # words: StefanBrain (chat_713744b59333428f8e6128a98397135c); badge + card are drawn by engine (offer props)

def link():
    (P / "gen").mkdir(exist_ok=True)
    for f in (P / GEN).glob("V_*.mp4"):
        d = P / "gen" / ("W" + f.name[1:])            # gen/W_<id>.mp4 = v2 clips (v1 clips keep gen/V_*.mp4)
        if not d.exists(): os.symlink(os.path.relpath(f, d.parent), d)

def shots(hook="H1"):
    link(); W = json.load(open(P / "song" / f"{hook}_words.json")); out = []
    last = max(w["e"] for ws in W.values() for w in ws); total = last + 4.5
    for line, anchor, sid, set_, refs, k, m, see in SC.S:
        ws = W[line]; ex = OV.get(sid, {})
        i = 0 if (line == "L01" or ex.get("flash") or ex.get("on") == 0 or len(ws) < 4) else 1
        if anchor:
            toks = [norm(t) for t in anchor.split()]
            i = next(q for q in range(len(ws)) if [norm(w["w"]) for w in ws[q:q + len(toks)]] == toks)
        s = {"sec": line, "w": i if not anchor else " ".join(w["w"] for w in ws[i:i + len(anchor.split())]), "src": f"gen/W_{sid}.mp4", "ss": ex.get("ss", 0.3), "_t": ws[i]["s"], "keep": True, "_clip": sid, "dt": ex.get("dt", 0),
             "fx": {"zoom": (1.0, 1.0), **{q: v for q, v in ex.items() if q in ("bw", "flash", "fy", "fx", "z")}}, "_len": ex.get("end", 7.8)}
        if ex.get("cap_y"): s["cap_y"] = ex["cap_y"]
        if sid in ("71a", "71b", "72a"): s.update(hook=END_CARD, hook_y=470, hook_from=W["L71"][0]["s"] + 0.1, offer_props=True)
        if sid in ("71b", "72a"): s["stickers"] = [{"img": "ARROW", "x": 540, "y": 1700, "t0": 0.0, "sc": 1.0}]
        out.append(s)
    for a, b in zip(out, out[1:] + [None]):
        d = (b["_t"] if b else total) - a["_t"] + 0.1; avail = a["_len"] - a["ss"]
        if d > avail: a["fx"]["speed"] = round(max(0.5, avail / d), 3)
        a["_d"] = round(d - 0.1, 2)
    return out

def sections(): return []

if __name__ == "__main__":
    import statistics as st
    sh = shots(); d = [s["_d"] for s in sh[:-1]]
    print(len(sh), "shots; total", round(sh[-1]["_t"] + sh[-1]["_d"], 1), "median", round(st.median(d), 2), "<1s", [(s["_clip"], s["_d"]) for s in sh if s["_d"] < 1.0], ">4.5s", [(s["_clip"], s["_d"]) for s in sh if s["_d"] > 4.5], "first cuts", [round(s["_t"], 2) for s in sh[1:4]])
    print("slowed:", [(s["_clip"], s["fx"]["speed"], s["_d"]) for s in sh if "speed" in s["fx"]])
