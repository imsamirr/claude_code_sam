"""engine adapter: exposes edl473song's shot list in the HOOKS/BODY/SECTIONS shape engine4.py expects."""
from edl473song import build_shots, sections, MUSIC_DB, SUPER_MAX
HOOKS = {h: [s for s in build_shots(h) if s["sec"] == h] for h in ("H1", "H2", "H3")}
BODY = [s for s in build_shots("H1") if not s["sec"].startswith("H")]
SECTIONS = sections()
