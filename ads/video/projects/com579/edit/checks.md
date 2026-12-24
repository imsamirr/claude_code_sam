# COM579 v1 checks (spanish-ads step 7), 2026-12-24

| # | Check | Result |
|---|---|---|
| 1 | Cut list beside the original's | Same shots, same order from 5.4 s on in all three (`qa/sbs_1-3.jpg`: original on top, ours below, beat-matched through the plan). Slowed spans and factors in README → Timing. H2/H3 openers re-order existing shots as the brief asks. |
| 2 | Text elements at full size, original beside ours | Captions: same face (TikTok Sans ExtraBold), white label per line, same place, same frames; 1.2x on 71 of 94, 1.08-1.32x on 23 (`qa/cover_H1_a.jpg`, `_b.jpg`). 14 captions take one more line than the English; none takes three. Title: the original's two boxes. |
| 3 | OCR of the finished H1 for leftover English, every 5th frame (832 frames, `qa/H1_qa.json`) | No English caption left. Hits are "Foam" (our own caption "Sk*chers Memory Foam", the brief's words) and the text printed on the Brooks box (footage). H2/H3 share the body; their openers were checked by eye at 2 fps (`qa/hooks_H2_H3.jpg`). |
| 4 | Whisper medium on the mixed voice of each version against the brief | Word for word in H1, H2, H3 (match 0.96-0.97; every difference is the transcriber's spelling of a brand or a number: ortofit, confort wear, jocas, uno/cuatro/ocho, dólares). |
| 5 | Voice gender, tone, accent | Woman; Charlotte + Mexican-accent tag; no "vosotros", brief vocabulary. Accent not confirmed by ear. |
| 6 | Music and loudness | Original bed at its level, replay of ~13 s with a crossfade; masters at -15 LUFS. Stem sound effects keep their original times. |
| 7 | Whole cut beside the original | `qa/sbs_*.jpg`: differs only in voice, text, the presenter's mouth, the offer overlay and the end card (brief), and the Skechers box blur. |
| 8 | Places where English was removed, full size, 3 consecutive frames | `qa/cover_H1_*.jpg`, `qa/fill_test.jpg`: no sliver, ghost or blur box after the fill was changed to treat the whole English label as unknown. Largest filled edge: ~4,000 px at 720 wide (states 26, 52, the title). |
| 9 | Speaking mouths at 3 fps beside the original | `build/sheets/lip_cmp.jpg` (H1): same person, mouth shapes follow the Spanish, no teeth/jaw glitch seen. H2/H3: `qa/hooks_H2_H3.jpg`. |
| 10 | Repeated frames and jumps on the presenter section of the master | H1 3.8 % (7 of 185), H2 5.0 %, H3 5.8 %: all under 6 %. Jumps flagged are the background cuts behind her (the original's own). |
| 11 | Voice pitch beside the original speaker | Original 207 Hz median; picked takes 154-184 Hz, median ~175 Hz (2.9 semitones under, never above); tempo 1.10x. |

Reference-match gate (usage_budget.md): `qa/sbs_1.jpg`, `sbs_2.jpg`, `sbs_3.jpg`. Every beat has the original's own picture; captions sit where the original's sit (never moved onto a subject). Known compromises: two captions with a lone short word on line 2 ("Y la punta angosta / no", "Prueba Comfortwear / sin") and two with a lone short word on line 1 ("de / Sk*chers y Orthofeet", "y cada / par se aplastaba"), each because that line covers an English label line; the Atria top-spender comparison was not run (this is a 1:1 Spanish version of a live ad, not a new edit).
