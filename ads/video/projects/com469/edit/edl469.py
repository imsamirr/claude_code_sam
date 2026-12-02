"""COM469 v1 "I lived in France for 2 years" (Pixar-style, like its reference Atria m1166990789313159). Copy: StefanBrain (sb_script_v2.md).
Scene direction: Claude (scenes469.py). 100 % generated footage in one French-town world, a literal scene for every line, one transition
style (clean cut), no hook headline (the reference has none: subtitle only), no top text, the offer on the end card only.
Each tuple: (first VO words of the shot, clip id in gen2/, in-point in the clip, extra). Clip lengths: v = 8 s (two staged beats), w = 5 s, s = still."""
import json, os, re
from pathlib import Path
from scenes469 import CLIPS
E = Path(__file__).resolve().parent; P = E.parent
MUSIC_DB, SUPER_MAX, DISSOLVE = -15.0, 3.0, 0
MIN_GAP, CAP_Y = 1.55, 1370
LEN = {c[0]: {"v": 8.0, "w": 5.0, "s": 8.0}[c[1]] for c in CLIPS}
LEN.update({i: 8.0 for i in json.load(open(P / "gen2" / "veo_fallback.json"))})   # close-ups that failed on Wan ("Internal Error") were made on Veo Lite: 8 s clips
norm = lambda x: re.sub(r"[^a-z0-9']", "", x.lower())
WORDS = {}
for take in ("H1", "H2", "H3", "bodyA", "bodyB"):
    for sec, ws in json.load(open(E / "vo3" / f"{take}_final.json"))["sections"].items(): WORDS[sec] = ws

HOOKS = {
 "H1": [("I lived in", "h1a", 0.0, {}), ("When I came", "h1c", 0.4, {}), ("my daughter asked", "h1b", 1.0, {})],
 "H2": [("When I moved", "h2a", 0.0, {}), ("I brought my", "h3a", 4.4, {}), ("What I didn't", "h2c", 0.3, {}), ("on European cobblestones.", "h2a", 4.6, {"keep": True})],
 "H3": [("If you're planning", "h3a", 0.0, {}), ("Most women pack", "h3a", 4.2, {}), ("but on hard", "h2a", 4.6, {}), ("that soft foam", "h2c", 0.3, {})],
}
BODY = {
 "P1": [("I moved to", "p1a", 0.0, {}), ("at 62 for", "p1a", 4.3, {}), ("Within the first", "p1b", 0.0, {}), ("that honestly made", "p1b", 4.3, {}),
        ("Every woman at", "p1c", 0.0, {}), ("every grandmother walking", "p1d", 0.0, {}), ("moved like they", "p1d", 4.4, {}), ("I'm not exaggerating.", "p1c", 4.6, {}),
        ("My friend Sylvie", "p1e1", 0.3, {}), ("She climbs cobblestone", "p1e", 3.9, {}), ("Meanwhile, I'd been", "p1f", 0.0, {}), ("limping by two", "p1f", 4.6, {}),
        ("because my heels", "p1g", 0.2, {})],
 "P2": [("I told myself", "p2a", 0.0, {}), ("We always say", "p2a", 4.5, {}), ("But after a", "p2b", 0.0, {}), ("One pair of", "p2b2", 0.0, {}),
        ("Meanwhile, I'd gone", "p2c", 0.0, {}), ("cushioned Hokas that", "p2d", 0.2, {}), ("then went completely", "p2e", 0.2, {}),
        ("$400 custom orthotics", "p2f", 0.0, {}), ("walking on hard", "p2f", 4.4, {}), ("physical therapy three", "p2g", 0.2, {}), ("And every morning,", "p2h", 0.0, {})],
 "P3": [("One afternoon at", "p3a", 0.0, {}), ("'Sylvie, you're 68.", "p3a", 4.4, {}), ("You're on your", "p3b", 0.0, {"crop": (0.06, 0.0, 0.88, 0.88)}), ("What's your secret?", "p3b", 4.2, {"crop": (0.06, 0.0, 0.88, 0.88)}),
        ("and my feet", "p3c", 0.3, {"keep": True}), ("She laughed and", "p3d", 0.0, {}), ("'American women buy", "p3e", 0.0, {}), ("but you forget", "p3d", 4.3, {}),
        ("She looked right", "p3f", 0.0, {}), ("'You don't have", "p3f", 4.2, {})],
 "P4": [("She explained that", "p4a", 0.1, {}), ("and narrow toe", "p4b", 0.0, {}), ("It feels heavenly", "p3e", 5.7, {}), ("but after two", "p4c", 0.2, {}),
        ("Your arch loses", "p4d", 0.2, {}), ("and your toes", "p4e", 0.0, {}), ("Then Sylvie pulled", "p4f", 0.0, {}), ("the Ortho Stretch", "p4g", 0.0, {}),
        ("Instead of squishy", "p4h", 0.1, {}), ("that holds its", "p4i", 0.0, {}), ("The front has", "p4j", 0.1, {}), ("and the slip-resistant", "p4l2", 0.2, {})],
 "P5": [("I ordered a", "p5a", 0.2, {}), ("I started wearing", "p5b", 0.2, {}), ("After two weeks,", "p5c", 0.0, {}), ("not sore, not", "p5c", 4.4, {}),
        ("afternoon walking the", "p5d", 0.3, {}), ("After a month,", "p5e", 0.0, {}), ("'You walk differently.", "p5e", 4.3, {})],
 "P6": [("I didn't realize", "p6a", 0.0, {}), ("for my grandson's", "p6a", 4.4, {"keep": True}), ("I walked into", "p6b", 0.0, {}), ("'Mom, what did", "p6b", 4.2, {}),
        ("My sister pulled", "p6c", 0.0, {}), ("'Seriously, what's your", "p6c", 4.2, {}), ("All I did", "p6d", 0.0, {}), ("with big cushion", "p6d", 4.3, {})],
 "P7": [("Over 500,000 women", "p7a", 0.0, {}), ("They're podiatrist-recommended,", "p7b", 0.0, {}), ("built for feet", "p7b", 4.2, {}), ("and they're HSA", "p7c", 0.2, {}),
        ("so you can", "p7d", 0.0, {})],
 "P8": [("Right now, Comfort", "p8a", 0.0, {}), ("60% off sitewide", "p8a", 4.4, {}), ("through the link", "p8b", 0.2, {}), ("they come with", "p8c", 0.0, {}),
        ("If they don't", "p8c", 4.3, {}), ("Tap the link", "p8e", 0.2, {}), ("before the Holiday", "p8d", 0.0, {"keep": True})],
}
END_CARD = (("HOLIDAY SALE", "60% OFF + FREE SHIPPING"), ("30-DAY MONEY-BACK GUARANTEE", "TAP BELOW 👇"))   # StefanBrain's end card, verbatim

def link():
    (P / "gen").mkdir(exist_ok=True)
    for f in (P / "gen2").glob("V_*.mp4"):
        d = P / "gen" / f.name
        if not d.exists(): os.symlink(os.path.relpath(f, d.parent), d)

def anchor(sec, phrase, cur):
    ws = WORDS[sec]; toks = [t for t in (norm(t) for t in phrase.split()) if t][:3]
    for i in range(cur, len(ws) - len(toks) + 1):
        if [norm(w["w"]) for w in ws[i:i + len(toks)]] == toks:
            n = sum(1 for k in range(i) if [norm(w["w"]) for w in ws[k:k + len(toks)]] == toks) + 1
            return i, (" ".join(w["w"] for w in ws[i:i + len(toks)]) + (f"#{n}" if n > 1 else ""))
    raise KeyError(f"{sec}: {phrase!r} after word {cur}")

def build_shots(hook):
    link(); out = []
    for sec, lst in [(hook, HOOKS[hook])] + list(BODY.items()):
        cur, ss_ = 0, []
        for ph, clip, ss, ex in lst:
            i, w = anchor(sec, ph, cur); cur = i + 1
            s = {"sec": sec, "w": 0 if i == 0 else w, "src": f"gen/V_{clip}.mp4", "clip": clip, "ss": ss, "cap_y": CAP_Y, "_t": WORDS[sec][i]["s"],
                 "fx": {"zoom": ex.get("zoom", (1.0, 1.035)), **{k: v for k, v in ex.items() if k in ("fx", "fy", "crop", "speed")}}}
            if ex.get("keep"): s["keep"] = True
            ss_.append(s)
        end = WORDS[sec][-1]["e"] + (0.9 if sec.startswith("H") else 0.5); kept = []
        for s in ss_:
            if kept and s["_t"] - kept[-1]["_t"] < MIN_GAP and not s.get("keep"): continue
            kept.append(s)
        for k, s in enumerate(kept):
            d = (kept[k + 1]["_t"] if k + 1 < len(kept) else end) - s["_t"] + 0.15; L = LEN[s["clip"]] - 0.25
            if "speed" not in s["fx"] and s["ss"] + d > L:              # the whole shot stays inside its clip: pull the in-point back, then slow the clip a little
                beat = 0.0 if s["ss"] < 3.0 or L < 6 else 4.0           # never pull a B-beat shot back into the A beat
                s["ss"] = round(max(beat, L - d), 2)
                if s["ss"] + d > L: s["fx"]["speed"] = round(max(0.6, (L - s["ss"]) / d), 3)
            s["_d"] = round(d, 2); s["sb"] = f"{sec}_{k + 1:02d}_{s['clip']}"; out.append(s)
    out[-1].update(hook=END_CARD, hook_y=430, nocap=True, stickers=[{"img": "ARROW", "x": 540, "y": 1540, "t0": 0.4, "sc": 1.0}])   # offer card in the top third, product below
    return out
sections = lambda: []

if __name__ == "__main__":
    import collections
    for h in ("H1", "H2", "H3"):
        sh = build_shots(h); c = collections.Counter((s["clip"], s["ss"] >= 3.0) for s in sh)
        ds = sorted(s["_d"] for s in sh)
        print(h, len(sh), "shots | median", ds[len(ds) // 2], "| shortest", ds[0], "| longest", ds[-1], "| same beat twice:", [k for k, v in c.items() if v > 1],
              "| slowed:", [(s["clip"], s["fx"]["speed"]) for s in sh if s["fx"].get("speed")])
    if "-v" in os.sys.argv:
        for s in build_shots("H1"): print(s["sec"], s["clip"], s["ss"], s["_d"], s["w"], s["fx"].get("speed", ""))
