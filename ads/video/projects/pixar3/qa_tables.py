"""QA tables for StefanBrain: per ad, every shot of H1 + the other hooks' openers: time, dur, VO words, on-screen, super."""
import json, sys, importlib, os
from pathlib import Path
R = Path(__file__).resolve().parent
J = {j["id"]: j["prompt"].split(" Pixar-style 3D animation")[0] for j in json.load(open(R / "gen/jobs_vid.json"))}
K = {j["id"]: j["prompt"].split("No text, no letters, no logos, no watermarks anywhere. ")[-1] for j in json.load(open(R / "gen/jobs_kf.json"))}
out = []
for code in ("471", "472", "473"):
    E = R.parent / f"com{code}" / "edit"; os.chdir(E); sys.path.insert(0, str(E))
    for m in ("engine4", "edl4", f"edl{code}"): sys.modules.pop(m, None)
    eng = importlib.import_module("engine4"); edl4 = importlib.import_module("edl4"); ed = importlib.import_module(f"edl{code}")
    out.append(f"\n## COM{code}\nHook cards: " + json.dumps(ed.HOOK_TEXT) + "\nEnd card: " + json.dumps(ed.END_CARD))
    for hook in ("H1", "H2", "H3"):
        audio, words, off, total = eng.timeline_audio(hook)
        shots = eng.build([dict(x) for x in edl4.HOOKS[hook] + edl4.BODY], words, total)
        heads = {}
        for sec, a, b, lines in edl4.SECTIONS: heads[(sec, a)] = " / ".join(lines)
        out.append(f"\n### COM{code} {hook} ({total:.1f}s)\n| # | time | dur | VO words | on screen | super |\n|---|---|---|---|---|---|")
        for s in shots:
            if hook != "H1" and not s["sec"].startswith("H"): continue
            t1 = s["t0"] + s["n"] / 30; ws = [w["w"] for sec in [s["sec"]] for w in words[sec] if s["t0"] - 0.05 <= w["s"] < t1 - 0.05]
            src = s["src"]
            if src.startswith("gen/"):
                g = src[4:].replace(".mp4", "").replace("_still", "")
                d = ("STILL: " + K.get(g, g)) if "_still" in src else ("ANIM from " + f"{s.get('ss', 0):.1f}s: " + J.get(g, g))
            else: d = "REAL library footage: " + Path(src).name
            card = " [HOOK CARD on screen]" if s.get("hook") and s["sec"].startswith("H") else (" [END CARD]" if s.get("hook") else "")
            out.append(f"| {s['i']} | {s['t0']:.1f} | {s['n']/30:.1f} | {' '.join(ws)} | {d[:230]}{card} | {heads.get((s['sec'], s['w']), '')} |")
        if hook == "H1": out.append("(H2/H3 below list only their hook shots; the body after the hook is identical to H1.)")
open(R / "qa_tables.md", "w").write("\n".join(out)); print("ok", len(out))
