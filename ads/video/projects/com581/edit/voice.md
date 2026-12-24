# COM581 voice
Original speaker: Dr. Brown, male, middle-aged (ElevenLabs "Eric" on COM494). Demucs vocals stem 4-64 s: median 168.6 Hz, 10th percentile 119.2 Hz, range 15.1 st, spectral centroid 1,364 Hz.
Gate (`edit/voicetest.py`, `edit/voicetest/results.json`): ten stock male voices x two Latin American tags on the first body sentences + "Gracias por los zapatos" (c/z test words).

| Voice + tag | median Hz | p10 | centroid | wpm | words heard |
|---|---|---|---|---|---|
| ORIGINAL | 168.6 | 119.2 | 1364 | | |
| Eric mx | 155.5 | 116.0 | 1367 | 159 | 0.975 |
| Eric la | 156.4 | 117.8 | 1302 | 152 | 1.0 |
| Bill la | 146.8 | 107.6 | 1425 | 154 | 1.0 |
| Bill mx | 143.0 | 108.6 | 1421 | 149 | 1.0 |
| Daniel mx | 139.3 | 100.4 | 1531 | 161 | 1.0 |
| George mx | 136.1 | 98.5 | 1295 | 147 | 1.0 |
| Will, Roger, Chris, Callum, Liam, Brian | 95-128 | | | | 0.975-1.0 |

Chosen: **Eric + "[natural Mexican Spanish accent]"**: the same voice as the English Dr. Brown (same person on screen), 1.3 semitones below the original in the test, same spectral centroid, nothing young about it; the brief: "a Latin American male voice (neutral Mexican is fine)". Accent of the voice: Mexican (tag); Whisper wrote "zapatos" and "gracias" with s/z as expected; no Spain forms are in the script. Not confirmed by ear.
Takes (`edit/make_takes.py`, `edit/vo.py`, `vo/vo.json`): one take per sentence, 3 seeds each (5 for eight lines), picked by exact words (Whisper medium, numbers and prices compared as words), then pitch within 1.5 st of the body median, then a natural raw pace (115-195 wpm). Result: all 46 lines word-exact; body median 166.7 Hz (0.2 st under the original); per line -1.6 to +1.2 st (P5d -1.6, P7e -1.5 are the two at the edge, both lower); tempo 1.00-1.10x; pauses over 0.30 s cut to 0.28 s.
Sent to the voice only: prices and numbers in words ("ciento sesenta y cinco dólares", "veinte mil", "cuarenta por ciento"), "HSA y FSA" as "hache ese a y efe ese a", Hoka as "Hóhka" (heard as "Hoka" / "Joka" = HOH-kah), Comfortwear as one word (heard "Comfortwear"). Brand lines heard: "los Nike Air Max", "los OnCloud", "los Hoka", "los Brooks Ghost", "los Skechers".
