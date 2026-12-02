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
LEN = {"veo": 7.7, "wan": 7.7, "still": 60.0}   # the "wan" shots were generated on Veo (8 s) after Wan failed
MUSIC_DB, SUPER_MAX = -99.0, 3.2
PLAN = {
 "H2a": [(None, "h2bench", 0.0, {})], "H2b": [(None, "h2alone", 0, {"zoom": (1.0, 1.08)})],
 "H3a": [(None, "h3down", 0.0, {})], "H3b": [(None, "lace", 0.0, {"end": 5.5})],
 "L01": [(None, "prop", 0.0, {})], "L02": [(None, "kneel", 0.0, {"end": 5.3})],
 "L03": [(None, "work", 0.0, {})], "L04": [(None, "fix", 0.0, {"end": 4.3})],
 "L05": [(None, "gotic", 0.0, {})], "L06": [(None, "burn", 0.0, {"end": 4.2})],
 "L07": [(None, "rambla", 0.0, {})], "L08": [(None, "lobby", 0.0, {})],
 "L09": [(None, "oldpair", 0, {"zoom": (1.0, 1.10)})], "L10": [(None, "press", 0.0, {"end": 1.8}), ("and brought back", "press", 3.0, {"end": 5.4, "zoom": (1.05, 1.09)})],
 "L11": [(None, "marks", 0, {"zoom": (1.0, 1.10)})], "L12": [(None, "hide", 0.0, {})],
 "L13": [(None, "mirror", 0.0, {"end": 4.8})], "L14": [(None, "watch", 0.0, {})],
 "L15": [(None, "call", 0, {"zoom": (1.0, 1.10), "zc": (600, 620)})], "L16": [(None, "nurse", 0.0, {})],
 "L17": [(None, "foam", 0.0, {})], "L18": [(None, "pound", 0.0, {})],
 "L19": [(None, "arch", 0.0, {"end": 5.6})], "L20": [(None, "rocker", 0.0, {})],
 "L21": [(None, "parcel", 0.0, {})], "L22": [(None, "loop", 0, {"zoom": (1.0, 1.10), "zc": (600, 700)})],
 "L23": [(None, "slide", 0.0, {"end": 5.2})], "L24": [(None, "stand", 0.0, {})],
 "L25": [(None, "walk", 0.0, {})], "L26": [(None, "stride", 0.0, {})],
 "L27": [(None, "guell", 0.0, {})], "L28": [(None, "steps", 0, {"zoom": (1.0, 1.09)})],
 "L29": [(None, "sagrada", 0, {"zoom": (1.10, 1.0), "zc": (540, 500)})], "L30": [(None, "grip", 0, {"zoom": (1.0, 1.10), "zc": (500, 760)})],
 "L31": [(None, "bench", 0.0, {})], "L32": [(None, "point", 0.0, {})],
 "L33": [(None, "tab", 0.0, {"end": 4.4}), ("until the day", "point", 4.6, {"zoom": (1.06, 1.10)})],
 "L34": [(None, "reial", 0, {"zoom": (1.0, 1.09)})],
 "L35": [(None, "almost", 0.0, {})], "L36": [(None, "dance", 0.0, {})],
 "L37": [(None, "feet", 0.0, {})], "L38": [(None, "colors", 0, {"zoom": (1.0, 1.08)})],
 "L39": [(None, "gift", 0, {"zoom": (1.0, 1.05), "card": True})],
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
            if ex.get("card"):
                s.update(hook=END_CARD, hook_y=470, hook_from=last + 0.35, stickers=[{"img": "ARROW", "x": 540, "y": 1600, "t0": 0.0, "sc": 1.0}])
            out.append(s)
    total = last + 4.2
    for a, b in zip(out, out[1:] + [None]):
        d = (b["_t"] if b else total) - a["_t"] + 0.2; avail = a["_len"] - a["ss"]
        if d > avail: a["fx"]["speed"] = round(max(0.6, avail / d), 3)
        a["_d"] = round(d, 2)
    hs = [s for s in out if s["_t"] < 3.0]
    for s in hs: s.update(label=LABELS[hook], label_until=3.0, label_nocap=(hook == "H1"))
    return out

def sections():
    return [(sec, 0, None, (txt,)) for sec, txt in FEATURES]

if __name__ == "__main__":
    for h in ("H1", "H2", "H3"):
        sh = shots(h); print(h, len(sh), "shots; slowed:", [(s["sec"], s["src"][6:-4], s["fx"]["speed"]) for s in sh if "speed" in s["fx"]])
