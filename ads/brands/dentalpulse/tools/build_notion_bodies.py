"""Notion card bodies for DLF concepts (copy verbatim; $ escaped).  python .../build_notion_bodies.py 2026-12-24 <uploads.txt> <outdir>"""
import json, sys, glob, subprocess, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; SB = ROOT / "output/longform/stefanbrain"
date, upl, outdir = sys.argv[1], sys.argv[2], Path(sys.argv[3]); outdir.mkdir(parents=True, exist_ok=True)
plan = json.loads((SB / f"plan_{date}.json").read_text())["dlf"]
scores = json.loads((SB / f"scores_{date}.json").read_text())
ups = dict(l.split() for l in Path(upl).read_text().splitlines() if l.strip())
esc = lambda s: s.replace("$", "\\$")
for f in sorted(glob.glob(str(SB / f"{date}_S?.json"))):
    d = json.loads(Path(f).read_text())
    for c in d["concepts"]:
        cid = c["id"]; p = plan[cid]
        md = (ROOT / f"output/longform/{cid}_{p['slug']}.md").read_text()
        meas = re.search(r"\*\*copy_length\.py:\*\* (.*)", md).group(1)
        L = [f"**Type:** Long-form static, net-new · **Persona:** {p['persona']} · narrator={p['narr']}",
             f"**Angle → hero mechanism:** {p['mech']}", f"**References (structure modelled):** {p['refs']}",
             f"**Core emotion:** {p['emo']} · **Pain point:** {p['pain']} · **Hook type:** {p['hook']}",
             f"**Headline:** {c['headline']}", f"**CTA:** {c['cta']}",
             "**Offer (evergreen):** 40% off, $99.95, free travel bag + free dental case, 120-day money-back guarantee. No end date.",
             f"**Length cell:** {p['cell']} · **Length check (copy length script):** {meas}", f"**Scorecard:** {scores[cid]['line']}",
             f"**Copy: StefanBrain** ([chat]({d['url']})), pasted verbatim.", "", "## Images"]
        for x in "ABCD":
            L += ["", f'<image source="file-upload://{ups[cid + "_" + x]}" />', ""]
        L += ["## Primary text", "", c["primary_text"].strip(), "", "## Alternate hooks (StefanBrain)"]
        for i, h in enumerate(c["alternate_hooks"], 2):
            L += [f"**H{i}:** " + h.replace("\n\n", " / "), ""]
        L += ["## Offer swaps", "None: the offer has no end date."]
        title = f"{cid} | Long-Form Static | {p['story']} ({p['angle']})"
        (outdir / f"{cid}.md").write_text(esc("\n".join(L)))
        (outdir / f"{cid}.title.txt").write_text(title)
        print(cid, title, len("\n".join(L)))
