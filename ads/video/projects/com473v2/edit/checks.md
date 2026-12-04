# COM473V2 v3: checks on the finished cut (cartoon-ads/references/checks.md)

Run 2026-12-04 on the three v3 masters. Scripts: `edit/checks_v3.py` (checks 1, 2, 6), `edit/pron_check.py` (11). Sheets were looked at, not committed.

| # | Check | Result |
|---|---|---|
| 1 | Still images | Pass. 58 shots per hook; static: the five step cards (1.17 to 1.4 s each) and the end card. v2 had 16 stills. |
| 2 | Freezes | Pass. No run of identical frames over 5 in any shot of H1, H2, H3 (first pass found two 0.2 s near-static stretches at the head of the knit-stretch clip; in-point moved). The renderer stops if a shot is longer than its clip. |
| 3 | Glitches | H3 scanned whole at 3 fps (6 sheets): nothing found. H1 and H2 share the body; their hook clips are the v2 clips, scanned on v2 at 2 fps, not again at 3 fps. Rejected before the cut: knuckle-knock clip (a mallet and a second scale appeared), knit-stretch clip (the shoe ballooned), kick-line clip (bodies read as headless), thumb keyframe (glove hand), shelf clip (refused twice by Veo; redrawn with Clara presenting). |
| 4 | Continuity | Read on the first frames in order. The ad is an explainer with one scene per line, so there is little carried state. Held: Clara wears foam sneakers in every "before" scene and our black/white shoe in every scene after the good-news line; clock times follow the lines (noon, seven, two, ten, twelve). No scene bible file was written for this revision. |
| 5 | Line to picture | Every row of `edit/script_table.md` yes, on the H3 sheet. Known soft spots: "almost every working woman wore them" lands partly on the first frames of the next scene (Clara with her clipboard); "Podiatrists recommend" shows Dr. Ray presenting our shoe. |
| 6 | Repeats | No overlapping reuse. Two clips appear twice with different parts: the doctors' thumbs-up (H3 hook 4.6 to 7.1 s, body 0 to 3.9 s) and, in H1, the 1960s nurse (two halves around her shoe insert). |
| 7 | Our shoe | Same black/white shoe in every product shot (sheet beside the product photo on v2; new v3 shots checked on the keyframe sheets). One wearer at a time except the working-women and dance shots, where all wear the same colour: the "two people, two colours" rule is not met there. |
| 8 | Competitor shoes | Not met as written: the flat rival is a recognisable thick-soled rocker running shoe WITHOUT a logo (the script names no brand; decision recorded in remarks_v3.md). |
| 9 | Text | No top labels, no hook label. Captions moved off the shoe on 13 shots (`cap_y`). On the sheets no caption covers the shoe or the named object. |
| 10 | Offer props | Gift tag "60% OFF + FREE SHIPPING", calendar "DEC 31", certificate "30-DAY MONEY-BACK GUARANTEE", card "HSA / FSA ELIGIBLE" (chip, wave, cross, no numbers): all legible through their clips. |
| 11 | Words | Final H3 audio, two passes (small.en, medium.en): podiatrist(s) 3 of 3, ComfortWear 4 of 4, plantar fascia, anatomical, HSA, FSA, 60%, 31st, 30 all present in both; overall match 0.957 and 0.973. A third model heard the H3 opening as "a podiatrist agrees". Not confirmed by ear: all three "podiatrist" places. |
| 12 | Persona | Clara reads as a nurse in every shot (cap, cape, apron). |
| 13 | Reference match | Reference: about 108 BPM, one scene per sentence, white outlined captions mid-frame, step cards. Ours: about 103 to 108 BPM, 58 shots in 3:30 (median about 3.3 s), same caption look, step cards 1.4 s. Difference: no hook headline (the reference has one; removed on the user's remark). |
| 14 | Brief re-read | Brief and its two comments re-read. Not answered: the brief's in-scene headlines and its "real product footage" transitions (both overruled by the user's later reviews: no top labels, 100% cartoon); "boardroom cats" are human bosses. |

## Gates not run as the skill describes
This revision re-entered at gates 2 and 6. Preview A (storyboard) and preview B (hook plus first scene) were not uploaded as separate rows: the keyframe and clip sheets were checked here and the full cut went up directly. No `edit/scene_bible.md`.
