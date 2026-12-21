# COM556: Kyro369v2 with flat feet (four-shoe Europe travel test), v1

Card: https://app.notion.com/p/43923caff4448156bc48c27cc74dd921 · Brief: https://app.notion.com/p/43723caff4448089bd35d85a02e35e6b (Samir).
Parent: Kyro369v2 hook2 (Atria video 903750899372649). Reference study: `reference/REF_breakdown.md` (also COM367 HO1, the "shoe in frame 1" test the brief cites). The brief comment "Reference" carries two videos that the Notion API does not expose; the study used the two ads the brief names.

## Words (StefanBrain, project Comfortorthowear Launch, chat_944a74462c1041438136589e08e3f554)
- Persona: Persona 2, The High-Step Vacationer (European cobblestone traveller with flat feet, late 40s to mid-50s).
- The brief's StefanBrain script with StefanBrain's compliance pass: "our testers" quotes and "their feet didn't hurt" rewritten (no invented testimonials, no pain-free claim); "roomy" toe box → "wide toe box and flexible stretch-knit upper"; H1 "on women" → "for women". `edit/vo_script.json`.
- Hook text (0-3 s, white box at the top as in the parent): StefanBrain's short alternatives, chosen for a compact block: H1 "4 TRAVEL SHOES TESTED FOR FLAT FEET", H2 "THE TRAVEL SHOE TEST FOR FLAT FEET", H3 "BEST TRAVEL SHOE FOR FLAT FEET?" (long versions in `edit/hook_text.json`).
- End card rows (brief's StefanBrain line): "HOLIDAY SALE / 60% Off / 30-Day Money-Back Guarantee / HSA/FSA Eligible / Shop Now". Sticker: HOLIDAY SALE / 60% OFF / FREE SHIPPING.

## Voice
ElevenLabs eleven_v3 "Jessica". Five premade voices measured on one body line (Sarah 221 Hz, Matilda 215, Alice 213, Laura 197, Jessica 195 Hz with a 23-semitone range) against Kyro369v2's narrator (160 Hz, wide range): Jessica closest. Chosen by measurement, not heard. Body speed 1.05 + tempo 1.15, pauses capped at 0.30 s (~170 wpm); hooks speed 0.9 (H2 0.78, untightened): H1 177, H2 183, H3 179 wpm.

## Picture (all owned or existing footage; no generation)
- Frame 1 of every hook: our shoe on stone pavers (creator Susan Ceklosky's park b-roll), then flat feet / persona / a European crowd or landmark by 3 s.
- Body: the parent's own Europe b-roll (Drive MISC B-ROLL/Others/Europe B-Roll), Susan's Rome b-roll in our shoes (Pantheon, St Peter's, Spanish Steps, Colosseum), Drive "Youtube/Tiktok Content" for the rivals (Nike box/unboxing, Hoka, Skechers, a flat-foot anatomy animation) and four library-generated older-traveller clips (bench, knees, packing, river), owned product b-roll and the categorized library for the features, the live home page (Holiday Sale headline only; the hero's second offer "+ FREE GIFTS / BUY 2 PAIRS" is cut out).
- Logos: only Skechers blurred (tracked ellipses, `blurk` in `edit/edl556.py`, checked with `edit/logo_grid.py`); Nike and Hoka logos sharp. The brief asked for competitor logos blurred; the ledger (2026-12-14) says Skechers only.
- Our shoe is not shown in the body before the reveal line ("Then we tested ComfortWear", 1:34, ~45 %; parent 57 %).
- 103 shots, median 1.90 s, hard cuts, one warm flash into the reveal, red X on the "foam gave up" shot, gray on the suffering-tester shots (parent's B&W device).
- Captions: white rounded box, black heavy sans, 84 px (parent's system, at the ledger floor), upper third on low subjects. Music: Suno V4_5 instrumental via Kie (12 credits), -19 dB.

## Checks
- Hook vs reference (house_style 2026-12-14 check): parent = handheld phone, night street crowd with suitcases → Sagrada Família → creator with shoe. Ours: H1 phone, our shoe on pavers → persona selfie → the parent's night-street suitcase shot → Trevi crowd; H2 our shoe on pavers → packing → Nike in box → Sagrada; H3 our shoe on pavers → London night street → Versailles cobbles crowd → cobblestone POV. Same camera type and intensity (no shock clip in the parent), shoe first per the brief.
- Offer audit: VO "holiday sale with 60% off sitewide plus free shipping", "HSA and FSA eligible", "30-day money-back guarantee", "60% off before the holiday sale ends" (no date); sticker HOLIDAY SALE / 60% OFF / FREE SHIPPING; site capture HOLIDAY SALE 60% OFF (countdown and second offer out of frame); end card 60% / 30-day / HSA/FSA. No 40 %, no 45 days, no Black Friday. Doctor names: none.
- Burned-in text: TikTok clips with captions dropped or zoom-cropped (Nike unboxing top label, reply bubble); "FLAT FOOT COLLAPSE" label kept on the anatomy clip (it says what the line says).
- Licences: `delivery/COM556_asset_sources.csv` lists every shot; 32 shots come from the Drive TikTok folder and need creator licences before launch.

## Rebuild
`python edit/libindex.py` (Drive index) → `edit/dl_index.py` / `library_pull.py` pulls (Europe B-Roll, Others, lib 01/02/03/10/12, Susan's folder, "Youtube/Tiktok Content") → `node gen/site_shot.js` → `python edit/make_vo_v3.py` (takes) → `gen/music.py` + loop → `python edit/build.py render H1` (H2, H3).

## v2 (2026-12-21): review round 1
User notes: (1) hook not like the reference in scenes and message, (2) show each competitor's own shoe model, (3) study the reference's scene types, our winners' scene pattern and the music, (4) remove creator captions from TikTok/YouTube clips.
- Reference used: Kyro369v2 hook 2 (`reference/REF_kyro369v2_h2.mp4`); the videos attached to the Notion review comment cannot be read through the connector.
- Hooks: rebuilt on the reference's pattern. H1 uses the reference's own three shots in order (night street with suitcases → Sagrada Família stairs → creator holding the shoe) then a Europe walking selfie; H2/H3 follow the same pattern with other owned clips. Text system as the reference: black caps on a white box at the top, two beats (question, then the result). New hook text and hook VO lines from StefanBrain (`edit/hook_text.json`, `edit/vo_script.json`): "We tested four … what we found will change how you pack." Hook box re-breaks StefanBrain's words when a line is wider than the frame at the ≥78 px floor (words unchanged).
- Rivals, model-exact: Nike = Air Max (Excee) only; Hoka = Bondi/Clifton only; Skechers = memory-foam slip-ons only. Three POV shots on cobblestones generated with Kie (Nano Banana Pro keyframe from a real frame of that model + Veo 3.1 Lite), plus four TikTok creator clips of the exact models (`tiktok/sources.tsv`). Silver Nike, Brooks and the anatomy label are gone.
- Creator text: every shot OCR'd at output framing (`edit/ocr_shots.py`); clips with captions removed, re-pointed or zoom-cropped; finals OCR'd with `edit/ocr_master.py`.
- Music: the reference bed measured after stem separation (Demucs): mellow lo-fi, sustained sub-bass + soft keys, C major, 14.6 dB under the voice. New Suno bed to match (`gen/music2.py`, 92 BPM C major), mixed 14.6 dB under VO. v1's bright acoustic bed is out.
- Reference-match gate: `qa/side_by_side.md` and `qa/sbs_*.jpg`.
- Spend v2: Kie 156 credits (3 keyframes 54, 3 Veo clips 90, music 12); Revana 0 (balance $0.05).
