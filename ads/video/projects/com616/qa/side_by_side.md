# COM616 v1: reference-match gate (Kyro369v2 hook2 vs our H1)

Sheets: `qa/sbs_hook.jpg` (2 fps, first 8.7 s / 5.8 s), `qa/sbs_hoka.jpg`, `qa/sbs_nike.jpg`, `qa/sbs_skechers.jpg`, `qa/sbs_comfortwear.jpg`, `qa/sbs_offer.jpg` (1 frame per 2 s; reference on top). Whole-ad sheet of the master: `qa/H1_sheet_2s.jpg`. Media is not committed; `python edit/sbs.py H1` rebuilds the sheets.
Our shots are our own (the brief forbids the parent's clips); the rows ask whether the editing quality, transitions and pacing match, and whether a caption covers the subject.

| beat | reference | ours | finish and transition as good? | caption over the subject? | literal to the VO noun? |
|---|---|---|---|---|---|
| hook 0-2 s | night shopping street, tourists with suitcases, phone | night Chinatown street with a crowd, phone; doctor keyed bottom-left from frame 1, talking | yes: same camera type and energy, hard cut | no | yes (Europe at night) |
| hook 2-3 s | Sagrada Família stairs | Spanish Steps in Rome, a woman climbing | yes | no | yes ("in Europe") |
| hook 3-6 s | creator holds our shoe; second text beat | worn rival sneakers held up; second text beat ("ONLY ONE SCORED 10/10") | yes; our shoe is held back for the reveal (ranking format) | no | yes ("four popular travel shoes") |
| hook text | white box, black caps, top, a question then a result | white box, black caps, top, two hits (StefanBrain's words) | yes: same system, at the 80 px floor size | no (top box sits on sky, lanterns, a wall) | n/a |
| Hoka | Hoka on foot, porch, track, cobble POV, B&W tester | Hoka in hand with boxes, Hoka on foot (logo), thick sole close, cobble POV, grey traveller holding her knees | yes | no | yes (thick foam = the midsole close-up; knees = knees) |
| Nike Air Max | POV on stone, Air Max in hand, toe-box pinch, red X, B&W nurse | Air Max on a store plinth, Air Max on foot, cobble POV, toe box, foot anatomy, grey traveller holding her foot | yes; no red X (one mark fewer) | no | yes |
| Skechers | Skechers on stone, in hand, heel squish, 3D foot on insole | Skechers on foot, in the box, slip-on heel pressed, a flattened insole flexed in two hands, bare arch on a flat insole, women resting on a bench | yes | no | yes (memory foam compresses = flattened insole) |
| Comfortwear | hand on shoe, woman holds a pair, scrubs, sole-flex and toe 3D, thumb on arch | pair held up (flash), on foot, nurse in scrubs, Rome walk, outsole turned, wet-look tile, arch and heel 3D inserts, hand on the arch, toe box from above, knit collar pulled, lace pulled, toes, Pantheon, selfie, bench, Trevi, Colosseum | yes | no | yes |
| offer | couch creator, driveway walk, end card (40 %, 45 days: stale) | airport traveller, pair in hand, bag packed in a case, shoe put on, park walk, two pairs, shoe shown, end shot with four offer rows | yes; our close ends 1.4 s after the last word | no | yes |

Numbers (scripts/pacing.py on the reference; build plan and gates on ours):

| | median shot | b-roll share of the body | cards | caption |
|---|---|---|---|---|
| Reference | 2.07 s | 100 % | end card only | white box, ~57 px, 68-73 % of the height, top on low subjects |
| Atria top spender in this layout (COM423_HO1) | 1.67 s | 100 % under a keyed presenter | none | on the chest, y ~1472, 68 px |
| Ours H1 / H2 / H3 | 2.07 / 2.03 / 2.03 s (within ±25 % of the reference) | 100 % under the keyed doctor | end shot only | white box, 84 px, one position (text lines y 1374-1621, on his chest) |

Soft-metrics gate (SKILL.md step 6):
- (a) frame 1 is the angle's place in motion, phone footage: H1 night street crowd, H2 a woman walking a Paris street, H3 a walking selfie in Rome. yes
- (b) expert keyed in a bottom corner from frame 1, talking; face centre ~63 % of the height, head and shoulders inside 4:5. yes
- (c) first cut at 2.0-2.8 s: H1 1.9 s, H2 1.9 s, H3 1.8 s. NO by 0.1-0.2 s (the hook lines are short: 5.5-7.5 s); listed for the user, not changed.
- (d) hook text 2-4 short lines, off or swapped by 3 s: two hits of 2-3 lines; swap at 2.8 s (H1), 3.8 s (H2), 4.7 s (H3: NO, the second hit waits for the ranking line). No red accent: the reference has none.
- (e) hook read ≤ 175 wpm, body ≤ 190: H2 167, H3 157, body 140-175 by section. H1 is 209 wpm on 18 words (5.5 s): over the line, under the reference's own 215 wpm, which the voice gate takes as the limit. Listed for the user.
- (f) expert returns full frame at each turn: NO. The brief asks for a corner cut-out the whole ad, and full-frame returns need 1080p clips (about twice the credits). Listed.
- (g) brand after the teardown: yes, Comfortwear is named at 43.8 s (H1), 42 % of the runtime.

Music (music gate): the bed is the one generated to the reference's measurements for COM556 v2 (Suno V4_5: lo-fi, sustained sub-bass, soft keys, 92 BPM, C major), mixed 14.6 dB under the voice, the reference's own level. 0 new credits.

Every "no" above: (c) first cut 0.1-0.2 s early, (d) H3's second text hit at 4.7 s, (e) H1 read speed, (f) no full-frame returns. None is fixed in v1; each is in the README's decisions list.
