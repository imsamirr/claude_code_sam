# COM509: The 1 shoe for 20,000 steps on European cobblestone (v2)

Brief: Notion COM509 (Samir). Reference: Oobend KyotoStep, Atria m1761461198734725 (reference/REF_breakdown.md). Three hooks, one body, 1:06.

- Shape: 17.7 s of text only over music (hook block 3 s + sentence, three wrong fixes, red X, black card), then a 44 s voiceover that starts on the reveal, labels, end card.
- Words: StefanBrain chat_68cd57d324794ac5b53a2d0b989bb784 (project Comfortorthowear Launch), persona European / Cobblestone Traveler. Its changes to the card's script: H2 "fixes" to "steadies" (cure claim); the wet-floor slipper line removed (brief: no wet-surface claims); wrong fix 3 cut from 45 to 18 words; "keep you safe" replaced; offer lines set to the live site. Sent back once: it had removed Hoka/Brooks from H3 and wrong fix 3; restored because the card names them.
- Offer audit (live site 2026-12-09): Holiday Sale 60% off, $59.95 (reg. $150), free shipping, 30-day money-back guarantee, HSA/FSA eligible. Appears in: VO P7-P8, labels (free shipping, guarantee, sale), site crops (hero headline; HSA/FSA row + add-to-cart price), end card. The hero's "+ FREE GIFTS / buy 2 pairs" lines, the countdown bar and ship dates are outside the crops. No doctor's name anywhere.
- Voice: ElevenLabs eleven_v3 "Sarah", speed 1.0, pauses capped 0.42 s, tempo 1.04; picked by measurement (212 Hz against the reference's 225 Hz, edit/pitch.py), not heard.
- Picture: owned library for every shot with our shoe (edit/edl509.py, delivery/COM509_asset_sources.csv). Four AI scenes without our shoe for the silent part (gen/jobs_k.json, jobs_v.json; Kie 400 credits). UGC grid cut: no verified European-trip reviews. Podiatrist cutaway: library "Dr. Jesse BROLL/Just smiling to the camera 2", badge, no name.
- Gaps to tell the strategist: no footage of our shoe on cobblestones; no Dr. Rachel footage; travel landing-page URL not confirmed.
- Rebuild: `library_pull.py pull misc "Others/Europe B-Roll"`, `pull lib` 01, 03, 04, `com389/edit/pull_named.py` for Others / 02 / 05 / 10 / Dr. Jesse (regexes in build/pull.log's commit message), `kie.py jobs gen/jobs_k.json gen`, then `jobs_v.json`, `node gen/site_shot.js`, `python edit/make_vo_v3.py body` (from edit/), music from the Atria task, `python edit/build.py render H1` (H2, H3).

## v2 (2026-12-09, user note in chat: "the hook does not seem extreme enough ... woman falling and its a CCTV")
- Hook 0:00-0:03 is now a CCTV-style fall on a cobblestone street (gen/V_cctv1, timestamp drawn in build.py); the fountain shot follows for 1.2 s. A doorbell-camera fall (gen/V_cctv2) plays under wrong fix 3 before the foam close-up and the red X.
- This overrides the brief's "no fall footage" line (the user's note is newer). Both clips are AI-generated (gen/jobs_k2.json, jobs_v2.json), no product in them. Kie +70 credits (470 in total).
- Body after the black card unchanged. v1 rows on the review platform are superseded; Drive holds v2 only (v1 files are in the Drive trash).
