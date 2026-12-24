# COM581 checks (spanish-ads step 7), v1, 2026-12-24

| # | Check | Result |
|---|---|---|
| 1 | Cut list beside the original's | Same 104 shots, same order (`qa/sbs_1-5_*.jpg`, viewed 1 and 5 in full, whole ad on `qa/h1_sheet_1-5.jpg`). Every shot stretched: factors in `edit/rows.md` (median 1.23x; 8 shots at the 0.83 / 1.46-1.50 edge). Hooks 2 and 3 are new (brief). |
| 2 | One frame per text element beside the original | Captions: same face and box, 90 px (1.2x of 76), on the original's box and centre, same line count as the English label. Supers 76 px in the original's boxes. Lower third, sticker, end card: same design and place (`qa/sbs_1`, `qa/sbs_5`). Boxes wider than the Spanish text only where COM494's own box is that wide. |
| 3 | OCR for leftover English, every 5th frame | H1 whole (6,987 frames): 11 hits, none a caption: 10 x "ikea shoe organization" (a watermark inside the closet shot's footage, also in the original) and 1 x "Wear" (print on the insole of the grey pair). H2 and H3 hooks: 0. Script check: 0 frames with an English box and no Spanish label over it; 0 caption runs of 2 frames or less. |
| 4 | Transcription against the provided words | Every used take word-exact on Whisper medium (`vo/vo.json`). |
| 5 | Voice gender, tone, accent | Male, same stock voice as the original, Mexican accent tag; no Spain markers in the test words. Not confirmed by ear. |
| 6 | Music and loudness | Original's own bed at its level; -15.1 / -15.2 / -15.2 LUFS vs -15.0; voice at the original vocals level (active RMS -16.2 dB). |
| 7 | Whole cut beside the original | `qa/sbs_*`: differs in voice, text, mouths, shot length; plus the new hooks and the end card colours (README). |
| 8 | Places where English was removed | No inpainting on footage anywhere: captions are covered label on label; the sticker shot is a blurred plate filled from its own blur (viewed, `build/fr/sample1.jpg`); doctor shots carry a constant white label rectangle under the Spanish caption. |
| 9 | Speaking mouths at 3 fps | `build/fr/lip_all.jpg`: D1-D4, hook 1 PIP, avatar H2/H3: same man, mouth moving on the Spanish, no teeth or jaw faults seen. |
| 10 | Repeated frames and jumps, presenter sections of the H1 master | 13.6-16.8 s 1.1 %, 151.5-157.8 s 0.5 %, 201.1-203.2 s 4.7 %, 206.9-210.0 s 1.1 % (limit 6 %; the original's own 1.1 %); jump scan: none on any doctor clip, the PIP or the avatars. No cut-outs or body patches exist in this ad. |
| 11 | Pitch | Body median 166.7 Hz vs the original's 168.6; lines -1.6 to +1.2 st; tempo at most 1.10x. |

Notes for a rebuild: the Brooks shot (source frames 2537-2585) shows COM494's caption low until frame 2560 and high after it, above a "Brooks Ghost" name label; `reference/boxes.json` holds that per frame (patched after `capbox3.py`; README Rebuild). The Spanish caption follows it, and the name label stays as in the original.
