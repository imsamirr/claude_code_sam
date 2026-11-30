"""EDL builder for the v2 Pixar story ads (COM471-473), after the 2026-11-30 review:
100 % generated footage (project gen2/, linked into gen/), a new scene every ~3-4 s, NO top supers, NO hook card:
a small label for the first 3 s only, subtitles throughout, the offer only on the end card.
Each ad's edl47x.py gives  HOOKS = {"H1": [(anchor phrase, clip id, in-point, extra), ...]}  and  BODY = {"P1": [...], ...}."""
import json, os, re
from pathlib import Path
norm = lambda x: re.sub(r"[^a-z0-9']", "", x.lower())
MIN_GAP = 1.6

def load_words(E):
    W = {}
    for take in ("H1", "H2", "H3", "bodyA", "bodyB"):
        for sec, ws in json.load(open(E / "vo3" / f"{take}_final.json"))["sections"].items(): W[sec] = ws
    return W

def link(P):
    (P / "gen").mkdir(exist_ok=True)
    for f in (P / "gen2").glob("V_*.mp4"):
        d = P / "gen" / f.name
        if not d.exists(): os.symlink(os.path.relpath(f, d.parent), d)

def make(P, WORDS, HOOKS, BODY, LABELS, END_CARD, cap_y=1370):
    link(P)
    def anchor(sec, phrase, cur):
        ws = WORDS[sec]; toks = [t for t in (norm(t) for t in phrase.split()) if t][:3]
        for i in range(cur, len(ws) - len(toks) + 1):
            if [norm(w["w"]) for w in ws[i:i + len(toks)]] == toks:
                n = sum(1 for k in range(i) if [norm(w["w"]) for w in ws[k:k + len(toks)]] == toks) + 1
                return i, (" ".join(w["w"] for w in ws[i:i + len(toks)]) + (f"#{n}" if n > 1 else ""))
        raise KeyError(f"{sec}: {phrase!r} after word {cur}")
    def build_shots(hook):
        out = []
        for sec, lst in [(hook, HOOKS[hook])] + list(BODY.items()):
            cur, ss_ = 0, []
            for ph, clip, ss, ex in lst:
                i, w = anchor(sec, ph, cur); cur = i + 1
                s = {"sec": sec, "w": 0 if i == 0 else w, "src": f"gen/V_{clip}.mp4", "ss": ss, "cap_y": ex.get("cap_y", cap_y), "_t": WORDS[sec][i]["s"],
                     "fx": {"zoom": ex.get("zoom", (1.0, 1.035)), **{k: v for k, v in ex.items() if k in ("fx", "fy", "crop", "speed", "zc")}}}
                if ex.get("keep"): s["keep"] = True
                ss_.append(s)
            end = WORDS[sec][-1]["e"] + (0.9 if sec.startswith("H") else 0.5); kept = []
            for s in ss_:
                if kept and s["_t"] - kept[-1]["_t"] < MIN_GAP and not s.get("keep"): continue
                kept.append(s)
            if len(kept) > 1 and end - kept[-1]["_t"] < MIN_GAP and not kept[-1].get("keep"): kept.pop()
            for k, s in enumerate(kept):                      # 8 s clips: keep the whole shot inside the clip
                d = (kept[k + 1]["_t"] if k + 1 < len(kept) else end) - s["_t"] + 0.15
                if s["ss"] + d > 7.75: s["ss"] = round(max(0.0, 7.75 - d), 2)
                s["_d"] = round(d, 2); out.append(s)
        for s in out:
            if s["sec"] == hook and LABELS.get(hook): s.update(label=LABELS[hook], label_until=3.0)
        out[-1].update(hook=END_CARD, hook_y=430, nocap=True, stickers=[{"img": "ARROW", "x": 540, "y": 1540, "t0": 0.4, "sc": 1.0}])   # offer card in the top third, product visible below
        return out
    return build_shots, (lambda: [])
