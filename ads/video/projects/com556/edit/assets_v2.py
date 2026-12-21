"""v2 asset/licence sheet for every hook: python edit/assets_v2.py -> delivery/COM556_asset_sources.csv"""
import sys, csv
sys.path.insert(0, "edit"); sys.argv = ["x", "plan", "H1"]
import build as B
TT = {f"{r[1]}_{r[2]}": (r[1], r[5]) for r in csv.reader(open("tiktok/sources.tsv"), delimiter="\t") if len(r) >= 6}
def origin(src):
    n = src.split("/")[-1]
    if src.startswith("tiktok/"):
        c, u = TT.get(n.rsplit(".", 1)[0], ("?", "?")); return f"TikTok UGC @{c} {u} - NEEDS CREATOR LICENCE before launch"
    if src.startswith("gen/pov/"): return "AI generated for COM556 (Kie Nano Banana Pro keyframe from a real product frame + Veo 3.1 Lite)"
    if src.startswith("reference/"): return "Parent ad Kyro369v2 (owned edit; creator shot)"
    if "snaptik" in n or "Youtube" in src: return "Drive Youtube/Tiktok Content (third-party UGC) - NEEDS CREATOR LICENCE before launch"
    if src.startswith("SITE:") or src in ("END", "STICK"): return "ComfortWear site / own graphic"
    return "ComfortWear Drive library (owned)"
rows = []
for h in ("H1", "H2", "H3"):
    a, words, total = B.timeline(h)
    for s in B.shots_for(h, words, total):
        if h != "H1" and not s["anchor"].startswith(h): continue
        rows.append([h if s["anchor"].startswith("H") else "body", f"{s['f0']/B.FPS:.2f}", f"{s['n']/B.FPS:.2f}", s["anchor"], s["src"], origin(s["src"])])
with open("delivery/COM556_asset_sources.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["part", "t", "dur", "anchor", "source", "origin"]); w.writerows(rows)
print(len(rows), "rows;", sum("LICENCE" in r[5] for r in rows), "need licences")
