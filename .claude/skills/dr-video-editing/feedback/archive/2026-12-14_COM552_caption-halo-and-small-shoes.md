date: 2026-12-14
task: COM552 (H1 v2)
source: chat
quote: "around the text there is some blur from the previous video. Also, the shoe style look too small. Can we increase the size of it? The quality needs to match the original video"
fix: v3 redraws every caption at 1080 in the original's style (Montserrat SemiBold, white line boxes, positions and timings from an OCR track of the original, edit/cap_track.py) and redraws the ORDER NOW pill and arrow per frame, instead of copying 720p caption pixels from the source (soft text + slivers of the old presenter at the box edges). Shoe cut-outs rebuilt at 1080 straight from the 2K cut-out images and enlarged ~1.4-1.7x the original's size (edit/shoes_hd.py); during the shoe section the captions sit just below the shoe.
rule: On presenter swaps and remakes, never copy burned-in captions or overlays from a lower-resolution source: redraw them at master resolution in the same style and timing. Rated products a presenter "holds" are shown large (about 60-65 % of the frame width), sharp from a high-resolution cut-out, never upscaled from the source.
scope: all
