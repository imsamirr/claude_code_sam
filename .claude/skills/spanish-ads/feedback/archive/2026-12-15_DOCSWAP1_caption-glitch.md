# DOCSWAP1 v2 → v3: captions glitching (user, 2026-12-15)

Quote: "Certain times, the caption is glitching as well. Example: 0:20. This happens many time in the video."

Cause (seen at 0:20, "LOS NIKE AIR MAX"): the original's captions were copied with masks built from each OCR sample; OCR split some lines into word boxes ("LOS NIKE" / "AIR" / "MAX") or missed words, so the copy mask had holes and the woman's frame showed through the caption on some frames; on the exact frame a caption changed, the next caption's boxes were applied to the outgoing caption; some boxes ran past the white box onto the man's tie or the b-roll.
Fix (v3, edit/capstates.py): words on a line merged into one box; samples grouped into caption states (same lines, compatible words); each state's box = median of its fullest reads, tightened to the largest connected white region and to the line's own middle rows/columns, copied with 11 px rounded corners; transition frames take the state whose own caption pixels match the frame. A sheet of all 125 states (each caption copied onto grey) is checked before rendering.
Rule: when the original's captions are copied rather than redrawn, build masks per caption state, never per OCR sample, and check one tile per state on a neutral ground before the render; check the frames on each side of every caption change.
Scope: every edit that keeps the original's burned-in captions (spanish-ads step 6, check 2; avatar swaps).
