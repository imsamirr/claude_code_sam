"""Print the Spanish cut plan (shots kept/dropped vs COM483) and write gen/doc/es_spans.json: per doctor clip, the timeline span it covers."""
import json, sys
sys.argv = sys.argv[:1]
import engine4 as E, edl4
res = {}
for h in ("H1", "H2", "H3"):
    audio, words, off, total = E.timeline_audio(h)
    raw = edl4.HOOKS[h] + edl4.BODY
    shots = E.build([dict(x) for x in raw], words, total)
    print(h, f"total {total:.1f}s", len(raw), "planned", len(shots), "kept;", "dropped:", sorted({x['sb'] for x in raw} - {x['sb'] for x in shots}))
    for s in shots:
        if s.get("doc"):
            tk = {"P1": "bodyA", "P3": "bodyA", "P4": "bodyA", "P5": "bodyA", "P6": "bodyB", "P9": "bodyC", "P10": "bodyC"}[s["sec"]]
            r = {"t0": round(s["t0"] - E.TAKE_T[tk], 3), "dur": round(s["n"] / 30, 3), "take": tk}
            if s["doc"] in res and abs(res[s["doc"]]["t0"] - r["t0"]) > 0.04: print("WARN differs by hook", s["doc"], res[s["doc"]], r)
            res[s["doc"]] = r
    res["D_" + h] = {"t0": 0.0, "dur": E.TAKE_T["bodyA"], "hook": True}
    res["_take_t_" + h] = E.TAKE_T.copy()
json.dump(res, open(E.P / "gen/doc/es_spans.json", "w"), indent=1)
for k, v in res.items():
    if not k.startswith("_"): print(k, {a: round(b, 2) if isinstance(b, float) else b for a, b in v.items()})
