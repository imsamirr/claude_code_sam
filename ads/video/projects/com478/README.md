# COM478 "Song ad: Husband helping wife walk in Barcelona" (v1, 2026-12-02)

Pixar-style 3D song ad, 100 % generated, original characters (Rosie 62, Hal 66; sung name "Frank" as in the brief), Barcelona shown as Barcelona
(Barri Gòtic / Pont del Bisbe, La Rambla, Park Güell, Sagrada Família, Plaça Reial). Persona: The Traveler (European bucket-list vacationer, 50-65+).

- Lyric: the brief's script, sung word for word (user, 2026-12-02: "make sure to follow our script"). Hooks H2/H3 = the brief's couplet sung before the same body. `edit/lyrics.json` (StefanBrain's original-wording lyric is kept there as `sb_alternative`).
- On-screen words: hook label = the brief's in-scene headline (small, top, 0-3 s); the brief's three feature callouts as a numbered list; end card wording by StefanBrain.
- Song: Suno V4_5 via Kie, generated to the reference's measured numbers (about 100 BPM, B-flat major, one line per two bars, about 5 s a line; fingerpicked guitar, bass, brushes, cello; warm mature alto). One take per hook (`song/`), intro cut so the voice starts at 0.45 s.
- Pacing: one scene per sung line, like the reference (median shot 4.97 s vs 5.0 s). 41-43 shots, 3:31 / 3:45 / 3:51.
- Captions: the sung phrase, white with a word-by-word light-blue highlight (the reference's system), at y 1400.

## Kie credits (target 1,000; ceiling 2,000 for cartoon ads)
| Item | Count | Credits |
|---|---|---|
| Character sheet (Nano Banana Pro 2K) | 1 | 18 |
| Keyframes (Nano Banana 2, 1K) incl. 2 re-rolls | 44 | 352 |
| Clips (Veo 3.1 Lite 720p, 8 s) | 32 | 960 (1 charged retry included: 952 logged + rounding) |
| Songs (Suno V4_5, 2 tracks each) | 5 generations | ~65 (13 measured per generation) |
| Total | | **about 1,390** |

Over the 1,000 target by about 390: (1) the user asked mid-build to sing the full brief script at the reference's pace, which needs 43 scenes instead of the 34 planned for 1,000;
(2) `wan/2-6-flash` (20 cr, planned for the 18 no-face shots) failed on every task with "Internal Error" after 610 s, so those shots ran on Veo 3.1 Lite (30 cr): +180.
Failed tasks were not charged. 11 scenes are stills with an engine push-in (no video credits).

## Files
`edit/scenes478.py` scene direction and prompts · `edit/edl478.py` shot list · `edit/song.py` song generation and word timings · `edit/engine4.py`, `edit/text376.py` (song timeline, lyric captions) · `reference/REF_breakdown.md`.

## v2 (2026-12-04, from the user's 11 review notes; cartoon-ads skill)
Remark table: `edit/remarks_v2.md`. Checks: `edit/checks.md`. New scenes: `edit/scenes478_v2.py`, `gen2/jobs_fix3.json`, `gen2/jobs_v2b.json`; cushion-flattening shot built from its keyframe by `edit/foam_squash.py`.
No stills (v1 had 11), no top labels, hard cuts, Hoka Bondi design on every close-up of her old shoe, new song takes for all three hooks (pronunciation of "podiatrists" and the brand checked with two transcription passes).
Lengths: H1 3:45, H2 3:51, H3 3:48.
Kie credits for v2: about 1,010 (about 955 for 17 keyframes and 28 Veo clips including re-rolls, plus 4 song generations at 13). Ad total: about 2,400. There is no cap on cartoon ads since 2026-12-03.
