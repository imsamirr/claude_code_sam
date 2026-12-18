# COM563 original: COM483 H2 ("plus-sized women STOP packing Hokas for Disney"), 298.1 s, 1080x1920, 30 fps

Source: Drive folder from the COM483 card (https://drive.google.com/drive/folders/1Y-DXHh65TEtiG1EbwU7w2pVAwNo_IbVW), `COM483_H2_final.mp4` (= the brief's 5-min reference). Our own engine cut (`../com483`), so the Spanish version is rebuilt from the same EDL: same 101 shots, same sources, same in-points, same text system (`edit/edl563.py` keeps every COM483 tuple and only swaps the anchor phrase for the matching Spanish words).
Study files: `reference/sheets/ref_01..02.jpg` (1 frame / 3 s, whole ad), `reference/ref_ocr.json` (OCR every 0.5 s), `reference/COM483_H2_asset_sources.csv` (cut list with in-points and rights).

## Quality bar
- Live-action edit: an AI podiatrist (man ~50, blue scrub cap, light-blue clinic coat over navy scrubs, bright clinic) cut out bottom-left over Disney UGC for the whole hook (raised "stop" hand), then full frame at each "we tested" turn, holding our shoe at the reveal, the offer and the CTA.
- Hard cuts, median ~2 s; real UGC of each rival shoe first, then a tester in the park; generated testers for the failure beats; our shoe as owned footage.
- What our Spanish cut must also do: (1) the doctor speaks every on-camera line in Spanish, (2) the same shot list in the same order with cuts on the same words, (3) the same text system in Spanish.

## Shots (101 in H2; the hooks share the body)
Hook 0-12.9 s: park walk (plus-size woman), Crocs in hand, crowd, Hoka on a table, sore-leg rub; doctor cut-out bottom-left (keyed green take) the whole time. Body: P1 walking problem (doctor 2.9 s + 8 park shots), P2 test intro, P3 On Cloud (doctor + label + shoe image, 11 shots), P4 Hoka (doctor + label, 16), P5 Skechers (doctor + label, 13; Skechers logos blurred), P6 reveal (doctor holding our shoe + 7), P7 three features (supers), P8 result, P9 offer (doctor + HSA scene), P10 guarantee + CTA (doctor) + end card.

## Text elements (from OCR)
| time (s) | element | position | style |
|---|---|---|---|
| 0-3.0 | hook label "plus-sized women STOP packing Hokas for Disney" | top, y 314-770, centred, max 940 px | Montserrat 900, red (236,28,36), dark outline, light shadow |
| whole ad | subtitles, 2-4 words | y 1300 over B-roll; 1500 under rival shoe; 1560 under held shoe / hook | Montserrat 800 62 px, white, soft black outline, sentence case, max 2 lines |
| 44-47.5 / 80.5-84 / 131.5-135 | rival label "On Clouds ($150)", "Hokas ($165)", "Skech*rs ($80)" + background-free shoe | y 836-980 over the doctor's chest, shoe under it | yellow (255,214,10), black outline, 60 px |
| 195.5 / 209.5 / 231 | "1. ARCH SUPPORT", "2. WIDE TOE-BOX", "3. NON-SLIP GRIP" | top, y ~355-410 | white, navy outline, 60 px |
| 293.5-298 | end card "HOLIDAY SALE: / 60% OFF SITEWIDE + FREE SHIPPING / 30-DAY MONEY-BACK GUARANTEE / HSA/FSA ELIGIBLE 👇" + pulsing red arrow | y ~470-650, white rounded box | red lines + black lines |
Footage text (left as footage): BONDI 9 on a Hoka, "Happiest Place on Earth" sign, "RESORT SHUTTLE" in a generated scene, the ComfortWear logo on box, bag and insole.

## Voice and music
- Male doctor, ElevenLabs Eric (eleven_v3), ~150 Hz, about 160-175 wpm, three body takes + one hook take.
- Music: Suno bed (calm pad/piano, ~62 BPM, C major) 15 dB under the voice; `gen/music/bed_0+1` crossfaded = the same bed.

## Speakers on camera
Only the doctor: hook PiP (whole hook) and full-frame lines in P1, P3, P4, P5, P6, P9, P10 (step 5 lip-sync list).
