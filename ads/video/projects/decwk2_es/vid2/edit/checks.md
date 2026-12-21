# DECWK2-VID2-ES checks (spanish-ads step 7)

Master: `vid2/out/DECWK2-VID2-ES_1080.mp4` (Drive https://drive.google.com/file/d/19mg-mp6o8eL2jetOUxLP4qh1QcQC9SFd/view), 1080x1920,
30 fps, 107.37 s (original 107.48 s, 720x1280). SRT: https://drive.google.com/file/d/1CQ8uvnUDsxB03nbgJdmlWTlaZMNvYEwU/view

| # | Check | Result |
|---|---|---|
| 1 | Cut list | Pass. Same 3,221 frames, nothing stretched. Detector 66 vs 62 cuts; the 4 unmatched (1010, 1048, 1157, 2564) have the same frame-difference profile in both files (18.5 vs 18.0, just at the 18 threshold). |
| 2 | Text elements beside the original (`qa/sbs_vid2_*.jpg`) | Pass. Hook 0-8.3 s, three stepped white boxes, 80 px, red on lines 1-2 as the original; sticker 88.9-101.3 s in place, 60 px; captions Title Case, two lines, 84 px (floor 83), centre y 1480. |
| 3 | OCR every 5th frame for leftover English | Pass: 645 frames read, 0 English hits. |
| 4 | Voice against the script | Pass. Whisper per take: every word; Whisper medium on number takes: 500,000, 30, 60% correct ("Pruébalos" heard as "Prueba los"). |
| 5 | Voice gender, tone, accent | Female (Sarah, 232 Hz vs 228 Hz, movement 3.6 vs 4.1 st), Mexican-accent tag. **Not confirmed by ear.** |
| 6 | Music and loudness | Pass. Original stem; -14.3 LUFS original, -14.4 ours. |
| 7 | Whole cut beside the original | Pass (sheets). |
| 9 | Speaking mouths | No on-camera narrator. Two b-roll women talk silently in the first 1.5 s (as in the original, their speech is not the voice-over): left as footage. |
| 8 | Where English was removed, full size (`qa/cover_vid2.jpg`) | Pass on 8 crops; clean plate 13% from other frames, the rest filled under and around the bigger Spanish captions (smooth grounds fully re-filled). |

Skechers: none (OCR and rival-shoe frames: New Balance, Hoka, On, Allbirds-style knit, left sharp). Nothing blurred.
Offer audit: VO 24 "garantía total de reembolso de 30 días", 27 "por fiestas: 60% de descuento y envío gratis", 28 "30 días", 29 "te devuelven todo"; sticker "60% DE DESCUENTO · ENVÍO GRATIS / GARANTÍA DE DEVOLUCIÓN 30 DÍAS". "For a limited time" removed.
