# COM486: the COM461 gift Q&A script as a knitted-mascot "claymation" ad, v1

Brand: ComfortWear. Card: Notion COM486 (strategist Samir, V-Editor Claude), "COM461 script in claymation cartoon format", angle "Gift Q&A: 3 non-negotiables for mom, cartoon format", Christmas Sale, Senior +65.
Built with `.claude/skills/cartoon-ads` (gates 1–9). Three hooks on one body, 1080x1920, about 2:51 to 2:58.

## Words left on the card and the brief (quoted)
- Samir, comment on the brief page, 2026-12-03: "Source script: TOFV1_QN1 | COM461_HO1. Atria report group 8afd38bb910e2db90caa101c4ca3f6c3. Cartoon format inspiration: https://app.tryatria.com/ad/m2815942988802741 (Metabolae, claymation/stop-motion)."
- Mica (strategist), comment on the source brief COM461, 2026-11-25: "This new nurse gifting angle seems to be working, so we should iterate on another audience, like plus size + seniors"
- The card itself had no comments on 2026-12-25. No editor note on the COM486 brief.
- User rule relayed by the dispatcher (2026-12-24): "Stefanbrain must be used exclusively for writing scripts unless I specify otherwise".

## Reference
Metabolae, Atria m2815942988802741 (61.7 s): a knitted plush mascot talks to camera with lip-sync in an office and a warehouse, 3D cutaways of customers, an offer burst above his head, no end card. Study: `reference/REF_breakdown.md`. The brief's Visual column asks for the same build ("Archie, our plush knit mascot", "Pixar-style 3D" cutaways).

## Script: StefanBrain wrote what is recorded
StefanBrain project "Comfortorthowear Launch", chat_548ad76c2bbb4e028a164855e0873825 (https://stefanbrain.com/chat/548ad76c-2bbb-4e02-8a16-4855e0873825), one turn. It got the COM486 brief script with its Visual column, the COM461 source differences, the offer, the claims list and the format facts. Recorded word for word: `edit/vo_script.json`; on-screen words: `edit/onscreen_text.json`.
Persona named by StefanBrain: gift buyers (mom, sister or wife) for "Active Retiree 65+ & Daily Walker" with "Plus-Size / Overweight Woman", and older women buying for themselves.

### Every line that differs: provided → as used (StefanBrain's reasons, shortened)
| Where | Provided (COM486 brief) | As used |
|---|---|---|
| Hook 2 | "…she needs to change her shoes" | "…she needs better shoes." ("change her shoes" sounds like swapping pairs mid-day) |
| Hook 3 | "Here are 3 features a woman in her 70s should look for when shopping for new shoes" | "Shopping for a woman in her 70s?" (the brief's line repeated "3" and "look for" right before the body's first line) |
| Block 1 | "…won't collapse under weight…" | "…won't collapse under real weight…" |
| Block 2 | "…or you want to get a head start on gifts for someone who's always telling you how much her feet hurt…" | "…or you're buying a gift for someone whose feet hurt every day…" (no repeat of "head start on gifts" with the close) |
| Block 3 | "…standard shoes become a painful trap… when getting home…" | "…standard shoes turn into a vice… when she gets home…" |
| Block 5 | "…was actually designed for nurses and teachers. Women who spend…" | "…was originally designed for nurses and teachers, women who spend…" |
| Block 6 | "My own sister's an elementary school teacher. She carries a bit of extra weight, and by two in the afternoon, her feet used to feel completely wrecked…" | "Take an elementary school teacher carrying a bit of extra weight. By two in the afternoon, her feet feel completely wrecked…" (a knitted mascot has no human sister; present tense matches the picture) |
| Block 7 | "…goes flat under your weight…" | "…goes flat under her weight…" (pronoun clash) |
| Block 8 | "…whether she's on her last 12-hour shift, cafeteria duty…" | "…whether she's on cafeteria duty…" (the nurse phrase clashes with the 65+ mom) |
| Block 9 | "Plus the outsole's slip-resistant grip, giving… And the flexible stretch collar means she can easily slip them on and off without painfully bending down to tie tight laces." | "Plus, the outsole has slip-resistant grip, giving… And the flexible stretch collar and no-tie bungee laces mean she can pull them on with the heel tab without fighting tight knots." (no hands-free promise) |
| Block 11 | "…getting a head start on gifts for your mom… with free shipping and HSA/FSA eligibility" | "…picking out gifts for your mom… with free shipping, and they're HSA/FSA eligible." |
| Block 12 | "If her feet don't feel completely relieved, just send them back…" | "If she doesn't love how they feel, just send them back…" (relief wording against the claims list) |
Unchanged: Hook 1, Blocks 4 and 10.

On-screen words (all StefanBrain's): monitor question H1 = the hook line; H2 "My mom's feet swell like balloons every afternoon. What shoes should I get her?"; H3 "What features should a woman in her 70s look for in new shoes?"; sale burst "HOLIDAY SALE: 60% OFF SITEWIDE"; closing badge "HOLIDAY SALE 60% OFF + FREE SHIPPING" / "HSA/FSA ELIGIBLE"; lower third "30-Day Money-Back Guarantee + Free Shipping". Captions are the spoken words.

Claims check against repo CLAUDE.md: 30-day money-back guarantee, HSA/FSA eligible, podiatrist-recommended, 60% off sitewide + free shipping are on the approved list or the current offer. Two lines kept from the source that the list does not cover, reported for the user: "ComfortWear was originally designed for nurses and teachers" (a product-history statement from Mica's COM461) and "taking pressure off her knees and lower back" (mechanism wording, also from COM461).

## Voice
ElevenLabs eleven_v3, premade voice "Chris" for Archie (male; the account's approved voices on file, Sarah and Matilda, are women; chosen from the voice description, not heard). Three takes of each body half, seven of each hook; picked by numbers and re-paced with atempo, never below 0.85 (`build/voice_gate.md`): H1 168 wpm, body 170 / 168 wpm. H2 (11 words) and H3 (7 words) read at 179 and 181 wpm on their own at the 0.85 floor, 167 and 158 wpm counted with the pause before the body; they are already one short sentence each, so they were not sent back for cutting.
Brand-word gate (`edit/brandword.py`, two transcribers on every body take): "ComfortWear" x6, "podiatrist-recommended", "HSA/FSA" right in both models on every take (`build/brandword.json`).
Music: an instrumental bed made with Suno through Kie (`edit/music.py`), at -19 dB under the voice.

## Picture
- `edit/scenes486.py`: 52 shots, one per line of the script. 17 are Archie to camera, lip-synced (Kling AI Avatar standard on Kie: the keyframe plus the exact stretch of the picked voice take, `edit/sync486.py`); 35 are Veo 3.1 Lite clips. Keyframes: Nano Banana 2, character sheets Nano Banana Pro. Script table, scene bible, takes log in `edit/`.
- Archie is our own design (a knitted shoe-fitter: navy beanie with a cream pom-pom, navy cable sweater, yellow tape measure), not the reference's mascot. He never wears the shoe; he holds it.
- Shoes from the product photos: Black Purple (Archie's demonstration pair), Burgundy (the gift pair, then on the mom), Navy on one friend. The script names no rival, so the mom's stiff brown flats and the white foam running shoe carry no logo; no Skechers appears, so nothing is blurred.
- The hook's customer question is pinned onto the green monitor screen in the edit (`edit/monitor_pin.py`); burst, badge and lower third are drawn in the edit (`edit/gfx486.py`). No lettering in any generated picture.
- Style test before the full build: `out/COM486_style_test.mp4` (12.3 s: Hook 1 lip-synced at the desk, then the walk into the warehouse), 127 credits.

## Edit
`edit/edl486.py` (cuts on the first words of each line; lip-sync clips start 0.08 s before their word and are never slowed; 5-frame dissolves at place changes; punch-in cuts inside Archie's five longest takes, as the reference pushes in), `edit/engine4.py`, captions `text376.cap486` (83 px white, dark outline, no box, low band; moved on five shots so they never sit on the shoe). No end card: the reference has none and the brief closes on Archie with the lower third.

## Rebuild
`python edit/scenes486.py`; `python ../../scripts/kie.py jobs gen/jobs_sheet.json gen`, then `gen/jobs_kf.json`, `gen/jobs_vid.json`; `for i in 1 2 3: VO_DIR=vo$i VO_SEED=<486+11i> python edit/make_vo.py H1 H2 H3 A B`; `python edit/brandword.py`; `python edit/pick_vo.py`; `python edit/make_vo.py tl`; `python edit/sync486.py run <ids>`; `python edit/monitor_pin.py h1_read H1 h2_over H2 h3_lean H3`; `python edit/music.py`; `cd edit && python engine4.py H1 && python deliver.py H1`.

## Delivery (v1, 2026-12-25)
Drive folder "COM486 - COM461 script in claymation cartoon format (in review)", id `1YgD-ILWRhtPdbIkc_Km_eFPL5Nla6Lv0` (https://drive.google.com/drive/folders/1YgD-ILWRhtPdbIkc_Km_eFPL5Nla6Lv0): `COM486_H1_v1.mp4` (2:58), `COM486_H2_v1.mp4` (2:52), `COM486_H3_v1.mp4` (2:51) and the three `.srt` files. Frame.io upload and Frame Link: dispatcher (editors have no Frame.io connector).
Checks: `edit/checks.md`. Reference match: `qa/side_by_side.md`. Takes: `edit/takes.md`.

## Credits
Kie, from this project's own job records (the Kie balance is shared with other editors and fell by 4,222 over the same hours): images 748 (character sheets 72, keyframes and re-rolls 676), Veo 3.1 Lite 1,290 (35 clips, 8 re-rolls), Kling AI Avatar lip-sync 943 (74.8 s in the cut, 18.6 s re-synced), Suno music about 12 (not in the logs). Total about 2,993 of the 3,000 cap. Style test before the full build: 127 of those.
Revana: 0 (balance $0.05 on 2026-12-25, cannot pay for a job). VidLab: 0. ElevenLabs: about 30 takes of voice. StefanBrain: 1 turn. Atria: 2 call credits (reference ad and transcript).

## Decisions for the user
1. Shoe identity: the Burgundy and Black Purple shoes are not identical from close-up to close-up. Re-rolling the eight product close-ups from one product sheet needs about 400 more Kie credits.
2. The brief's "real product footage" rows are animation, as the reference and the card's "claymation cartoon format" ask. Real clips can be cut in if wanted.
3. Archie's voice is a man's (ElevenLabs "Chris"); the approved voices on file are women. His name is close to the competitor Archies; it is never spoken or shown.
4. Two lines from COM461 the claims list does not cover: "originally designed for nurses and teachers" and "taking pressure off her knees and lower back".
5. Hooks 2 and 3 are one short sentence each (3.7 s and 2.3 s) and read at 179 and 181 wpm on their own.
6. No end card (the reference has none; the brief closes on Archie). CW_Endcard_2 can be added if "every ComfortWear ad" covers this one.
