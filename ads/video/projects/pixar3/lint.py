"""lint an ad's EDL: dropped anchors (engine merges shots < 1.2 s) and gen shots that run past their 8 s clip."""
import sys, os, importlib
from pathlib import Path
code = sys.argv[1]; E = Path(__file__).resolve().parent.parent / f"com{code}" / "edit"; os.chdir(E); sys.path.insert(0, str(E))
eng = importlib.import_module("engine4"); ed = importlib.import_module(f"edl{code}"); edl4 = importlib.import_module("edl4")
for hook in ("H1", "H2", "H3"):
    audio, words, off, total = eng.timeline_audio(hook)
    plan = ed.build_shots(hook)
    built = eng.build([dict(x) for x in edl4.HOOKS[hook] + edl4.BODY], words, total)
    keys = {(s["sec"], str(s["w"])) for s in built}
    for s in plan:
        if (hook == "H1" or s["sec"].startswith("H")) and (s["sec"], str(s["w"])) not in keys: print(hook, "DROPPED", s["sec"], s["w"], s["src"][-30:])
    for s in built:
        if hook != "H1" and not s["sec"].startswith("H"): continue
        d = s["n"] / 30
        if s["src"].startswith("gen/V") and s.get("ss", 0) + d > 7.9: print(hook, "OVERRUN", s["sec"], s["w"], s["src"], f"ss {s.get('ss',0)} + {d:.1f}s")
        if s["src"] == "gen/V_heel.mp4" and s.get("ss", 0) + d > 3.9: print(hook, "HEEL MORPH", s["sec"], s["w"], f"ss {s.get('ss',0)} + {d:.1f}s")
        if d > 3.6 and not s.get("hook"): print(hook, "LONG", s["sec"], s["w"], f"{d:.1f}s")
