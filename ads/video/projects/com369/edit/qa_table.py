"""Write the cut as a table for StefanBrain QA: shot, time, dur, VO covered, on screen, headline."""
import json, sys, re
from pathlib import Path
import engine4 as E, edl4, edl369
hook = sys.argv[1] if len(sys.argv) > 1 else "H1"
audio, words, off, total = E.timeline_audio(hook)
shots = E.build([dict(x) for x in edl4.HOOKS[hook] + edl4.BODY], words, total)
SBV = {x["shot"]: x for x in edl369.SB}
heads = []
for sec, a, b, lines in edl4.SECTIONS:
    st = words[sec][E.wi(words, sec, a)]["s"]; heads.append((st, " / ".join(lines)))
src_desc = {}
for g in ("DOC", "PLUS", "COMP"):
    for x in json.load(open(f"sourcing_{g}.json")):
        if x.get("file"): src_desc[x["file"]] = (x.get("note") or "")[:110]
allw = [(w["s"], w["w"]) for sec in [hook] + E.BODY_SECS for w in words[sec]]
rows = []
for i, s in enumerate(shots):
    t0 = s["t0"]; t1 = shots[i + 1]["t0"] if i + 1 < len(shots) else total
    vo = " ".join(w for st, w in allw if t0 - 0.05 <= st < t1 - 0.05)
    f = s["src"]; name = Path(f).name.replace(".px.mp4", "").rsplit(".", 1)[0]
    kind = "OWNED LIBRARY" if f.startswith("assets/") else "STOCK ACTOR" if f.startswith("stock/") else "UGC"
    face = " (faceless crop: hands/foot only)" if "doc_olga" in f else ""
    desc = f"{kind}: {name}{face}" + (f" - {src_desc[f]}" if f in src_desc and kind == "UGC" else "")
    hd = next((h for st, h in reversed(heads) if st <= t0 + 0.3), "")
    if s.get("hook"): hd = "HOOK CARD: " + " / ".join(list(s["hook"][0]) + list(s["hook"][1]))
    rows.append(f"| {s['sb']} | {t0:.1f} | {t1 - t0:.1f} | {vo} | {desc} | {hd} |")
med = sorted(r for r in [(shots[i + 1]['t0'] if i + 1 < len(shots) else total) - s['t0'] for i, s in enumerate(shots)])
print(f"# {E.CODE} {hook} cut: {len(shots)} shots, {total:.0f}s. Median shot {med[len(med)//2]:.2f}s, {sum(1 for d in med if d < 1.0) / len(med):.0%} under 1.0s.\n")
print("| # | time | dur | VO covered | on screen | top headline |\n|---|---|---|---|---|---|")
print("\n".join(rows))
