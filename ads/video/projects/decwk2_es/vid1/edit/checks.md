# DECWK2-VID1-ES checks (spanish-ads step 7)

Master: `vid1/out/DECWK2-VID1-ES_1080.mp4` (Drive https://drive.google.com/file/d/14fMHcXRZcIfRik3-HrNcyAMtrAmrMfQ_/view), 1080x1920,
30 fps, 169.67 s (original 169.76 s, 720x1280), h264 + AAC. SRT: https://drive.google.com/file/d/15_PGYMn6xcojY9IZPAxx77NA2y560ecR/view

| # | Check | Result |
|---|---|---|
| 1 | Cut list beside the original's (`tools/cuts.py`) | Pass. Same 5,090 frames, no stretched span. Detector: 96 cuts in the original, 93 in ours; the 3 "missing" (frames 4644-4646) sit in a fast-motion run after the cut at 4643, where both files have the same frame-difference profile (19.4/20.0/19.5 vs 18.1/19.7/19.7): a threshold effect, not a changed cut. |
| 2 | Text elements, original beside Spanish (`qa/sbs_vid1_*.jpg`) | Pass. Hook banner 0-7.6 s same place and style, three lines instead of two (80 px floor, boxes widened to cover the English); pills on the same shots and frames (start fixed to the shot cuts 1920/2227/2733/3053/3509 after the first render showed them on the white "3"/"2" cards), 62 px; sticker 159.3-164.5 s, two lines at 60 px; captions 86 px (floor 83), same centre y 1470, same karaoke yellow. |
| 3 | OCR every 5th frame for leftover English (`tools/qa_english.py`) | Pass: 1,018 frames read, 0 English hits. |
| 4 | Spanish voice against the script | Pass. Whisper small per take (`build/vo/vo.json`): every word, numbers heard as digits; Whisper medium on every take with a number (`tools/numcheck.py`): 1,200, 5, 8, 3.8, $140 ("140 dólares"), 4.6 (heard on the isolated first 2 s), 5.9, 6.7, 9.1, 500,000, 60%, 30 all read correctly. |
| 5 | Voice gender, tone, accent | Female like the original (Sarah, 219 Hz vs 204 Hz, movement 3.3 vs 2.8 st); `[Mexican Spanish accent]` tag; no vosotros, Latin American words. **Not confirmed by ear.** |
| 6 | Music and loudness | Pass. Original music/effects stem (Demucs) at its own level; voice matched to the original voice stem's loudness (-4.1 dB); integrated -14.2 LUFS in both files. |
| 7 | Whole cut beside the original | Pass on the sheets (1 frame / 2 s, `qa/sbs_vid1_1..5.jpg`): same shots, order and graphics; only voice, text and the podiatrist's mouth differ. |
| 9 | Speaking mouths at 3 fps beside the original | Pass. All 10 podiatrist shots (38.3 s, 1,148 frames) lip-synced (Kie volcengine, `qa/lip_faces_3fps.jpg`, `qa/lip_D00110.jpg`): same face, framing and hook text, mouth follows the Spanish; jump scan on every clip: no flags (median frame diff 0.5-1.4). No exceptions. |
| 8 | Where English was removed, full size | Pass after two fixes found on full-size crops (`qa/cover_vid1_v1.jpg`, `qa/ringfix.jpg`, `qa/pillfix.jpg`): a pale letter contour at 98 s ("and cause") and pill corners showing under the Spanish pill. Fix: on smooth ground the whole letter mask is Telea-filled, residual contours inside and just outside the mask are re-filled, pills cover the English pill +4-6 px. No smudge seen on the checked frames. |

Skechers: none in the ad (no Skechers text in the OCR of every 2nd frame; rival shoes New Balance, Brooks, Hoka, On, Puma insole, Aetrex box seen and left sharp). Nothing blurred.
Offer audit (house_style): VO 37 "Por fiestas: 60% de descuento", 38 "30 días o te reembolsan todo"; sticker "OFERTA DE FIESTAS · 60% DE DESCUENTO / ENVÍO GRATIS · GARANTÍA DE 30 DÍAS". No 45 days, no Black Friday, no end date.
