# COM454_HO3 (fix discount): study of the original (spanish-ads step 1)

Source: Drive file in the SPANISH3 folder, 720x1280, 30 fps, 87.5 s. Measured with cuts.py (frame-difference peaks), transcribe_ref.py (faster-whisper small.en, word times), ocr_ref.py + elements.py (every caption, frame-exact), and the contact sheets in build/sheets (whole ad at 1 frame / 2 s, hook at 2 fps).

## Quality bar

Edited like a native social ad: hard cuts every 1-2 s on the beat of the words, literal b-roll for each phrase (toe box -> toes spreading, slip resistant -> wet floor), product shown in hand and on foot, captions on every word group. Must keep: the same shot order and cut points; the caption rhythm (a new label every 2-5 words); the offer graphics and end card in the same design.

## Voice

female podiatrist character ('Dr. Sarah Adams'), warm and conversational, on camera 0-24 s (talking head over a website screenshot in the hook, then seated with the shoe); voiceover over b-roll after that. 16 sentences, 256 words, 191 wpm overall.

## Who speaks on camera

0-16 s: presenter cut out over a ComfortWear product-page screenshot (lip movement in English); 16-24 s: presenter seated on camera (English lip movement); 24 s on: b-roll, no lips except short UGC clips

## Text on screen

hook captions: white Montserrat Medium on translucent dark labels, lower left (0-16 s); title box 'BEST HSA/FSA HACK FOR NURSES' white heavy caps on black, mid frame (0-16 s); website bar 'HSA/FSA ELIGIBLE | END-OF-YEAR SALE UP TO 40% OFF' (stale 40%); body captions: black Montserrat ExtraBold on white rounded labels, 1-2 lines, centred, position moves per shot; lower third 'Dr. Adams, DPM / PODIATRIST PHYSICIAN' types on at 16.5 s; '60% OFF' sticker 59 s; 'FREE SHIPPING' red burst 62.7 s; Christmas Sale end card from 77 s. 65 caption elements catalogued (build/elements.json: words, lines, box, first and last frame).

## Music

Music and effects bed under the voice for the whole ad; separated from the voice with Demucs htdemucs (build/stems/no_vocals.wav) and kept as it is.

## Shot list (49 shots; Spanish version keeps every one)

| # | in | out | length |
|---|---|---|---|
| 1 | 0.00 | 16.33 | 16.33 |
| 2 | 16.33 | 16.37 | 0.03 |
| 3 | 16.37 | 16.43 | 0.07 |
| 4 | 16.43 | 16.47 | 0.03 |
| 5 | 16.47 | 16.53 | 0.07 |
| 6 | 16.53 | 24.20 | 7.67 |
| 7 | 24.20 | 24.23 | 0.03 |
| 8 | 24.23 | 24.30 | 0.07 |
| 9 | 24.30 | 24.33 | 0.03 |
| 10 | 24.33 | 24.40 | 0.07 |
| 11 | 24.40 | 25.70 | 1.30 |
| 12 | 25.70 | 27.70 | 2.00 |
| 13 | 27.70 | 30.03 | 2.33 |
| 14 | 30.03 | 31.23 | 1.20 |
| 15 | 31.23 | 33.83 | 2.60 |
| 16 | 33.83 | 35.60 | 1.77 |
| 17 | 35.60 | 36.83 | 1.23 |
| 18 | 36.83 | 39.23 | 2.40 |
| 19 | 39.23 | 40.27 | 1.03 |
| 20 | 40.27 | 42.13 | 1.87 |
| 21 | 42.13 | 43.07 | 0.93 |
| 22 | 43.07 | 44.07 | 1.00 |
| 23 | 44.07 | 45.87 | 1.80 |
| 24 | 45.87 | 47.03 | 1.17 |
| 25 | 47.03 | 47.07 | 0.03 |
| 26 | 47.07 | 47.10 | 0.03 |
| 27 | 47.10 | 47.13 | 0.03 |
| 28 | 47.13 | 47.17 | 0.03 |
| 29 | 47.17 | 47.23 | 0.07 |
| 30 | 47.23 | 50.83 | 3.60 |
| 31 | 50.83 | 55.77 | 4.93 |
| 32 | 55.77 | 58.67 | 2.90 |
| 33 | 58.67 | 59.07 | 0.40 |
| 34 | 59.07 | 60.27 | 1.20 |
| 35 | 60.27 | 63.57 | 3.30 |
| 36 | 63.57 | 65.47 | 1.90 |
| 37 | 65.47 | 66.63 | 1.17 |
| 38 | 66.63 | 66.67 | 0.03 |
| 39 | 66.67 | 66.73 | 0.07 |
| 40 | 66.73 | 66.77 | 0.03 |
| 41 | 66.77 | 66.83 | 0.07 |
| 42 | 66.83 | 68.83 | 2.00 |
| 43 | 68.83 | 70.70 | 1.87 |
| 44 | 70.70 | 72.67 | 1.97 |
| 45 | 72.67 | 73.77 | 1.10 |
| 46 | 73.77 | 75.07 | 1.30 |
| 47 | 75.07 | 77.47 | 2.40 |
| 48 | 77.47 | 77.50 | 0.03 |
| 49 | 77.50 | 87.53 | 10.03 |
