"""engine adapter for COM459 v2 (edl459)."""
from edl459 import build_shots, sections, MUSIC_DB, SUPER_MAX
HOOKS = {h: [s for s in build_shots(h) if s["sec"] == h] for h in ("H1", "H2", "H3")}
BODY = [s for s in build_shots("H1") if s["sec"].startswith("P")]
SECTIONS = sections()
