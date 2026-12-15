# COM511: COM55 recut, expensive shoes first

Final code COM511 (user, 2026-12-14). Built first as "COM55R" while COM511 held the podiatrist-ranking ad; that ad is now COM514
(`projects/com514`). Everything here was re-keyed from COM55R to COM511: this folder (was `projects/com55r`), the review rows
COM511-H1..H3-v1 (superseded) and -v2 (current), and the Drive file names.

- Script page: Notion 42f23caff44480b1a52fd1037398f590 (hooks, re-record list, "Samir to confirm" notes). Card: 43623caff4448162bd0ffb1c1d572591.
- Source: live COM55, Meta ad 120249091946750335 (76 s), pulled with Atria analytics_ad_get (1 credit). Not in the repo's weekly folders (sheets there are uncommitted).
- Every word comes from the script page (StefanBrain copy), used as written. Nothing was rewritten here.

## What was built (per hook, about 72–75 s)
| Time (H1) | Section | Picture | Sound |
|---|---|---|---|
| 0:00–0:04.9 | Hook H1/H2/H3 | Her own take 0:39.4–0:43.45 lip-synced to the new line (Kie volcengine/video-to-video-lip-sync, lite, reverse loop); old caption painted out; headline (page wording, title case) in the lap area 0–3 s; the four rival cut-outs (Hoka, Brooks, Vionic, Orthofeet, lifted from COM55 frames, logos already blurred there) pop at chest height on "four"/"walking shoes"; punch-in at 3 s | cloned voice (below) + COM55 bed |
| +5.6 s | Hoka Bondi 3/10 | COM55 frames 238–407 (0:07.933–0:13.567) as recorded | original |
| +24.6 s | Brooks 4/10, Vionic 4/10, Orthofeet 3/10 ($200), ComfortWear 10/10, "Why 10/10…" | COM55 frames 566–1305 (0:18.867–0:43.5), one continuous take as recorded | original |
| +4.5 s | Firm arch support | COM55 0:43.5–0:48.033 as recorded | original |
| R1 | Wide toe box … especially … bunions or arthritis | COM55 toe shot (its burned captions are the same words and land on the new VO within 0.01 s) then the owned bunion 3D animation on navy | re-recorded |
| R2 | Elastic no-tie laces … heel pull tab … just pull the tab | Drive "senior showing non-tie feature" close-up, then "senior putting on CW shoes" | re-recorded |
| | Slip resistant sole | COM55 0:57.367–0:58.533 as recorded | original |
| R3 | Stretch-knit upper … swell by the afternoon | Brenda "stretching knit upper", then "OSCS Senior happy wearing new shoes" | re-recorded |
| R4 | Women across the country have already switched | "5 star reviews" screen recording, cropped below its old "July 4th Summer Sale – Up to 40% Off" bar | re-recorded |
| R5 | 60% off sitewide + free shipping, 30-day money-back guarantee | live home page photo (captured 2026-12-14, gift/"buy 2" lines and countdown out of frame) with 60% OFF + FREE SHIPPING sticker; pink-cardigan senior with the burgundy pair + gold 30-DAY MONEY-BACK GUARANTEE seal | re-recorded |
| End | Link is below | end card: HOLIDAY SALE / 60% OFF SITEWIDE / + FREE SHIPPING / HSA/FSA ELIGIBLE / gold 30-day seal / SHOP NOW + arrow, over a senior holding our shoes | original "Link is below" |

Skechers and New Balance are gone. COM55's music bed was separated from her voice with Demucs (htdemucs) and runs under every re-recorded line and the hook.

## Voice
- ElevenLabs key cannot clone (no voices_read / voices_write), so the doctor's voice was cloned on Kie `bytedance/seed-audio-1-5-text-to-audio` with one reference file (her 0:29.8–0:43.4 take; several reference files fail with "Invalid reference audio").
- 3–9 takes per line, picked by WeSpeaker ResNet34 similarity to her real takes (`edit/spk.py`, `edit/score_takes.py`) plus an exact-words whisper check: 0.78–0.88 against her own take-to-take 0.80–0.85. Pauses capped and sped 1.15–1.25x to 165–190 wpm (hooks under 180), levelled and EQ-matched to her recording (`edit/make_vo.py`, `edit/eq_vo.py`). Chosen by measurement, not heard.

## Files
- `edit/build.py` compositor (plan / render), `edit/deliver.py` (-15 LUFS), `edit/kie_task.py` (Kie market jobs), `edit/vo_lines.json` (the page's words), `vo/words.json`, `vo/vo_report.json`.
- Media (not in git): reference/COM55.mp4, gen/vo, gen/lip, vo/*.wav, stock/lib (Drive library pulls by `edit/pull_lib.py` from `build/libindex.json`), stock/site, stock/cutouts, out/.

## Spend
- Atria: 1 credit (analytics_ad_get). Revana: $0 (balance $0.33, too little for any job). VidLab: $0.
- Kie: voice tests and takes 127 credits, lip-sync 136 credits (3 hooks): about 263 credits (balance 19,270.95 -> 19,007.77).



## Hook check against the source (house_style, check of 2026-12-14)
COM55's first 3 s: studio, silent white-box headline over a blurred shoe, the doctor small and pointing; first score at 2.5 s.
- H1/H2/H3: same camera type (studio, the same doctor seated), not calmer: she speaks the line from frame 1, the headline box sits in the lap area 0–3 s (face clear), the four rival shoes pop at chest height on "four" (H1 0.9 s, H3 4.8 s) or "walking shoes" (H2 4.2 s), punch-in at 3 s. H3's line runs 7.8 s, so its first score lands at about 8 s (COM55: 2.5 s).

## Offer audit (every offer, guarantee and date on screen or in VO)
- VO: "60% off sitewide plus free shipping, backed by a 30-day money-back guarantee" (R5). No "40%", "45 day", "Under $60", "500,000" or "only shoe on this list" left: COM55 0:62.8–0:72.6 is not used.
- Sticker: 60% OFF / + FREE SHIPPING. Badge: 30-DAY MONEY-BACK GUARANTEE (R5 and end card). End card: HOLIDAY SALE / 60% OFF SITEWIDE / + FREE SHIPPING / HSA/FSA ELIGIBLE / SHOP NOW.
- Home page photo: crop below "Shop Sale Now", so no countdown, "+ FREE GIFTS" or "BUY 2 PAIRS". Reviews recording: cropped below its "July 4th Summer Sale – Up to 40% Off" bar. No dates anywhere.
- Kept as recorded (Samir to decide): "$200" for Orthofeet. Doctor name: none on screen or in VO.

## v3 (2026-12-15, the user's four notes)
- No spoken hook: the ad opens on COM55's Hoka score; each hook is the page's headline on that shot for 0–3 s (`HOOKS`, `HEAD_SECS`). The cloned hook lines and lip-syncs (gen/lip) are no longer used; the body re-records still are.
- Every caption redrawn (`ORIG_CAPS` for COM55's frames, `CAPS` for the re-records): black Montserrat-800 72 px on white boxes at y 1381; COM55's burned captions painted out first (`clean_caption_band`, limited to the old caption's own box). Full brand names, digits for numbers.
- Punch-ins between scores (`ZOOM`). Every hook is 67.8 s.
- Review: COM511-H1..H3-v3 (v2 superseded; v1 rows and assets deleted for platform space). Drive folder holds only v3.

## v4 (2026-12-15, "the hook is separate from the rating")
- The hook is its own 2.6 s shot before any rating: COM55 frames 0–76 (the doctor pointing up at a headline over a blurred ComfortWear shoe), each hook's page headline drawn over COM55's (`hook_headline_layer`). The Hoka score then runs with captions from its first word. Every hook is 70.4 s.
- Review: COM511-H1..H3-v4 (v3 superseded; v2 rows and assets deleted for platform space). Drive folder holds only v4.
