# COM552 v1 checks
| # | Check | Result |
|---|---|---|
| 1 | Cuts vs original (scene filter 0.25) | 46 vs 45 detections; same shots in the same order (1 frame / 2 s sheet beside the original). Length 102.4 s (original 104.3 s: 1.9 s of the end-card intro dropped so the old 40 % / 45-day card never shows) |
| 2 | Captions | Copied pixel for pixel from the original (OCR track + box mask, edit/caps.py) on top of every layer; the two guarantee captions re-set in Montserrat SemiBold 600 in the same box style (font matched by overlay, work/fonttest.jpg) |
| 3 | Offer audit | VO: "30 days" (was 45), "Wear them on your shifts" (was "Most brands panic at 30"). Captions: same. End card: HOLIDAY SALE, 60% OFF SITEWIDE, 30 DAYS money-back badge, FREE SHIPPING (original badge, typo "FOR ALL ODERS" kept), DOCTOR-RECOMMENDED, HSA/FSA ELIGIBLE. No other offer, %, date, ship speed or guarantee anywhere |
| 4 | Voice vs script | Whisper transcript of the new voice matches the script; "by hour six" confirmed on a 52-56 s re-check |
| 5 | Voice | Adult male like the reference (112 Hz vs reference 131 Hz); chosen by measurement, not heard |
| 6 | Loudness | -15.8 LUFS integrated, peak -1.3 dBFS (loudnorm target -15 / -1.5 dBTP, limited by true peak) |
| 7 | Shoe cut-outs | Same shoes, same swap frames (0/212/457/654/956/1146); scaled 0.8-1.0 and moved down so they sit at the baby's chest, under his chin (the baby's chin is lower than the doctor's); v2: Hoka, Crocs, Nike, Brooks logos restored and readable; Skechers shows no readable logo (as in the winner) |
| 8 | PiP | Doctor removed (one isnet mask per shot, b-roll inpainted where the baby does not cover); full-size checks at 43.3 s and 63.3 s: no trace of him. Not inspected on every frame in motion |
| 9 | Lip-sync clips | 11 Kling avatar clips, no internal scene cuts (scene filter), consistent baby across clips (1 fps sheet of F6, P3) |
| 10 | 4:5 safe area | All captions/CTA unchanged from the original (y 795-1060 of 1280 = 1192-1590 of 1920); end-card additions at y 1066 x1.5 = 1599 < 1635 |
