"""Turn StefanBrain briefs into Notion-ready markdown with a yellow editor-notes callout.
Usage: python3 -I build_notion.py <batch_dir> <notes.json>
notes.json: {"COM466": ["note 1", "note 2"], ...}; reads <batch_dir>/<CODE>_brief.md, writes <batch_dir>/notion/<CODE>.md
Rules it applies: drop the H1, normalise <br />, escape every $ once (Notion reads $...$ as inline math),
and put the callout first. In table rows, a | inside a `code span` becomes / (Notion splits
the cell there even when escaped; COM599 lost its end-card headline on 2026-12-21). Prints a [ ] bracket count (should be 0) and a double-escape count (must be 0).
"""
import re, os, sys, json
D, notes = sys.argv[1], json.load(open(sys.argv[2]))
esc = lambda s: re.sub(r"(?<!\\)\$", lambda m: "\\$", s)
os.makedirs(f"{D}/notion", exist_ok=True)
for k, ns in notes.items():
    t = open(f"{D}/{k}_brief.md", encoding="utf-8").read()
    t = re.sub(r"\A# [^\n]*\n+", "", t)
    t = esc(re.sub(r"<br\s*/?>", "<br />", t))
    t = "\n".join(re.sub(r"`[^`]*`", lambda m: m.group(0).replace("\\|", "/").replace("|", "/"), l)
                  if l.startswith("|") else l for l in t.split("\n"))
    call = ('<callout icon="⚠️" color="yellow_bg">\n\t**Notes for editor before production (copy: StefanBrain):**\n'
            + "".join(f"\t- {esc(n)}\n" for n in ns) + "</callout>\n\n")
    open(f"{D}/notion/{k}.md", "w", encoding="utf-8").write(call + t)
    print(k, len(call + t), "brackets:", len(re.findall(r"\[[^\]]*\]", t)), "double-escaped:", (call + t).count("\\\\$"))
