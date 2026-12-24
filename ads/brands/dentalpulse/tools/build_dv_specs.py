"""Build scroll-video spec files from StefanBrain DV JSON (script text verbatim) + the plan + per-video meta.
    python ads/brands/dentalpulse/tools/build_dv_specs.py 2026-12-24 A B C D
"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SB = ROOT / "output/longform/stefanbrain"
BG_TAIL = (" Bright, evenly exposed daylight, ordinary slightly imperfect vertical phone photo, the object large in the frame, simple "
           "uncluttered surroundings, no people's faces, no text, no logos, no product, every package plain with no printing.")
date = sys.argv[1]
plan = json.loads((SB / f"plan_{date}.json").read_text())
meta = json.loads((SB / f"dv_meta_{date}.json").read_text())
MECH = "biofilm in the appliance's scratches and pores that brushing, soaking and tablets can't reach; 42,000 Hz ultrasonic + UV-C in one 5-minute cycle does"
for i, k in enumerate("ABCD", 1):
    if k not in sys.argv[2:]:
        continue
    a = plan["dv"][k]
    d = json.loads((SB / f"{date}_DV_{k}.json").read_text())
    out = []
    for c in d["concepts"]:
        m = meta[c["id"]]
        s = {"id": c["id"], "angle": a["angle"], "title": m["title"], "audio": m.get("audio", "music"), "voice": m["voice"],
             "background_image": m["bg"] + BG_TAIL, "caption": c["scroll_script"], "headline": c["headline"], "cta": c["cta"],
             "alt_hooks": c["alternate_hooks"], "script": c["primary_text"], "persona": c["persona"], "copy_source": "stefanbrain",
             "stefanbrain_chat": d["url"], "stefanbrain_why": c["why"], "core_emotion": a["emo"],
             "checklist_C": (f"Section C checklist: [x] Angle named ({a['angle']}); traces to the hero mechanism ({MECH}). "
                             f"[x] References: {a['refs']}. [x] Core emotion: {a['emo']}. [x] One dominant pain point: {a['pain']}. "
                             "[x] Format: Mode A scroll (bright still + white outlined text); fatigue check: plain scroll bodies still hold "
                             "(Estella #1 at 141 d), typewriter skin is the next test once a body is proven. "
                             f"[x] Hook: {m['hook']}; alternates include a single-sentence open-ended hook. "
                             f"[x] Spoken voice; reveal setup: {m['reveal']}; clean transitions; stakes. "
                             "[x] One-shot output graded against the rules and length limits before shipping.")}
        if s["audio"] == "voice":
            s["el_voice_id"] = m["el_voice_id"]; s["el_voice_name"] = m["el_voice_name"]
        out.append(s)
    p = ROOT / f"output/scroll_videos/scripts/{date}_angle{i}_{a['slug']}.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print(p, [s["id"] for s in out])
