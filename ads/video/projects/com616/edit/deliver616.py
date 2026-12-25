"""Licence sheet per hook from build/<hook>_shots.json: python edit/deliver616.py H1 H2 H3 -> out/COM616_<hook>_v1_asset_sources.csv"""
import sys, json, csv, re, os
def origin(s):
    b = os.path.basename(s)
    if s == "END": return "end shot: owned product b-roll (Drive MISC B-ROLL/Others) + offer rows drawn in the edit"
    if "/susan/" in s: return "Creator Susan Ceklosky, Drive New Content/2026 'The Trip You Refuse To Ruin' (owned creator content)"
    if "/insoles/" in s: return "Drive New Content/2026/Olivia/952_Aubrey b-roll (owned creator content)"
    if s.startswith("tiktok/"):
        m = re.match(r"(.+)_(\d{15,})\.mp4", b); u = m.group(1).rstrip("_") + ("_" if "lyssamariexo" in b else "")
        return f"TikTok UGC @{u} https://www.tiktok.com/@{u}/video/{m.group(2)} - NEEDS CREATOR LICENCE before launch"
    if s.startswith("gen/pov/"): return "Generated for COM556 v2 on Kie (keyframe from a real frame of that model + Veo 3.1 Lite); reused, 0 new credits"
    if "/ytt/" in s:
        if b.startswith("hf_") or b.startswith("generated"): return "Drive 'Youtube/Tiktok Content': library-generated traveller clip (owned)"
        return "Drive 'Youtube/Tiktok Content': third-party TikTok clip (creator not in the file name) - NEEDS CREATOR LICENCE before launch"
    return "ComfortWear Drive library (owned)"
for h in sys.argv[1:]:
    sh = json.load(open(f"build/{h}_shots.json"))
    with open(f"out/COM616_{h}_v1_asset_sources.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["part", "t", "dur", "anchor", "source", "in_point", "origin"])
        for s in sh: w.writerow([s["anchor"].split("|")[0], f"{s['t']:.2f}", f"{s['d']:.2f}", s["anchor"], s["src"].replace("../sciatica_v1/assets/", ""), s["ss"], origin(s["src"])])
    print(h, len(sh), "rows;", sum("NEEDS" in origin(s["src"]) for s in sh), "need a creator licence")
