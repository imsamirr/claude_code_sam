# COM578 checks (spanish-ads step 7), v1, 2026-12-21

| # | Check | Result |
|---|---|---|
| 1 | Cut list beside COM55 | Same shots, same order (`python edit/build.py plan`). Stretched spans listed in README "Timing"; tie-dye shot trimmed to 0.8 s; three offer/chair shots bounce at 0.8x instead of >1.4x slow motion. |
| 2 | Text elements beside COM55 | Captions: COM55's face (TikTok Sans), 52 px measured, soft shadow, y 1385, 3-5 words, scores as captions, censored rival names. Opener supers: same white box and place, 3 lines (Spanish longer). End card: every English piece replaced in place (headline, banner, seal, shipping badge, doctor line). Chair seal: same place, same scale-in. |
| 3 | Leftover English, OCR every 5th frame (`edit/qa_english.py A`) | 84 hits: 77 are the customer reviews printed in the reviews screenshot (footage text, left as the skill says), 7 are our own "H0ka Bondi" caption. No English caption or graphic left. |
| 4 | Spanish voice against the brief's words (Whisper medium, `vo/words_check.txt`) | Word for word; differences are digits for spelled numbers and "facitis" for "fascitis" (Latin American seseo). P7f "duelan": Whisper writes "duelen" on all four takes; not confirmed by ear. |
| 5 | Voice gender, tone, accent | Female doctor (Laura + Mexican tag, 204 Hz vs ~190-203 Hz), male brand names (Brian, 93 Hz vs 99 Hz). Latin American tag; script has no vosotros. Not confirmed by ear. |
| 6 | Music and loudness | COM55's music stem at its own level under a voice levelled to COM55's doctor; master -15.6 LUFS / -1.4 dBTP (COM55 -15.4 LUFS). |
| 7 | Whole cut beside COM55 | 0.5 fps sheet of A (`build/sheetA.jpg`) against `build/com55_1fps.jpg`: same sequence; differences are the voice, the text, the mouths, the cut-outs with real logos (user rule) and the offer graphics (brief rule 9). |
| 8 | Covered regions at full size | Doctor shots: caption on plain scrubs/lap, clean. B-roll: clean plate (`edit/capfill.py`), crops `build/capcov2.jpg`: faint grain residue at the right of the caption on the grass shot (0:55-0:57 body) and around the reviewer's avatar on the reviews screen; both small and mostly under the Spanish caption. End card: letters inpainted on the soft ground, no block. |
| 9 | Speaking mouths at 3 fps, beside COM55 | All 9 lip-sync clips: same face, framing and gestures; mouth closed during the man's brand names; no teeth/jaw glitches on the sheets checked (H, hooks); jump scan clean apart from COM55's own cut-out swaps (O frame 63, CW frame 73). |
