date: 2026-12-14
task: COM553 (H1 v1 -> v2)
source: chat (same note as on COM552, relayed by the dispatcher and repeated by the user in the COM553 session)
quote: "It seems there is a quality issue here. Also, the shoe style look too small. Can we increase the size of it? The quality needs to match the original video"
fix: v2 redraws every caption and the ORDER NOW pill/arrow crisp at 1080 (Montserrat SemiBold, same positions and timings, edit/cap_track.json from the OCR track), clears any old burned-in box edge that sticks out past a new box in b-roll frames (inpaint), and replaces the 720p shoe layers with 1080p ones ~1.45x bigger (480 px wide in 720 space, band y 615-855 below her chin) built from the 1K/2K images (edit/shoes_hd.py), popping in with the original's measured scale.
rule: same as 2026-12-14_COM552_caption-halo-and-small-shoes.md: on presenter swaps of a lower-resolution source, never copy burned-in text or overlays; redraw them at master resolution; rated products are shown large and sharp.
scope: all
