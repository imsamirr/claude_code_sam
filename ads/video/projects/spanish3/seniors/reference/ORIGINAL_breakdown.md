# 2026's Favorite Shoes For Seniors: study of the original (spanish-ads step 1)

Source: Drive file in the SPANISH3 folder, 720x1280, 30 fps, 149.0 s. Measured with cuts.py (frame-difference peaks), transcribe_ref.py (faster-whisper small.en, word times), ocr_ref.py + elements.py (every caption, frame-exact), and the contact sheets in build/sheets (whole ad at 1 frame / 2 s, hook at 2 fps).

## Quality bar

Reply-to-comment format: the question is the hook, the doctor answers with three non-negotiables, then pain b-roll (3D swelling feet), persona b-roll (teacher, grocery, kitchen) and the offer. Must keep: comment bubble hook; every b-roll shot in order with its cut; offer stickers and end card in the same design.

## Voice

male doctor character in a white coat (AI presenter), mature, energetic, ~200 wpm; on camera for the hook and sections between b-roll, small picture-in-picture over some b-roll. 31 sentences, 514 words, 216 wpm overall.

## Who speaks on camera

presenter speaks on camera 0-14 s, 54-58 s, 63-66 s, 89-98 s (PIP), 118-131 s: English lip movement throughout (no lip-sync asked)

## Text on screen

TikTok-style comment-reply bubble 0-6 s; body captions black Montserrat ExtraBold on white labels, 1-2 lines, centred, positions vary; top banner 'HOLIDAY SALE: 60% OFF SITE-WIDE / THE PERFECT GIFT FOR SORE FEET' 14.8-27.6 s; '60% OFF' sticker 127 s; gold 30-day money-back seal 130 s; red arrows (no text) 128-138 s; Christmas Sale end card from 139 s. 104 caption elements catalogued (build/elements.json: words, lines, box, first and last frame).

## Music

Music and effects bed under the voice for the whole ad; separated from the voice with Demucs htdemucs (build/stems/no_vocals.wav) and kept as it is.

## Shot list (97 shots; Spanish version keeps every one)

| # | in | out | length |
|---|---|---|---|
| 1 | 0.00 | 8.10 | 8.10 |
| 2 | 8.10 | 9.20 | 1.10 |
| 3 | 9.20 | 10.13 | 0.93 |
| 4 | 10.13 | 11.57 | 1.43 |
| 5 | 11.57 | 13.17 | 1.60 |
| 6 | 13.17 | 14.70 | 1.53 |
| 7 | 14.70 | 17.43 | 2.73 |
| 8 | 17.43 | 19.30 | 1.87 |
| 9 | 19.30 | 20.47 | 1.17 |
| 10 | 20.47 | 21.70 | 1.23 |
| 11 | 21.70 | 23.83 | 2.13 |
| 12 | 23.83 | 26.07 | 2.23 |
| 13 | 26.07 | 27.67 | 1.60 |
| 14 | 27.67 | 27.70 | 0.03 |
| 15 | 27.70 | 27.77 | 0.07 |
| 16 | 27.77 | 27.80 | 0.03 |
| 17 | 27.80 | 29.60 | 1.80 |
| 18 | 29.60 | 31.73 | 2.13 |
| 19 | 31.73 | 35.20 | 3.47 |
| 20 | 35.20 | 37.10 | 1.90 |
| 21 | 37.10 | 38.33 | 1.23 |
| 22 | 38.33 | 40.23 | 1.90 |
| 23 | 40.23 | 40.90 | 0.67 |
| 24 | 40.90 | 42.23 | 1.33 |
| 25 | 42.23 | 43.67 | 1.43 |
| 26 | 43.67 | 45.50 | 1.83 |
| 27 | 45.50 | 46.90 | 1.40 |
| 28 | 46.90 | 48.30 | 1.40 |
| 29 | 48.30 | 49.47 | 1.17 |
| 30 | 49.47 | 50.67 | 1.20 |
| 31 | 50.67 | 51.90 | 1.23 |
| 32 | 51.90 | 51.93 | 0.03 |
| 33 | 51.93 | 51.97 | 0.03 |
| 34 | 51.97 | 52.00 | 0.03 |
| 35 | 52.00 | 52.03 | 0.03 |
| 36 | 52.03 | 53.33 | 1.30 |
| 37 | 53.33 | 53.37 | 0.03 |
| 38 | 53.37 | 54.47 | 1.10 |
| 39 | 54.47 | 56.13 | 1.67 |
| 40 | 56.13 | 56.77 | 0.63 |
| 41 | 56.77 | 57.53 | 0.77 |
| 42 | 57.53 | 59.80 | 2.27 |
| 43 | 59.80 | 61.90 | 2.10 |
| 44 | 61.90 | 63.73 | 1.83 |
| 45 | 63.73 | 67.33 | 3.60 |
| 46 | 67.33 | 68.70 | 1.37 |
| 47 | 68.70 | 70.93 | 2.23 |
| 48 | 70.93 | 72.00 | 1.07 |
| 49 | 72.00 | 73.40 | 1.40 |
| 50 | 73.40 | 73.43 | 0.03 |
| 51 | 73.43 | 73.47 | 0.03 |
| 52 | 73.47 | 73.50 | 0.03 |
| 53 | 73.50 | 73.53 | 0.03 |
| 54 | 73.53 | 75.57 | 2.03 |
| 55 | 75.57 | 77.13 | 1.57 |
| 56 | 77.13 | 79.23 | 2.10 |
| 57 | 79.23 | 80.63 | 1.40 |
| 58 | 80.63 | 81.93 | 1.30 |
| 59 | 81.93 | 84.03 | 2.10 |
| 60 | 84.03 | 84.07 | 0.03 |
| 61 | 84.07 | 84.10 | 0.03 |
| 62 | 84.10 | 84.13 | 0.03 |
| 63 | 84.13 | 84.17 | 0.03 |
| 64 | 84.17 | 84.23 | 0.07 |
| 65 | 84.23 | 85.87 | 1.63 |
| 66 | 85.87 | 87.37 | 1.50 |
| 67 | 87.37 | 89.00 | 1.63 |
| 68 | 89.00 | 92.80 | 3.80 |
| 69 | 92.80 | 94.47 | 1.67 |
| 70 | 94.47 | 95.83 | 1.37 |
| 71 | 95.83 | 97.67 | 1.83 |
| 72 | 97.67 | 99.97 | 2.30 |
| 73 | 99.97 | 102.27 | 2.30 |
| 74 | 102.27 | 102.80 | 0.53 |
| 75 | 102.80 | 104.13 | 1.33 |
| 76 | 104.13 | 105.63 | 1.50 |
| 77 | 105.63 | 108.10 | 2.47 |
| 78 | 108.10 | 110.53 | 2.43 |
| 79 | 110.53 | 111.53 | 1.00 |
| 80 | 111.53 | 112.43 | 0.90 |
| 81 | 112.43 | 113.37 | 0.93 |
| 82 | 113.37 | 115.83 | 2.47 |
| 83 | 115.83 | 118.33 | 2.50 |
| 84 | 118.33 | 118.37 | 0.03 |
| 85 | 118.37 | 118.40 | 0.03 |
| 86 | 118.40 | 118.43 | 0.03 |
| 87 | 118.43 | 118.47 | 0.03 |
| 88 | 118.47 | 124.57 | 6.10 |
| 89 | 124.57 | 124.60 | 0.03 |
| 90 | 124.60 | 124.63 | 0.03 |
| 91 | 124.63 | 124.67 | 0.03 |
| 92 | 124.67 | 124.70 | 0.03 |
| 93 | 124.70 | 131.77 | 7.07 |
| 94 | 131.77 | 135.17 | 3.40 |
| 95 | 135.17 | 137.27 | 2.10 |
| 96 | 137.27 | 139.00 | 1.73 |
| 97 | 139.00 | 149.00 | 10.00 |
