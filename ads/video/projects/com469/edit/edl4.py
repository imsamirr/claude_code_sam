"""engine adapter for COM469 (edl469)."""
from edl469 import build_shots, sections, MUSIC_DB, SUPER_MAX, DISSOLVE
HOOKS = {h: [s for s in build_shots(h) if s["sec"] == h] for h in ("H1", "H2", "H3")}
BODY = [s for s in build_shots("H1") if s["sec"].startswith("P")]
SECTIONS = sections()
