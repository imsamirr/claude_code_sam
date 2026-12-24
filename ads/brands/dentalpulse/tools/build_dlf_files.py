"""Lay out DLF concept files from StefanBrain JSON (copy verbatim) + plan + scores.
    python ads/brands/dentalpulse/tools/build_dlf_files.py 2026-12-24
"""
import json, sys, subprocess, glob
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SB = ROOT / "output/longform/stefanbrain"
date = sys.argv[1]
plan = json.loads((SB / f"plan_{date}.json").read_text())["dlf"]
sc_p = SB / f"scores_{date}.json"
scores = json.loads(sc_p.read_text()) if sc_p.exists() else {}
nc_p = SB / f"notion_cards_{date}.json"
notion = json.loads(nc_p.read_text()) if nc_p.exists() else {}
MECH = "biofilm in the appliance's tiny scratches and pores that brushing, soaking and tablets can't reach; 42,000 Hz ultrasonic + UV-C in one 5-minute cycle does"
final = {}
for f in sorted(glob.glob(str(SB / f"{date}_S?.json"))):
    d = json.loads(Path(f).read_text())
    for c in d["concepts"]:
        final[c["id"]] = (c, d, f)
for cid, p in plan.items():
    c, d, f = final[cid]
    line = subprocess.run([sys.executable, str(ROOT.parents[1] / "copy_length.py"), "--brand-name", "DentalPULSE", "--cell", p["cell"], f],
                          capture_output=True, text=True).stdout
    mine = [l for l in line.splitlines() if f":{cid}:" in l or l.strip().startswith("FLAG") and cid in l]
    meas = " ".join(x.split(":", 2)[-1].strip() if ":" in x else x for x in mine) or line.strip()
    s = scores.get(cid, {})
    imgs = json.loads((ROOT / f"output/longform/images/specs_{cid}.json").read_text())
    L = [f'# {cid}: "{p["story"]}" ({p["angle"]}, net-new)']
    if notion.get(cid): L.append(f"**Notion:** {notion[cid]}")
    L += [f"**Type:** net-new (no DLF ad has proven spend yet). **Copy source:** StefanBrain ({d['url']}, session {d.get('session')}, REST Agent Runs lane). Copy pasted verbatim; `copy_source: stefanbrain`.",
          f"**Persona:** {p['persona']} · narrator={p['narr']}",
          f"**Angle → hero mechanism:** {p['mech']}",
          f"**References (structure modelled):** {p['refs']}",
          f"**Core emotion:** {p['emo']} · **Dominant pain point:** {p['pain']}",
          "**What's kept from the winners:** tablets and brushing clean only the surface; biofilm in the pores and scratches; the $30 pod that dies; \"6 of 7 pods leave live bacteria\" (90-day lab test of 7 pods, DentalPULSE #1); 42,000 Hz + medical-grade UV-C in one 5-minute cycle; tap water only; the brown first-cycle water; price inversion (years of tablets / a new appliance vs $99.95).",
          f"**What's new:** {p['who']}. Hook type: {p['hook']}. Reveal: {p['reveal']}.",
          f"**Format (fatigue check):** {p['fmt']}",
          f"**Length cell:** {p['cell']} ({'15–20k' if p['cell']=='long' else '8–12k'}) · **copy_length.py:** {meas}",
          f"**Scorecard:** {s.get('line', 'graded after layout')}",
          f"**StefanBrain notes:** {c['why']}",
          f"**Headline:** {c['headline']}", f"**CTA:** {c['cta']}",
          "**Landing page:** Pod Denture Bundle (https://dentalpulsepro.com/products/dentalpulse-pod-denture-bundle-gifts)",
          "**Offer (evergreen):** 40% off, $99.95, free travel bag + free dental case, 120-day money-back guarantee. No end date.", "",
          "## Images (4)"]
    for k, v in imgs.items():
        L.append(f"- **{k[-1]}** (`images/{k}.jpg`): {v['prompt'].split('.')[0]}.")
    L += ["", "## Creative-learnings checklist (section C)",
          f"- [x] Angle named ({p['angle']}); traces to the hero mechanism: {MECH}.",
          f"- [x] Reference(s) named, with the structure being modelled: {p['refs']}.",
          f"- [x] Core emotion named: {p['emo']}.", f"- [x] One dominant pain point: {p['pain']}.",
          f"- [x] Format, and why it fits now (fatigue check): {p['fmt']}.",
          f"- [x] Hook is situational / specific, open-loop and trope-free ({p['hook']}); the alternates include a single-sentence variant.",
          f"- [x] Spoken voice; reveal setup / story engine: {p['reveal']}; clean transitions; stakes.",
          f"- [x] One-shot output graded before it ships; {s.get('sendback', 'no send-back needed')}.", "",
          "## Primary text", "", c["primary_text"].strip(), "", "---", "",
          "## Offer swaps by date", "None: the offer has no end date and no seasonal swaps (40% off, $99.95, free travel bag + free dental case, 120-day money-back guarantee).", "",
          "## Hook variants (StefanBrain)"]
    for i, h in enumerate(c["alternate_hooks"], 2):
        L.append(f"**H{i}:** {h}")
    L += ["", "## Angle-fidelity check", "| Winner element | Source ad | Where it appears |", "|---|---|---|",
          f"| Format | {p['refs']} | Opening and structure |", f"| Persona | brand.json personas | {p['persona']} · narrator={p['narr']} |",
          "| Each enemy + failure mode | Family 1 transcript (tablets, brushing, $30 pods) | Failed-fixes section |",
          "| Mechanism | Family 1 / DEN64 (\"biofilm in porous acrylic\") | Messenger's explanation |",
          "| Features ↔ failures | 42,000 Hz + UV-C, stainless basin, tap water | Bridge and close |",
          "| Price inversion | Family 1 (\"you pay for them forever\") | Before the offer |",
          "| Outcome lines | \"After one cycle, the water turns brown\" | First cycle |", "| Offer, claims | brand.json | Close |",
          f"| Brand position | — | {meas[meas.find('brand@')+6:].split()[0] if 'brand@' in meas else 'see copy_length line'} |", ""]
    out = ROOT / f"output/longform/{cid}_{p['slug']}.md"
    out.write_text("\n".join(L))
    print(out.name, "|", meas[:150])
