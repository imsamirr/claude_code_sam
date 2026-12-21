# COM556 v2: reference-match gate (Kyro369v2 hook 2 vs COM556 H1)

Reference: `reference/REF_kyro369v2_h2.mp4` (the parent; the review comment's attached video could not be read through the Notion connector).
Sheets: `qa/sbs_<n>_<section>.jpg` (reference top row, ours bottom row, one frame per 2 s), `qa/hook_ref_2fps.jpg` vs `qa/hook_H1_2fps.jpg`.

| Section | Reference | Ours (v2) | Match |
|---|---|---|---|
| Hook scenes | night street with suitcases → Sagrada Família stairs → creator holding the shoe → walking selfie | H1: same three source clips in the same order (IMG_5322, IMG_4459, reference beat at 5.75 s) → walking selfie IMG_4350. H2/H3: same pattern (night street / landmark / creator holding shoe / Europe walk) with different clips | yes |
| Hook text | black caps on a white box, top 19–30 %, 2 beats: question + "RESULTS WERE EMBARRASSING" | same system, StefanBrain words, 2 beats, box at y 360; beat 2 box covers the burned reference box (y 381–554) | yes |
| Hook VO | "We tested four of the most popular travel shoes…" | "We tested four popular travel shoes for flat feet…" (StefanBrain) | yes |
| Nike | white Air Max on feet, in hand, at dinner, then pain b-roll | POV Air Max on cobblestones (generated from a real Air Max frame), Air Max Excee in hand, white Nike in hand; no other brand | yes, brand-exact |
| Hoka | Hoka Clifton/Bondi on feet, in hand, side-roll b-roll | Hoka Bondi/Clifton only (POV, store, on feet, in hand, lit product) | yes, brand-exact |
| Skechers | white/navy Skechers slip-ons, logo blurred | Skechers memory-foam only (a nurse holding a non-Skechers shoe was swapped for the Skechers POV in the final QA), all marks blurred (tracked + auto tag blur) | yes |
| ComfortWear reveal | flash reveal on our shoe, testers walking | flash reveal on purple ComfortWear, walking b-roll, foot graphics | yes |
| Payoff / offer | selfie walkers, site, end card | selfie walkers, site hero (cropped below the gift banner), sticker, end card | yes |
| Captions over subject | no | no (cap top on hand/shoe shots) | yes |
| Creator text on TikTok/YouTube clips | none | none: per-shot OCR (`edit/ocr_shots.py`) shows only shoe brand marks and real street signs; master OCR per final below | yes |
| Median shot | 2.33 s (scene detect, 67 cuts) | 1.77 s (103 cuts), −24 % | inside ±25 % |
| Music | lo-fi bed, sustained sub-bass + soft keys, C major, ~76 BPM feel, 14.6 dB under VO; energy sub 69 % / bass 20 % / mid 11 % | Suno lo-fi chill-hop bed, C major 92 BPM, sub 40 % / bass 28 % / mid 32 %, mixed 14.6 dB under VO | close (v1 was bright acoustic, 103 BPM D major, mid 69 %) |

Known differences: the same creator clip appears twice at different moments in a few places (Y165 ×3, lyssamariexo ×2, run.ant.run ×2, Y213 ×2) because brand-exact footage of these three models is thin.

## Soft-metrics gate (SKILL.md step 6)
- (a) frame 1 persona in motion: reference opens on a walking night street with suitcases (traveller POV); ours copies it. Reference rule wins.
- (b) expert keyed in a corner: no expert in this format (reference has none).
- (c) first cut 2.0-2.8 s: H1 2.5 s (Sagrada), H2 ~2.4 s, H3 ~2.3 s. yes.
- (d) hook text 2-4 lines, swapped by 3 s: H1 question box is 4 lines and stays to 5.7 s like the reference's; no red accent (reference has none). Reference rule wins.
- (e) hook ≤175 wpm: H1 178, H2 175, H3 177 (whisper words). H1/H3 are 2-3 wpm over: listed for the user, not re-voiced.
- (f) expert returns: n/a.
- (g) brand after the teardown: "Then we tested ComfortWear" after all three rivals (~47 %). yes.
