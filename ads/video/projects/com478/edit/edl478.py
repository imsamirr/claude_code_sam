"""COM478 "Husband helping wife walk in Barcelona" (song ad, Pixar-style 3D). Lyric = the brief's script, sung (edit/lyrics.json).
Scene direction: Claude (scenes478.py). Pacing follows the reference (Viasox sung ad): ONE scene per sung line, cut on the first word of the line, hard-cut feel.
PLAN[line] = [(anchor words or None for the line's first word, clip id, in-point, extra)]."""
import json, os
from pathlib import Path
import re
E = Path(__file__).resolve().parent; P = E.parent
norm = lambda x: re.sub(r"[^a-z0-9']", "", x.lower())
L = json.load(open(E / "lyrics.json"))
KIND = {}
import importlib.util
_sp = importlib.util.spec_from_file_location("scenes478", E / "scenes478.py"); _sc = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_sc)
for sid, kind, *_ in _sc.S: KIND[sid] = kind
KIND = __import__("collections").defaultdict(lambda: "veo", KIND)   # every v2 shot is an animated Veo clip (no stills, user rule 2026-12-03)
LEN = {"veo": 7.7, "wan": 7.7, "still": 60.0}   # the "wan" shots were generated on Veo (8 s) after Wan failed
MUSIC_DB, SUPER_MAX = -99.0, 3.2
PLAN = {
 "H2a": [(None, "h2bench", 0.0, {})], "H2b": [(None, "h2alone2", 0.0, {})],
 "H3a": [(None, "h3wait", 0.0, {})], "H3b": [(None, "lace2", 0.0, {"end": 6.3, "cap_y": 470})],
 "L01": [(None, "prop", 0.0, {})], "L02": [(None, "kneel", 0.0, {"end": 5.3})],
 "L03": [(None, "work", 0.0, {})], "L04": [(None, "fix3", 0.0, {})],
 "L05": [(None, "gotic2", 0.0, {})], "L06": [(None, "burn3", 0.0, {"end": 6.0})],
 "L07": [(None, "rambla", 0.0, {})], "L08": [(None, "lobby2", 0.0, {})],
 "L09": [(None, "oldpair2", 0.0, {"cap_y": 470})], "L10": [(None, "insole", 0.0, {})],
 "L11": [(None, "toes", 0.0, {})], "L12": [(None, "hide", 0.0, {})],
 "L13": [(None, "mirror", 0.0, {"end": 4.8})], "L14": [(None, "watch", 0.0, {})],
 "L15": [(None, "call2", 0.0, {"end": 6.0})], "L16": [(None, "nurse", 0.0, {})],
 "L17": [(None, "foam3", 0.0, {"cap_y": 470})], "L18": [(None, "pound2", 0.0, {"cap_y": 470})],
 "L19": [(None, "arch2", 0.0, {"cap_y": 470})], "L20": [(None, "rocker", 0.0, {})],
 "L21": [(None, "parcel", 0.0, {})], "L22": [(None, "loop2", 0.0, {})],
 "L23": [(None, "toebox", 0.0, {"cap_y": 1500, "end": 5.0})], "L24": [(None, "stand", 0.0, {})],
 "L25": [(None, "walk", 0.0, {})], "L26": [(None, "stride", 0.0, {})],
 "L27": [(None, "guell", 0.0, {})], "L28": [(None, "steps2", 0.0, {})],
 "L29": [(None, "sagrada2", 0.0, {"end": 5.6})], "L30": [(None, "grip2", 0.0, {"end": 4.2})],
 "L31": [(None, "bench", 0.0, {})], "L32": [(None, "point", 0.0, {})],
 "L33": [(None, "tab", 0.0, {"end": 4.4}), ("until the day", "point", 4.6, {"zoom": (1.30, 1.34), "zc": (540, 330)})],
 "L34": [(None, "dancing", 0.0, {})],
 "L35": [(None, "almost", 0.0, {})], "L36": [(None, "dance2", 0.0, {})],
 "L37": [(None, "feet2", 0.0, {"cap_y": 470})], "L38": [(None, "guarantee", 0.0, {"cap_y": 1545})],
 "L39": [(None, "hsa", 0.0, {"cap_y": 470})],
}
LABELS = L["brief_headlines"]
FEATURES = [("L19", "1. ARCH SUPPORT"), ("L23", "2. WIDE TOE-BOX"), ("L30", "3. NON-SLIP GRIP")]
END_CARD = (("60% OFF HOLIDAY SALE", "+ FREE SHIPPING"), ("30-DAY MONEY-BACK GUARANTEE", "HSA/FSA ELIGIBLE", "COMFORTORTHOWEAR.COM"))

def link():
    (P / "gen").mkdir(exist_ok=True)
    for f in (P / "gen2").glob("V_*.mp4"):
        d = P / "gen" / f.name
        if not d.exists(): os.symlink(os.path.relpath(f, d.parent), d)

def shots(hook):
    link(); W = json.load(open(P / "song" / f"{hook}_words.json")); out = []
    last = max(w["e"] for ws in W.values() for w in ws)
    for sec, ws in W.items():
        cur = 0
        for ph, clip, ss, ex in PLAN[sec]:
            i = 0
            if ph:
                toks = [norm(t) for t in ph.split()]
                i = next(k for k in range(cur, len(ws)) if [norm(w["w"]) for w in ws[k:k + len(toks)]] == toks)
            cur = i + 1; kind = KIND[clip]
            s = {"sec": sec, "w": 0 if i == 0 else " ".join(w["w"] for w in ws[i:i + 3]), "src": f"gen/{'S' if kind == 'still' else 'V'}_{clip}.mp4", "ss": ss, "_t": ws[i]["s"], "_k": kind, "_end": ex.get("endt"), "keep": True,
                 "fx": {"zoom": ex.get("zoom", (1.0, 1.035)), **{k: v for k, v in ex.items() if k in ("zc", "fy", "fx", "crop")}}}
            s["_len"] = min(LEN[kind], ex.get("end", 99))
            if ex.get("cap_y"): s["cap_y"] = ex["cap_y"]
            if ex.get("fit"): s["_fit"] = True
            if ex.get("speed"): s["fx"]["speed"] = ex["speed"]; s["_len"] = s["_len"] / ex["speed"]
            out.append(s)
    total = last + 4.2
    for a, b in zip(out, out[1:] + [None]):
        d = (b["_t"] if b else last + 0.45) - a["_t"] + 0.2; avail = a["_len"] - a["ss"]
        if a.get("_fit"): a["fx"]["speed"] = round(7.75 / d, 3); continue      # play the whole clip inside the line (thick -> completely flat)
        if d > avail: a["fx"]["speed"] = round(max(0.6, a["fx"].get("speed", 1.0) * avail / d), 3)
        a["_d"] = round(d, 2)
    lw = W[sec]; z = lw[-1]                                   # end card: the one static frame (gift-box still), from just after the last sung word
    out.append({"sec": sec, "w": len(lw) - 1, "dt": z["e"] - z["s"] + 0.45, "src": "gen/S_gift.mp4", "ss": 0, "keep": True, "nocap": True, "fx": {"zoom": (1.0, 1.04)},
                "hook": END_CARD, "hook_y": 470, "stickers": [{"img": "ARROW", "x": 540, "y": 1600, "t0": 0.3, "sc": 1.0}], "_t": z["e"] + 0.45, "_k": "still", "_len": 60, "_d": 3.8})
    return out                                                # v2: no hook label, no top feature labels (captions only)

def sections():
    return []

if __name__ == "__main__":
    for h in ("H1", "H2", "H3"):
        sh = shots(h); print(h, len(sh), "shots; slowed:", [(s["sec"], s["src"][6:-4], s["fx"]["speed"]) for s in sh if "speed" in s["fx"]])
