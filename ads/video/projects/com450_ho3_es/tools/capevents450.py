"""English caption events of COM450 (from OCR every 6th frame, matched to the VO): text, time span, union box at 1080, line count.
    python capevents450.py -> ho3/build/capevents.json"""
import json, glob, re, sys
sys.argv = ["x"]; exec(open("tools/capboxes450.py").read().split("ob = {}")[0])
ev = []
for f in sorted(o):
    L = [l for l in o[f] if l[5] >= 0.55 and 12 <= l[3] - l[1] <= 90 and not excluded(f, l[:4]) and match(l[4], f / 30)]
    if not L: continue
    L.sort(key=lambda l: l[1]); txt = " / ".join(l[4] for l in L)
    box = [min(l[0] for l in L), min(l[1] for l in L), max(l[2] for l in L), max(l[3] for l in L)]
    key = norm(txt)
    if ev and f - ev[-1]["f1"] <= 12 and difflib.SequenceMatcher(None, ev[-1]["key"], key).ratio() >= 0.75: ev[-1]["f1"] = f; ev[-1]["boxes"].append(box); continue
    ev.append({"key": key, "txt": txt, "f0": f, "f1": f, "boxes": [box], "lines": len(L)})
for e in ev:
    b = np.median(np.array(e["boxes"]), 0) * 1.5; e["box"] = [int(v) for v in b]; e["cy"] = int((b[1] + b[3]) / 2); del e["boxes"], e["key"]
json.dump(ev, open(f"{k}/build/capevents.json", "w"), indent=0)
print(len(ev))
for e in ev: print(e["f0"], e["f1"], e["cy"], e["lines"], e["box"], e["txt"])
