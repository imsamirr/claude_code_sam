"""COM469 v3 "I lived in France for 2 years" (Pixar-style, like its reference Atria m1166990789313159). Copy: StefanBrain (sb_script_v2.md).
Scene direction: Claude (scenes469.py). 100 % generated footage in one French-town world, a literal scene for every line, one transition
style (clean cut), no hook headline (the reference has none: subtitle only), no top text, the offer on the end card only.
v2 (review of 2026-12-02): captions in the reference's style (capref.py: one clause per caption, inside its own shot), glitch clips
regenerated (h1c2, p2a2)
v3 (14 review notes of 2026-12-03, edit/remarks_v3.md): one caption style (no hook box), real Hoka Bondi / Brooks Adrenaline designs with logo,
the same Hoka new then worn flat, Eiffel hook for H3, insole-led animation, 4:5 safe framing, toes wiggling, no still images,, animated insole scene (p4m) and a level cutaway (p4i2), in-points moved off clip tails.
Each tuple: (first VO words of the shot, clip id in gen2/, in-point in the clip, extra). Clip lengths: v = 8 s (two staged beats), w = 5 s, s = still."""
import json, os, re
from pathlib import Path
from scenes469 import CLIPS
E = Path(__file__).resolve().parent; P = E.parent
MUSIC_DB, SUPER_MAX, DISSOLVE = -18.0, 3.0, 0      # reference: the bed sits about 18 dB under the voice (level in the pauses against the voice level)
MIN_GAP, CAP_Y = 1.55, 1370
LEN = {c[0]: {"v": 8.0, "w": 5.0, "s": 8.0}[c[1]] for c in CLIPS}
LEN.update({i: 8.0 for i in json.load(open(P / "gen2" / "veo_fallback.json"))})
LEN.update({c[0]: 8.0 for c in CLIPS if c[1] == "w" and c[0] in ("",)})   # close-ups that failed on Wan ("Internal Error") were made on Veo Lite: 8 s clips
UP = (0.13, 0.26, 0.74, 0.74)      # caption-safe framing for close-ups: the subject moves above the caption band (user: the text must not block the scene)
DN = (0.13, 0.0, 0.74, 0.74)       # ... or below it
LEN["hk3x"] = 8.0                  # second half of the hk3 clip (the Hoka sole gone flat), a file copy so the two halves are not joined into one take
LOW, HIGH = 1420, 800              # caption heights for shots where the usual one would sit on a face or the subject; both inside the 4:5 safe area (y 285-1635)
norm = lambda x: re.sub(r"[^a-z0-9']", "", x.lower())
WORDS = {}
for take in ("H1", "H2", "H3", "bodyA", "bodyB"):
    for sec, ws in json.load(open(E / "vo3" / f"{take}_final.json"))["sections"].items(): WORDS[sec] = ws

HOOKS = {
 "H1": [("I lived in", "h1a", 0.0, {}), ("When I came", "h1c3", 0.4, {}), ("my daughter asked", "h1b", 1.0, {})],
 "H2": [("When I moved", "h2a", 0.0, {}), ("I brought my", "hk4", 0.0, {"end": 3.8, "cy": LOW}), ("What I didn't", "h2c", 0.3, {"crop": DN}), ("on European cobblestones.", "h2a", 4.6, {"keep": True})],
 "H3": [("If you're planning", "h3e", 0.0, {"cy": LOW}), ("Most women pack", "h3a", 4.2, {}), ("but on hard", "h2a", 4.6, {}), ("that soft foam", "h2c", 0.3, {"crop": DN})],
}
BODY = {
 "P1": [("I moved to", "p1a", 0.0, {}), ("at 62 for", "p1a", 3.6, {}), ("Within the first", "p1b", 0.0, {}), ("that honestly made", "p1b", 4.3, {}),
        ("Every woman at", "p1c", 0.0, {}), ("every grandmother walking", "p1d", 0.0, {}), ("moved like they", "p1d", 4.4, {}), ("I'm not exaggerating.", "p1c", 4.6, {}),
        ("My friend Sylvie", "p1e1", 0.3, {}), ("She climbs cobblestone", "p1e", 3.9, {}), ("Meanwhile, I'd been", "p1f", 0.0, {}), ("limping by two", "p1f", 4.6, {}),
        ("because my heels", "p1g", 0.2, {})],
 "P2": [("I told myself", "p2a2", 0.0, {}), ("We always say", "p2a2", 4.5, {}), ("But after a", "p2b", 0.0, {}), ("One pair of", "p2b4", 0.0, {"end": 3.2}),
        ("Meanwhile, I'd gone", "p2c2", 0.3, {}), ("cushioned Hokas that", "hk1", 0.2, {"end": 4.2, "cy": LOW}), ("then went completely", "hk2", 0.0, {"end": 3.7, "cy": LOW}),
        ("$400 custom orthotics", "p2f", 0.0, {"end": 3.8}), ("walking on hard", "p2f", 3.9, {}), ("physical therapy three", "p2g", 0.2, {}), ("And every morning,", "p2h", 0.0, {})],
 "P3": [("One afternoon at", "p3a", 0.0, {}), ("'Sylvie, you're 68.", "p3a", 4.4, {}), ("You're on your", "p3b", 0.0, {"crop": (0.06, 0.0, 0.88, 0.88), "cy": LOW}), ("What's your secret?", "p3b", 3.9, {"crop": (0.06, 0.0, 0.88, 0.88), "cy": LOW}),
        ("and my feet", "p3c", 0.3, {"keep": True}), ("She laughed and", "p3d", 0.0, {}), ("'American women buy", "p3e", 0.0, {}), ("but you forget", "p3d", 4.3, {}),
        ("She looked right", "p3f2", 0.0, {}), ("'You don't have", "p3f2", 4.2, {})],
 "P4": [("She explained that", "p4a", 0.1, {"crop": UP}), ("and narrow toe", "p4b2", 0.6, {"crop": UP}), ("It feels heavenly", "p3e", 5.7, {}), ("but after two", "hk3", 0.1, {"cy": LOW, "end": 2.6}), ("that soft foam", "hk3x", 5.4, {"cy": LOW}),
        ("Your arch loses", "p4d", 0.2, {"crop": UP}), ("and your toes", "p4e2", 0.0, {"crop": (0.1, 0.0, 0.8, 0.8)}), ("Then Sylvie pulled", "p4f2", 0.0, {}), ("the Ortho Stretch", "p4g2", 0.6, {"crop": (0.1, 0.0, 0.8, 0.8), "end": 5.2}),
        ("Instead of squishy", "p4m4", 0.0, {"cy": LOW}), ("that holds its", "p4i2", 0.3, {"crop": UP, "cy": LOW}), ("The front has", "p4j2", 0.1, {"cy": LOW}), ("and the slip-resistant", "p4l2", 0.2, {"crop": UP})],
 "P5": [("I ordered a", "p5a", 0.2, {}), ("I started wearing", "p5b", 0.2, {"cy": LOW}), ("After two weeks,", "p5c", 0.0, {}), ("not sore, not", "p5c", 4.4, {}),
        ("afternoon walking the", "p5d", 0.3, {}), ("After a month,", "p5e", 0.0, {}), ("'You walk differently.", "p5e", 4.3, {})],
 "P6": [("I didn't realize", "p6a", 0.0, {}), ("for my grandson's", "p6a", 4.4, {"keep": True}), ("I walked into", "p6b", 0.0, {"end": 5.3}), ("'Mom, what did", "p6b", 4.2, {}),
        ("My sister pulled", "p6c", 0.0, {}), ("'Seriously, what's your", "p6c", 4.2, {}), ("All I did", "p6d", 0.0, {}), ("with big cushion", "p6d", 4.3, {})],
 "P7": [("Over 500,000 women", "p7a", 0.0, {}), ("They're podiatrist-recommended,", "p7b", 0.0, {}), ("built for feet", "p7b", 4.2, {}), ("and they're HSA", "p7c", 0.2, {}),
        ("so you can", "p7d2", 0.3, {"cy": HIGH})],
 "P8": [("Right now, Comfort", "p8a", 0.0, {}), ("60% off sitewide", "p8a", 4.4, {}), ("through the link", "p8b", 0.2, {"crop": UP}), ("Best of all,", "p8c2", 0.0, {}),
        ("If they don't", "p8c2", 4.3, {}), ("Tap the link", "p8e", 0.2, {}), ("before the Holiday", "p8d", 0.0, {"keep": True})],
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
                 "fx": {"zoom": ex.get("zoom", (1.0, 1.035)), **{k: v for k, v in ex.items() if k in ("fx", "fy", "crop", "speed", "rev")}}}
            if ex.get("keep"): s["keep"] = True
            if "end" in ex: s["_end"] = ex["end"]
            if "cy" in ex: s["cy"] = ex["cy"]
            ss_.append(s)
        end = WORDS[sec][-1]["e"] + (0.9 if sec.startswith("H") else 0.5); kept = []
        for s in ss_:
            if kept and s["_t"] - kept[-1]["_t"] < MIN_GAP and not s.get("keep"): continue
            kept.append(s)
        runs = []
        for s in kept:
            if runs and runs[-1][-1]["clip"] == s["clip"]: runs[-1].append(s)
            else: runs.append([s])
        for run in runs:
            for k, s in enumerate(run):
                nx = kept[kept.index(s) + 1]["_t"] if kept.index(s) + 1 < len(kept) else end
                s["_d"] = round(nx - s["_t"] + (0.15 if k == len(run) - 1 else 0.0), 2)
            L = min([LEN[run[0]["clip"]] - 0.25] + [s["_end"] for s in run if "_end" in s]); D = sum(s["_d"] for s in run)
            if len(run) == 1:
                s = run[0]
                if "speed" not in s["fx"] and s["ss"] + D > L:        # the whole shot stays inside its clip: pull the in-point back, then slow the clip a little
                    beat = 0.0 if s["ss"] < 3.0 or L < 6 else 4.0     # never pull a B-beat shot back into the A beat
                    s["ss"] = round(max(beat, L - D), 2)
                    if s["ss"] + D > L: s["fx"]["speed"] = round(max(0.55, (L - s["ss"]) / D), 3)
            else:                                                     # continuous take: each shot starts on the frame where the one before ended
                sp = min(1.0, max(0.55, L / D)); want = run[1]["ss"] - run[0]["_d"] * sp if run[1]["ss"] >= 3.0 else run[0]["ss"]   # the staged second beat starts on the second shot's words
                t = max(0.0, min(want, L - D * sp)); z0, z1 = run[0]["fx"]["zoom"]; done = 0.0
                for s in run:
                    s["ss"] = round(t, 3); t += s["_d"] * sp
                    if sp < 1.0: s["fx"]["speed"] = round(sp, 3)
                    s["fx"]["zoom"] = (round(z0 + (z1 - z0) * done / D, 4), round(z0 + (z1 - z0) * (done + s["_d"]) / D, 4)); done += s["_d"]
                    s["cont"] = True
            for k, s in enumerate(run): s["sb"] = f"{sec}_{kept.index(s) + 1:02d}_{s['clip']}"; out.append(s)
    out[-1].update(hook=END_CARD, hook_y=430, nocap=True, stickers=[{"img": "ARROW", "x": 540, "y": 1540, "t0": 0.4, "sc": 1.0}])   # offer card in the top third, product below
    return out
sections = lambda: []

if __name__ == "__main__":
    import collections
    for h in ("H1", "H2", "H3"):
        sh = build_shots(h); c = collections.Counter((s["clip"], s["ss"] >= 3.0) for s in sh if not s.get("cont"))
        ds = sorted(s["_d"] for s in sh)
        print(h, len(sh), "shots | median", ds[len(ds) // 2], "| shortest", ds[0], "| longest", ds[-1], "| same beat twice:", [k for k, v in c.items() if v > 1],
              "| slowed:", [(s["clip"], s["fx"]["speed"]) for s in sh if s["fx"].get("speed")])
    if "-v" in os.sys.argv:
        for s in build_shots("H1"): print(s["sec"], s["clip"], s["ss"], s["_d"], s["w"], s["fx"].get("speed", ""), "cont" if s.get("cont") else "")
