# COM500 "OCTWK4_VID4 Plus-size holiday shopping" (iteration, Christmas Sale) — v1

Card: https://app.notion.com/p/43823caff444813e8d4bf2f05126adcc · Brief: https://app.notion.com/p/42923caff44481de8575ff2a219cc43a (Strategist Mica)
Base ad: OCTWK4_VID4_JACK_GeneralOverweightParkDay_Hook2 (Drive folder 1AwVt-kfz6Sj2BSa1MoplW_3I4XZuwX32, `2026s_Favorite_Shoes_For_Disney_Trips_4_SOURCE.mp4`; the card's "Base ad" comment attachments cannot be downloaded through the Notion connector, so this is the same ad from Drive). Study: `reference/REF_breakdown.md`.

- **Format:** live action, dr-video-editing skill. 3 hooks (real b-roll only, super 0-3 s), one body, ~1:52 per video (brief target ~2:15; the brief's script read at a natural pace is 1:47 of voice).
- **Copy:** StefanBrain (project "Comfortorthowear Launch", chat chat_9c5a70b671934568a1d03d501ced7c98). The brief's script is StefanBrain's; its claims pass changed five lines (`edit/sb/COM500_script.md`). Persona: plus-size women, problem aware, holiday shoppers.
- **Voice:** ElevenLabs eleven_v3 "River", the closest of 19 voices to the base ad's podiatrist (DISNEY4/COM505 `voice_match.py`: 190 Hz vs 195 Hz). Chosen by measurement, not heard. Hooks 161-167 wpm (H1 re-read with "[speaking slowly and calmly]"), body 167/189 wpm.
- **Podiatrist:** the base ad's podiatrist (same woman, white coat, bookshelf office) from the clean DISNEY4 kling avatar renders of her (`gen/docsrc`, re-downloaded from their Kie URLs), re-mouthed to our VO with Kie `volcengine/video-to-video-lip-sync` (lite), one job at a time (`gen/mk_lip.py`, `gen/lip_seq.sh`). Body only, never in a hook (brief). Split shots copy the base ad: the 2D foot animation on top, the podiatrist keyed (green) small at the bottom-left.
- **Animation:** the base ad's own 2D foot/shoe animation (foot steps, impact arrow, "FOAM FLATTENS", "ARCH DROPS") taken from the source frames, top 60 % redrawn on its floor colour; the owned 3D skeleton-in-shoe render (Drive MISC B-ROLL/Plantar Fasciitis/scene 2 render) for the built-in arch line.
- **Footage:** Larissa (the base ad's plus-size creator; Drive New Content/2025/Larissa content incl. "Nov 2025/615 bfcm"), Drive MISC B-ROLL (overweight lady set, foot pain, product hands-on), base-ad frames for four shots (swollen feet, heel hold, bench with bags, thumb press; 1.34x punch-in from the top pushes its old caption out), TikTok creator clips (`edit/tiktok_sources.tsv`: Hoka walls, On/Hoka foam squeeze, mall crowd), Mixkit free-licence stock (mall atrium, shoppers in a store), live-site product photos (colourway pan, 2026-12-17).
- **Edit:** `edit/build.py` (COM527's builder + ANIM split shots, keyword colours, offer cards, arrow) and `edit/edl500.py`. Captions = base ad system (black bold on white rounded boxes, red negatives/numbers, blue brand/features) at the 84 px house size; hook super = base ad label look (white caps on navy, yellow key word), 0-3 s, no captions under it. Hard cuts; flash into the reveal; zoom blur into the arch and knit lines. Offer cards from the brief in Part 7; the last card + red arrow is the end card (the base ad had none). Music = the base ad's own music stem (Demucs `htdemucs` no_vocals of the source), ~15 dB under the voice.

## Gaps (footage)
No real footage of plus-size women inside a mall exists in Drive, and two TikTok sourcing agents (~60 searches) found none either: no mall bench with bags, no walking a mall with bags, no parking-lot car shot, no festive plaza. The brief forbids AI-generated people. Used instead: a public-seating heel rub (slim woman) for the H3 bench line, the base ad's park bench with bags for the body bench line, Larissa at home and at her car for the persona, real crowded Christmas-mall phone footage and stock for "everyone else shops". A plus-size mall pickup (bench with bags, mall walk with bags, car trunk) would lift all three hooks.

## Rebuild
`python edit/libindex.py` -> `python edit/pull.py edit/pull1.txt` (+ pull2, pull3) -> TikToks from `edit/tiktok_sources.tsv` (`scripts/tt_pull.sh`) -> Mixkit ids in edl (stock/mix_<id>.mp4 = https://assets.mixkit.co/videos/<id>/<id>-720.mp4) -> base ad SOURCE.mp4 to reference/ -> `gen/docsrc` from disney4/gen/doc/tasks.json URLs -> lip-sync clips from `gen/doc/_log.json` URLs -> Demucs music -> `python edit/build.py render H1|H2|H3` -> `python edit/finish.py H1 H2 H3`.

## Hook check (house_style 2026-12-14, first 3 s beside the base ad's, build/hooks.jpg)
Base ad: phone selfie of a plus-size woman walking outdoors at the destination, candid, label on top, picture changes at 4 s.
- H1: plus-size woman (Larissa) at home pulling off her sneaker and rubbing her foot (phone, pain: stronger than the base) -> real crowded Christmas mall at 2.7 s. Super 0-3 s.
- H2: plus-size woman getting out of bed in foot pain (phone, pain) -> Larissa lying exhausted at 2.6 s.
- H3: woman on public seating rubbing her heel (phone, pain; slim, no plus-size mall footage exists) -> crowded Christmas mall at 1.7 s.
Same camera type as the base ad, equal or higher intensity; H3's opener is not plus-size (footage gap above).

## Checks
- Every borrowed/library/creator shot scene-cut checked inside its window (`edit/cutcheck.py`): clean after three in-point/speed fixes.
- Base-ad shot boundaries from scene detection; no borrowed shot crosses a cut; old captions out of frame (1.34x from the top).
- Skechers: none on screen. Hoka / On logos stay sharp (rule: only Skechers is blurred).
- Doctor name: none anywhere (no lower third; the base ad has none).

## Offer audit (live site 2026-12-17: Christmas hero, product $79.95 compare-at $200 = 60% off, HSA/FSA, free-shipping countdown)
| Where | What | Matches |
|---|---|---|
| VO P7, captions | "Christmas Sale ... 60% off sitewide with free shipping, and HSA/FSA eligible" | yes |
| VO P7, captions | "feel the difference in 30 days, get 100% of your money back" | yes (30 days) |
| Card P7 | CHRISTMAS SALE: 60% OFF | yes |
| Card P7 | FREE SHIPPING / HSA/FSA ELIGIBLE | yes |
| Card P7 | 30-DAY MONEY-BACK GUARANTEE / 100% RISK-FREE | yes |
| Card P7 (end) | TAP BELOW TO SHOP / 60% OFF CHRISTMAS SALE | yes |
| Colourway pan | live product photos, no prices or banners | n/a |
| Borrowed base-ad frames | captions cropped out; none of its "Black Friday" / "free gifts" lines used | yes |
No 45 days, no Black Friday, no free gifts, no end date, no shipping speed, no doctor name.

## Delivered (v1, 2026-12-17)
- Drive "(in review)": https://drive.google.com/drive/folders/1hwNW4TXigYSkt_VgKBknl2oYcxQC9Y81 (COM500_H1/H2/H3_final.mp4 1080x1920 -15.2 LUFS 112.6 / 113.0 / 111.8 s, SRTs, H1 licence sheet; sizes verified).
- Review platform rows COM500-H1/H2/H3-v1 (status in_review) carry the Drive file links: the asset upload was refused (store full at 1 GB); nothing was deleted.
- Card: In Review, Frame Link = the Drive folder, comment posted.
- Pacing (scripts/pacing.py, H1): median 2.03 s (base ad 2.2 s), 55 shots.

## Spend
Kie 288.8 credits (cap 300): volcengine lip-sync dP1a 48, dP1b 16; kling/ai-avatar-pro dP2 73.5, dP3 74.9, dP6 76.4 (volcengine answered "server busy" to every other job for ~1.5 h). Revana $0 (balance $0.05, cannot pay any job). VidLab $0. ElevenLabs ~4,000 characters (5 takes + 1 H1 re-read). StefanBrain 1 turn. Mixkit free.

## v2 (2026-12-18, Mica's review notes on the card, feedback/2026-12-18_COM500_review-v1-mica.md)
- Body cut to her proposal by cutting the recorded take (`edit/cut_take.py` -> vo3/bodyA2_final; dP3 re-pointed to it in gen/doc/segments.json): P1 "A day of holiday shopping ... tile.", P2 "That soft sneaker foam ... 2 sizes too small.", P3 "But there's a way ..." only, P4 without the sneaker pile. No new copy, no new generation.
- Supers set by hand in 2-3 lines ("|" breaks, width-checked at 78 px); captions from 0 s under the super.
- Shots: H1/H3 open on the base ad's bench with bags (55.45 / 57.85 s, she pulls off her shoe and rubs her foot); "2 sizes too small" = Larissa IMG_0380 squeezing her laced white sneaker; "On Clouds" = On Cloudsurfers (cchungy); H2 last cut = woman massaging her foot on the bed; H3 "When you carry more weight" = Larissa limping in. Per-hook body openers (`alt` in edl): H1 mix_25516 + ANIM 31.0, H2 meganmauk 12.1 + ANIM 27.5, H3 meganmauk 36.55 + ANIM 23.0. All windows scene-cut clean.
- Masters: COM500_H1/H2/H3_v2_final.mp4 (86.3 / 86.6 / 85.4 s, -15.2 LUFS), ComfortWear at 39.4 / 39.7 / 38.5 s; Drive "(in review)" (v1 files moved to its "v1 (superseded)" subfolder); review rows COM500-H*-v2 in_review with Drive links (store full), v1 rows superseded; card In Review, Revision Round 1, reply on Mica's thread.
- Spend v2: Kie 0 (podiatrist clips reused), ElevenLabs 0, StefanBrain 0.

## Ready to Launch (2026-12-19)
Card moved to Ready to Launch by the team (v2 approved). Drive folder renamed to "COM500 - OCTWK4_VID4 Plus-size holiday shopping" (https://drive.google.com/drive/folders/1hwNW4TXigYSkt_VgKBknl2oYcxQC9Y81): v2 masters, SRTs and all three licence sheets; v1 in "v1 (superseded)". Review rows COM500-H1/H2/H3-v2 approved (drive_url = folder, handled). Open: licences for 8 TikTok clips from 7 creators (alexfilitti x2, cchungy, paulthepodiatrist, annadani, jdofficial, attractions, meganmauk).
