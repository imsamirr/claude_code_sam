"""Drive name map + Notion card bodies for scroll-video angles.
    python .../build_dv_cards.py 2026-12-24 map <out.json>          # {local mp4: Drive file name}
    python .../build_dv_cards.py 2026-12-24 cards <outdir>          # needs drive_link in the specs (run after upload)
    python .../build_dv_cards.py 2026-12-24 links <drive_upload stdout file>   # write drive_link/drive_name into specs + drive_links.json
"""
import json, sys, glob, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; SV = ROOT / "output/scroll_videos"; SB = ROOT / "output/longform/stefanbrain"
date, mode, arg = sys.argv[1], sys.argv[2], sys.argv[3]
plan = json.loads((SB / f"plan_{date}.json").read_text())["dv"]
FOLDER = "https://drive.google.com/drive/folders/1Lh1fDwGSW9OnLrsrsj_-WtYKGzfX7gBO"
def specs():
    for i, k in enumerate("ABCD", 1):
        a = plan[k]; p = SV / f"scripts/{date}_angle{i}_{a['slug']}.json"
        yield a, p, json.loads(p.read_text())
def card_title(a): return f"{a['ids'][0]}-{a['ids'][2]} | Long-Form Scroll Video | {a['card']}"
def dname(a, s): return f"{card_title(a)} - {s['id']} {s['title']}" + (" (voice)" if s["audio"] == "voice" else "") + ".mp4"
if mode == "map":
    m = {str(SV / f"{s['id']}.mp4"): dname(a, s) for a, p, sp in specs() for s in sp}
    Path(arg).write_text(json.dumps(m, indent=1)); print(json.dumps(m, indent=1))
elif mode == "links":
    txt = Path(arg).read_text(); dl_p = SV / "drive_links.json"; dl = json.loads(dl_p.read_text())
    for a, p, sp in specs():
        for s in sp:
            n = dname(a, s)
            m = re.search(re.escape(s["id"]) + r"\.mp4\s+(https://drive\.google\.com/\S+)(?![\s\S]*" + re.escape(s["id"]) + r"\.mp4\s+https)", txt)
            if m: s["drive_link"] = m.group(1); s["drive_name"] = n; dl[s["id"]] = m.group(1)
            else: print("NO LINK", s["id"])
        p.write_text(json.dumps(sp, ensure_ascii=False, indent=1))
    dl_p.write_text(json.dumps(dl, indent=1)); print("links saved")
else:
    out = Path(arg); out.mkdir(parents=True, exist_ok=True)
    for a, p, sp in specs():
        L = [f"**Format:** scrolling long-form video (9:16, about 5 min; a bright still of the narrator's world with the story scrolling up as white outlined text). 3 variations of one angle: same core emotion, different narrator, situation and place.",
             f"**Angle:** {a['angle']}", f"**Core emotion:** {a['emo']} · **Pain point:** {a['pain']}", f"**References:** {a['refs']}",
             "**Offer (evergreen):** 40% off, $99.95, free travel bag + free dental case, 120-day money-back guarantee. No end date.",
             f"**All videos (Drive folder):** [DentalPULSE - LFS Video]({FOLDER})", "**Copy: StefanBrain** ([chat](" + sp[0]["stefanbrain_chat"] + ")), scripts pasted verbatim.", ""]
        for s in sp:
            n = dname(a, s)[:-4]
            L += [f"## {s['id']}: {s['title']}", f"**Video (Drive):** [{n}]({s.get('drive_link', 'PENDING')})",
                  f"**Audio:** " + (f"voice-over ({s.get('el_voice_name')}, ElevenLabs Turbo v2.5) + soft music" if s["audio"] == "voice" else "music only"),
                  f"**Persona:** {s['persona']}", f"**Headline:** {s['headline']}", f"**Caption:** {s['caption']}",
                  f"**Background photo:** {s['background_image'].split(' Bright, evenly')[0]}", f"**Checklist (section C):** {s['checklist_C'].replace('[x]', '✓')}", "",
                  "**Script (on screen" + (" and voice-over" if s["audio"] == "voice" else "") + "):**", "", s["script"].strip(), "", "**Alternate hooks:**"]
            for i, h in enumerate(s["alt_hooks"], 1):
                L += [f"- H{i}: " + h.replace("\n\n", " / ")]
            if s.get("qa_note"): L += ["", f"**Open note for StefanBrain (not yet sent):** {s['qa_note']}"]
            L += ["", "---", ""]
        (out / f"{a['ids'][0]}.md").write_text("\n".join(L).replace("$", "\\$"))
        (out / f"{a['ids'][0]}.title.txt").write_text(card_title(a) + " (3 variations)")
        print(card_title(a), len("\n".join(L)))
