"""engine adapter for COM458 v2 (edl458)."""
from edl458 import build_shots, sections, MUSIC_DB, SUPER_MAX, DISSOLVE
HOOKS = {h: [s for s in build_shots(h) if s["sec"] == h] for h in ("H1", "H2", "H3")}
BODY = [s for s in build_shots("H1") if s["sec"].startswith("P")]
SECTIONS = sections()
R376 = "reference/COM376_HO1.mp4"
