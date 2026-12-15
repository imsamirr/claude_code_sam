date: 2026-12-08
task: SPANISH3 retro (editor's notes, not user feedback): three finished English MP4s, no Spanish provided, StefanBrain wrote it
scope: spanish
project: ads/video/projects/spanish3 (README.md has the delivery report)

What worked
- One generic pipeline for "only a finished MP4 exists" (spanish3/*.py): OCR -> caption elements (words, lines, box, style, first/last frame) -> Spanish words dealt onto the English caption grid by relative position in the sentence -> per-frame erase + sprite. No picture retiming was needed.
- Brief StefanBrain with every line's time span AND then send back the lines that measure too long with a word budget per line (room x natural words/s). The first draft ran 20-28 % longer than the English; after one tightening round every sentence fits with at most 1.15x speed-up and <1 s drift.
- End-card intros (pieces fade/zoom/slide/spin in separately): track each piece by template matching (scale; scale + rotation for badges; fixed scale for sliding badges), inpaint its English, lay the Spanish piece with the same transform and measured opacity. A whole-card crossfade or one global affine does not work.
- Ribbons: fill letters inside the band (band = bright red r>185 so a burgundy shoe is not taken), lay the Spanish word along a line fitted through the band pixels on each frame.

Traps (each cost a re-render)
1. OCR line height cap: big captions (Traveling, ~77 px at 720 wide) were dropped by a 70 px cap -> whole captions stayed English. Cap is now 115 px.
2. Dropping "small" lines to exclude page text also dropped caption lines without ascenders ("resistant"). Keep lines >= 0.5 x the tallest line, and exclude page/footage text by region instead.
3. OCR splits one caption line into words; merge same-line boxes before grouping (lost "hips").
4. Mixed caption styles in one ad (Seniors hook = outline text, body = white labels): detect per element (white rows just above/below the text), never per ad.
5. Outline-caption erase over a white coat: mask only white pixels next to the dark outline, or the coat gets smeared grey.
6. Word-by-word captions and dissolves leak 1-2 frames at element edges: extend every element by 2 frames (not into its neighbour), clear the whole caption band where captions always sit, and hold the last caption through a dissolve into the end card.
7. Graphic windows must end exactly when the English graphic ends: a colour-rule DynPatch will happily find "red" in the next shot (Seniors banner).
8. Website screenshots and printed b-roll text are footage: report them, do not rewrite them; exclude them from caption detection by region.

Skill changes worth making (for the user to OK; not edited here): step 2 should say "when no Spanish is provided, measure the first draft against the spans and send overlong lines back with word limits before recording"; step 7 check 3 should group OCR hits and classify footage text.
Blocked: review platform asset store full (1 GB); live site behind a bot check.
