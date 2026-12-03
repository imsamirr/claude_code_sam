# Cartoon / Pixar-style footwear ads: scene construction and product depiction, shot by shot (2026-12-03)

Why: the user's Loom review of COM480 and COM473V2 (`.claude/skills/dr-video-editing/feedback/2026-12-03_CARTOON_loom-review-COM480-COM473V2.md`): "study other brands, other footwear brands, especially like the Hike Footwear ads, and understand how they're developing the scenes, where they're putting the shoes, how they're talking about the shoes, how they're creating the scenes as well." Their complaints about ours: stills instead of animated action, scenes that do not show the line, filler, continuity breaks, products that are not the real shoes, messy pain scenes, shoe close-ups at the wrong scale, glitches.

Yesterday's study (`CARTOON_EDITING_STUDY_2026-12-02.md`) measured hooks and cuts. This one is about what is inside each shot and how the product is shown. Its cut and hook measurements are not repeated here.

Sheets: `ads/video/research/animation/study_2026-12-03/` (40 files). Every shot of every ad is on a sheet as its middle frame, labelled `shot number, start time, length, A/N/S` (A = animated, N = near-still, S = still, from the motion test below).

## The eight findings that change how we build scenes and show the shoe

1. **A story is two or three anchor scenes, each built from dozens of shots on one set, plus short memory montages.** HIKE plane: one cabin, two seats, 152 shots, 0:00 to 3:47. Orthora: one kitchen, shots 57 to 107, 1:33 to 3:25. Healthy Feet: one service corridor, shots 79 to 120, 2:21 to 3:36. HIKE parking lot: one park, shots 70 to 143, 2:10 to 4:52, with cutaways to her home and to one metaphor world. In every two-shot of an anchor scene each person keeps her side and her seat. [measured from the shot lists]
2. **Nothing is a still.** HIKE: 97 to 100 % of shots are animated (parking lot 278 of 278, "fell apart" 230 of 232, plane 225 of 232). Healthy Feet 195 of 195, Stepprs 31 of 31. Orthora 143 of 163; its 20 stills and near-stills are 2.2 s or shorter and sit on moments of stillness (asleep on the couch, sitting in the dark, a bucket on the floor). Pack shots move too: the camera drifts, the shoe turns, toes wiggle under the knit, a tag swings in. [measured]
3. **Our shoe arrives early, on a confident peer's feet, and somebody's eyes take us to it.** First sight at 3 % (plane, 0:09), 8 % (parking lot, 0:44) and 14 % ("fell apart", 1:04) of the ad, unnamed. The cut order is always face, eyes go down, shoes, face again (parking lot 27 to 30; "fell apart" 33 to 36; plane 75 to 77). The name comes later, on the shoe: 2:47 plane, 4:00 "fell apart", 4:15 parking lot. [measured]
4. **The product section is a fixed catalogue of about twelve shot types, 1 to 2.5 s each, and each feature is proved by a hand or a foot doing something to the shoe.** Fold = flexible. Thumb on the heel counter = secure heel. Foot out and back in with no hands = hands-free. Finger on the knit over the big-toe joint = room for a bunion. Product is the subject for 150 s of the parking-lot ad (28 %), 96 s of "fell apart" (21 %), 105 s of the plane ad (29 %); Orthora 43 s (14 %), Healthy Feet 56 s (15 %), Stepprs 46 s (29 %). HIKE tells the features three times: the mentor, the heroine to the rival, the narrator's recap. [measured; shot tags are mine]
5. **Two characters, two colours.** In the plane ad the mentor wears black and the heroine's own pair is beige (plane 8 to 136 against 148 to 229). This is what the user asked for (cousin purple, heroine navy_blue). In the other two HIKE ads both women wear beige. [measured]
6. **The competitor is a real silhouette without a logo, and it fails in someone's hands.** Orthora's rival is plainly a Hoka Bondi shape (white, stacked ridged rocker sole) with no mark on it; the brand names are spoken and captioned over a pile of worn shoes (Orthora 143 to 144). The failure is a thumb crushing the heel foam (Orthora 77, 80), a side-by-side on one surface (plane 77, 81; Healthy Feet 97 to 98), a finger tapping the narrow toe (Healthy Feet 98). Nobody shows a logo. **This differs from the user's rule ("the actual Hoka shoes with the logo"); the user's rule stands, this is flagged for their decision.** [measured; why they omit logos is my reading]
7. **Pain is one body part per shot, acted with a support object; overlays are one device per ad or none.** HIKE uses no pain effect at all: hands on knees (plane 27), hand pushing the armrest (plane 28), both palms on hallway walls ("fell apart" 86). Healthy Feet uses one red glow under the feet (66 to 67). Orthora keeps glowing bones for the mechanism only (81, 102). At rest the shoes are off: on the passenger seat (Orthora 13), feet in ice (Orthora 29 to 30), trainers pulled off on camera (Healthy Feet 89). [measured]
8. **The shoe is always at true scale because every close-up has an anchor in it.** A product insert is at ground level with a piece of leg, a hand, a floorboard or a bench in frame; the shoe fills about half the frame width. The clean pack shots live in a separate grey studio (parking lot 221, 264, 265) and never sit on top of a room. Offer props are objects in that studio: a kraft "half price" tag and a moulded "30-day guarantee" badge, 11 s in a nine-minute ad. [measured; frame shares estimated from the sheets]

Also true and worth knowing: the winners make mistakes. Orthora's suitcase is navy on the porch (50) and teal on the kitchen table (93). The plane window changes side (1 against 72). Healthy Feet's heroine is back in her old cardigan for one shot of the anniversary dance (162, 170). "Fell apart" borrows the other ad's "after" woman for seven shots (176 to 182). Each lasts under 2.5 s. They are not licence for ours: the user has ruled on continuity.

## Method

- Atria (15 calls, all read-only): one `inspo_ad_search` scoped to HIKE Footwear (m275270825974823, `visual_styles` 3d_cartoon, by impression rank, 49 distinct creatives); two library searches for footwear cartoon video outside HIKE (the first, by keyword, returned supplements and socks; the second, by advertiser name, returned Orthora, Stepprs and Viasox); `inspo_ad_get` ×6; `inspo_ad_transcript_get` ×6.
- Video: downloaded from the Atria CDN, analysed, deleted. Whole ad in every case (not only the first four minutes), so every shot is on a sheet.
- Cuts: frame difference plus colour-histogram change, streamed (ffmpeg's scene score was used as a cross-check on the Stepprs ad). Minimum shot 0.25 s. This counts fewer shots than yesterday's finder (parking lot 282 against 306; "fell apart" 240 against 305; Orthora 165 against 252) because pop-ins and very fast inserts are not split. It misses cuts between two pictures of the same colour: Stepprs shots 4, 5, 7 and 11 (10 to 13 s each) hold several pictures, and Orthora 100 holds two.
- Per shot: first, middle and last frame saved; the middle frame goes on the sheet.
- **Motion test:** the first and last frame of each shot are compared after removing camera movement (feature tracking, similarity fit, caption band masked). Residual under 3 grey levels with almost no frame-to-frame change = still or near-still; otherwise animated. Camera: scale above 1.02 = push-in, under 0.98 = pull-out, shift above 3 % = pan or track, else locked. I checked the test by eye on 35 first/last pairs (two pair sheets kept). It cannot tell good animation from a warped one.
- Words: the Atria transcripts are complete for the three voiced ads and broken for the three HIKE ads (two are sung). All six were re-transcribed locally (faster-whisper "small", word timings) and the words falling inside each shot are printed in the table as heard by the machine. Sung lines contain errors ("hack footwear" for HIKE Footwear, "Homolulu"). Where the "what it proves" column quotes a line, it is read from the burned-in caption on the sheet.
- Rows: every shot of the first four minutes of each ad has a row, and I continued to the end of the first try-on where that came later (parking lot to 5:19, "fell apart" to 4:45, plane to 4:06, Orthora to 5:03, Healthy Feet to 4:04, Stepprs complete). The rest of each ad is summarised under its table from the sheets.
- Limits: I cannot listen. I looked at the middle frame of every shot and at first/last pairs for about 35; a glitch in the middle of a shot would not show. Shot sizes, "what it proves", location counts and product-shot tags are my reading. Spend and hook rates of these ads are not available; rank is Atria's impression rank inside each advertiser.

Size codes: W wide, M medium, MCU / CU / ECU close-ups, 2S two-shot, INS insert of an object or body part, POV from the wearer's eyes, PRODUCT the shoe alone.

## Ads studied

| # | Brand, ad | Atria | Length | Rank | Shots | Animated shots | Camera locked / push / pull / pan | Product on screen | First product |
|---|---|---|---|---|---|---|---|---|---|
| 1 | HIKE Footwear, "He left because I got slow" (Target) | https://app.tryatria.com/ad/m1444337187285929 | 9:02 | best #171 of 2,081, rising | 282 | 100 % | 44 / 24 / 22 / 11 % | 150 s, 28 %, 70 shots | 0:44 (8 %) on her feet |
| 2 | HIKE Footwear, "He left me, and I fell apart" (sung) | https://app.tryatria.com/ad/m2590349628147652 | 7:43 | best #221 of 1,695 | 240 | 99 % | 49 / 19 / 16 / 16 % | 96 s, 21 %, 51 shots | 1:04 (14 %) on her feet |
| 3 | HIKE Footwear, "I ignored the woman beside me" (flight to Seattle, sung) | https://app.tryatria.com/ad/m2300534650487715 | 5:58 | best #237 of 1,695 | 238 | 97 % | 59 / 14 / 14 / 13 % | 105 s, 29 %, 67 shots | 0:09 (3 %) on the stranger's feet |
| 4 | Orthora Footwear, "I put my aching feet in my husband's lap" | https://app.tryatria.com/ad/m1794541261839977 | 5:10 | #37 of 445 | 165 | 88 % | 58 / 18 / 8 / 15 % | 43 s, 14 %, 20 shots | 3:02 (59 %) out of the friend's suitcase |
| 5 | Healthy Feet (Ravule), New Year's Eve dance | https://app.tryatria.com/ad/m5400400963519929 | 6:13 | #137 of 1,354 | 196 | 100 % | 5 / 88 / 4 / 4 % | 56 s, 15 %, 28 shots | 2:32 (41 %) on the server's feet; close-up 2:51 |
| 6 | Stepprs insoles (Foot Health Club), "I'm your plantar fasciitis" | https://app.tryatria.com/ad/m1875111390333728 | 2:39 | best #28 of 220, rising | 32 (under-counted) | 100 % | 26 / 35 / 26 / 13 % | 46 s, 29 %, 10 shots | 1:36 (60 %) |

Ad 3 is the new HIKE ad, chosen from the advertiser search because it is the cleanest case of a stranger introducing the shoe in one location. Ad 4 is the Orthora ad noted on 2026-12-01 under another id (m1966759870979131); this id is the better-ranked copy. Ad 6 is an insole, kept because it is the only one here with a mascot for the pain and a cutaway of failed cushioning. Ads 4 and 6 are tagged "3d_cartoon + realistic" by Atria; both are fully 3D.

"Product on screen" counts shots where the advertised product is the subject (in hand, on a foot in close-up, alone, in its box). Wide shots where it is merely worn are not counted.

## Shot lists

### 1. HIKE Footwear, "He left because I got slow" (m1444337187285929): shots 1 to 158, 0:00 to 5:19

Sheets: `hike_parking_shots_001-035.jpg` to `hike_parking_shots_281-282.jpg`; `hike_parking_product_first_last_pairs.jpg`. Voiced by the heroine.

| # | time | s | spoken over it | on screen | size | motion | what it proves |
|---|---|---|---|---|---|---|---|
| 1 | 0:00.0 | 2.6 | He left because I got slow | Car park at sunset: he strides ahead right, she trails left, head down, beige sweatsuit, chunky white trainers | W 2S | anim, push-in | "slow" = she is behind him in the frame |
| 2 | 0:02.6 | 2.0 | He left because I got | At the open car boot: she looks at him, he looks away | M 2S | anim, locked | "he left me" = he will not look at her |
| 3 | 0:04.6 | 2.9 | heavy He left because I held shopping | Store aisle: she is bent over a cart using it as a walker, he walks beside her upright | W 2S | anim, pan/track | "heavy / shopping carts" shown literally |
| 4 | 0:07.5 | 0.9 | carts Like | Outdoor steps: she hauls herself up a metal rail | M | anim, locked | "like walkers": the rail takes her weight |
| 5 | 0:08.4 | 1.3 | walkers and railings, like | Her hand with wedding ring sliding on the rail | INS hand | anim, locked | "railings" = the named object |
| 6 | 0:09.6 | 1.1 | lifelines He | Wide of the same steps: she is halfway, he waits at the top by the door | W | anim, locked | "lifelines": the distance between them |
| 7 | 0:10.7 | 1.4 | never said it, he didn't | Inside the car: his profile at the wheel, eyes ahead | CU | anim, push-in | "He never said it": silent face |
| 8 | 0:12.1 | 0.8 | have to But | Same car, her face past his shoulder, eyes down | CU over-shoulder | anim, locked | "He didn't have to": her reaction |
| 9 | 0:13.0 | 0.7 | five years | Target store: his face turning, surprised | CU | anim, locked | time jump lands on his reaction |
| 10 | 0:13.7 | 0.8 | later | Her "after" face: long silver hair down, cream off-shoulder jumper | CU | anim, locked | the after-state by 0:14 |
| 11 | 0:14.5 | 0.9 | at Target He | Wide: she stands tall in jeans, he faces her, red store fittings | W 2S | anim, locked | "at Target": place + her new body in one frame |
| 12 | 0:15.3 | 1.8 | couldn't say anything | His stunned face | CU | anim, locked | "couldn't say anything": mouth open, no speech |
| 13 | 0:17.1 | 0.8 | at | Her calm face | CU | anim, locked | contrast to his |
| 14 | 0:17.9 | 1.6 | all | Same wide two-shot, held | W 2S | anim, locked | master returns |
| 15 | 0:19.6 | 0.9 | I was | Exterior of the Target store, cars, shoppers | W establishing | anim, push-in | resets the scene: "I was" |
| 16 | 0:20.5 | 0.4 | reaching for | Water aisle: she reaches up to a shelf, he approaches behind | W | anim, locked | "reaching for" |
| 17 | 0:20.9 | 1.4 | a case of water When | Her hand on a water bottle | INS hand | anim, push-in | "a case of water" = the object |
| 18 | 0:22.3 | 1.1 | I heard his voice | Same aisle, he is nearer, she still reaching | W | anim, locked | "I heard his voice": he is behind her |
| 19 | 0:23.4 | 1.5 | behind me, Linda | His face, mouth open calling | CU | anim, locked | "Linda": he speaks |
| 20 | 0:24.9 | 1.8 | My stomach dropped, I hadn't seen | Her face, wide-eyed | CU | anim, locked | "My stomach dropped" |
| 21 | 0:26.7 | 3.3 | Robert In almost five years Not | Two-shot in the aisle: he looks down, she looks at him | M 2S | anim, locked | "hadn't seen Robert in almost five years" |
| 22 | 0:30.0 | 2.8 | since he told me After 34 years | FLASHBACK living room, dim: she sits holding papers, he stands over her handing them | W 2S | anim, locked | "since he told me": the divorce papers |
| 23 | 0:32.7 | 2.2 | of marriage That he wanted a different | Her "before" face (bun, beige jumper), tearful, papers in hand | CU | anim, locked | her hurt |
| 24 | 0:34.9 | 2.0 | life | Him standing by the lamp, shrugging, papers in hand | M | anim, locked | "wanted a different life" |
| 25 | 0:36.9 | 2.1 |  | Framed photo of the couple on the table beside a teapot | INS prop | anim, locked | "34 years of marriage" as an object |
| 26 | 0:39.0 | 1.0 | I turned | Back in aisle: two-shot, she has turned to him | M 2S | anim, locked | "I turned around" |
| 27 | 0:40.0 | 2.2 | around And I watched his face do | His face, eyes going wide | CU | anim, pan/track | "watched his face" |
| 28 | 0:42.3 | 2.3 | something I will never forget his | Her face, slight smile | CU | anim, pan/track | she is in control |
| 29 | 0:44.5 | 4.6 | eyes went wide Then he looked down at my legs At my shoes | Her legs in jeans; camera tilts down to her beige knit shoes | INS legs to shoes | anim, pull-out | "looked down at my legs, at my shoes": FIRST sight of the product, on her feet, unnamed (0:44) |
| 30 | 0:49.1 | 1.4 | And backed up | His face, eyebrows up | CU | anim, locked | "and back up" |
| 31 | 0:50.6 | 1.4 | at me | Her face, smiling | CU | anim, pan/track | "at me" |
| 32 | 0:51.9 | 1.7 | You look incredible, he | His face speaking | CU | anim, locked | "You look incredible" |
| 33 | 0:53.6 | 2.0 | said Now let me be | Two-shot master again | M 2S | anim, push-in | closes the scene |
| 34 | 0:55.6 | 2.6 | honest With you | Park at dusk, "before" her (bun, beige sweatsuit) clutching her chest | M | anim, pan/track | "let me be honest": cut to the old self |
| 35 | 0:58.3 | 2.4 | Now let me be honest with you | Closer on the same, eyes shut | MCU | anim, locked | her shame |
| 36 | 1:00.7 | 2.7 | five years earlier. I was | Living room: slumped in armchair with crisps, wrappers on the floor, trainers on | W | anim, locked | "five years earlier": the low point as a room |
| 37 | 1:03.4 | 1.9 | a completely different woman I gained | Extreme close-up of her face chewing a crisp | ECU | anim, locked | "a completely different woman" |
| 38 | 1:05.3 | 1.9 | almost 35 pounds | Legs over the armrest, crisp packet and magazines on the floor | INS legs/props | anim, locked | "35 pounds" |
| 39 | 1:07.2 | 9.0 | after the divorce My shoulders start around and forward my knees hurt my feet hurt and somewhere along the way I | She pushes up from the armchair, hand on the side table, stained jumper | M | anim, pull-out | "my knees hurt, my feet hurt": struggling to stand (9 s, one continuous action) |
| 40 | 1:16.2 | 2.3 | stopped walking like myself | Park path: shuffling, looking at her feet | W | anim, pan/track | "stopped walking like myself" |
| 41 | 1:18.5 | 2.8 | Shuffled I held | Her chunky white trainers shuffling on cracked tarmac | INS feet | anim, push-in | "shuffled": the old shoe named by picture |
| 42 | 1:21.3 | 1.6 | the railing going downstairs. | Hallway stairs: both hands on the banister | M | anim, locked | "held the railing going downstairs" |
| 43 | 1:22.9 | 0.8 | I grabbed the | Her feet on the stair treads | INS feet | anim, locked | same line, the feet |
| 44 | 1:23.7 | 2.5 | grocery cart before I even needed it I | Supermarket: leaning on a cart | W | anim, locked | "grabbed the grocery cart before I needed it" |
| 45 | 1:26.2 | 1.7 | stopped taking new walks because | Front door: she stands inside, a couple with a dog walks past outside | M | anim, locked | "stopped taking walks": others walk, she does not |
| 46 | 1:27.8 | 1.5 | uneven sidewalks | A young woman walking alone on a paved path | W | anim, pull-out | the walk she no longer takes |
| 47 | 1:29.3 | 2.1 | made me nervous Then I | Her worried face at the door frame | CU | anim, push-in | "made me nervous" |
| 48 | 1:31.4 | 0.9 | fell in my kitchen, | Kitchen, blurred whip as she falls | M blur | anim, locked | "fell in my kitchen" |
| 49 | 1:32.2 | 4.3 | nothing dramatic, my foot slipped I reached for the counter, missed it and | On the kitchen floor, cheek on tile, hand out | M floor-level | anim, pull-out | "hit the floor" |
| 50 | 1:36.5 | 4.2 | hit the floor hard enough That I lay there staring at the ceiling, thinking | Top view: flat on her back on a chequered floor | W overhead | anim, pan/track | "lay there staring at the ceiling" |
| 51 | 1:40.7 | 2.7 | So this is what getting old feels | Side close-up of her face on the floor, eyes closed | CU | anim, locked | "this is what getting old feels like" |
| 52 | 1:43.4 | 0.9 | like | Same, eyes open, darker | CU | anim, locked | "feels like" |
| 53 | 1:44.3 | 1.2 | After that, everything | Living room: walking, eyes on the floor | M | anim, locked | "After that, everything changed" |
| 54 | 1:45.5 | 2.6 | changed I started watching the ground | Her tan/white chunky trainer stepping onto a rug edge | INS foot | anim, push-in | "watching the ground" |
| 55 | 1:48.1 | 1.3 | everywhere I went | Living room, arms out for balance | M | anim, pan/track | "everywhere I went" |
| 56 | 1:49.4 | 1.4 | Parking lights, curb | Car park: arms out, stepping carefully | M | anim, pull-out | "parking lots, curbs" |
| 57 | 1:50.8 | 1.0 | stairs, wet | Stairs, clutching banister | M | anim, locked | "stairs" |
| 58 | 1:51.7 | 1.6 | floors I | Slipper on a shiny wood floor | INS foot | anim, pull-out | "wet floors" |
| 59 | 1:53.4 | 2.0 | stopped going places alone | Park: daughter holds her arm as she walks bent | M 2S | anim, pull-out | "stopped going places alone" |
| 60 | 1:55.4 | 1.8 | If I knew there would be a | Hand gripping the daughter's forearm | INS hands | anim, push-in | dependence |
| 61 | 1:57.1 | 1.9 | lot of walking And the worst | Two pairs of feet on the path, leaves | INS feet | anim, pull-out | "a lot of walking" |
| 62 | 1:59.0 | 1.6 | part I thought this | Kitchen: stirring a pot, hunched | M | anim, locked | "the worst part" |
| 63 | 2:00.7 | 1.1 | was simply what | Spoon in a pot of soup | INS prop | anim, pull-out | filler-like insert, same scene (0.5 line) |
| 64 | 2:01.8 | 1.5 | 67 looked | Her tired face over the stove | CU | anim, pan/track | "what 67 looked like" |
| 65 | 2:03.3 | 1.5 | like Then about | Scuffed chunky trainers on the kitchen floor | INS feet | anim, push-in | "looked like": the worn shoes |
| 66 | 2:04.7 | 0.9 | four months | Hand on the banister | INS hand | anim, push-in | "four months ago" bridge |
| 67 | 2:05.7 | 1.5 | ago I made a decision | Going up the stairs, wide | W | anim, locked | "I made a decision" |
| 68 | 2:07.2 | 1.9 | I was done shrinking my life | Her face, eyes wide, resolved | CU | anim, push-in | "I was done shrinking my life" |
| 69 | 2:09.1 | 1.7 | Step one was a morning | Her face eyes closed, breath in, outdoors | CU | anim, pull-out | "Step one" |
| 70 | 2:10.8 | 3.9 | Walking group, my daughter Had been begging me to join I almost didn't go But | Walking group on a park path, her in front in beige | W group | anim, pull-out | "walking group" |
| 71 | 2:14.7 | 1.9 | on my first morning I noticed a | Group of women in bright sportswear; mentor Carol in orange jacket centre | W group | anim, pan/track | new character introduced inside a group, the only saturated colour |
| 72 | 2:16.5 | 2.2 | woman Who made absolutely no sense | Carol striding, heroine trailing behind | W | anim, pull-out | "made absolutely no sense to me" |
| 73 | 2:18.7 | 1.3 | to me Her name was | Carol's torso passes close, heroine looks up at her | M over-shoulder | anim, pan/track | "Her name was Carol" |
| 74 | 2:20.0 | 2.7 | Carol She was 71, four | Side view: Carol strides ahead, heroine bent behind | W profile | anim, push-in | "She was 71": posture comparison in one frame |
| 75 | 2:22.7 | 2.9 | years older than me And she walked | Carol smiling back over her shoulder | MCU | anim, push-in | "older than me" |
| 76 | 2:25.5 | 2.5 | like she was 50 upright | Carol's bare ankle and beige knit shoe mid-stride | INS foot | anim, pull-out | "walked like she was 50": product on the mentor's foot (2:25) |
| 77 | 2:28.1 | 2.0 | quick confidence She | Carol's face | CU | anim, pan/track | "confident" |
| 78 | 2:30.0 | 1.9 | stepped off curbs | Side close-up of the shoe on gravel, "HF" on the tongue | INS shoe | anim, push-in | "stepped off curbs" |
| 79 | 2:31.9 | 1.8 | without staring at her feet | Legs of the group walking | INS legs | anim, pull-out | "without staring" |
| 80 | 2:33.7 | 1.8 | Across the grass | Carol leading a family group toward camera | W | anim, locked | "at her feet" |
| 81 | 2:35.5 | 1.7 | without slowing down One of | Shoe stepping through grass | INS shoe | anim, pull-out | "across the grass without slowing down" |
| 82 | 2:37.2 | 2.0 | the park stairs without touching the | Carol coming down park steps, hand off the rail | W | anim, pull-out | "stairs without touching the railing" |
| 83 | 2:39.2 | 1.2 | railing Meanwhile, | Her shoe landing on a stone step | INS shoe | anim, pull-out | same line, the foot |
| 84 | 2:40.3 | 1.1 | I was six steps | Group: Carol front, heroine behind looking down | W | anim, push-in | "I was six steps behind" |
| 85 | 2:41.4 | 2.0 | behind her Watching every crack | Heroine's chunky white trainer on a crack in the path | INS old shoe | anim, push-in | "watching every crack": old shoe vs new in back-to-back inserts |
| 86 | 2:43.4 | 2.1 | in the pavement I | Carol's legs ahead, heroine far behind in frame | W low | anim, locked | "in the pavement" |
| 87 | 2:45.5 | 0.8 | assumed | Carol's face | CU | anim, pan/track | "I assumed" |
| 88 | 2:46.4 | 2.1 | genetics That's what | Carol with the family group | W | anim, push-in | "genetics" |
| 89 | 2:48.5 | 6.9 | we always say, some women just age better Then I noticed | Low back view of Carol's feet walking away, sole visible | INS feet | anim, pull-out | "some women just age better / then I noticed" |
| 90 | 2:55.4 | 2.5 | something else Her | Shoe side-on mid-step | INS shoe | anim, pull-out | "something else" |
| 91 | 2:57.9 | 5.4 | shoes looked strange, they weren't thick There wasn't a giant cushion under her heel And the | Carol's legs walking toward camera | M legs | anim, pull-out | "her shoes looked strange" |
| 92 | 3:03.3 | 3.2 | front looked wider than every sneaker I owned | The pair alone on a wooden deck, three-quarter view | PRODUCT pair | anim, push-in | "wider than every sneaker I owned": first clean product shot (3:03) |
| 93 | 3:06.5 | 1.2 | After all walk, I | Heroine's face, curious | CU | anim, pan/track | "after our walk" |
| 94 | 3:07.6 | 2.4 | finally asked her what shoes are those | Two-shot standing on the path, Carol lifts a foot | W 2S | anim, locked | "what shoes are those?" |
| 95 | 3:10.1 | 2.2 | She looked down and | Carol's shoe on the path, side view | INS shoe | anim, locked | "She looked down" |
| 96 | 3:12.3 | 2.3 | left These are the reason I'm still | Carol and heroine close, talking | M 2S | anim, locked | "the reason I'm still walking" |
| 97 | 3:14.6 | 1.6 | walking like this | Carol's legs walking | INS legs | anim, locked | "walking like this" |
| 98 | 3:16.1 | 1.1 | I thought she was | Heroine kneeling at a shoe rack full of chunky trainers at home | W | anim, locked | "what I normally wore": her shoe history as a rack |
| 99 | 3:17.2 | 1.6 | joking She wasn't, she asked | Thumbs pressing the thick blue collar of a trainer | INS hands | anim, pan/track | "big soft" |
| 100 | 3:18.8 | 2.3 | what I normally wore I told her, big soft | Chunky grey trainer on her foot at home | INS old shoe | anim, pull-out | "normally wore" |
| 101 | 3:21.1 | 2.6 | cushioned shoes Because I thought more | She wobbles in the living room, hand to the sofa | M | anim, pan/track | "cushioned shoes" |
| 102 | 3:23.7 | 2.1 | cushion meant more protection Carol | Chunky trainer on a rug | INS old shoe | anim, push-in | "more protection" |
| 103 | 3:25.8 | 0.6 | shook | Park two-shot: Carol shakes head, hands out | M 2S | anim, locked | "Carol shook her head" |
| 104 | 3:26.4 | 2.4 | her head, that's exactly | Carol's face speaking | CU | anim, locked | "that's exactly" |
| 105 | 3:28.8 | 1.1 | what I used to | Heroine's face listening | CU | anim, push-in | "what I used to think" |
| 106 | 3:29.9 | 1.6 | think When she | Carol's slim shoe next to heroine's bulky white trainer on the path | INS both shoes | anim, locked | comparison in one frame |
| 107 | 3:31.4 | 2.0 | explained something nobody had | Heroine at the rack pulling trainers out | M | anim, locked | "explained something" |
| 108 | 3:33.4 | 2.0 | ever explained to me When | Heroine's face, eyes shut | CU | anim, locked | "nobody had ever explained" |
| 109 | 3:35.5 | 3.9 | your shoe sits on a big soft platform Your feet have | Her face looking down, worried | CU | anim, pan/track | "sits on a big soft platform" |
| 110 | 3:39.4 | 1.3 | a harder time sensing | Bulky tan trainer pressing down on a white road marking | INS old shoe | anim, locked | "harder time sensing": thick sole between foot and ground |
| 111 | 3:40.7 | 0.4 | what's | Same shoe, closer, sole squashing | INS | anim, locked | same |
| 112 | 3:41.1 | 2.3 | underneath them When the heel is | Her legs in white trainers on tarmac | INS feet | anim, pull-out | "underneath them" |
| 113 | 3:43.4 | 3.4 | raised Your body isn't standing completely flat anymore | White trainers on a cracked path, heel raised | INS feet | anim, locked | "heel is raised / isn't standing flat" |
| 114 | 3:46.8 | 2.1 | You're slightly pitched | A plus-size woman in a floral top braces both hands on hallway walls | M | anim, pan/track | "slightly pitched forward": a second persona for the consequence |
| 115 | 3:48.9 | 2.6 | forward And when a narrow | Dark trainers shuffling on a hallway floor | INS feet | anim, pull-out | "forward" |
| 116 | 3:51.5 | 2.1 | front squeezes your toes | Heroine at the rack holding a trainer sole-up, looking at its narrow front | M | anim, locked | "narrow front squeezes" |
| 117 | 3:53.6 | 0.8 | together The | Her face beside the trainer toe | CU | anim, pull-out | "together" |
| 118 | 3:54.4 | 3.5 | very toes that should give you a broad, steady base | METAPHOR WORLD: bare foot on a black mirror floor, toes spreading, sparkles | INS foot | anim, pull-out | "toes that should give you a broad steady base" |
| 119 | 3:57.9 | 3.9 | Have nowhere to spread And she said | Two bare feet on the mirror floor, toes spread | INS feet | anim, pull-out | "nowhere to spread" (shown as its opposite) |
| 120 | 4:01.8 | 2.8 | the sentence that stayed with me | Bare toes gripping mossy stones | INS foot | anim, locked | "the sentence that stayed with me" |
| 121 | 4:04.6 | 1.9 | At our age, I don't | Carol barefoot in a white dress in a forest, arms out | W | anim, pull-out | "At our age" |
| 122 | 4:06.5 | 2.1 | want more shoe between me | Bare foot on moss | INS foot | anim, locked | "more shoe between me" |
| 123 | 4:08.5 | 3.0 | And the ground I wanna know where | Bare feet walking on moss under a white hem | INS feet | anim, pan/track | "and the ground" |
| 124 | 4:11.5 | 3.7 | the ground is She was | The beige shoe stepping on grass | INS shoe | anim, pan/track | "know where the ground is": from bare foot to the shoe on the same grass |
| 125 | 4:15.2 | 2.7 | wearing the HF stride from hack footwear | PRODUCT: the pair on the wooden deck, caption "HF STRIDE" | PRODUCT pair | anim, push-in | name on the product (4:15) |
| 126 | 4:17.9 | 1.9 | Completely flat from heel to | Shoe on foot, low front three-quarter, heel and toe level | INS shoe | anim, push-in | "completely flat from heel to toe" |
| 127 | 4:19.8 | 1.8 | toe So your body stays naturally | Group legs walking | INS legs | anim, pull-out | "your body stays" |
| 128 | 4:21.6 | 2.3 | aligned A | Shoe on foot in grass, profile | INS shoe | anim, pull-out | "aligned" |
| 129 | 4:23.9 | 3.2 | wide toe box so your toes can finally spread | TOP VIEW of both shoes on soil from the wearer's eye, toes wiggle under the knit | POV top | anim, push-in | "wide toe box so your toes can finally spread" |
| 130 | 4:27.0 | 2.4 | And grip a thin flexible sole So | Two hands fold the shoe in half, sole outward | INS hands+shoe | anim, locked | "thin, flexible sole" |
| 131 | 4:29.5 | 2.6 | your feet can actually feel what you're walking on | Graphic: a foot sole on pale blue, green tick appears | GRAPHIC | anim, locked | "feel what you're walking on" |
| 132 | 4:32.1 | 1.3 |  | Legs walking along a fallen log | M legs | anim, locked | balance, "walking on" |
| 133 | 4:33.4 | 1.0 | Lightweight with grip | Shoe on the log, side | INS shoe | anim, pull-out | "Lightweight" |
| 134 | 4:34.4 | 1.2 | underneath In a | Hand holds the shoe sole-up | INS sole | anim, locked | "grip underneath" |
| 135 | 4:35.6 | 1.3 | heel that stays secure Instead | Macro of the tread with HF logo | ECU sole | anim, pull-out | "grip": real tread pattern |
| 136 | 4:37.0 | 1.2 | of sliding around | Top view walking the log | POV | anim, pull-out | "heel that stays secure / not sliding" |
| 137 | 4:38.2 | 2.1 | But the part that really | Bench: Carol slips a shoe off, heroine leans in | M 2S | anim, locked | "the part that really got me" |
| 138 | 4:40.3 | 2.2 | got me She | Heroine's face, impressed | CU | anim, push-in | reaction |
| 139 | 4:42.5 | 0.8 | stepped into | Carol standing, shoes on the path | M | anim, locked | "She stepped" |
| 140 | 4:43.3 | 1.9 | there without bending over | Foot sliding into the shoe, no hands | INS shoe | anim, pull-out | "stepped in without bending over" |
| 141 | 4:45.2 | 5.4 | No bouncing on one leg, no fighting with laces She literally | Legs walk away down the path | M legs | anim, push-in | "no fighting with laces" |
| 142 | 4:50.6 | 1.0 | stepped in | Shoe side on the path | INS shoe | anim, pan/track | "stepped in" |
| 143 | 4:51.6 | 0.8 | and walked away | Carol stands, heroine still on the bench watching | W 2S | anim, locked | "and walked away" |
| 144 | 4:52.4 | 1.8 | I ordered a pair that night | Home: heroine on the sofa with her phone, order screen | M | anim, push-in | "I ordered a pair that night" |
| 145 | 4:54.3 | 0.8 | when they arrived | She lifts the shoe out of a plain box with tissue | M | anim, locked | "When they arrived" |
| 146 | 4:55.0 | 1.8 | I expected another | Hands hold the shoe, three-quarter top | INS product in hand | anim, pull-out | "I expected another comfortable shoe" |
| 147 | 4:56.8 | 1.1 | comfortable shoe | She studies it over the box | M | anim, locked | same |
| 148 | 4:57.9 | 2.2 | I'd bought plenty of those, | Hands sorting a floor of old trainers | INS hands | anim, locked | "I'd bought plenty of those" |
| 149 | 5:00.2 | 1.1 | this felt different | Heel sliding into the shoe, macro | ECU heel | anim, pan/track | "This felt different": the try-on |
| 150 | 5:01.3 | 2.5 | The first thing I noticed was my toes | Shoe on her foot on the living-room floor | INS shoe | anim, pull-out | "I noticed" |
| 151 | 5:03.8 | 2.0 | They weren't touching each other | She sits forward on the sofa touching her toes through the knit | M | anim, locked | "my toes weren't touching each other" |
| 152 | 5:05.7 | 1.0 | They had room, | Both shoes on her feet, front | INS shoes | anim, locked | "They had room" |
| 153 | 5:06.7 | 2.6 | real room Then I stood up | Top/front of both shoes, toes moving | INS shoes | anim, push-in | "Real room" |
| 154 | 5:09.3 | 2.3 | And instead of | Her face, surprised | CU | anim, push-in | relief acted on the face |
| 155 | 5:11.5 | 2.5 | feeling like I was standing on two pillars, | A toe pressing a mauve foam block | INS metaphor | anim, push-in | "standing on two pillars": the old feeling as a prop |
| 156 | 5:14.0 | 2.1 | I felt planted like my whole foot | Shoe planted on wood floor | INS shoe | anim, push-in | "I felt planted" |
| 157 | 5:16.2 | 1.9 | was actually underneath | Legs walking across the living room | M legs | anim, pull-out | "actually underneath me" |
| 158 | 5:18.1 | 1.2 | me By | Full figure standing in the living room looking down at her feet | W | anim, locked | she stands unaided |

Rest of the ad (shots 159 to 282, from the sheets):
- 159 to 190 (5:19 to 6:16), the wins. Each is one place and the support she no longer uses: kitchen counter wiped standing (160 to 162); Target with a hand basket, then a grey flash of her old self on the cart (163 to 167); front steps with the hand off the rail (168 to 173, then a top view of her shoes, 174); the walking group, her in front (175 to 179); "A month later" in a new navy jacket (180 to 183); then the full after-look, hair down, cream top, jeans, in four errands of one shot each (184 to 190).
- 191 to 242 (6:16 to 7:43), back in the Target aisle. An exterior re-establishes the place (191). The new partner walks into an existing two-shot (193 to 194) and is introduced by her props: ponytail, lilac set, a tumbler with a readable brand (195 to 197). Looks pass between three faces in shots of 0.6 to 1.2 s (198 to 212). Her eyes go down to the shoes (213, 216). "What shoes are those?" starts the second feature run, told by the heroine: named pair on the aisle floor (218), a rainbow-soled cushioned shoe dropped in a pedal bin (220), the shoe floating in a grey studio for "flat zero drop" (221), lace and knit macro for "wide toe box" (222), on the floor and in grass (223 to 224), folded in two hands (225), walking (226 to 227), step-in with no hands on a doormat and at home (228 to 229). The rival takes out her phone (232). The heroine leaves with her cart and walks off through a mall (237 to 242).
- 243 to 250 (7:43 to 7:57), the recap: eight product shots, one per feature caption, most of them the mentor's shots again (log, top view, fold, sole in hand).
- 251 to 263 (7:57 to 8:20), "you": four other women of different builds (a tall woman on porch steps, a large woman in a blazer, a woman sweeping, a very large woman in a floral top holding furniture and walls), a shop assistant and an older woman holding the shoe up to camera (256 to 257), then the old self on the cart again and the bare foot on stones.
- 264 to 267 (8:20 to 8:31), the offer: pair in the grey studio, a kraft tag reading "half price" swings in, caption "is up to 50% OFF" (264); the shoe from the front, a moulded "30-day guarantee" badge pops on (265); a foot stepping on a wood floor (266); the pair on a sheepskin rug in warm light, "The link is" (267).
- 268 to 282 (8:31 to 9:02), the P.S.: she reads his text, the phone screen is readable (269, 271), she puts the shoes on (274), walks out of the door (275 to 276), joins the walkers (278 to 281), logo and stars over the last shot.

### 2. HIKE Footwear, "He left me, and I fell apart" (m2590349628147652): shots 1 to 153, 0:00 to 4:45

Sheets: `hike_fellapart_shots_*.jpg`. Sung; the spoken column is a machine transcript of a song and has errors.

| # | time | s | spoken over it | on screen | size | motion | what it proves |
|---|---|---|---|---|---|---|---|
| 1 | 0:00.0 | 1.8 | He left me and | Hallway: she stands left in beige sweatsuit, frightened, round belly; he in navy suit pulls a suitcase out of the door | W 2S | anim, locked | "He left me": the leaving is the action in frame |
| 2 | 0:01.8 | 2.9 | I fell apart 20 pounds came out so fast | On the bed edge against a grey wall, crying into her hand, belly visible | M | anim, locked | "Twenty pounds came on": weight shown in the pose |
| 3 | 0:04.6 | 1.6 | started smoking Stop | Plastic chair in a fenced yard, slumped | M | anim, locked | "stopped going out" (caption says "Started smoking": no cigarette shown) |
| 4 | 0:06.2 | 1.5 | going out stop | Armchair by the window, people pass outside | M | anim, locked | "stopped going out": the world outside the glass |
| 5 | 0:07.7 | 1.6 | looking like the woman from my past | Her face at the window, eyes down | CU | anim, locked | "the woman from my past" |
| 6 | 0:09.3 | 2.4 | my skin looked tired my tummy changed | Standing at a mirror, hand on belly | M | anim, locked | "my tummy changed": hand on the named body part |
| 7 | 0:11.7 | 2.3 | my knees got weak My feet complained | Store freezer aisle: bent over a cart | W | anim, push-in | "my knees got weak, my feet complained": leaning is the proof |
| 8 | 0:14.1 | 2.1 | some days walking through the grocery store | Her strained face over the cart handle | CU | anim, pan/track | "walking through the grocery store" |
| 9 | 0:16.2 | 2.0 | felt harder than the day | Chunky beige trainers shuffling beside the cart wheel | INS old shoes | anim, locked | "felt harder than the day before" |
| 10 | 0:18.2 | 2.0 | before Stop dressing up | At the wardrobe, hand on a hanging coat, not taking it | M | anim, locked | "stopped dressing up" |
| 11 | 0:20.2 | 1.4 | stop making plans stop | Her face at the wardrobe, eyes closed | CU | anim, push-in | "stopped making plans" |
| 12 | 0:21.6 | 1.6 | feeling like myself somehow | Bathroom mirror: over-shoulder, touching her face | M mirror | anim, locked | "stopped feeling like myself" |
| 13 | 0:23.2 | 2.4 | then five years later He saw me again | TIME JUMP: his face, older, a younger woman at his shoulder | CU 2 | anim, locked | "he saw me again" |
| 14 | 0:25.6 | 1.7 | and barely recognized me now | Her AFTER face: silver bob, olive shirt, eyes closed, calm | CU | anim, locked | "barely recognized me now": after-state at 0:25 |
| 15 | 0:27.3 | 2.9 | I was waiting for my granddaughter's school bell | School gate: children run out | W | anim, locked | "my granddaughter's school bell": the place of the meeting |
| 16 | 0:30.2 | 3.3 | ringing through the air Kids came running through the | Her smiling down at a child's head in foreground | M | anim, locked | "Kids came running" |
| 17 | 0:33.5 | 2.5 | gates, parents waiting everywhere | Wide: gate with bell, she stands left in jeans, children and a parent | W | anim, pull-out | "parents waiting" |
| 18 | 0:36.1 | 1.8 | Then I saw him by | Her face turning, startled | CU | anim, locked | "Then I saw him" |
| 19 | 0:37.8 | 1.9 | the sidewalk, and my whole chest | Over her shoulder: he and the new wife stand far down the pavement | W over-shoulder | anim, push-in | "twenty feet away" shown as real distance |
| 20 | 0:39.7 | 1.4 | pulled in tight Robert's | Her face, tight smile | CU | anim, locked | "my whole chest pulled in tight" |
| 21 | 0:41.1 | 2.4 | standing 20 feet away, his new | His face with the wife beside | CU 2 | anim, locked | "twenty feet away" |
| 22 | 0:43.5 | 1.0 | wife right by | Him and the new wife, her arm through his | M 2S | anim, locked | "his new wife right by his side" |
| 23 | 0:44.6 | 1.3 | his side Perfect | Her hand on his suit sleeve | INS hand | anim, pull-out | "by his side" |
| 24 | 0:45.9 | 2.0 | ponytail fitted jeans, slim and | New wife: ponytail, lilac vest top, slim | MCU | anim, locked | "fitted jeans": the rival introduced by her outfit |
| 25 | 0:47.9 | 1.8 | polished, looking bright | Her profile | CU | anim, locked | "slim and polished" |
| 26 | 0:49.7 | 1.2 | She was everything | Heroine's face, wide-eyed | CU | anim, locked | "She was everything" |
| 27 | 0:50.9 | 1.3 | I pictured through those | FLASHBACK blue night: the old her curled on the bed | M | anim, pan/track | "through those long" |
| 28 | 0:52.2 | 4.0 | long and lonely nights then And Robert turned and | Black-and-white vignette: he embraces the new wife, the old her faint in the corner | M B&W | anim, pan/track | "lonely nights": imagined scene in one separate grade |
| 29 | 0:56.2 | 1.8 | saw me And a smile just | Her face now, steady smile | CU | anim, locked | "and his smile" |
| 30 | 0:58.1 | 2.2 | disappeared One looked turned into | His face turning to her | CU | anim, pan/track | "One look turned into another" |
| 31 | 1:00.2 | 1.7 | another Like he | Over his shoulder: she stands composed | M over-shoulder | anim, pan/track | "into another" |
| 32 | 1:01.9 | 1.6 | couldn't place me there | He steps forward staring, wife looks at him | M 2S | anim, push-in | "place me there" |
| 33 | 1:03.5 | 1.1 | His eyes went down | His face, eyes dropping | ECU | anim, locked | "His eyes went down" |
| 34 | 1:04.6 | 1.0 | toward my shoes | Her feet on the pavement: beige knit shoes under jeans (near-still, 1.0 s) | INS shoes | near-still, locked | "toward my shoes": FIRST product sight at 1:04, unnamed |
| 35 | 1:05.6 | 1.1 | And slowly back | His face, eyes rising | ECU | anim, push-in | "then slowly back" |
| 36 | 1:06.6 | 1.2 | up to my face | Her face, pleased | CU | anim, locked | "up to my face" |
| 37 | 1:07.8 | 2.2 | Five years since he walked away | Wide at the gate: she looks up at him, wife's back in foreground | W 2S | anim, push-in | "he walked away" (line says the past, picture holds the present) |
| 38 | 1:10.0 | 1.5 | Now he couldn't | His face, eyes wide | ECU | anim, locked | "now he couldn't" |
| 39 | 1:11.5 | 0.9 | look away | Her face | CU | anim, locked | "look away" |
| 40 | 1:12.3 | 1.5 | He left when I got | FLASHBACK muted beige: the old her bent over an armchair arm | M | anim, pan/track | "when I got slower" |
| 41 | 1:13.9 | 1.1 | slower When | Him in a dark suit at the door, eyes down, greyed grade | MCU | anim, pull-out | "when I got slower" |
| 42 | 1:14.9 | 0.7 | my world | Him leaving through the door | M | anim, locked | "when my world got" |
| 43 | 1:15.6 | 1.4 | got small and tight | Wide empty room: she stands by the chair, he exits with the suitcase | W | anim, pan/track | "small and tight": the room is the small world |
| 44 | 1:17.0 | 0.9 | When I held | Porch steps: both hands on the rail | M | anim, locked | "When I held" |
| 45 | 1:17.9 | 2.1 | the rail on every stair Stop | Hands gripping the rail | INS hands | anim, locked | "on every stair" |
| 46 | 1:20.0 | 1.7 | going out at night | Armchair by a dark window | M | anim, locked | "stopped going out" |
| 47 | 1:21.7 | 2.3 | He left for someone younger Someone | He and the new wife walk in a park | M 2S | anim, push-in | "someone younger" |
| 48 | 1:24.1 | 1.8 | active, thin and free But | Him looking at her smiling | MCU 2 | anim, locked | "thin and free" |
| 49 | 1:25.9 | 2.2 | the woman at those school gates Wasn't who we | Back at the gate: she in foreground, he small behind | W | anim, pan/track | "at those gates wasn't who" |
| 50 | 1:28.1 | 2.0 | left behind She was me | Her face, smile | CU | anim, push-in | "she was me" |
| 51 | 1:30.1 | 2.6 | at 62 I got in heavy, 20 | Bedroom: the old her pushing up from the bed, hand on knee | M | anim, locked | "I'd gotten heavy" |
| 52 | 1:32.6 | 1.7 | pounds Came on so fast, | Sitting on the bed, hands braced | M | anim, locked | "on so fast" |
| 53 | 1:34.3 | 1.1 | my shoulders curved | Top of her bowed head | CU | anim, push-in | "my shoulders curved, my knees" |
| 54 | 1:35.4 | 2.5 | My knees complained, I bit into the woman From | Her face, eyes down | MCU | anim, locked | "I barely knew" |
| 55 | 1:37.9 | 1.4 | my past, my feet hurt | Chunky beige trainers on a store floor | INS old shoes | anim, push-in | "from my past" |
| 56 | 1:39.3 | 1.7 | Walking through the market | Store aisle: walking stiffly, hand on belly | M | anim, push-in | "walking through" |
| 57 | 1:41.0 | 2.0 | Parking lots felt twice as long I | Outside the store on the kerb, standing still | W | anim, locked | "twice as long" |
| 58 | 1:43.0 | 2.1 | grabbed a cart before I needed | Leaning on a cart in the aisle | W | anim, push-in | "before I needed it" |
| 59 | 1:45.1 | 2.1 | it Just to have something to lean on | Hands on the cart handle against her belly | INS hands | anim, pan/track | "just to have something" |
| 60 | 1:47.2 | 2.2 | Started smoking when I felt stressed I | Porch chair, slumped, eyes shut | M | anim, locked | "when ..." |
| 61 | 1:49.4 | 2.0 | stopped doing my hair some days | Bathroom mirror, hand to her hair | M mirror | anim, pan/track | "my hair some days" |
| 62 | 1:51.4 | 0.9 | My skin looked | Her face in the mirror | CU | anim, locked | "looked tired" |
| 63 | 1:52.3 | 1.3 | tired, my tummy changed, | Full-length mirror, hand on belly | M mirror | anim, locked | "my tummy changed" |
| 64 | 1:53.6 | 2.0 | and slowly I just faded away | Her face, eyes aside | CU | anim, locked | "just faded away" |
| 65 | 1:55.6 | 2.2 | I shuffled more than I was walking, | Garden path: shuffling | W | anim, push-in | "I shuffled more" |
| 66 | 1:57.8 | 1.1 | watched every | Trainers at a kerb edge | INS old shoes | anim, pull-out | "walking, watched" |
| 67 | 1:59.0 | 1.0 | curve below | Stepping down a kerb, eyes on her feet | M | anim, locked | "every curb below" |
| 68 | 1:60.0 | 2.5 | Even in amongst became a memory, | Evening room: standing at a dark window | M | anim, locked | "became a memory" |
| 69 | 2:02.5 | 1.9 | I kept finding reasons not to go | Armchair under a lamp, hands in lap | M | anim, locked | "reasons not to go" |
| 70 | 2:04.4 | 1.7 | But I still wanted | Market: he walks ahead holding out a hand, she lags | W 2S | anim, locked | "he wanted weekends" |
| 71 | 2:06.0 | 0.9 | weekends, | Her anxious face, his hand in the corner | CU | anim, locked | "wanted weekends" |
| 72 | 2:06.9 | 1.0 | I'll mark its parks | He gestures onward, she stays back | M 2S | anim, locked | "out, markets" |
| 73 | 2:07.9 | 2.9 | and trails to see I kept choosing benches, over | Park bench: she sits, he stands over her | W 2S | anim, locked | "I kept" |
| 74 | 2:10.8 | 2.0 | walking, till they stopped waiting for | He walks away from the bench | W 2S | anim, locked | "till he stopped": he leaves the frame she stays in |
| 75 | 2:12.8 | 0.2 | me | Kitchen, standing (0.2 s) | M | anim, locked | "waiting for me" |
| 76 | 2:13.0 | 2.4 | Then one morning in my kitchen, | Kitchen: falling, arm flung at the counter | M | anim, pull-out | "in my kitchen": the fall acted |
| 77 | 2:15.4 | 2.6 | my foot slipped across the floor I reached out | Top view: on hands and knees on the floor | W overhead | anim, locked | "across the floor" |
| 78 | 2:17.9 | 1.6 | fast to grab the counter, | Hands on her knee | INS hands on knee | anim, push-in | "the counter": one body part, the knee |
| 79 | 2:19.5 | 2.2 | missed it I went down hard, | Sitting on the floor against the cabinet holding her knee, scared | M | anim, locked | "down hard" |
| 80 | 2:21.7 | 2.5 | nothing broke but fear, moved in and fear | Bathroom mirror, frightened face | M mirror | anim, locked | "but fear moved in" |
| 81 | 2:24.2 | 1.9 | can change you fast | POV down her leg: trainer on a cracked kerb stone | POV foot | anim, pan/track | "change you fast" |
| 82 | 2:26.2 | 2.1 | Every curb became a question, | Stepping off a kerb sideways | M | anim, locked | "Every curb became" |
| 83 | 2:28.3 | 1.9 | every staircase made me pause | Her face beside a metal stair rail | MCU | anim, push-in | "made me pause" |
| 84 | 2:30.2 | 1.5 | Railings became something | At the stairs, hand on banister | MCU | anim, locked | "Railings became" |
| 85 | 2:31.6 | 1.1 | I searched for, walls | Hand on banister | INS hand | anim, pan/track | "for, walls" |
| 86 | 2:32.7 | 0.9 | became something | Hallway: both palms on the walls as she walks | W | anim, locked | "became something" |
| 87 | 2:33.6 | 1.0 | and I touched | Palm flat on the wall | INS hand | anim, push-in | "I'd touch" |
| 88 | 2:34.6 | 0.9 | Parking lots | Top view of a car park, her small on the path (still, 0.9 s) | W overhead | STILL, locked | "Parking lots and" |
| 89 | 2:35.5 | 1.3 | and lets, how floor | Trainer stepping in a puddle on tile | INS old shoe | anim, push-in | "wet tile floors" |
| 90 | 2:36.7 | 1.8 | started feeling like too | Doorway: gripping both door frames, looking out | M | anim, locked | "like too much" |
| 91 | 2:38.5 | 1.4 | much Little by little, | At the front door, holding the handle | M | anim, locked | "Little by little" |
| 92 | 2:39.9 | 0.9 | day by day, | Trainer on a door mat | INS old shoe | anim, pull-out | "day by day" |
| 93 | 2:40.8 | 2.5 | I gave more of my life away Nah, | Hallway walls again (same set-up as 86) | W | anim, locked | "of my life away" |
| 94 | 2:43.3 | 1.4 | because I wanted | Palm on wall again (same as 87) | INS hand | anim, push-in | "I wanted to" |
| 95 | 2:44.7 | 2.4 | to, I just got scared of what my feet | Trainers on store tile | INS old shoes | anim, locked | "scared of what" |
| 96 | 2:47.2 | 1.7 | might do I got slow, I | Armchair by the window, people outside | M | anim, locked | "I got slow, I got" |
| 97 | 2:48.9 | 1.2 | got scared, stop | Hands clasped on her lap | INS hands | anim, locked | "scared, stopped" |
| 98 | 2:50.0 | 1.9 | going everywhere Watch | Back of her head, the street beyond the window | CU from behind | anim, locked | "going everywhere" |
| 99 | 2:52.0 | 2.6 | my world get smaller from the | Bedroom: pushing up from the bed, bent | M | anim, pan/track | "get smaller" |
| 100 | 2:54.5 | 1.3 | safety of a chair | Sitting on the bed edge, hands braced | M | anim, push-in | "of a chair" |
| 101 | 2:55.8 | 1.7 | And I thought this was just | Her face, eyes down | CU | anim, push-in | "this was just" |
| 102 | 2:57.6 | 0.3 | age | Same, eyes aside (0.3 s) | CU | anim, locked | "aging, something" |
| 103 | 2:57.9 | 2.1 | And something 62 would bring | Armchair, hands on knees | M | anim, locked | "sixty-two" |
| 104 | 3:00.0 | 3.0 | I didn't know that five years later I'd be | AFTER: walking a suburban pavement upright, olive shirt, jeans | W | anim, push-in | "five years later" |
| 105 | 3:03.0 | 1.1 | walking differently | Her beige knit shoes striding on the pavement | INS shoes | anim, pull-out | "differently": product on feet again |
| 106 | 3:04.2 | 0.3 | than | Same, wider (0.3 s) | INS shoes | anim, pull-out | "differently" |
| 107 | 3:04.5 | 3.9 | four months ago My daughter found a walking group nearby | FLASHBACK: the old her on the phone in a doorway | MCU | anim, locked | "found a walking" |
| 108 | 3:08.4 | 2.5 | I nearly stayed home that morning | At the open front door, phone in hand, hesitating | W | anim, locked | "I nearly stayed" |
| 109 | 3:10.8 | 2.0 | But something made me try | Park path: the old her in beige, looking at her feet | W | anim, pan/track | "but something" |
| 110 | 3:12.8 | 5.7 | That's where I noticed Carol 71 And moving strong, older than me But | Park: Carol in the orange jacket strides past, heroine behind | W 2S | anim, pull-out | "and moving strong": mentor enters by walking past her |
| 111 | 3:18.5 | 3.0 | somehow always several steps beyond She | Over heroine's shoulder: Carol's back moving ahead | M over-shoulder | anim, pull-out | "always several" |
| 112 | 3:21.5 | 2.3 | stepped off curves without looking | Carol steps off a kerb, heroine small behind | W | anim, push-in | "off curbs" |
| 113 | 3:23.8 | 2.3 | Crossed the grass without a care Walked | Carol's shoes crossing grass, heroine small in background | INS shoes + figure | anim, pan/track | "without a care" |
| 114 | 3:26.1 | 4.0 | straight up the park, sat stairs Without reaching for the rail | Carol climbs park steps, hand off the rail | W | anim, push-in | "without reaching" |
| 115 | 3:30.1 | 2.3 | I was six steps back behind her | Heroine at the bottom of the steps holding the rail, Carol above | W 2S | anim, locked | "back behind her" |
| 116 | 3:32.4 | 1.4 | Eyes on every crack | POV: heroine's own feet in beige shoes straddling a crack (the old trainers elsewhere; here slim shoes) | POV top | anim, pull-out | "every crack below" |
| 117 | 3:33.9 | 1.1 | below And all | Heroine's profile watching Carol ahead | CU over-shoulder | anim, pan/track | "And all I kept" |
| 118 | 3:34.9 | 1.2 | I kept on wondering | Carol's face | CU | anim, pan/track | "on wondering was" |
| 119 | 3:36.2 | 2.1 | Was how does she move like that | Carol with a family group | W | anim, pull-out | "move like" |
| 120 | 3:38.3 | 6.7 | Everywhere she goes Then I noticed careless sneakers No | Carol's legs and shoes walking toward camera (6.7 s) | M legs | anim, pull-out | "her shoes ..." |
| 121 | 3:45.0 | 2.1 | giant cushion stacked up high, | Shoe on foot, three-quarter, on the path | INS shoe | anim, locked | "No giant cushion" |
| 122 | 3:47.1 | 2.5 | no narrow front squeeze in her toes, no | Shoe toe-on mid-step | INS shoe | anim, pull-out | "squeezing her" |
| 123 | 3:49.6 | 1.9 | raised heel beneath her stride | Shoe from behind/side, HF on tongue | INS shoe | anim, locked | "heel beneath" |
| 124 | 3:51.5 | 1.8 | Wide in front so toes could | Carol's legs beside a friend, shoe forward | M legs | anim, pull-out | "Wide in front so" |
| 125 | 3:53.3 | 2.5 | spread, flat beneath from heel to toe | Shoe on grass, low profile view | INS shoe | anim, pull-out | "from heel to toe": flat sole against the ground line |
| 126 | 3:55.8 | 2.4 | Thin and flexible underfoot, | Shoe side-on | INS shoe | anim, locked | "underfoot, closer" |
| 127 | 3:58.2 | 2.0 | closer to the ground below | Carol's legs walking the path | M legs | anim, pull-out | "to the ground" |
| 128 | 4:00.2 | 4.1 | H-shaped stride from hike was what she wore | PRODUCT: the pair on a wooden deck | PRODUCT pair | anim, push-in | "from HIKE was what": named at 4:00 |
| 129 | 4:04.3 | 1.1 | Secure heel | Legs walking a fallen log | M legs | anim, pan/track | "Secure heel" |
| 130 | 4:05.4 | 1.2 | grip underneath, | Hand holds the shoe sole-up | INS sole | anim, locked | "grip underneath" |
| 131 | 4:06.6 | 0.8 | light enough | Macro tread with logo | ECU sole | anim, pan/track | "light enough" |
| 132 | 4:07.4 | 1.9 | to walk some more And then came | Two hands fold the shoe | INS hands+shoe | anim, pull-out | "to walk some more" (flex) |
| 133 | 4:09.3 | 1.4 | the part I love, | Feet on the log from above | POV | anim, pull-out | "the part I loved" |
| 134 | 4:10.8 | 1.8 | no bending Low to | Heel sliding in, macro | ECU heel | anim, pan/track | "no bending low" |
| 135 | 4:12.5 | 1.3 | start, no laces and | Top view of both shoes on soil | POV top | anim, push-in | "No laces" |
| 136 | 4:13.8 | 2.0 | no balancing No making shoes | Shoe on foot on a rug at home | INS shoe | anim, pan/track | "no making shoes" |
| 137 | 4:15.8 | 1.6 | the hardest part Step | Carol standing looking down at her feet | W | anim, locked | "the hardest part" |
| 138 | 4:17.4 | 2.0 | right in, heel stays firm | Shoe on the path, side | INS shoe | anim, pull-out | "Step right in" |
| 139 | 4:19.4 | 2.0 | and you're already out the door | Carol coming down garden steps | W | anim, pull-out | "out the door" |
| 140 | 4:21.3 | 2.6 | I wanted my life back, I | Shoe landing on a stone step | INS shoe | anim, pull-out | "back, I wanted" |
| 141 | 4:23.9 | 2.1 | wanted places I could go | Heroine and Carol jog-walk together in the park | W 2S | anim, pull-out | "places I could go" |
| 142 | 4:26.0 | 2.0 | I was tired of every sidewalk | Carol's laughing face, friends behind | MCU | anim, push-in | "I was tired of" |
| 143 | 4:28.0 | 1.1 | making me | Group walking, heroine behind looking down | W | anim, pull-out | "making me" |
| 144 | 4:29.0 | 1.0 | move slow | Old white trainer on a pavement crack | INS old shoe | anim, pull-out | "move slow" |
| 145 | 4:30.0 | 2.2 | More walks, more plans, | Home: ordering on her phone | M | anim, push-in | "More walks" |
| 146 | 4:32.3 | 0.8 | more | Lifting the shoe from the box | M | anim, locked | "more people" |
| 147 | 4:33.0 | 2.0 | people I could see I wasn't | Shoe in hand, three-quarter top | INS product in hand | anim, pan/track | "I could see" |
| 148 | 4:35.0 | 1.7 | trying to be younger, | Studying the shoe over the box | M | anim, locked | "to be younger" |
| 149 | 4:36.7 | 1.1 | I just wanted | Heel sliding into the shoe, macro | ECU heel | anim, pan/track | "I just wanted back": the try-on |
| 150 | 4:37.8 | 1.8 | Back the woman | Shoe on foot on the floor | INS shoe | anim, pan/track | "I just wanted back" |
| 151 | 4:39.6 | 2.0 | in me | On the sofa, bending to touch her toes | M | anim, locked | "the woman in me" |
| 152 | 4:41.6 | 1.2 | Day | Both shoes on her feet from the front | INS shoes | anim, push-in | toe room |
| 153 | 4:42.8 | 1.8 | four, I watched the ground last | Legs walking across the room | M legs | anim, locked | "I watched" |

Rest of the ad (shots 154 to 240, from the sheets):
- 154 to 175 (4:44 to 5:28), the wins, same construction and several of the same shots as ad 1: Target with a basket, neighbourhood walks from behind and from the front, front steps with the hand hanging free (159 to 162), the walking group, the navy jacket, hair down in a bedroom mirror.
- 176 to 182 use the heroine of ad 1 (long hair, cream off-shoulder top) for a café, a shop and a hairdresser. In this ad the "after" woman has a bob and an olive shirt: a character break of seven shots.
- 183 to 200 (5:38 to 6:04), back at the school gate. The opening scene is replayed with new lines: the same faces, the hand on his sleeve (190), his eyes, her shoes on the pavement (197).
- 201 to 204, the leaving scene again in a grey grade: the flashback has one look every time it returns.
- 205 to 218, she takes her granddaughter's hand at the gate and walks away up the centre of the frame.
- 219 to 227 (6:50 to 7:04), the recap: grey studio shoe "HF Stride" (219), lace macro "Wide toe box" (220), on grass "Flat sole" (221), fold "Thin and flexible" (222), the log "Secure heel" (223 to 224), sole in hand "Grip underneath" (225), held flat on two palms "Lightweight" (226), step-in at home "Hands-free" (227). One caption, one shot, 0.4 to 2.8 s.
- 228 to 239, his message lights her phone on a table; she puts the phone down, puts the shoes on (233, 236) and walks out at night with the child. No price, no guarantee.
- 240, the end card, 6.3 s: logo, stars, the pair on a sheepskin rug.

### 3. HIKE Footwear, "I ignored the woman beside me" (m2300534650487715): shots 1 to 165, 0:00 to 4:06

Sheets: `hike_plane_shots_*.jpg`. Sung. One set (an aircraft row and its aisle) for the first 152 shots.

| # | time | s | spoken over it | on screen | size | motion | what it proves |
|---|---|---|---|---|---|---|---|
| 1 | 0:00.0 | 2.0 | I ignored the woman beside me | Aircraft row: heroine left (bun, beige sweatsuit, big headphones, round belly), mentor right (silver bob, green silk blouse, dark trousers), both seated | M 2S | anim, locked | "ignored the woman": she looks away from her |
| 2 | 0:02.0 | 0.9 | for almost six | Heroine's profile at the window | CU | anim, locked | "for almost six" |
| 3 | 0:02.9 | 1.7 | hours in the air | Mentor's face by a window, serene | CU | anim, locked | "hours in the air" |
| 4 | 0:04.6 | 1.3 | Headphones on, | Heroine presses headphones on, eyes shut | M | anim, locked | "Headphones on" |
| 5 | 0:05.9 | 0.7 | window seat, | Her face, hand on the ear cup | CU | anim, pan/track | "window seat" |
| 6 | 0:06.6 | 0.9 | barely | Profile, eyes shut | CU | anim, locked | "window seat" |
| 7 | 0:07.5 | 1.6 | noticed she was there | Two-shot master | M 2S | anim, locked | "she was there" |
| 8 | 0:09.1 | 1.4 | Korean woman, | Mentor's feet under the seat: black knit shoes (near-still) | INS shoes | near-still, locked | "Korean woman": FIRST product sight at 0:09, on the stranger's feet, unnamed |
| 9 | 0:10.5 | 1.7 | silver hair, maybe | Mentor's face | CU | anim, locked | "silver hair" |
| 10 | 0:12.2 | 1.5 | 60, maybe less | Two-shot from the heroine's side | M 2S | anim, locked | "maybe less" |
| 11 | 0:13.7 | 2.0 | And she stood up from that airplane seat | Side view: mentor rises from her seat without hands | W profile | anim, locked | "stood up from that airplane seat" |
| 12 | 0:15.7 | 1.1 | and I couldn't stop | Mentor standing, profile | MCU | anim, locked | "and I couldn't" |
| 13 | 0:16.8 | 1.8 | watching her step I | Her black shoes stepping into the aisle | INS shoes | anim, push-in | "her steps" |
| 14 | 0:18.5 | 1.5 | don't talk to people | Two-shot seated, heroine looks at her | M 2S | anim, locked | "I don't talk" |
| 15 | 0:20.0 | 1.6 | on airplanes, that's | Heroine's worried face, headphones at her neck | CU | anim, pull-out | "on airplanes" |
| 16 | 0:21.6 | 1.4 | always been my way | Heroine from the side, mentor's head in foreground | M over-shoulder | anim, locked | "been my way" |
| 17 | 0:23.0 | 1.1 | Buckle up, | Hands closing a seat belt over her belly | INS hands | anim, pull-out | "Buckle up": the named action |
| 18 | 0:24.1 | 1.2 | put my headphones on, | Headphones on again | M | anim, pan/track | "put my headphones on" |
| 19 | 0:25.3 | 0.9 | disappear until | Profile, eyes shut | CU | anim, locked | "until we land" |
| 20 | 0:26.2 | 1.6 | we land that day We | Two-shot master | M 2S | anim, locked | "that day" |
| 21 | 0:27.9 | 2.1 | were flying out to Seattle, | Wing and clouds through the window | INS window | anim, locked | "to Seattle" |
| 22 | 0:30.0 | 2.0 | clouds rolling underneath | Two-shot, wider | M 2S | anim, locked | "clouds rolling" |
| 23 | 0:31.9 | 2.5 | She sat quietly beside me, | Mentor's face | CU | anim, locked | "She sat quietly" |
| 24 | 0:34.4 | 2.5 | little black shoes on her feet Four | Her black shoes, three-quarter | INS shoes | anim, locked | "little black shoes": the line names the shoe, the shot shows it |
| 25 | 0:36.9 | 2.1 | hours in, I had to stand, | Heroine's strained face | CU | anim, push-in | "I had to stand" |
| 26 | 0:39.0 | 1.3 | and my knees were | Her belly and thighs in the seat | INS body | anim, pan/track | "and my knees were" |
| 27 | 0:40.3 | 1.3 | stiff and tight I | Hands on her knees, chunky beige trainers below | INS knees | anim, locked | "stiff and tight": the knee, with her old shoes in the same frame |
| 28 | 0:41.6 | 1.0 | pushed against the | Hand pushing on the armrest | INS hand | anim, locked | "I pushed against" |
| 29 | 0:42.7 | 1.9 | armrest twice, just to get | Half-risen, gripping the armrest | M | anim, locked | "the armrest twice" |
| 30 | 0:44.6 | 1.8 | myself upright Held | Standing bent, both hands on armrests | M | anim, locked | "myself upright" |
| 31 | 0:46.4 | 1.7 | the seats along the | Hand on a seat-back headrest cover | INS hand | anim, pull-out | "along the aisle" |
| 32 | 0:48.1 | 2.0 | aisle, took each step a little | Chunky trainers shuffling in the aisle | INS old shoes | anim, push-in | "took each step" |
| 33 | 0:50.1 | 0.7 | slow Watching | From behind: walking the aisle holding seats | M back | anim, pull-out | "a little slow" |
| 34 | 0:50.8 | 0.8 | where | From the front: walking the aisle, hands out to both seat rows | W | anim, pull-out | "where I placed" |
| 35 | 0:51.6 | 1.4 | I placed my feet, | Over-shoulder down the aisle | CU back | anim, pull-out | "my feet everywhere" |
| 36 | 0:53.0 | 0.8 | everywhere | Trainers stepping | INS old shoes | anim, push-in | "my feet everywhere" |
| 37 | 0:53.8 | 1.6 | I had to go Then | At the lavatory door | M | anim, locked | "I had to go" |
| 38 | 0:55.4 | 1.8 | I came back from the | Returning, hand on a seat | M | anim, pull-out | "Then I came back" |
| 39 | 0:57.2 | 2.3 | bathroom Watched her right beside her | Side view: mentor seated, about to rise | W profile | anim, locked | "her rise beside" |
| 40 | 0:59.5 | 1.0 | seat No pushing, | Mentor standing in the aisle, heroine small behind watching | W 2 | anim, locked | "No pushing" |
| 41 | 1:00.4 | 0.7 | pulling, | Mentor's hand hanging free by her trousers | INS hand | anim, locked | "pulling, grabbing": the hand that grabs nothing |
| 42 | 1:01.1 | 1.3 | grabbing on Just | Black shoes planted | INS shoes | anim, locked | "just standing" |
| 43 | 1:02.4 | 1.3 | standing straight upon | Mentor's profile, upright | MCU | anim, locked | "straight upon" |
| 44 | 1:03.7 | 1.3 | her feet No | Heroine watching, mouth open | M over-shoulder | anim, locked | "her feet" |
| 45 | 1:05.0 | 1.4 | pause, no sway, | Mentor in the aisle facing camera | M | anim, push-in | "No pause" |
| 46 | 1:06.4 | 2.6 | no looking down | Mentor's torso and free arm | M | anim, pull-out | "No looking down" |
| 47 | 1:09.0 | 2.1 | She stood and walked | Black shoes walking in the aisle | INS shoes | anim, push-in | "She stood" |
| 48 | 1:11.1 | 1.0 | right through | Mentor walking down the aisle, full figure | W | anim, push-in | "and walked right" |
| 49 | 1:12.1 | 2.3 | the crowd Down that | Shoes passing seats | INS shoes | anim, push-in | "through the crowd" |
| 50 | 1:14.4 | 1.7 | narrow airplane I | Heroine standing in the aisle, stunned | M | anim, locked | "airplane aisle" |
| 51 | 1:16.1 | 2.2 | steady Even when it shook, | Mentor mid-aisle, smiling | M | anim, push-in | "steady even" |
| 52 | 1:18.3 | 0.8 | stepped around | Mentor's face in profile | ECU | anim, locked | "Stepped around" |
| 53 | 1:19.1 | 2.0 | the bag with ease Never | Mentor walking | W | anim, push-in | "a bag with ease" |
| 54 | 1:21.1 | 1.2 | once had | Mentor walking toward camera | W | anim, locked | "never once" |
| 55 | 1:22.3 | 2.6 | to look back into her sea She | Mentor lowering herself into her seat | M | anim, locked | "Back into her seat" |
| 56 | 1:24.9 | 2.3 | went easy as could | Two-shot master, both seated | M 2S | anim, locked | "she went, easy" |
| 57 | 1:27.2 | 1.4 | be And one thought kept | Heroine's face, troubled | CU | anim, locked | "And one thought" |
| 58 | 1:28.6 | 1.0 | repeating | Hands kneading her knee | INS knee | anim, locked | "kept repeating" |
| 59 | 1:29.7 | 1.9 | How is she moving better | Heroine turning to the mentor (mentor's head foreground) | M over-shoulder | anim, locked | "how is she moving" |
| 60 | 1:31.5 | 2.0 | than me? Then somehow age came | Mentor answering over the heroine's shoulder | M over-shoulder | anim, locked | "Then somehow" |
| 61 | 1:33.5 | 0.8 | up 74 | Mentor's face | ECU | anim, locked | "Seventy-four" |
| 62 | 1:34.3 | 1.3 | I looked at | Heroine's shocked face | CU | anim, locked | "I looked at her" |
| 63 | 1:35.7 | 2.0 | her then looked at me I was | Two-shot: heroine looks down at her own body | M 2S | anim, locked | "then looked at me" |
| 64 | 1:37.7 | 1.8 | 65, nine years younger | Heroine's face | CU | anim, locked | "Nine years younger" |
| 65 | 1:39.5 | 1.5 | in the seat Beside | Two-shot | M 2S | anim, locked | "in the seat" |
| 66 | 1:41.0 | 2.3 | her, nine years older than me | Mentor's face | CU | anim, locked | "Nine years older" |
| 67 | 1:43.3 | 0.8 | But moving | Heroine's bowed head | CU | anim, locked | "but moving" |
| 68 | 1:44.1 | 1.8 | younger, somehow I | Heroine, hand on belly | M | anim, locked | "younger somehow" |
| 69 | 1:46.0 | 2.2 | was holding seats along the aisle | Flash: heroine clinging to seats in the aisle | W | anim, push-in | "seats along" |
| 70 | 1:48.2 | 1.0 | She was steady | Flash: mentor walking free | W | anim, push-in | "she was steady" |
| 71 | 1:49.2 | 1.8 | here and now And all | Mentor's shoes standing | INS shoes | anim, pull-out | "here and now" |
| 72 | 1:51.0 | 1.8 | I could think is I looked down | Two-shot, heroine smiling at her | M 2S | anim, locked | "think as I looked" |
| 73 | 1:52.8 | 1.4 | below Does | Mentor's face | CU | anim, locked | "down below" |
| 74 | 1:54.2 | 1.9 | she know that I don't know | Two-shot, heroine eyes down | M 2S | anim, locked | "that I don't know?" |
| 75 | 1:56.0 | 0.8 | that I notice | Heroine's face, eyes dropping | ECU | anim, locked | "Then I noticed" |
| 76 | 1:56.8 | 1.8 | both our shoes, | Two-shot, both seated, feet visible | W 2S | anim, locked | "both our shoes" |
| 77 | 1:58.5 | 1.0 | mine are thick and | BOTH pairs on the cabin floor: chunky beige trainers left, slim black shoes right (near-still) | INS both shoes | near-still, locked | "Mine were thick": the comparison in one frame |
| 78 | 1:59.5 | 1.5 | soft and tall | Her chunky trainers alone | INS old shoes | anim, locked | "and soft and tall" |
| 79 | 2:01.0 | 0.8 | Hers were flat | The black shoes alone (still, 0.8 s) | INS shoes | STILL, locked | "Hers were flat" |
| 80 | 2:01.8 | 1.1 | and wide in front, | Black shoes from the front, wide toe (near-still) | INS shoes front | near-still, locked | "and wide in front" |
| 81 | 2:02.9 | 0.7 | barely | Both pairs side by side (still, 0.7 s) | INS both shoes | STILL, locked | "barely raised up" |
| 82 | 2:03.6 | 1.7 | raised up at all | Heroine's face looking down | CU | anim, locked | "barely raised up" |
| 83 | 2:05.2 | 2.2 | I'd always thought more cushion, meant | Her trainers from the front | INS old shoes | anim, locked | "more cushion meant" |
| 84 | 2:07.5 | 2.3 | more comfort, more control But | Over her shoulder down to her own trainer | POV | anim, locked | "more control" |
| 85 | 2:09.8 | 1.5 | all that foam beneath my | Her face, doubt | CU | anim, push-in | "beneath my feet" |
| 86 | 2:11.2 | 1.8 | feet kept me farther | Trainer side-on, thick sole | INS old shoe | anim, pan/track | "kept me farther": the thick midsole is the picture of "farther" |
| 87 | 2:13.0 | 0.9 | from below Her | Trainer three-quarter | INS old shoe | anim, push-in | "from below" |
| 88 | 2:13.9 | 1.6 | toes had room to open, | Black shoes side-on | INS shoes | anim, pull-out | "Her toes had room" |
| 89 | 2:15.5 | 1.8 | her heels sat flat | Black shoe heel on the floor | INS shoe | anim, locked | "her heel sat flat" |
| 90 | 2:17.3 | 1.6 | and low with an inflexible | Mentor reaches down and slips a shoe off | INS hand+shoe | anim, locked | "and low": the shoe leaves her foot on camera |
| 91 | 2:19.0 | 1.7 | underneath closer | The shoe on her open palm, mentor's smile above | INS product in hand | anim, pan/track | "underneath, closer" |
| 92 | 2:20.7 | 1.5 | to the ground below | Shoe held between two hands, three-quarter top | INS product in hand | anim, locked | "below" |
| 93 | 2:22.2 | 1.8 | and suddenly those little | Heroine's face, eyes wide | CU | anim, locked | "And suddenly" |
| 94 | 2:24.0 | 1.7 | shoes started making | Two-shot: mentor holds the shoe up between them | M 2S | anim, locked | "started making": the hand-over staged as show-and-tell |
| 95 | 2:25.7 | 1.0 | sense to | Shoe held toe-first to camera, wide toe box | INS product front | anim, locked | "sense to me" |
| 96 | 2:26.7 | 1.5 | me maybe feeling | Shoe on a palm against the window, profile | INS product profile | anim, locked | "Maybe feeling" |
| 97 | 2:28.1 | 1.9 | what you walk on matters | Mentor seated, shoe in her lap | M | anim, locked | "matters more" |
| 98 | 2:30.0 | 1.2 | more than I believe | Shoes on feet from behind, pull tabs | INS shoes back | anim, pan/track | "than I believed" |
| 99 | 2:31.3 | 1.3 | than she bent the | Mentor's legs and both shoes, front (still, 1.3 s) | INS shoes | STILL, locked | "Then she bent" |
| 100 | 2:32.6 | 1.0 | sole with one hand | Shoe held sole-up in one hand, bending | INS sole | anim, locked | "the sole with one" |
| 101 | 2:33.6 | 2.0 | folded easy underneath | Shoe bent in an arc against the window | INS flex | anim, pan/track | "easy underneath": the flex proof |
| 102 | 2:35.5 | 1.6 | that little shoe | Shoe on foot, side | INS shoe | anim, locked | "That little" |
| 103 | 2:37.1 | 0.9 | could move and | Two-shot, both look down at it | M 2S | anim, locked | "shoe could move" |
| 104 | 2:38.0 | 1.5 | flex right along with | Heroine's face, delighted | CU | anim, locked | "and flex right" |
| 105 | 2:39.6 | 1.2 | both her feet | Shoe on foot | INS shoe | anim, pan/track | "her feet" |
| 106 | 2:40.8 | 1.2 | and I looked down at | Heroine's face, eyes down | ECU | anim, locked | "And I looked down" |
| 107 | 2:42.0 | 0.8 | mine again | Her trainer from behind, thick heel | INS old shoe | anim, locked | "at mine again" |
| 108 | 2:42.8 | 1.4 | big cushion | Her knees and trainers | INS body | anim, pull-out | "big cushion" |
| 109 | 2:44.2 | 1.0 | thick sole | Trainer side-on (still, 1.0 s) | INS old shoe | STILL, locked | "Thick sole" |
| 110 | 2:45.1 | 0.8 | and one big | Her face | CU | anim, locked | "And one" |
| 111 | 2:46.0 | 1.5 | question in my head | POV: her own two trainers from above | POV top | anim, push-in | "in my head" |
| 112 | 2:47.5 | 1.8 | HF stride from | Mentor holds the shoe up beside her face, caption "HF Stride" | M product+face | anim, locked | the NAME on the shoe in the mentor's hand (2:47) |
| 113 | 2:49.3 | 1.2 | height, that was | Thumb on the heel collar and pull tab | INS heel | anim, locked | "That was what" |
| 114 | 2:50.5 | 1.2 | what she wore Flat | Sole held up, tread | INS sole | anim, pull-out | "she wore" |
| 115 | 2:51.8 | 0.9 | from heel to | Two-shot | M 2S | anim, locked | "Flat from heel" |
| 116 | 2:52.7 | 0.5 | toe | Heroine's face | CU | anim, locked | "to toe beneath" |
| 117 | 2:53.1 | 1.8 | beneath Wide across the | Black shoes on feet, three-quarter front | INS shoes | anim, locked | "wide across the" |
| 118 | 2:54.9 | 2.0 | front for more Thin enough | Same, closer | INS shoes | anim, locked | "front for more" |
| 119 | 2:56.8 | 1.8 | to feel the ground | Wide of both seated, feet in frame | W 2S | anim, locked | "to feel the" |
| 120 | 2:58.6 | 1.6 | Flexible when you move | Shoes side-on | INS shoes | anim, pan/track | "when you move" |
| 121 | 3:00.2 | 1.4 | Secure around | Shoes from behind | INS shoes back | anim, locked | "Secure around" |
| 122 | 3:01.6 | 1.0 | the heel behind | Thumb pressing the heel counter | INS heel | anim, locked | "the heel behind" |
| 123 | 3:02.6 | 1.8 | Grid beneath the shoe | Side view: mentor rising from the seat | W profile | anim, locked | "the shoe" |
| 124 | 3:04.4 | 1.7 | Life way, when she | Shoe side-on on the floor | INS shoe | anim, pull-out | "Lightweight when" |
| 125 | 3:06.0 | 1.9 | walked around Nothing bulky | Her legs walking the aisle, sole lifting | INS legs | anim, pull-out | "nothing bulky" |
| 126 | 3:08.0 | 0.9 | on her feet | Mentor standing in the aisle, smiling | M | anim, push-in | "on her feet" |
| 127 | 3:08.8 | 1.7 | Then came the part that | Heroine's face, smiling | CU | anim, locked | "Then came the part" |
| 128 | 3:10.5 | 1.3 | got me most Right there | Two-shot, heroine astonished | W 2S | anim, locked | "most right there" |
| 129 | 3:11.8 | 2.0 | beside my seat She | Mentor's socked foot lifts out, the shoe stays on the floor | INS foot+shoe | anim, locked | "beside my seat" |
| 130 | 3:13.8 | 0.8 | slipped them | Socked feet above the empty shoes | INS | anim, locked | "them off" |
| 131 | 3:14.5 | 1.4 | off, set them down | Empty pair on the floor, socked feet behind | INS pair | anim, locked | "Set them down" |
| 132 | 3:15.9 | 1.9 | One foot in there, number two, | Heroine's face | CU | anim, pull-out | "then number two" |
| 133 | 3:17.8 | 1.7 | no bending over, no | Mentor's face | CU | anim, locked | "No bending over" |
| 134 | 3:19.5 | 2.7 | tying knots to step And she was through, | Foot slides back into the shoe, no hands | INS step-in | anim, push-in | "Just step, and she": the hands-free proof as one action |
| 135 | 3:22.2 | 1.0 | nine years | Mentor standing, heroine seated looking up | M 2S | anim, push-in | "Nine years older" |
| 136 | 3:23.2 | 1.2 | older than me Still | Shoes planted | INS shoes | anim, locked | "than me" |
| 137 | 3:24.5 | 1.9 | moving lighter, somehow | Mentor rising, heroine behind | M | anim, locked | "lighter somehow" |
| 138 | 3:26.3 | 1.6 | I was holding seats along | Flash: heroine clutching a seat | M | anim, locked | "I was holding" |
| 139 | 3:28.0 | 1.0 | the aisle She | Flash: her trainers in the aisle | INS old shoes | anim, pull-out | "the aisle" |
| 140 | 3:29.0 | 1.9 | was steady here and now, and | Two-shot, feet in frame | W 2S | anim, locked | "here and now" |
| 141 | 3:30.8 | 1.9 | all I could think is I looked down | Mentor over heroine's shoulder | M over-shoulder | anim, locked | "as I looked down" |
| 142 | 3:32.8 | 0.9 | below Maybe it | Heroine over mentor's shoulder | M over-shoulder | anim, locked | "below, maybe it" |
| 143 | 3:33.6 | 1.5 | wasn't only age, | Two-shot master | M 2S | anim, pan/track | "wasn't only age" |
| 144 | 3:35.2 | 1.8 | maybe there was something I | Mentor over-shoulder | M over-shoulder | anim, locked | "was something" |
| 145 | 3:37.0 | 2.2 | didn't know | Heroine's face | ECU | anim, pull-out | "I didn't know" |
| 146 | 3:39.1 | 0.7 | I | Heroine alone, phone in both hands, airport outside the window | M | anim, locked | landed: she orders |
| 147 | 3:39.8 | 1.9 | ordered mine as soon as we landed | Her face, finger to the phone | CU | anim, locked | "as soon" |
| 148 | 3:41.8 | 1.6 | I wasn't looking for a | Phone screen: beige shoe on a product page, "HF Stride" | INS screen | anim, locked | the order shown as the product page, in HER colour (beige) |
| 149 | 3:43.4 | 1.5 | miracle, I just | Her face, pleased | CU | anim, pan/track | "I just liked" |
| 150 | 3:44.9 | 1.2 | liked the way she | Memory: mentor in the aisle | M | anim, push-in | "the way she moved" |
| 151 | 3:46.0 | 1.0 | moved when they | Mentor walking the aisle | W | anim, push-in | "When they arrived" (memory still over the new line) |
| 152 | 3:47.0 | 0.3 | arrived | Black shoes passing (0.3 s) | INS | anim, pan/track | same |
| 153 | 3:47.4 | 1.0 | The first | HOME: top view of the beige pair on a wood floor | PRODUCT top | anim, locked | "the first thing": toe-box shape from above |
| 154 | 3:48.4 | 1.5 | thing I noticed, my | Heroine (now olive shirt, jeans, hair down) on a bench putting them on, box on the floor | M | anim, locked | "I noticed": the try-on, seated |
| 155 | 3:49.9 | 1.9 | toes finally had some | Beige shoes on her feet, side, with socks | INS shoes | anim, push-in | "had some space" |
| 156 | 3:51.8 | 1.2 | space No squeezing from | Both shoes from the front | INS shoes front | anim, locked | "No squeezing from" |
| 157 | 3:53.0 | 0.9 | the sides anymore, | Seated, eyes closed, hand on belly, relief | M | anim, locked | "the sides anymore": relief acted with the face |
| 158 | 3:53.9 | 0.8 | nothing | POV past her head down to her feet | POV | anim, locked | "the sides anymore" |
| 159 | 3:54.7 | 1.8 | pushing them in place | Shoes on feet, three-quarter | INS shoes | anim, locked | "them in place" |
| 160 | 3:56.5 | 1.9 | Then I stood, | She stands in the doorway, full figure, box on the floor | W | anim, locked | "Then I stood" |
| 161 | 3:58.4 | 2.2 | no giant pillow stacked beneath | Shoes under rolled jeans | INS shoes | anim, locked | "stacked beneath" |
| 162 | 4:00.7 | 1.3 | my feet Just | Her face looking up, calm | MCU | anim, pan/track | "Just flat" |
| 163 | 4:02.0 | 1.1 | flat and | Shoe side-on on the floor | INS shoe | anim, locked | "Just flat": sole against the floor line |
| 164 | 4:03.0 | 1.8 | close and flexible with the floor | Heel from behind | INS heel | anim, locked | "with the floor" |
| 165 | 4:04.9 | 1.2 | beneath me | Standing, hand off the door frame | M | anim, locked | "beneath me" |

Rest of the ad (shots 166 to 238, from the sheets):
- 166 to 184 (4:06 to 4:36), the wins: "Day four" feet on the floor; kitchen with a mug; "shopping felt less like stress" as a hand choosing an apple and her shoes on the shop floor (168 to 169); an evening walk; the front steps in the morning with the shoe on the stone step (174 to 176). She keeps the same large body and the same olive shirt and jeans through all of it.
- 185 to 190, memory of the plane: window, the mentor from behind walking the aisle, her black shoe.
- 191 to 198, the old self in grey-beige: kitchen, chunky trainers, a kerb.
- 199 to 202, "maybe I didn't need more shoe": watering a plant, then two shots of her beige shoe on the wood floor.
- 203 to 207, mentor and heroine alternate: black shoe in the aisle (206), beige shoe on a pavement (207). The two colours stay with their owners.
- 208 to 219, walking: front door, porch boards, pavement; "Flat sole" from the front (216), "Wide toes" three-quarter (217).
- 220 to 224, the cabin again, quoting the first scene.
- 225 to 237 (5:27 to 5:52), "three months later": her shoes at an airport gate beside a suitcase (225), a slimmer heroine boards through the jet bridge, her shoes cross the door sill (229), a woman behind looks at them (line only, she is not shown), she walks the aisle the way the mentor did.
- 238, the end card, 5 s: logo, the beige pair on a sheepskin rug. No price, no guarantee, no call to action on screen.

### 4. Orthora Footwear, "I put my aching feet in my husband's lap" (m1794541261839977): shots 1 to 160, 0:00 to 5:03

Sheets: `orthora_shots_*.jpg`; `orthora_stills_check_first_last_pairs.jpg`; `competitor_shoes_enlarged.jpg`. Voiced, with dialogue.

| # | time | s | spoken over it | on screen | size | motion | what it proves |
|---|---|---|---|---|---|---|---|
| 1 | 0:00.0 | 2.0 | Last night, I put | Couch, low angle: her white-socked feet land on his lap (jeans, plaid shirt), his fist beside them | INS feet | anim, pan/track | "I put my aching feet in my husband's lap": the act itself is frame 1 |
| 2 | 0:02.0 | 1.5 | my aching feet in my husband's | Two-shot on the couch: he looks away, she (navy scrubs, grey cornrows, heavy build) leans back | M 2S | anim, locked | "my aching feet in" |
| 3 | 0:03.4 | 1.3 | lap. | His profile, phone in shirt pocket | CU | anim, pan/track | "my husband's lap" |
| 4 | 0:04.7 | 1.6 | He moved them off like | His hands lift her socked foot off | INS hands+foot | anim, pan/track | "He moved them off": the rejection as a hand action |
| 5 | 0:06.4 | 1.8 | they were nothing and went to bed | Her face, hurt, eyes down | CU | anim, pan/track | "like they were nothing" |
| 6 | 0:08.1 | 1.8 | without a word. | Over her shoulder: he walks to the door, her socked foot still in frame | W over-shoulder | anim, locked | "without a word" |
| 7 | 0:09.9 | 0.9 |  | The closed door | INS door | anim, locked | silence held 0.9 s |
| 8 | 0:10.8 | 1.1 |  | Her alone on the couch looking at the door | M | anim, locked | aftermath |
| 9 | 0:11.9 | 1.7 | By hour six, | Hospital corridor: she grimaces, hand on a cart | M | anim, locked | "By hour six": pain acted with the face, one hand for support |
| 10 | 0:13.6 | 2.5 | my heels were on fire. | Her legs and white thick-soled trainers on the lino | INS old shoes | anim, pan/track | "heels were on fire": the shoe named by the line is on screen |
| 11 | 0:16.0 | 2.2 | By hour 12, | From behind: limping down the corridor, hand on the wall rail | W back | anim, locked | "By hour twelve" |
| 12 | 0:18.2 | 2.5 | I was counting the steps to my car. | Parking garage, low wide, her small by the car | W | anim, push-in | "was counting the steps to my car" |
| 13 | 0:20.7 | 0.7 | Then | In the car, head back, eyes shut; the white trainers sit OFF on the passenger seat (still) | M | STILL, locked | "Then I'd sit": shoes are off once she stops |
| 14 | 0:21.4 | 1.2 | I'd sit in the parking | Dashboard dials, hands on the wheel, not moving | INS | anim, locked | "sit in the parking garage" |
| 15 | 0:22.6 | 3.0 | garage for 10 minutes before I could drive home. | Same car shot, she exhales | M | anim, locked | "before I could drive home" |
| 16 | 0:25.6 | 3.8 | I told myself that's just what 56 feels like. | Her eyes in the rear-view mirror | INS mirror | anim, locked | "just what fifty-six feels like" |
| 17 | 0:29.4 | 2.0 | And it's not like I didn't | Top view: closet floor, a row of worn trainers and clogs, her socked foot nudging one | POV top | anim, locked | "it's not like I didn't try": the shoe graveyard |
| 18 | 0:31.4 | 0.8 | try. | Low angle along the row: grey running shoes, clogs | INS old shoes | anim, locked | "I didn't try" |
| 19 | 0:32.2 | 1.7 | Mike and I used to walk the lake | Framed wedding-style photo of the couple on the wall over a lamp | INS prop | anim, push-in | "Mike and I used" |
| 20 | 0:33.9 | 1.1 | every Sunday. | FLASHBACK golden lake: younger-looking couple laughing | M 2S | anim, pan/track | "every Sunday" |
| 21 | 0:35.0 | 1.7 | Two miles holding | Hands clasped walking | INS hands | anim, pan/track | "Two miles, holding hands" |
| 22 | 0:36.7 | 1.4 | hands like teenagers. | Low angle legs walking, hands swinging | M legs | anim, pan/track | "like teenagers" |
| 23 | 0:38.1 | 1.3 | But when you can barely | Laughing two-shot against the sun | M 2S | anim, push-in | same |
| 24 | 0:39.4 | 1.0 | walk to your car, | A white trainer landing on gravel | INS old shoe | anim, pull-out | "barely walk to your" |
| 25 | 0:40.4 | 1.1 | you stop walking | Home, dark: socked feet shuffling on a rug | INS feet | anim, locked | "car, you stop walking" |
| 26 | 0:41.5 | 1.1 | anywhere else. | On the couch, slumped | M | anim, locked | "anywhere else" |
| 27 | 0:42.6 | 2.1 | First, I stopped the Sunday walks. | He stands in the bright doorway holding her white walking shoes up by the laces | M | anim, push-in | "First I stopped the Sunday walks": the invitation as a prop |
| 28 | 0:44.6 | 2.3 |  | Her profile looking away, him small in the doorway | M over-shoulder | anim, locked | she refuses |
| 29 | 0:46.9 | 1.7 | Then I started eating dinner on the couch | Couch at night: plate on her lap, feet in a tub of ice | W | anim, locked | "Then I started eating dinner on the couch" |
| 30 | 0:48.6 | 2.1 | with my feet in a bucket of ice. | Feet in the ice tub | INS feet | anim, locked | "a bucket of ice": the named object |
| 31 | 0:50.6 | 1.7 | Then I was asleep before | Her face over the plate, eyes closing | CU | anim, locked | "Then I was asleep" |
| 32 | 0:52.3 | 1.7 | he even got home from the shop. | Asleep on the couch, ice tub beside (still) | W | still+cam, push-in | "home from the shop" |
| 33 | 0:54.0 | 3.6 | Last Sunday, he went to the lake without me. | He stands at the door with a cooler, looking back at her | M | anim, push-in | "Last Sunday, he went" |
| 34 | 0:57.6 | 0.5 |  | He walks out of the bright door, seen from the couch (0.5 s) | W | anim, locked | "to the lake without me" |
| 35 | 0:58.1 | 1.5 | Then I'd catch him smiling | Bedroom: he sits on the bed lit by his phone (near-still) | W | near-still, locked | "Then I'd catch him" |
| 36 | 0:59.6 | 2.2 | at his phone, and | His smile lit by the phone | CU | anim, locked | "smiling at his phone" |
| 37 | 1:01.8 | 1.6 | turning it over when I walked in. | She stands in the doorway with a toothbrush, watching | M | anim, locked | "And turning it over" |
| 38 | 1:03.5 | 0.6 |  | His hand turning the phone face-down | INS hand+phone | anim, pan/track | "when I walked in": the suspicious action as an insert |
| 39 | 1:04.0 | 0.7 |  | His face, caught (still 0.7 s) | CU | STILL, locked | same |
| 40 | 1:04.7 | 1.8 | He started staying late at the shop. | Her reflection at a dark window, street lamp outside | M | anim, pan/track | "He started staying late" |
| 41 | 1:06.6 | 1.8 | So I | Couch in the dark, arms crossed, clock reads 11:00 (still) | W | STILL, locked | "so I sat on that couch": the clock states the hour |
| 42 | 1:08.3 | 1.3 | sat on that couch in the dark, | Her profile at the window | MCU | anim, locked | "that couch in the" |
| 43 | 1:09.6 | 2.5 | building a case in my head. | Her eye, extreme close | ECU | anim, locked | "dark, building a case" |
| 44 | 1:12.1 | 1.5 | I was so sure he'd | Couch, facing camera | M | anim, locked | "I was so sure" |
| 45 | 1:13.6 | 2.3 | found somebody who could still keep up with him. | Her belly and thighs, hands on stomach, socked feet | INS body | anim, pull-out | "could still keep up": her body is the reason she gives |
| 46 | 1:15.9 | 1.5 | And when I thought about it, | Couch, wider | M | anim, locked | "And when I thought" |
| 47 | 1:17.5 | 1.3 | honestly, | Her reflection in the black TV (still) | INS reflection | STILL, locked | "about it honestly" |
| 48 | 1:18.7 | 1.9 | I couldn't blame him. | Her face, eyes down | CU | anim, pan/track | "I couldn't blame him" |
| 49 | 1:20.6 | 2.0 | Then Renee flew in from | DAY: Renee arrives, arms wide, red hibiscus shirt, sunglasses on her head | M | anim, locked | "Then Renee flew in": new character enters at the door, loud colour |
| 50 | 1:22.6 | 1.6 | Homiluly, my best friend | Navy suitcase with a luggage tag wheeled across the porch | INS prop | anim, push-in | "from Honolulu" |
| 51 | 1:24.3 | 1.1 | since nursing school. | Renee leaning in at the door | M | anim, locked | "nursing school" |
| 52 | 1:25.4 | 1.2 | I hadn't seen her in two | Dee peers round the door, Renee's back in foreground (near-still) | M over-shoulder | near-still, locked | "I hadn't seen her" |
| 53 | 1:26.6 | 2.5 | years D | Renee's face falls | CU | anim, pull-out | she sees the change |
| 54 | 1:29.1 | 1.4 | What happened to you? | Renee, frowning, hand on the door | MCU | anim, locked | "What happened to you?" |
| 55 | 1:30.5 | 1.6 | I'm good. | Dee fakes a smile at the door | MCU | anim, locked | "I'm good" |
| 56 | 1:32.1 | 1.3 | No, you're not | Renee walks in past her with the suitcase | W 2S | anim, pull-out | "No, you're not": she enters the house on camera |
| 57 | 1:33.4 | 7.1 | Last time I stood in this kitchen you just worked a double and you still dragged Mike onto the dance floor | Kitchen: Dee arms crossed by the wall, Renee leaning on the counter (7.1 s, two beats) | W 2S | anim, push-in | "in this kitchen, you'd": the kitchen named and shown |
| 58 | 1:40.4 | 1.0 |  | Dee by the fridge, keys sliding on the counter in foreground | M | anim, pan/track | restless detail |
| 59 | 1:41.4 | 2.1 | Renee I think Mike's seeing someone | Close two-shot, heads together | CU 2S | anim, locked | "Renee, I think Mike's" |
| 60 | 1:43.6 | 1.5 | he's not cheating on you D | Renee, palm up, fierce | CU | anim, pull-out | "He's not cheating on" |
| 61 | 1:45.1 | 1.7 | then who's he texting every night? | Dee, angry | CU | anim, push-in | "Then who's he texting" |
| 62 | 1:46.8 | 2.1 |  | Renee holds up her phone with the thread | M | anim, pull-out | the proof as a prop |
| 63 | 1:48.9 | 1.9 | Me he bought my ticket | Phone thrust toward camera | M | anim, locked | "Me." |
| 64 | 1:50.8 | 0.7 |  | Dee's shocked face | CU | anim, push-in | reaction |
| 65 | 1:51.5 | 0.9 |  | Dee has slid down to sit on the kitchen floor against the oven | W | anim, push-in | she collapses: shown, not jumped |
| 66 | 1:52.4 | 1.7 | He misses his wife. | Renee crouches beside her on the floor | M 2S | anim, locked | "He misses his wife." |
| 67 | 1:54.1 | 2.0 | You stopped being the woman he married. | Renee's face close | CU | anim, push-in | "You stopped being the" |
| 68 | 1:56.1 | 1.9 | I wanted to throw her out for that. | Dee turns to the oven door | M | anim, locked | "I wanted to throw" |
| 69 | 1:58.0 | 5.5 | But then I saw myself in the oven door. The scrubs I'd been sleeping in, | Dee's reflection in the oven glass (5.5 s) | INS reflection | anim, push-in | "I saw myself in the oven door" |
| 70 | 2:03.5 | 1.8 | ankles swollen over my socks, | Her ankles bulging over her socks (still) | INS ankles | STILL, locked | "Ankles swollen over my socks": one body part, the named one |
| 71 | 2:05.2 | 1.5 | puffy face, | Her face, heavy-lidded (near-still) | ECU | near-still, locked | "Puffy face." |
| 72 | 2:06.8 | 1.4 | heavy everywhere. | Reflection of both in the oven door (near-still) | INS reflection | near-still, locked | "Heavy everywhere." |
| 73 | 2:08.2 | 1.6 | That wasn't me. | Her hand on the glass over her reflected eye | ECU | anim, locked | "That wasn't me." |
| 74 | 2:09.8 | 1.8 | That used to not be me. | Profile, hand on the oven | CU | anim, pan/track | "That used to not" |
| 75 | 2:11.6 | 0.9 |  | Renee listening, a pair of trainers on the floor behind her | MCU | anim, locked | "be me." |
| 76 | 2:12.4 | 2.5 | It's not your age, Dee. | Renee picks up Dee's white trainer and holds it between them | M 2S | anim, locked | "It's not your age": the mentor picks up the OLD shoe first |
| 77 | 2:14.9 | 1.4 | Look at this heel. | Fingers squeeze the thick white heel foam | INS hand+old shoe | anim, locked | "Look at this heel.": thumb-press on the rival |
| 78 | 2:16.3 | 5.6 | At 7 in the morning, this foam is a mattress. by hour six it's a bath mat | Renee presents the shoe on her palm, other hand flat above it | M | anim, pan/track | "a mattress.": hand mimes the foam |
| 79 | 2:21.9 | 1.9 | and after four months of 12s | Dee's face | CU | anim, locked | "And after four months" |
| 80 | 2:23.8 | 2.2 | it's flat before you even clock in so | Thumb crushing the foam flat | ECU | anim, locked | "before you even clock in": the flat-foam proof, on the real shoe |
| 81 | 2:26.0 | 5.6 | your heel sits right on the floor your arch sags your knees pay your back pays | CUTAWAY LOOK: her leg with glowing bones standing in the trainer on a hospital floor | GRAPHIC | anim, pull-out | "Your arch sags.": x-ray drawn on the same shoe in the same world |
| 82 | 2:31.6 | 3.9 | and you come home with nothing left for him this | Renee close to Dee | CU 2S | anim, locked | "And you come home" |
| 83 | 2:35.5 | 2.1 | is a running shoot D you | Renee holds the trainer by the collar beside her face | M | anim, locked | "This is a running shoe" |
| 84 | 2:37.6 | 1.5 | don't run you | Same, closer, shoe toward camera | CU | anim, push-in | "You don't run." |
| 85 | 2:39.1 | 2.1 | stand for 12 hours no | Renee standing, hands on hips | W | anim, pull-out | "You stand for twelve" |
| 86 | 2:41.2 | 1.4 | gel insole | A gel insole on the counter (near-still) | INS object | near-still, locked | "No gel insole": one insert per item in the list |
| 87 | 2:42.5 | 1.1 | no ice bucket | An ice bucket on the floor (still) | INS object | STILL, locked | "ice bucket" |
| 88 | 2:43.6 | 1.4 | no ibuprofen in your pocket | An ibuprofen bottle in her scrubs pocket (near-still) | INS object | near-still, locked | "no ibuprofen" |
| 89 | 2:45.0 | 1.9 | is ever gonna fix that because | Her socked feet on the lino (near-still) | INS feet | near-still, locked | "ever gonna fix that." |
| 90 | 2:46.9 | 2.0 | the problem is is what you're standing on. | Renee crouched, pointing at the floor | M 2S | anim, locked | "Because the problem is": what you stand on |
| 91 | 2:48.9 | 1.7 | So what do I do? | Dee, palms up | M | anim, locked | "So what do I" |
| 92 | 2:50.6 | 0.4 |  | Wide: both on the floor (0.4 s) | W | anim, locked | "do?" |
| 93 | 2:51.0 | 1.5 |  | Renee lifts a teal suitcase onto the kitchen table (the porch one was navy) | M 2S | anim, pan/track | her answer comes out of her luggage |
| 94 | 2:52.5 | 3.3 | I worked 12s in a different hospital every 13 weeks. | She unzips it, leis inside | M | anim, pan/track | "a different hospital every" |
| 95 | 2:55.8 | 2.3 | I looked into different brands for years, | She lifts out a black shoe box | M | anim, locked | "I looked into different": the product enters in a box, from the friend's bag |
| 96 | 2:58.1 | 3.9 | and I found one small American company called Orthora that does it the right way. | Box on the table between them | M 2S | anim, locked | "small American company called" |
| 97 | 3:02.0 | 1.7 |  | Lid off, tissue, a black shoe inside | INS box | anim, pull-out | the reveal |
| 98 | 3:03.7 | 2.8 | These have three things, and each one does a different job. | Renee lifts the pair out, one in each hand, smiling | M | anim, locked | "These have three things": FIRST product shot at 3:03 (59 %) |
| 99 | 3:06.5 | 0.8 |  | Dee stares at the shoe held in front of her | CU | anim, locked | "a different job." |
| 100 | 3:07.3 | 4.2 | Soft on top, but firm underneath, so the heel doesn't go flat by hour six. | Renee holds the shoe side-on at counter height (white air-bubble sole visible) | M product in hand | anim, pull-out | "firm underneath, so the" |
| 101 | 3:11.5 | 1.6 | A brace under the arch so | A finger presses the insole arch inside the shoe, seen from the collar | INS finger in shoe | anim, locked | "A brace under the": the arch claim shown by a finger |
| 102 | 3:13.1 | 1.7 | your knees stop paying. | CUTAWAY LOOK: leg bones aligned from knee to foot in the shoe | GRAPHIC | anim, pan/track | "stop paying." (the knees) |
| 103 | 3:14.8 | 1.6 | And room for when your feet swell. Well, | Top view: the black shoe with a skeleton foot inside, toes splayed | GRAPHIC top | anim, locked | "And room for when": toe room from above |
| 104 | 3:16.4 | 3.3 | $60 D, a third of what you paid for this one. | Renee holds the shoe out, the white trainer in her other hand | M | anim, locked | "Sixty dollars, Dee.": price said over both shoes in frame |
| 105 | 3:19.7 | 1.6 | I didn't believe her, | Dee's doubtful face, the shoe sole held in front (still) | CU | STILL, locked | "I didn't believe her." |
| 106 | 3:21.3 | 2.5 | but Renee held my hand through my first code. | Dee sits on a kitchen chair, Renee kneels and fits the shoe on her foot | W 2S | anim, locked | "hand through my first": the try-on, friend kneeling |
| 107 | 3:23.9 | 1.6 | I'd trust her with my life. | Dee's hands tie the lace | INS hands+shoe | anim, locked | "I'd trust her with" |
| 108 | 3:25.4 | 2.0 | First shift, I drove straight home. | Garage: her legs walking in the black shoes | INS legs | anim, push-in | "First shift, I drove" |
| 109 | 3:27.5 | 2.3 |  | In the car, awake, looking out | M | anim, locked | contrast to shot 13 |
| 110 | 3:29.7 | 1.7 | Shoes still on. | Her foot on the pedal, shoe on | INS shoe | anim, locked | "Shoes still on.": the mirror of the shoes-off shot |
| 111 | 3:31.4 | 1.4 | Week two, I made | Kitchen: stirring at the stove, standing | M | anim, locked | "Week two, I made" |
| 112 | 3:32.8 | 1.1 | dinner standing up | Her feet in the shoes at the stove (still) | INS shoes | STILL, locked | "dinner standing up." |
| 113 | 3:33.9 | 2.4 | after a 12. You're cooking? | Mike arrives with keys and a lunch box, surprised | M | anim, push-in | "After a twelve." |
| 114 | 3:36.3 | 0.8 |  | She offers the spoon | M | anim, locked | same |
| 115 | 3:37.1 | 1.5 | Week three, I worked | Bedroom doorway: she sits on the bed rubbing her calf | W | anim, push-in | "Week three, I worked": the honest dip |
| 116 | 3:38.6 | 1.9 | three twelves in a row and I was sore. | Her worried face | CU | anim, locked | "row, and I was" |
| 117 | 3:40.5 | 1.9 | I was scared it was all starting again | On the bed, hand on shin, shoes on | M | anim, locked | "I was scared it" |
| 118 | 3:42.3 | 1.9 |  | Her hand reaches a phone on the night stand | INS hand | anim, push-in | she texts |
| 119 | 3:44.2 | 1.3 |  | Phone: "Renee: Sore isn't flat. Keep going." | INS screen | anim, push-in | the line is on the screen |
| 120 | 3:45.6 | 1.3 |  | Her face lit by the phone | CU | anim, pan/track | relief |
| 121 | 3:46.9 | 1.9 | Week five I asked Mike to | She stands in a pink top and headband holding his boots; he sits with coffee | W 2S | anim, locked | "Week five, I asked": new outfit marks the change |
| 122 | 3:48.7 | 1.2 | walk the lake with me. | His walking boots held up by the laces (her earlier pose reversed) | INS prop | anim, pan/track | "lake with me." |
| 123 | 3:49.9 | 1.9 | He looked at me like I'd asked him to go to Paris | His astonished face | CU | anim, locked | "like I'd asked him" |
| 124 | 3:51.9 | 1.1 |  | Her face, hopeful | CU | anim, pan/track | "to go to Paris." |
| 125 | 3:53.0 | 0.9 |  | Living room: he is on the couch, she at the door with the boots | W 2S | anim, locked | same |
| 126 | 3:53.9 | 6.3 | Week seven I came down the stairs in the blue dress from our anniversary picture | She comes down the stairs in a blue dress, hair in twists, black shoes on (6.3 s) | W | anim, push-in | "Week seven": the after-state walks down to camera |
| 127 | 4:00.2 | 1.6 |  | Her face, earrings, smile | CU | anim, push-in | same |
| 128 | 4:01.8 | 3.8 | Mike was on the phone with his brother. He stopped in the middle of a sentence | His face, phone at his ear, frozen | CU | anim, pull-out | "Mike was on the phone" |
| 129 | 4:05.6 | 1.3 | Told him he'd call him back | From behind him: he lowers the phone | M over-shoulder | anim, locked | "Told him he'd call" |
| 130 | 4:06.9 | 0.8 |  | Phone face-down on the counter | INS phone | anim, locked | "him back.": the phone goes down, for her this time |
| 131 | 4:07.8 | 1.7 | And he looked at me the way he used | Her at the banister | M | anim, push-in | "And he looked at" |
| 132 | 4:09.4 | 1.5 | to | Two-shot at the foot of the stairs, he looks up at her | W 2S | anim, locked | "me the way he used to" |
| 133 | 4:10.9 | 2.1 | That night, he reached for me, | Couch (the frame-1 set): both seated, her feet toward him | M 2S | anim, locked | "That night, he reached": the opening composition returns |
| 134 | 4:13.0 | 2.0 | first | He takes her ankle | M | anim, pull-out | same |
| 135 | 4:15.0 | 1.9 | time in eight months. | His hands holding her bare foot on his lap | INS hands+foot | anim, pan/track | "First time in eight": frame 1 answered |
| 136 | 4:16.9 | 1.0 |  | Her face, tears | CU | anim, locked | "months" |
| 137 | 4:17.9 | 1.9 |  | They embrace on the couch | M 2S | anim, pan/track | payoff |
| 138 | 4:19.7 | 2.1 | There's my girl. | Foreheads together | CU 2S | anim, pan/track | "There's my girl." |
| 139 | 4:21.9 | 1.6 | I've been waiting for you to come back. | His face | CU | anim, push-in | "I've been waiting for" |
| 140 | 4:23.5 | 1.6 | Maybe you come home from your shift | CLOSE: the before-Dee alone on the dark couch (still) | W | STILL, locked | "Maybe you come home": the viewer's own state |
| 141 | 4:25.1 | 2.0 | with nothing left for the people you love. | Clasped hands at the lake, backlit | INS hands | anim, pan/track | "nothing left for the" |
| 142 | 4:27.1 | 0.5 |  | High wide of the dark living room (0.5 s still) | W | STILL, locked | "people you love." |
| 143 | 4:27.6 | 1.7 | Maybe you tried them all, | A pile of worn trainers and clogs by the door | INS old shoes | anim, pull-out | "Maybe you tried them" |
| 144 | 4:29.3 | 3.6 | hokies, skisshers, brooks, new balance, crocs. | Same pile, wider: thick white runners, Crocs-style clogs, grey trainers; no logo visible | INS old shoes | anim, push-in | "Skechers.": brands SPOKEN and captioned, shown as recognisable shapes |
| 145 | 4:33.0 | 1.8 | That's not your age. | After-Dee laughing | CU | anim, push-in | "That's not your age." |
| 146 | 4:34.8 | 1.4 | Your shoes are flat by | Hand drops the white thick-soled trainer in a bin | M | anim, locked | "Your shoes are flat" |
| 147 | 4:36.2 | 1.0 | hour six. | The trainer in the bin | INS | anim, locked | "by hour six." |
| 148 | 4:37.2 | 2.5 | Orthora is soft on | PRODUCT on foot, heel-side macro: black knit, white sole with clear air units (small disclaimer text at the bottom) | INS shoe | anim, push-in | "Orthora is soft on top" |
| 149 | 4:39.7 | 3.4 | top and firm underneath. Arch support like a brace and | CUTAWAY: leg bones in the shoe, foot skeleton showing | GRAPHIC | anim, locked | "top and firm underneath" |
| 150 | 4:43.1 | 2.2 | room for when your feet swell. | CUTAWAY top view: foot bones in the shoe (still) | GRAPHIC top | STILL, locked | "when your feet swell." |
| 151 | 4:45.3 | 1.7 | Right now, Orthora is 70 | Open box, tissue, pair inside, on the kitchen table | INS box | anim, push-in | "Right now Orthora is" |
| 152 | 4:47.0 | 2.0 | % off. $60. | One shoe on the table, side-on | PRODUCT | anim, push-in | "seventy percent off.": the offer is said and captioned; no price card |
| 153 | 4:49.0 | 2.4 | Wear them for 45 days on your hardest shifts. | After-Dee walks a hospital corridor smiling, a colleague beside | W | anim, locked | "Wear them for forty-five" |
| 154 | 4:51.5 | 2.3 | If they don't survive your shift, send them back for | Her legs walking the corridor in the shoes | INS legs | anim, pan/track | "your shift, send them" |
| 155 | 4:53.8 | 1.8 | every penny. $60 now or | Hand on the closed shoe box on the table | INS box | anim, locked | "back for every penny.": the guarantee = the box you can send back |
| 156 | 4:55.6 | 1.5 | another year of living like roommates. | Shoes standing on the corridor floor | INS shoes | anim, locked | "Or another year of" |
| 157 | 4:57.1 | 1.0 |  | Before-couple on the dark couch, apart (near-still) | M 2S | near-still, locked | "living like roommates." |
| 158 | 4:58.1 | 1.1 | Renee didn't save | Dee hugs Renee at the door | M 2S | anim, locked | "Renee didn't save my" |
| 159 | 4:59.2 | 1.9 | my marriage with a pair of shoes. | Dee's face over Renee's shoulder | CU | anim, locked | "marriage with a pair" |
| 160 | 5:01.1 | 2.2 | She saved it by telling me | Renee waves from the path with her suitcase, car behind | W | anim, push-in | she leaves the way she came |

Shots 161 to 165 (5:03 to 5:10): Renee waves from the path, Dee in the doorway (161); the couple from behind walking the lake path hand in hand, she in the black shoes (162); they turn to each other (163); the empty lake (164); black. No end card, no logo, no badge. Shot 100 holds a missed cut (kitchen, then the bone cutaway).

### 5. Healthy Feet (Ravule), New Year's Eve dance (m5400400963519929): shots 1 to 135, 0:00 to 4:04

Sheets: `hf_nye_shots_*.jpg`. Voiced by the heroine. Every shot carries a slow push-in.

| # | time | s | spoken over it | on screen | size | motion | what it proves |
|---|---|---|---|---|---|---|---|
| 1 | 0:00.0 | 1.9 | My husband slow dance with my | Ballroom: husband in navy tuxedo slow-dances cheek to cheek with a blonde in a silver sequin dress | M 2S | anim, push-in | "my husband slow-danced with": the betrayal is frame 1 |
| 2 | 0:01.9 | 1.2 | best friend | The blonde's face over his shoulder, her hand on his back | CU | anim, push-in | "my best friend" |
| 3 | 0:03.2 | 1.3 | New | Heroine (dark hair with a grey streak, grey cardigan over a grey dress, stocky) at the table holding two champagne flutes | M | anim, push-in | "my best friend": she is the one left holding the glasses |
| 4 | 0:04.5 | 2.0 | Year's Eve at our country club the | Wide of the dance floor, the pair centre under a chandelier | W | anim, push-in | "our country club": place |
| 5 | 0:06.5 | 2.1 | last song before midnight | Stage: a singer under a giant clock at five to twelve | W | anim, push-in | "the last song before midnight": time as a prop |
| 6 | 0:08.6 | 1.8 | Renee | Clock at midnight, singer closer | M | anim, push-in | same line, the hand has moved |
| 7 | 0:10.4 | 1.4 | my best friend for | Blonde leans over the seated heroine's shoulder | M 2S | anim, push-in | "Renee my best friend": relation shown by touch |
| 8 | 0:11.8 | 1.7 | 40 years | Same, closer, heroine looks up | CU 2S | anim, push-in | "for forty years" |
| 9 | 0:13.4 | 1.6 | Said if you won't | Blonde offers her hand to the husband at the table | M 2S | anim, push-in | "if you won't dance with him" |
| 10 | 0:15.0 | 1.6 | dance with him, I | Husband raises a palm, unsure | M | anim, push-in | "dance with him" |
| 11 | 0:16.7 | 2.1 | will And | Blonde's face | CU | anim, push-in | "I will" |
| 12 | 0:18.8 | 1.4 | I said go | Heroine waves them off | M | anim, push-in | "and I said" |
| 13 | 0:20.2 | 1.7 | ahead | Blonde leads him away, hand on his arm | M 2S | anim, push-in | "go ahead" |
| 14 | 0:21.9 | 1.8 | When | Heroine alone, eyes shut, two empty flutes on the table | M | anim, push-in | "go ahead" |
| 15 | 0:23.7 | 0.7 | the ball | The ball dropping on a screen | INS | anim, push-in | "when the ball dropped" |
| 16 | 0:24.4 | 0.6 | dropped | The pair dancing in confetti | M 2S | anim, push-in | same |
| 17 | 0:25.0 | 0.5 | he | Closer, his eyes closed | CU 2S | anim, push-in | same |
| 18 | 0:25.5 | 0.5 | was still in her | Her face on his shoulder | CU | anim, push-in | "he was still in" |
| 19 | 0:26.1 | 0.7 | arms and | Two hands clink two flutes (hers, holding both) | INS hands | anim, push-in | "her arms": the two glasses |
| 20 | 0:26.8 | 0.8 | I was holding their | Heroine holding both flutes, confetti in her hair | MCU | anim, push-in | "and I was holding" |
| 21 | 0:27.5 | 2.4 | champagne Back | Heroine at the table, the pair dancing behind her | W | anim, push-in | "their champagne" |
| 22 | 0:30.0 | 1.7 | at our table, my husband Tony | Over her shoulder: husband sits down across the table | M over-shoulder | anim, push-in | "back at our table" |
| 23 | 0:31.7 | 1.8 | said it quietly Nadia, | Husband, eyes down, hands flat on the table | MCU | anim, push-in | "Tony said it quietly" |
| 24 | 0:33.5 | 1.5 | five years I've | Over her shoulder, he looks at her | M over-shoulder | anim, push-in | "Nadia five years I've" |
| 25 | 0:35.0 | 1.4 | asked you to dance, I'm done | His face | CU | anim, push-in | "asked you to dance" |
| 26 | 0:36.4 | 1.0 | asking | His face, eyes shut | ECU | anim, pull-out | "I'm done asking" |
| 27 | 0:37.4 | 1.0 | Then | Her face, eyes shut | MCU | anim, push-in | "I'm done asking": her reaction on the same words |
| 28 | 0:38.4 | 1.7 | he told our daughter Layla, | Husband leans to the daughter (orange dress) at the table | M 2S | anim, push-in | "daughter Layla": new character introduced by the line and by leaning to her |
| 29 | 0:40.1 | 1.8 | who's planning our 35th anniversary | Daughter with a notebook | M | anim, push-in | "who's planning our thirty-fifth" |
| 30 | 0:41.9 | 2.5 | party Six | Daughter smiling up at him | M | anim, push-in | "anniversary party" |
| 31 | 0:44.4 | 2.7 | weeks away Take | Daughter, notebook open | M | anim, push-in | "six weeks away" |
| 32 | 0:47.1 | 1.4 | the first dance off, honey | Her hand writing on a programme | INS hand | anim, push-in | "take the first dance" |
| 33 | 0:48.5 | 1.2 | Don't | Daughter looks back at her mother | M 2 | anim, push-in | "off honey" |
| 34 | 0:49.7 | 1.1 | put your mom on the | Heroine at the table, his hand on the daughter's | M | anim, push-in | "don't put your mom" |
| 35 | 0:50.8 | 1.5 | spot At | Heroine, eyes shut, pen on the table | MCU | anim, push-in | "on the spot" |
| 36 | 0:52.2 | 4.3 | our wedding, we danced to the band Unploney called me the girl | FLASHBACK hallway: heroine holds a framed wedding photo of them dancing | M | anim, push-in | "at our wedding we danced till the band" |
| 37 | 0:56.6 | 1.4 | who never sat down | Hands hold the photo, a finger on the dancing bride | INS photo | anim, push-in | "sat down" |
| 38 | 0:58.0 | 1.3 | now | She hangs it back on the wall | M | anim, push-in | "the girl who never sat down" |
| 39 | 0:59.3 | 1.4 | at parties I | Ballroom: seated, a pile of handbags on her lap, dancers behind | M | anim, push-in | "now at parties I" |
| 40 | 1:00.7 | 2.1 | hold everybody's purses and | Closer: her hands on the purses | M | anim, push-in | "hold everybody's purses": the line as a prop on her lap |
| 41 | 1:02.8 | 2.0 | when he asked I say not | Husband offers his hand, over her shoulder | M over-shoulder | anim, push-in | "I say" |
| 42 | 1:04.8 | 1.5 | this one honey is | Her face, his hand in frame | CU | anim, push-in | "honey it's my back" |
| 43 | 1:06.3 | 2.2 | my back and | She twists in the chair, hand to her lower back | M | anim, push-in | "honey it's my back": the excuse acted on the named part |
| 44 | 1:08.5 | 2.0 | Tony had five years | Car at night in rain: he drives, eyes ahead | M | anim, push-in | "and Tony had five" |
| 45 | 1:10.5 | 2.1 | of reasons to | His face in the car | CU | anim, push-in | "years of reasons to" |
| 46 | 1:12.7 | 2.8 | stop asking At | Her in the passenger seat looking out | M | anim, push-in | "stop asking" |
| 47 | 1:15.4 | 2.4 | Layla's wedding three years | Marquee wedding: the couple at a table, a DJ arm raised | W | anim, push-in | "at Layla's wedding three" |
| 48 | 1:17.8 | 2.4 | ago | The DJ | M | anim, push-in | "years ago" |
| 49 | 1:20.2 | 2.5 | The | DJ points, husband stands, heroine stays seated | W | anim, push-in | "the DJ called the" |
| 50 | 1:22.7 | 1.8 | DJ called the | Husband offers his hand, she looks down | M 2S | anim, push-in | "parents to the floor" |
| 51 | 1:24.5 | 2.2 | parents to the floor And | His hand out, hers stay on the chair arms | M | anim, push-in | "my chair": she grips the chair |
| 52 | 1:26.7 | 2.8 | I stayed in my chair And | Her face turned away | CU | anim, push-in | "my chair" |
| 53 | 1:29.5 | 2.3 | Tony stood out | Husband alone on the dance floor in a spotlight | W | anim, push-in | "and Tony stood out" |
| 54 | 1:31.8 | 1.8 | there alone The | Him, lost | M | anim, push-in | "there alone" |
| 55 | 1:33.6 | 2.9 | whole room looking till | High wide: him alone, the whole room seated around | W high | anim, push-in | "the whole room looking": the line as a camera position |
| 56 | 1:36.5 | 2.4 | Layla came and | Bride in a veil walks to him | M | anim, pull-out | "till Layla came and" |
| 57 | 1:38.9 | 2.1 | took his hand | Father and daughter hands | M 2S | anim, push-in | "took his hand" |
| 58 | 1:41.0 | 2.6 | At | Bride and father dance | W | anim, pull-out | "took his hand" |
| 59 | 1:43.6 | 2.5 | every party since that | Heroine at a table, wide-eyed | M | anim, push-in | "at every party since" |
| 60 | 1:46.2 | 2.4 | wedding I wore chunky white | Floor level: long grey dress hem, white trainers under it | INS shoes | anim, locked | "that wedding" |
| 61 | 1:48.5 | 2.2 | gym lace ups under my gown And | One chunky white platform trainer under the hem | INS old shoe | anim, push-in | "gym lace-ups under my gown": the rival shoe on screen for its line |
| 62 | 1:50.7 | 2.0 | untied them under the tablecloth by | Under the tablecloth: hands untying the laces | INS hands+shoes | anim, locked | "under the tablecloth by": the secret action shown where it happens |
| 63 | 1:52.8 | 2.4 | the salad And | Trainer with loose laces | INS old shoe | anim, push-in | "the salad" |
| 64 | 1:55.1 | 1.2 | I can't say I hadn't | Her face at the table | M | anim, push-in | "and I can't say" |
| 65 | 1:56.4 | 2.7 | pushed him there Because | Seated, the pair dancing far behind | W | anim, push-in | "I hadn't pushed him there" |
| 66 | 1:59.0 | 1.7 | for five years my feet have | She stands, hands on her lower back; a RED GLOW pools under her trainers | W | anim, push-in | "because for five years my feet have burned": pain = one coloured glow on one body part |
| 67 | 2:00.8 | 1.6 | burned every single day | Under the table: trainers lit red from below | INS feet | anim, push-in | "every single day" |
| 68 | 2:02.4 | 1.2 | One | Her face, one tear | ECU | anim, push-in | "every single day" |
| 69 | 2:03.6 | 1.5 | slow song and I'd be | Same, tear running | CU | anim, push-in | "one slow song and" |
| 70 | 2:05.1 | 2.2 | blinking back tears Even | Husband offers a hand, she is teary | M 2S | anim, pull-out | "tears even at my" |
| 71 | 2:07.3 | 2.1 | in my own daughter's wedding I | Trainers under a white cloth, warm glow | INS feet | anim, pan/track | "own daughter's wedding" |
| 72 | 2:09.5 | 1.8 | couldn't get up And | Gripping the chair back, cannot rise | M | anim, push-in | "I couldn't get up" |
| 73 | 2:11.3 | 2.1 | I said it was my back because | Hand on her lower back, his hand entering | M | anim, push-in | "was my back" |
| 74 | 2:13.4 | 2.4 | I was ashamed It | Her face, eyes shut | CU | anim, push-in | "because I was ashamed" |
| 75 | 2:15.8 | 1.5 | was never my back | Her hand on her back | INS body | anim, push-in | "it was never my back" |
| 76 | 2:17.3 | 1.5 | So | At the table, straight to camera | M | anim, push-in | "it was never my back" |
| 77 | 2:18.8 | 1.3 | after Tony told | She pushes up from the table, daughter behind | M | anim, push-in | "so after Tony told" |
| 78 | 2:20.1 | 1.7 | Layla I slipped out to | She slips through a service door | M | anim, push-in | "Layla I slipped out": she LEAVES the room on camera |
| 79 | 2:21.8 | 1.9 | the hallway by the kitchen just | Service corridor, racks, her small | W | anim, push-in | "the kitchen": the new location established wide |
| 80 | 2:23.7 | 2.1 | to breathe A | Hand on belly, breathing out | M | anim, push-in | "just to breathe" |
| 81 | 2:25.8 | 3.1 | server sat on a milk crate on her break, the | A server (bun with a grey streak, white shirt, burgundy apron) sits on a milk crate with a paper cup | M | anim, push-in | "a milk crate on": new character introduced seated, at rest, by her prop |
| 82 | 2:28.9 | 2.1 | one who brought champagne to our table | FLASH back to the ballroom: the same server pours at their table | M 2S | anim, push-in | "champagne to our table": proves she was already in the story |
| 83 | 2:31.0 | 1.4 | all night. And | Heroine notices her | CU | anim, push-in | "all night" |
| 84 | 2:32.4 | 1.1 | there's on her feet since | Server on the crate, black flats visible | W | anim, push-in | "Inez on her feet": product on feet at 2:32, unnamed |
| 85 | 2:33.5 | 1.8 | noon, carrying trays with | Flash: server clearing plates | M | anim, push-in | "carrying trays" |
| 86 | 2:35.4 | 1.0 | three more hours to | Flash: server with a tray of flutes | M | anim, push-in | "with three more hours" |
| 87 | 2:36.4 | 1.5 | go. | Server under a wall clock, tray down | M | anim, push-in | "to go" |
| 88 | 2:37.9 | 1.5 | I sat on the bench across from her, | Heroine sits on the bench opposite, both in frame | M 2S | anim, push-in | "bench across from her": seat positions fixed here (heroine left on the bench, server right on the crate) |
| 89 | 2:39.4 | 1.4 | pulled off those | Heroine bends, trainers off on the floor | M 2S | anim, push-in | "pulled off those sneakers": shoes come OFF on camera |
| 90 | 2:40.8 | 1.0 | sneakers and pressed my | Her thumbs press her socked foot, trainers beside | INS hands+foot | anim, push-in | "and pressed my thumbs" |
| 91 | 2:41.8 | 2.4 | thumbs into my feet. | Her face, relief and pain | M | anim, push-in | "into my feet" |
| 92 | 2:44.2 | 2.1 | She said, I know that look honey, | Server looks up at her from the crate | M 2S | anim, push-in | "I know that look" |
| 93 | 2:46.3 | 1.4 | I've been on mine since noon and | Server over heroine's shoulder | M over-shoulder | anim, push-in | "mine since noon" |
| 94 | 2:47.8 | 1.8 | they feel fine. She | Server swings her foot forward, heroine smiling behind | M | anim, locked | "and they feel fine" |
| 95 | 2:49.5 | 1.8 | slipped off one of hers, a | Server's legs standing, one flat lifted in her hand | INS | anim, push-in | "of hers" |
| 96 | 2:51.4 | 2.7 | soft knit flat with a strap across, and | The black knit Mary-Jane on her palm | INS product in hand | anim, push-in | "with a strap across": FIRST product close-up (2:51) |
| 97 | 2:54.1 | 2.5 | set it next to my sneaker. Mine | She sets it on the wooden bench beside the white trainer | INS both shoes | anim, push-in | "to my sneaker": side-by-side, on a surface, at true scale |
| 98 | 2:56.5 | 2.6 | was narrow across the toes, | A finger taps the trainer's narrow toe | INS finger+shoes | anim, push-in | "the toes": the claim is pointed at |
| 99 | 2:59.1 | 1.4 | like my old pointed pumps hers | Heroine holds an old pointed pump | M | anim, push-in | "like my old pointed": the comparison object in her hand |
| 100 | 3:00.5 | 2.0 | was round and wide. | Server's hands show the round front of the flat | INS hands+product | anim, push-in | "and wide" |
| 101 | 3:02.5 | 1.5 | She pressed inside mine flat, | A finger presses inside the trainer | INS finger in old shoe | anim, push-in | "she pressed inside mine" |
| 102 | 3:03.9 | 2.8 | nothing there. She | A finger presses the insole of the flat (the line says the trainer: picture and line disagree here) | INS finger in product | anim, push-in | "flat nothing there" |
| 103 | 3:06.7 | 1.7 | said, your toes are | Hands squeeze the trainer's toe on the heroine's foot | INS | anim, push-in | "she said" |
| 104 | 3:08.4 | 2.5 | squeezed and nothing's holding you up. | Hand lifts the trainer by its sole | INS | anim, push-in | "and nothing's holding you" |
| 105 | 3:10.8 | 1.8 | It's not your age, and | Server's face | CU | anim, push-in | "age and it's not" |
| 106 | 3:12.6 | 1.9 | it's not your back. I | Server's hand on heroine's shoulder | M | anim, push-in | "your back" |
| 107 | 3:14.5 | 1.8 | said every comfort pair I've tried looks | Heroine over server's shoulder | M over-shoulder | anim, push-in | "every comfort pair I've" |
| 108 | 3:16.2 | 2.2 | like a hospital shoe. She | Flash: heroine holds beige orthopaedic shoes at a wardrobe | M | anim, push-in | "hospital shoe": the objection shown as an object |
| 109 | 3:18.4 | 2.2 | said I passed your table 40 times tonight | Flash: server passes the table with a tray | M | anim, push-in | "I've passed your table" |
| 110 | 3:20.7 | 1.6 | Did you ever look at | Server with tray | M | anim, pan/track | "forty times tonight" |
| 111 | 3:22.3 | 1.5 | my feet? | Server on the crate points at her own flats | M | anim, push-in | "at my feet" |
| 112 | 3:23.8 | 0.7 | I had not | Heroine, eyes down | M | anim, push-in | "I hadn't" |
| 113 | 3:24.5 | 1.2 | once She | Server's foot in the flat, stepping | INS shoe | anim, push-in | "not once" |
| 114 | 3:25.7 | 1.9 | let me try her zone And | Server kneels and holds the flat for heroine's foot | M 2S | anim, push-in | "hers on": the try-on, the owner offers it |
| 115 | 3:27.6 | 0.9 | I stood up, I | Heroine seated, flats on, hands on the bench | M | anim, push-in | "and I stood up" |
| 116 | 3:28.5 | 1.9 | didn't believe it yet Her | Heroine stands, server crouched beside | W 2S | anim, push-in | "I didn't believe it yet": doubt kept in |
| 117 | 3:30.4 | 1.6 | boss yelled down the hall for her | A chef leans through the door, palm up, shouting | M | anim, pull-out | "her boss yelled down": outside pressure as a new figure in a doorway |
| 118 | 3:32.0 | 1.4 | twice And she | Server looks back, chef behind | M 2 | anim, push-in | "twice and she stayed" |
| 119 | 3:33.5 | 2.0 | stayed till I'd ordered my own on my | Two hands over a phone | INS hands+phone | anim, push-in | "till I'd ordered my" |
| 120 | 3:35.5 | 1.4 | phone | Server standing with tray, heroine seated with phone | M 2S | anim, push-in | "own on my phone" |
| 121 | 3:36.8 | 2.8 | They came four days | HOME: heroine at her door holding a parcel | M | anim, push-in | "they came four days" |
| 122 | 3:39.7 | 1.8 | later Wide in | Open box, the black pair inside | INS box | anim, push-in | "later wide in front" |
| 123 | 3:41.4 | 2.0 | front, so nothing | Her foot in the flat, box behind on the floor | INS shoe | anim, push-in | "later wide in front" |
| 124 | 3:43.5 | 2.0 | pinches This soft knit | Flat on her foot, side, kitchen tiles | INS shoe | anim, pan/track | "so nothing pinches" |
| 125 | 3:45.5 | 2.5 | over my bunion An | Her finger presses the knit over the big-toe joint | INS finger+shoe | anim, push-in | "soft knit over my bunion": the claim pointed at on the foot |
| 126 | 3:48.0 | 1.8 | arch that'll listen to me | Seated: shoe in her lap, thumb on the raised arch of the insole | INS product in hand | anim, push-in | "an arch that lifts" |
| 127 | 3:49.8 | 2.3 | Cushing for a hard dance floor A | Foot in the flat on a shiny floor | INS shoe | anim, push-in | "hard dance floor" |
| 128 | 3:52.1 | 1.7 | strap I ease out when | Hands at the strap buckle | INS hands+strap | anim, push-in | "a strap I ease" |
| 129 | 3:53.8 | 1.6 | I swell My | Fingers loosening the strap | INS | anim, push-in | "out when I swell" |
| 130 | 3:55.3 | 1.2 | usual size and | Hand in the box | INS box | anim, push-in | "my usual size" |
| 131 | 3:56.6 | 1.3 | pretty The | Full figure in grey loungewear looking down at the flats | W | anim, push-in | "and pretty" |
| 132 | 3:57.9 | 2.0 | first night I danced one song in | She dances a step in the kitchen, radio on the counter | W | anim, push-in | "danced one song in" |
| 133 | 3:59.9 | 1.5 | the kitchen And | Sits on a stool, eyes down | M | anim, push-in | "the kitchen" |
| 134 | 4:01.4 | 1.5 | sat down, sure the burn | Hands on her knees | INS hands | anim, push-in | "then sat down" |
| 135 | 4:02.9 | 1.8 | would come The | Flats on her feet on the tiles | INS shoes | anim, locked | "sure the burn would come": waiting for pain that does not come |

Rest of the ad (shots 136 to 196, from the sheets):
- 136 to 144 (4:04 to 4:23), time passing as a wall calendar she marks ("the first week", "by day ten", 136 to 138), then dancing by the radio in the kitchen (139 to 140); her husband comes home early and watches from the door (141 to 144).
- 145 to 147, the after-look as an object first: a red dress on a hanger (145), then on her (146), then her legs and the flats under the hem (147, "nothing to hide under the hem anymore": the opposite of shots 60 to 62).
- 148 to 170 (4:30 to 5:18), the anniversary party: a gold "35" over the room (148 to 149), the friend greeted (150), a hand on the programme (151), the daughter (152), the heroine at the door (153 to 154), the band leader (155), the husband crosses the floor past the friend (159 to 160) and holds out his hand (161, 164 to 165), they dance (166 to 169). Shots 162 and 170 show her in the old grey cardigan: a continuity error.
- 171 to 176, the reversal: the friend sits with the purse on her lap, rubbing a bare foot, stilettos on the floor (171 to 173), and asks for the link with her phone out (176).
- 177 to 179, husband, daughter in tears, embrace.
- 180 to 182, "you": two other older women at party tables holding purses.
- 183 to 188 (5:45 to 5:58), the recap, back on the corridor bench: hands set the trainer and the flat side by side again (183 to 185), then on her feet on the dance floor from the front "wide in front" (186), side "arch, a strap that" (187), fingers at the buckle "loosens" (188).
- 189 to 196, the close: she poses in the red dress, captions carry "a hundred thousand women" and "four point nine stars" (189 to 191); a friend handed a pair (192); she waves, "tap below" (193); a hand gestures at the pair on the dance floor (194); the couple; her alone, smiling (196). No price on screen, no badge, no end card.

### 6. Stepprs insoles, "I'm your plantar fasciitis" (m1875111390333728): complete, 0:00 to 2:39

Sheet: `stepprs_shots_001-032.jpg`. Voiced by the mascot. The cut finder merged several pictures into shots 4, 5, 7 and 11; shot 32 is 0.5 s of the end card and is folded into row 31.

| # | time | s | spoken over it | on screen | size | motion | what it proves |
|---|---|---|---|---|---|---|---|
| 1 | 0:00.0 | 4.0 | I'm your plantar fasciitis, and here's how you finally get rid of me. | Bedroom floor at dawn: a bare foot coming down from the bed onto a small red goblin made of twisted fibres, who jabs a spike up at the heel | INS foot + mascot | anim, locked | "I'm your plantar fasciitis": the pain is a character attacking one body part |
| 2 | 0:04.0 | 3.2 | You think I'm here because you're getting older? Wrong! | Sofa: the woman (grey bob, green cardigan, slim) rubs her heel, the goblin grins on the armrest | M 2 | anim, locked | "you think I'm here because you're getting older" |
| 3 | 0:07.3 | 5.0 | You think I'm here because you didn't stretch enough? Also, wrong! | Floor: she stretches her foot with a band, goblin beside | W | anim, locked | "because you didn't stretch enough": the failed remedy acted |
| 4 | 0:12.3 | 10.5 | I'm here because that band of tissue running from your heel to your toes is taking strain it was never built to absorb when your arch has nothing holding it up. | INSIDE THE FOOT (amber cutaway world): goblin pulls a red fibre band taut (10.5 s, several beats) | M mechanism | anim, pull-out | "that band of tissue from your heel to your toes" |
| 5 | 0:22.7 | 13.1 | Every step pulls and stretches the fascia. Imagine the impact of 10 ,000 steps, day after day. That repeated strain creates tiny tears. The tears get inflamed. | Same world: goblin rides and frays a thick braided band (13.1 s) | W mechanism | anim, pull-out | "every step pulls and stretches... tiny tears" |
| 6 | 0:35.8 | 5.0 | And then there's me, stabbing into your heel every time your foot hits the floor. | Goblin stabs a spike into the heel wall | M mechanism | anim, push-in | "stabbing into your heel" |
| 7 | 0:40.8 | 10.5 | Every time you take painkillers, I chuckle. Every time you slip in a fresh pair of drugstore insoles, I laugh again. | Hallway bench: she slides a blue gel insole into a white trainer, goblin on the box (10.5 s) | W | anim, pan/track | "painkillers... drugstore insoles": remedy shown as the object in her hands |
| 8 | 0:51.3 | 3.0 | I'm back in 20 minutes when the gel flattens out. | Cutaway of the trainer's heel: goblin sits under the squashed blue gel | INS cutaway | anim, locked | "I'm back in 20 minutes when the gel flattens out": flat cushioning shown in cross-section |
| 9 | 0:54.3 | 2.8 | stretches, frozen water bottles, | Sofa: she rolls her foot on a frozen water bottle, goblin dances | M | anim, locked | "stretches, frozen water bottles" |
| 10 | 0:57.2 | 2.2 | night splints, I don't budge. | In bed with a night splint, goblin sits on her shin | M overhead | anim, push-in | "night splints, I don't budge" |
| 11 | 0:59.4 | 10.7 | None of that takes the strain off the fascia that I'm tearing. You're wasting your time. You can get cortisone shots, see specialists, and drop $1 ,200 on custom orthotics. I'm not going anywhere. | Doctor's room: a doctor injects her heel, goblin on the tray with an orthotic (10.7 s) | W | anim, pull-out | "cortisone shots, specialists, custom orthotics" |
| 12 | 1:10.1 | 6.0 | That's because as long as that fascia keeps absorbing the full load of every step, | Skeleton foot from behind, goblin hanging on the band | M mechanism | anim, push-in | "as long as that fascia keeps absorbing the full load" |
| 13 | 1:16.1 | 2.7 | the tears keep forming. | The band fraying with sparks | INS mechanism | anim, push-in | "the tears keep forming" |
| 14 | 1:18.8 | 5.6 | And I keep firing from your heel the moment your foot touches the floor. | Bedroom: the foot comes down again, goblin with spike | INS foot + mascot | anim, pull-out | "I keep firing from your heel": frame 1 returns |
| 15 | 1:24.4 | 2.1 | So what actually makes me leave? Easy. | Goblin facing camera inside the foot | M mechanism | anim, push-in | "So what actually makes me leave" |
| 16 | 1:26.5 | 4.2 | You have to support the arch so it shares the load. | A light opens in the arch, goblin shields his eyes | M mechanism | anim, pull-out | "support the arch so it shares the load" |
| 17 | 1:30.7 | 5.3 | And take the repeated strain off the fascia that's tearing so it can heal. | The band relaxes, goblin loses his grip | W mechanism | anim, push-in | "take the repeated strain off the fascia" |
| 18 | 1:36.1 | 2.4 | And this is where steppers comes in. | PRODUCT: an orange insole with massage nodes floats upright on an orange backdrop, sparkles | PRODUCT | anim, push-in | "this is where Stepprs comes in": first product at 1:36 (60 %) |
| 19 | 1:38.4 | 2.3 | You slide them into any shoe and | Hands slide the insole into a white trainer (logo on the insole readable) | INS hands+product | anim, push-in | "You slide them into any shoe": use shown as one hand action |
| 20 | 1:40.7 | 4.1 | they go to work with every step you take with four key features. A | Her legs walking a park path in the trainers | M legs | anim, pull-out | "they go to work with every step" |
| 21 | 1:44.8 | 5.0 | non-collapsing arch cradle that holds its shape under your full body weight. | Bare foot on the insole on a block, a gold line glows along the arch | PRODUCT + overlay | anim, pull-out | "a non-collapsing arch cradle": glow on the exact part |
| 22 | 1:49.8 | 4.6 | A deep heel cup that cradles your heel and keeps every footstep aligned. | Socked heel sinking into the heel cup | INS foot+product | anim, push-in | "a deep heel cup that cradles your heel" |
| 23 | 1:54.4 | 6.1 | Massage nodes that redistribute the pressure away from your heel and arch. Whilst promoting good blood flow, | Two insoles, top and underside; gold lines flow from the nodes | PRODUCT + overlay | anim, pan/track | "massage nodes that redistribute the pressure" |
| 24 | 2:00.5 | 6.2 | shock absorption that soaks up the impact of your 10 ,000 daily steps so your feet and joints don't have to. | Bare foot stepping onto the insole, side | INS foot+product | anim, push-in | "soaks up the impact of your 10,000 daily steps" |
| 25 | 2:06.6 | 4.7 | All four together take the strain off the band of tissue I've been tearing and | X-ray foot on the insole, tiny goblin slipping off the band | GRAPHIC | anim, locked | "take the strain off the band of tissue" |
| 26 | 2:11.3 | 2.6 | give it the chance to finally settle down. The | Goblin sulking on a calm band | M mechanism | anim, locked | "give it the chance to finally settle down" |
| 27 | 2:13.9 | 4.4 | relief won't take weeks or months either. I'm talking a few days and | Bedroom: she stands in pyjamas smiling, goblin drags a suitcase out | W | anim, pan/track | "The relief won't take weeks": the pain leaves as a character with luggage |
| 28 | 2:18.3 | 6.3 | if you're not convinced There's a 90-day money-back guarantee get a full refund. No questions asked | Pair of insoles on a plinth | PRODUCT | anim, push-in | "there's a 90-day money-back guarantee": said over the pack shot, no badge |
| 29 | 2:24.6 | 5.5 | If you want to finally get rid of me stop masking the pain and | Goblin blown back by gold light | M mechanism | anim, pan/track | "if you want to finally get rid of me" |
| 30 | 2:30.1 | 5.5 | stop taking the strain off the fascia That I'm tearing you've got to click the link below | X-ray foot on the insole, goblin walking off | GRAPHIC | anim, pull-out | "that I'm tearing" |
| 31 | 2:35.6 | 3.1 | step into comfort step into steppers | End card: logo, open box with insoles, a round "90-Day Money-Back Guarantee" seal, tagline | END CARD | anim, locked | offer as box + seal |


## Answers

Shot references are `ad shot-number (time)`. P = HIKE parking lot, F = HIKE "fell apart", A = HIKE plane (airplane), O = Orthora, N = Healthy Feet New Year's Eve, S = Stepprs. **[M]** measured from the shot lists or the motion test; **[R]** my reading of the sheets.

### a. Line to picture

- **One shot per two to four words, and the shot is the noun or the verb.** [M] "Buckle up" = hands closing a belt (A17, 0:23). "little black shoes" = the shoes (A24, 0:34). "stiff and tight" = hands on her knees (A27, 0:40). "I pushed against the armrest" = a hand on the armrest (A28, 0:41). "a bucket of ice" = feet in the ice (O30, 0:48). "hold everybody's purses" = a pile of handbags on her lap (N40, 1:00). "under the tablecloth" = hands untying laces under the cloth (N62, 1:50). "looked down at my legs, at my shoes" = a tilt from her legs to her shoes (P29, 0:44).
- **Lists get one insert per item.** [M] "shopping carts / railings / lifelines" (P3 to P6). "No gel insole, no ice bucket, no ibuprofen" = insole on the counter, bucket on the floor, bottle in her pocket (O86 to O88, 2:41 to 2:45). "Parking lots, curbs, stairs, wet floors" (P56 to P58; F88 to F89).
- **Negatives are shown by the thing not happening.** [M] "No pushing, pulling, grabbing" = the mentor's hand hanging free by her trousers (A41, 1:00). "without touching the railing" = coming down steps with the hand off the rail (P82, 2:37). "Shoes still on" = her foot on the car pedal in the new shoe (O110, 3:29), the mirror of the shoes lying on the passenger seat (O13, 0:20).
- **Feelings are a face, on the word.** [M] "My stomach dropped" (P20), "my whole chest pulled in tight" (F20), "I'm done asking" played once on his face and once on hers (N26, N27).
- **Abstract quantities become an object or a camera position.** [R] "34 years of marriage" = a framed photo of the two of them (P25, 0:36). "twenty feet away" = him seen small over her shoulder down the pavement (F19, 0:37). "the whole room looking" = a high wide of him alone on the floor (N55, 1:33). "the girl who never sat down" = a wedding photo in her hands (N36 to N38). "a mattress" = the friend's flat hand hovering over the shoe (O78, 2:16). "standing on two pillars" = a toe pressing a block of foam (P155, 5:11).
- **Time passing is a prop or an outfit, not a title card.** [M] A clock that has moved between two shots (N5, N6). A bedside clock reading 11:00 (O41). A wall calendar she marks (N136 to N138). A new top and a headband for "Week five" (O121), a blue dress for "Week seven" (O126). The caption carries the number.
- **The mechanism has its own world, entered once.** [M] Bare feet on a black mirror floor, then on moss (P118 to P123, 3:54 to 4:11). Glowing bones inside the actual shoe (O81; O102 to O103; O149 to O150). The inside of the foot with the goblin (S4 to S6, S12 to S17).
- **Filler:** very little. [R] In the 802 rows I can name three shots that prove nothing about their line: a spoon in a pot (P63, 2:00), a car ride in the rain for "five years of reasons" (N44 to N46), a memory of the mentor running under "When they arrived" (A150 to A152). I also found two plain mismatches: the caption says "Started smoking" and there is no cigarette (F3 to F4), and "she pressed inside mine: flat, nothing there" is shown on the wrong shoe (N102, 3:03).

### b. Scene continuity

- **Locations.** [R] Each story has two or three anchor scenes and many one-to-three-shot memory locations.

| Ad | Anchor scenes (shots, time) | Short locations |
|---|---|---|
| P | Target aisle: 9 to 33 (0:13 to 0:55) and again 191 to 238 (6:16 to 7:38). Park with the walking group: 70 to 143 (2:10 to 4:52). Her living room for the try-on: 144 to 158 (4:52 to 5:19) | about 20 (car, steps, kitchen floor, stairs, shoe rack, front steps, café, mall) |
| F | School gate: 13 to 39 (0:23 to 1:12) and 183 to 218. Park: 109 to 143 | about 20, most of them the same sets as P |
| A | Aircraft row and aisle: 1 to 152 (0:00 to 3:47). Her hallway bench: 153 to 165 | about 8 after 4:06 |
| O | Couch: 1 to 8 and 133 to 139. Front door: 49 to 56 (1:20 to 1:33). Kitchen: 57 to 107 (1:33 to 3:25) | corridor, garage and car, lake, bedroom, stairs |
| N | Ballroom table: 1 to 35, 59 to 77. Service corridor: 79 to 120 (2:21 to 3:36). Home kitchen: 121 to 144. Anniversary room: 148 to 179 | hallway photo, car, marquee wedding |
| S | Her home (sofa, hallway bench, bed) and the inside of the foot, alternating | doctor's room |

- **Sides and seats are fixed for the whole anchor scene.** [M] Plane: heroine on the left, mentor on the right in every two-shot (A1, 7, 10, 14, 20, 22, 56, 63, 65, 72, 74, 76, 94, 103, 115, 119, 128, 140, 143). Orthora kitchen: Dee left, Renee right (O57, 59, 66, 76, 82, 90, 93, 96, 106). Healthy Feet corridor: heroine on the bench at left, server on the milk crate at right (N88, 89, 92, 114, 116, 120); the crate is in N81, 84, 92, 93, 111 and 118.
- **A change of posture is a shot.** [M] Dee goes from standing to sitting on the kitchen floor in O64 to O65 and the friend crouches to join her in O66. The mentor rises from her seat in a side view (A11, A39, A123) and sits back down in A55. The heroine pushes up with a hand on the armrest (A28 to A30). Nobody is standing in one shot and seated in the next without one of these.
- **Props stay where they were put.** [M] The trainers the heroine pulls off (N89) lie on the floor in N90 and on the bench in N97 to N104. The two champagne flutes go from her hands (N3) to the table (N14) to her hands (N19 to N21). The white trainer the friend picks up (O76) stays in her hand through O77 to O84 and is in her other hand when she holds up the new shoe (O104). The shoe the mentor slips off (A90) is in her hand until A101 and back on her foot from A102.
- **People enter and leave through a door, on camera.** [M] He walks out with the suitcase (F1; F42 to F43). He goes to the bedroom door and the door is held for 0.9 s (O6 to O7). She slips out of the ballroom through a service door (N78) and the corridor is established wide (N79). Renee's arrival takes eight shots at the front door (O49 to O56) before the kitchen scene starts. A scene never opens with a new person simply present.
- **A new character gets an entrance, a prop, a colour and a name in the caption.** [M] Carol: inside a group, the only orange jacket (P71), named two shots later (P73 to P74). Renee: arms wide at the door, red hibiscus shirt, a suitcase with a luggage tag (O49 to O51). Inez: seated on a milk crate with a paper cup (N81), then a flash of her pouring at their table earlier (N82), which proves she was already in the story. The daughter: the husband leans to her (N28). The new wife: her hand on his sleeve (F22 to F23).
- **A scene is entered with a wide or with an insert that the wide then explains.** [M] Store exterior (P15, P191), school gate with children (F15), corridor (N79), the gold "35" over the room (N148). Insert first: the hand on the rail, then the steps (P5 to P6).
- **Flashbacks have one grade per ad and keep it.** [M] Grey in F40 to F43 and again F201 to F204; warm-dim in P22 to P25; golden for the lake (O20 to O23, O141).

### c. Stills and motion

- Share of animated shots [M]: P 100 %, F 99 %, A 97 %, N 100 %, S 100 %, O 88 %. By time: O 91 %, A 98 %, the rest 100 %.
- The stills that exist [M]: A79, A81, A99, A109 (0.7 to 1.3 s, shoes on the cabin floor); F34 (1.0 s, first product sight), F88 (0.9 s, top view of a car park); O13, 32, 39, 41, 47, 70, 87, 105, 112, 140, 142, 150 (0.5 to 2.2 s). None is a face that should be speaking or a person who should be moving.
- What moves in a typical shot [R, from the first/last pairs]: in a face shot, the eyes, the brows and the head, with a small change of expression between first and last frame (P8, N3). In a two-shot, one person gestures or turns. In an insert, the hand or the foot performs the action of the line: fingers squeeze the foam (O77, O80), a hand sets a shoe down (N97), a heel slides in (P149), toes wiggle under the knit (P129), a hand drops a shoe in a bin (P220).
- Camera [M]: HIKE locks the camera on 44 to 59 % of shots. Healthy Feet pushes in slowly on 88 % of shots while the characters act; it is the only one built that way. In pack shots the camera drifts (P92, P125, P264) and the shoe may turn in the air (P221).
- Shot length [M]: medians 1.5 to 1.8 s in the five story ads; 4 % or fewer of shots over 4 s (Healthy Feet 2 %, plane none). The few long ones are single continuous actions: pushing up from the armchair (P39, 9.0 s), coming down the stairs in the blue dress (O126, 6.3 s), walking away (P141, 5.4 s).

### d. The pain

| Pain | How it is shown | Shots |
|---|---|---|
| Knees | hands on the knees, seated; hand pressing a side table to stand | A27, A58; P39; F78 to F79 (after a fall) |
| Feet, burning | grimace and one hand on a cart; one red glow under the shoes; thumbs into a socked foot; feet in an ice tub | O9 to O10; N66 to N67, N71; N90; O29 to O30 |
| Feet, swelling | ankles bulging over the sock, a 1.8 s insert | O70 |
| Balance, fear | leaning on a cart; both hands on a rail; palms on hallway walls; arms out; a fall and the floor | P3, P44; F7, F58 to F59; P4 to P6, P42; F86 to F87, F93 to F94; P55 to P56; P48 to P52; F76 to F79 |
| Getting up | push on the armrest, twice; push off the bed with a hand on the knee | A28 to A30; F51, F99 |
| Back (the false excuse) | hand on the lower back | N43, N73, N75 |
| Heel (plantar fasciitis) | a goblin stabbing the heel from the floor; the cutaway | S1, S14; S4 to S6 |

- **One part, one gesture, one shot of 1 to 2.5 s.** [M] A run of pains is a run of shots: knees, then shuffling feet, then the rail, then the cart (P39 to P44).
- **The face comes after the body part, not with it.** [R] Hands on knees (A27), then the hand on the armrest (A28), then her strained face as she rises (A29).
- **Overlays:** HIKE none. Healthy Feet one red floor glow, twice. Orthora none on pain. Stepprs a mascot. [M] No lightning bolts, no red joints, no x-ray inside a story shot.
- **At rest, the old shoes are off and in frame.** [M] O13 (on the car seat), O25 and O45 (socks), O29 (ice), N89 to N90 (pulled off on camera, lying beside her). While she is out, they are on and get their own insert (P41, P54, P65; F9, F55; A32, A36; N60 to N63).

### e. The competitor shoes

- **Design.** [M] Orthora: one rival, an all-white running shoe with a very thick, ridged, rocker-shaped sole. Anyone who knows the Hoka Bondi will read it as one. No logo on it in any of its shots (`competitor_shoes_enlarged.jpg`). It appears in O10, 13, 15, 27, 76 to 78, 80, 83 to 84, 104, 146 to 147: 13 shots, 29 s. The other brands are a pile at the door: grey knit runners, two clogs with holes in the Crocs pattern, a worn white walking shoe (O143 to O144, 5 s), with "Hokas. Skechers. Brooks. New Balance. Crocs." spoken and captioned one name at a time.
- HIKE: three generic chunky trainers (white; tan and white; grey), no logo, on her feet in every "before" shot and in 15 to 20 inserts per ad. One wide of her shoe rack has trainers with a swoosh-like mark that I cannot read for certain (P98, P107). The rival in the heroine's own account is a rainbow-soled cushioned shoe dropped in a bin (P220, 2.6 s).
- Healthy Feet: a plain white platform lace-up (N60 to N63, 66 to 67, 71, 89 to 90, 97 to 98, 101, 103 to 104) and an old pointed pump (N99).
- **How the failure is shown.** [M]
  - Flat foam: fingers squeeze the heel foam (O77, 1.4 s), the friend mimes a mattress over it (O78), a thumb crushes it flat in extreme close-up (O80, 2.2 s), then the bones of her leg sag inside that same shoe (O81, 5.6 s). In the close it goes in the bin (O146 to O147). For gel: a cross-section of the trainer's heel with the goblin sitting under the squashed blue pad (S8).
  - Thick sole between foot and ground: the trainer pressing down on a painted road line (P110 to P111); side-on profiles of the thick sole under the captions "kept me farther" and "Thick sole" (A86, A109).
  - Narrow toe box: never by anatomy. Both shoes side by side on a bench and a finger taps the trainer's toe (N97 to N98); the old pointed pump in her hand (N99); the trainer held sole-up while she looks at its front (P116); both pairs on the cabin floor from the front (A77 to A81). The spread toes are shown in our shoe or bare (P118 to P119, P129; O103).
- **No ad shows bunions pushing out of the rival, a top view of the rival's toe box, or a competitor logo.** The user asked for all three in ours (feedback items 3 and 4). They are additions to what the winners do, not copies of it.

### f. The advertised shoe

- **First appearance** [M]: on the after-self, found by the ex-husband's eyes (P27 to P29, 0:40 to 0:49; F33 to F35, 1:03 to 1:06); on the stranger in the next seat, named by the lyric before the heroine cares (A8, 0:09; A24, 0:34); on the server who has been on her feet since noon (N84, 2:32); out of the friend's suitcase, in a black box, lifted out one in each hand (O93 to O98, 2:51 to 3:06).
- **Who introduces it** [M]: a peer who is older or works harder and moves better. "She was 71" (P74). "Seventy-four" (A61). A travel nurse on twelve-hour shifts (O94). A server "on her feet since noon" (N84). She takes it off her own foot (A90; N95; P137) or out of her own bag (O95).
- **The shot catalogue** [M]:

| Shot type | What is in frame | Examples | Length |
|---|---|---|---|
| On-foot insert at ground level | one shoe side-on or three-quarter, ankle and hem, real ground | P76, 78, 95, 126, 128; F121 to F126; A88, 105, 120 | 1.0 to 2.5 s |
| Pair on a surface | both shoes three-quarter on boards, nothing else | P92, P125; F128 | 2.7 to 4.1 s |
| Top view from the wearer's eyes | both shoes, her knees at the bottom edge | P129, P174, P245; F135; A153 (empty pair) | 1.1 to 3.2 s |
| Front view on feet | both toes toward camera | P152 to P153; A80, A117, A156, A216 | 1.0 to 2.6 s |
| In two hands | shoe three-quarter from above, fingers at toe and heel | P146; A92, A95 | 1.0 to 1.8 s |
| On a flat palm | profile against a plain background | A91, A96; F226 | 1.1 to 1.7 s |
| Fold | two hands bend it in half, sole out | P130, P225; F132, F222; A100 to A101 | 1.0 to 2.4 s |
| Sole in hand, then tread macro | sole to camera; then the tread filling the frame | P134 to P135, P248; F130 to F131, F225; A114 | 1.2 to 1.6 s |
| Heel | thumb on the heel counter; heel from behind on feet | A113, A122; A98, A121; F123 | 0.9 to 1.3 s |
| Heel slides in | macro of a bare heel entering the collar | P149; F134, F149 | 1.1 s |
| Step-in, no hands | socked foot lifts out, empty pair, foot goes back in | A129 to A134; P140, P228 to P229 | 0.8 to 2.7 s each |
| Studio pack shot | shoe or pair on plain grey, slow drift | P221, P264, P265; F219 | 1.9 to 2.9 s |
| Knit and lace macro | toe box filling the frame | P222; F220 | 1.6 to 1.9 s |
| Beside the mentor's face, with the name caption | shoe held up at shoulder height | A112 (2:47); O98 | 1.8 to 2.8 s |
| Box | lid off, tissue, pair inside; or her lifting one out | O97, O151; N122; P145 to P147 | 1.7 to 2.5 s |
| Product page on a phone | the shoe on a shop page in her colour | A148 | 1.6 s |
| Cutaway on the real shoe | bones inside the shoe, side and top | O102 to O103, O149 to O150 | 1.6 to 3.4 s |
| Finger shows the feature | finger pressing the arch inside; finger on the knit over the big-toe joint; thumb on the insole arch; fingers at the strap | O101; N125; N126; N128 to N129 | 1.6 to 2.5 s |

- **Feature claim to picture** [M]: flat from heel to toe = low side view on level ground (P126, F125, A89) or the shoe floating level in the studio (P221). Wide toe box = top view with toes moving (P129), front view (A80, A117), lace macro (P222), skeleton foot from above (O103). Flexible = the fold. Grip = sole in hand, tread macro, then feet on a fallen log (P132 to P136). Secure heel = thumb on the counter (A122). Lightweight = on a flat palm (F226). Hands-free = the step-in. Arch = a finger pressing it inside the shoe (O101). Firm under soft = side-on with the sole units in view, then bones (O100 to O102). Strap = fingers easing the buckle (N128 to N129).
- **Size in frame** [R]: in on-foot inserts the shoe spans roughly 45 to 70 % of the frame width and sits in the lower two thirds; the caption sits on or just under it in HIKE's 4:5 frames (P126, P128) and is moved to the top of the frame by Healthy Feet when the shoe is low (N102, N122 to N123, N126 to N129). Every one has a scale anchor.
- **Consistency** [R]: HIKE's shoe is the same beige knit, white sole and "HF" tongue across about 70 shots per ad, with small drifts in the side panel and sole thickness (P152 to P153 against P126; A155 to A159 look chunkier than A207). Orthora's black knit with a white sole and clear units is the same in all 20 shots. Healthy Feet's black Mary-Jane is the same in all 28.
- **HIKE reuses product clips across ads** [M]: the pair on the deck (P92 = F128), the fold (P130 = F132), the tread macro (P135 = F131), the heel sliding in (P149 = F149), the unboxing (P145 to P147 = F146 to F148), the log (P132 = F129). The mentor in the orange jacket is in both. A product library shot once and cut into every story.
- **Colours per character** [M]: plane, mentor black and heroine beige. P and F, both beige. Orthora and Healthy Feet, one colour.

### g. The try-on and the after

- **At home, seated, alone, in this order** [M] (P144 to P158, 27 s, 15 shots): phone order (1.8 s), lifting it from the box (0.8 s), the shoe in her hands (1.8 s), her face over the box (1.1 s), her old pile of trainers (2.2 s), heel sliding in (1.1 s), shoe on the floor (2.5 s), she bends and touches her toes through the knit (2.0 s), both shoes from the front (1.0 s, 2.6 s), her face (2.3 s), a metaphor insert (2.5 s), the shoe planted (2.1 s), legs walking (1.9 s), full figure standing with nothing to hold (1.2 s). The plane ad runs the same order in 13 shots (A153 to A165).
- **Or on the spot, with the owner's help** [M]: the friend kneels and fits it while the heroine sits on a kitchen chair, then the heroine ties the lace herself (O106 to O107). The server holds her own flat for the heroine's foot; the heroine stands; the server stays crouched (N114 to N116).
- **Relief is small and physical** [R]: eyes close and she breathes out with a hand on her stomach (A157); a look of surprise (P154); she stands and looks down at her feet (P158; A160). **Doubt is kept in:** "I didn't believe it yet" (N116); she sits and waits for the burn (N133 to N135); "Week three... I was scared it was all starting again" with a calf rub and a text from the friend (O115 to O120). None of the six plays instant relief, which fits our own claims rule.
- **The after is a list of small wins, each one the old support left unused** [M]: a hand basket where the cart was (P163 to P165 against P166 to P167); the front steps with the hand off the rail (P168 to P173; F159 to F162; A174 to A176); dinner cooked standing (O111 to O112); driving home with the shoes on (O108 to O110); a dance by the radio (N139 to N140).
- **Confidence is a walk straight at the camera in the middle of the frame, in a new outfit** [M]: P226, P239; F104, F211 to F213; A226 to A237; down the stairs to camera (O126; P189). Nobody walks sideways.
- **The story closes by replaying the opening set-up with the outcome reversed** [M]: feet in his lap again and he holds them (O133 to O135 against O1 to O4); she becomes the woman in the aisle (A225 to A237 against A11 to A13); the friend holds the purse and rubs her foot (N171 to N173 against N39 to N40).

### h. Offer and close

| Ad | Price | Guarantee | Extras | End |
|---|---|---|---|---|
| P | kraft tag "half price" swinging beside the pair, caption "is up to 50% OFF" (P264, 8:20, 2.9 s) | moulded badge "30-day guarantee" popping on the shoe's front view (P265, 2.7 s) | none | pair on a rug, "The link is" (P267); then a 31 s P.S. scene; logo and stars over the last walk |
| F | none | none | feature recap, one caption per product shot (F219 to F227) | logo, stars, pair on a rug, 6.3 s |
| A | none | none | none | logo, pair on a rug, 5 s |
| O | "$60" said by the friend holding both shoes (O104, 3:16); "seventy percent off" over the open box and the shoe on the kitchen table (O151 to O152) | "Wear them for forty-five days" = her walking a shift (O153 to O154); "send them back" = a hand on the closed box (O155) | "Or another year of living like roommates" = the before couple on the couch (O157) | the lake; no end card |
| N | none on screen (buy one get one is in the ad copy only) | none | "a hundred thousand women", "four point nine stars", "they keep selling out": captions over her in the red dress and a friend receiving a pair (N189 to N192) | "tap below", her wave and a hand toward the pair on the floor (N193 to N194); no end card |
| S | none | said over the pair on a plinth (S28, 6.3 s) | none | end card: logo, open box, a round "90-Day Money-Back Guarantee" seal |

- [M] The offer takes 11 s of 542 in P, about 10 s in O, and nothing in F and A.
- [M] Offer props, where there are any, are objects in the picture (a tag on a string, a moulded badge, a box), not flat banners.
- [M] None of the six shows an HSA/FSA card, a certificate, a price card, stars on the product, or a stack of bonuses. Our card and certificate (user rule, feedback item 8) have no model here; the nearest is HIKE's tag and badge treatment: one object, one shot, in the pack-shot studio.

### i. Character design

- **The heroine before** [M]: grey or silver hair in a messy bun; rounded shoulders; a plainly round belly that the camera frames on purpose (F1 to F6; A1, A26; O45); a shapeless outfit in one dull colour (the same beige sweatsuit in all three HIKE ads; navy scrubs with a name badge; a grey sack dress and cardigan); the chunky old shoes.
- **The heroine after** [M]: the same face, upright, hair down or cut, a shirt or jumper with jeans or a dress. The plane ad keeps her large through every win (A154 to A218) and slims her only in the last scene, "three months later" (A226 to A237). P and F make her slim as soon as the after-state appears.
- **The mentor** [M]: older than the heroine, the age is spoken; slim, short silver hair; the one saturated colour in the ad (orange jacket, emerald blouse, red hibiscus shirt, burgundy apron).
- **Job and situation are a uniform plus one prop** [M]: scrubs and an ID badge; white shirt, apron and a tray; over-ear headphones for the woman who will not talk; a suitcase with a luggage tag for the friend who flew in; a tumbler and a lilac gym set for the younger rival.
- **Other bodies appear in the "you" section** [M]: a very large woman in a floral top steadying herself on furniture and walls (P114; P258 to P259), a large woman in a blazer (P252 to P253), a thin older woman with glasses (P257). The persona is widened in the close, not in the story.
- **Men** [M]: one outfit for the whole ad (blue polo; navy suit; plaid shirt; tuxedo), grey hair.
- **Ages read from hair, posture and hands, with light wrinkles.** [R] Faces stay smooth and large-eyed; nobody is drawn frail.

## Scene patterns to copy

Fifteen recipes. Each gives where it sits, the shots in order, what the product looks like, and the keyframe and motion prompt we would write. The shot orders and lengths are **measured** from the ads named. The prompts are **mine**: they are production prompts for our pipeline, not ad copy, and every spoken or sung word still comes from StefanBrain. In the prompts, OUR SHOE means the Ortho Stretch drawn from the product photos passed as reference images; "her colour" follows the scene bible (mentor or cousin purple, heroine navy_blue). Where the user's rules go further than the winners (logo on the rival, bunions in the rival's toe box, HSA/FSA card, certificate badge), the user's rules are written in and marked **[user rule]**.

**1. The eyes-down reveal** (first sight of our shoe)
- Where: inside the opening confrontation, by 15 % of the ad. Measured: P27 to P30, F33 to F36, A75 to A77.
- Shots: (1) CU the other person's face, eyes widen, 1.1 to 2.2 s. (2) CU the same face, eyes travel down, 1.1 s. (3) INS her legs from the knee, camera tilts down to the shoes on the real floor, 1.0 to 4.6 s. (4) CU the face again, eyes come back up, 1.1 to 1.4 s. (5) CU the heroine, small smile, 1.2 s.
- Product: on her feet, both shoes, three-quarter, the hem of her trousers in frame, floor of the scene. Not named.
- Keyframe (shot 3): "Same store aisle, same light. Low camera at shin height. A woman's legs from the knee down in dark jeans, standing, wearing OUR SHOE in navy_blue, both shoes fully visible three-quarter view on the polished floor, shoes about half the frame width. No face."
- Motion: "Locked-off camera, then a slow tilt down from her knees to her shoes. She shifts her weight once. Nothing else moves."

**2. The confident peer enters**
- Where: start of act two. Measured: P70 to P77, O49 to O56, N81 to N87.
- Shots: (1) W the place with the heroine alone and low, 1.7 to 3.9 s. (2) W or M the peer inside a group or in a doorway, the one saturated colour, in motion, 1.9 to 2.0 s. (3) M the peer passes or leans in, heroine watching from behind, 1.3 to 2.2 s. (4) W profile, both in one frame, the peer upright and ahead, the heroine bent and behind, 2.7 s. (5) MCU the peer smiling back, 2.9 s. (6) INS the peer's prop (jacket zip, suitcase tag, tray), 1.0 to 1.6 s.
- Product: on the peer's feet from her first shot, never pointed at yet.
- Keyframe (shot 4): "Side view on a park path at golden hour. Right: a slim woman of 71, short silver hair, orange zip jacket, grey leggings, OUR SHOE in purple, striding upright. Left, two steps behind: the heroine from the character sheet, beige sweatsuit, shoulders rounded, looking at the ground, old white chunky trainers. Full bodies, feet on the path."
- Motion: "Camera tracks sideways with them at walking speed. The woman in orange walks with long even steps and swinging arms. The woman in beige shuffles with short steps and looks at her feet."

**3. The walk comparison in alternating inserts**
- Where: straight after the peer enters. Measured: P78 to P86 (2:30 to 2:45), F112 to F116.
- Shots, 1.1 to 2.1 s each: INS her shoe stepping off a kerb; INS group legs; W the peer leading; INS her shoe through grass; W the peer on steps with the hand off the rail; INS her shoe on a stone step; W the heroine behind; INS the heroine's old trainer on a crack; W low, the peer's legs near, the heroine far.
- Product: on foot, side-on, ground level, one obstacle per shot (kerb, grass, step).
- Keyframe (kerb insert): "Ground-level side view of a kerb on the same park path. One foot in OUR SHOE in purple stepping down from the kerb, heel still on the stone, bare ankle, grey legging hem. Shoe fills half the frame. Soft warm light."
- Motion: "Locked-off camera. The foot steps off the kerb and lands flat; the other foot follows through the frame."

**4. The ask**
- Where: end of the comparison. Measured: P93 to P97 (3:06 to 3:16), A59 to A62.
- Shots: CU heroine, curious, 1.2 s. W 2S both standing, the peer lifts one foot slightly, 2.4 s. INS the peer's shoe on the path, 2.2 s. M 2S the peer laughs and answers, 2.3 s. INS her legs walking on, 1.6 s.
- Product: the same on-foot insert as recipe 3, held longer.
- Keyframe (2S): "The two women face each other on the path, heroine left, mentor right, full bodies. The mentor has her right foot turned out to show OUR SHOE in purple. The heroine points down at it."
- Motion: "Locked-off camera. The mentor looks down at her own foot, turns it once, laughs and looks up. The heroine lowers her hand."

**5. The shoe comes off her own foot**
- Where: the answer to the ask, the start of the product section. Measured: A90 to A97 (2:17 to 2:30), N94 to N96, P137.
- Shots: INS her hand reaches down and slips the shoe off, 1.6 s. INS the shoe on her open palm with her smile above it, 1.7 s. INS the shoe between two hands, three-quarter from above, 1.5 s. CU heroine, eyes wide, 1.8 s. M 2S the peer holds it up between them, 1.7 s. INS the shoe held toe-first to camera, 1.0 s. INS profile on the palm, 1.5 s. M the peer seated with the shoe in her lap, 1.9 s.
- Product: in hand at chest height, at hand scale. Toe-first shows the width; profile shows the sole height.
- Keyframe (toe-first): "Two hands hold OUR SHOE in purple toe-first toward the camera at lap height, laces and wide rounded toe box in sharp focus, the mentor's green blouse soft behind. The shoe is the size of her two hands."
- Motion: "Locked-off camera. The hands tip the toe up a few degrees and back. Nothing else moves."

**6. Two shoes on one surface** (rival against ours)
- Where: inside the product section. Measured: N97 to N104 (2:54 to 3:10), A77 to A81, P106.
- Shots: INS a hand sets our shoe down next to the rival on the bench, 2.5 s. INS a finger taps the rival's toe, 2.6 s. M the heroine holds an old narrow shoe she used to wear, 1.4 s. INS hands show our rounded front, 2.0 s. INS a finger presses inside the rival, 1.5 s. INS a hand lifts the rival by its sole, 2.5 s.
- Product: both shoes the same size in frame, same light, same surface, side by side, toes the same way.
- Keyframe: "A wooden bench top, close. Left: a worn white Hoka Bondi in cartoon style with its logo **[user rule]**, thick ridged sole, narrow toe. Right: OUR SHOE in purple. Same size, side by side, toes pointing right. A woman's hand rests behind them."
- Motion: "Locked-off camera. The hand comes forward and one finger taps the narrow toe of the white shoe twice, then moves to the wide toe of the other shoe."

**7. The flat-foam proof**
- Where: the mentor's explanation, before our shoe appears. Measured: O76 to O81 (2:12 to 2:31), S8.
- Shots: M 2S she picks the heroine's old shoe up off the floor, 2.5 s. INS fingers squeeze the heel foam, 1.4 s. M she shows it on her palm, other hand flat above it, 5.6 s. CU heroine, 1.9 s. ECU a thumb crushes the foam flat, 2.2 s. GRAPHIC the heroine's leg, bones glowing, standing in that same shoe, the arch dropping, 5.6 s.
- Product: the rival only, the real design, worn and creased, heel toward camera. **[user rule]** it is the actual Hoka Bondi with its logo; the foam is that shoe's foam gone flat, never spray.
- Keyframe (ECU): "Extreme close-up of the heel of a worn white Hoka Bondi, cartoon style, held in a hand. A thumb pressed deep into the creased midsole foam, which stays dented. Kitchen light."
- Motion: "Locked-off camera. The thumb presses in, the foam flattens and does not spring back; the thumb lifts and the dent stays."

**8. The toe box from above**
- Where: the feature run. Measured: P129 (4:23, 3.2 s), P174, A153, O103; front views A80 and A117.
- Shots: POV top view of both shoes on the ground, 1.1 to 3.2 s. Then the front view on feet, 1.0 to 2.0 s. Then, if the script names the bunion, a finger on the knit over the big-toe joint, 2.5 s (N125).
- Product: both shoes from directly above, toes up the frame, her knees at the bottom edge, filling about two thirds of the width. **[user rule]** before it, the same top view of the rival with the bunion pressing against its side.
- Keyframe: "Looking straight down from the wearer's eyes at her own two feet in OUR SHOE in navy_blue on a dirt path. Whole shoes in frame, laces and the wide rounded toe box sharp, her knees in grey leggings at the bottom edge."
- Motion: "Locked-off camera. Her toes spread and wiggle under the knit, visibly lifting the fabric; one foot rocks slightly."

**9. Fold, sole, tread, use**
- Where: the feature run, in this order. Measured: P130 to P136 (4:27 to 4:38).
- Shots: INS two hands fold the shoe in half, 2.4 s. (HIKE puts a 2.6 s graphic of a foot sole with a green tick here.) M legs walking a fallen log, 1.3 s. INS the shoe on the log, 1.0 s. INS a hand holds the sole to camera, 1.2 s. ECU the tread, 1.3 s. POV feet on the log, 1.2 s.
- Product: the real tread pattern from the sole photo; the sole fills the frame only in the macro, and that shot follows one where a hand gives its size. For our non-slip line the use shot is the nurse walking through water on the floor **[user rule]**.
- Keyframe (sole in hand): "A woman's hand holds OUR SHOE in purple sole-up toward the camera in a park, the full outsole visible with the exact tread pattern of the reference sole photo, her orange sleeve at the edge."
- Motion: "Locked-off camera. The hand turns the sole a little toward the light and back."

**10. Step in with no hands**
- Where: the last feature. Measured: A127 to A134 (3:08 to 3:22), P139 to P143, P228 to P229. Only if our shoe does this; it is HIKE's claim.
- Shots: CU heroine, 1.7 s. W 2S, 1.3 s. INS a socked foot lifts out and the shoe stays on the floor, 2.0 s. INS socked feet above the empty pair, 0.8 s. INS the empty pair, 1.4 s. CU faces, 1.9 s and 1.7 s. INS the foot slides back in, 2.7 s. INS shoes planted, 1.2 s.
- Product: the pair on the floor, three-quarter, collars open, at floor scale.
- Keyframe: "Cabin floor, low. OUR SHOE pair in purple standing empty, collars open. Above them a woman's feet in black socks, lifted."
- Motion: "Locked-off camera. One socked foot comes down and slides into the shoe without hands; the heel settles."

**11. Order, box, first try-on at home**
- Where: after the peer scene. Measured: P144 to P158 (4:52 to 5:19), A146 to A165, N121 to N135.
- Shots: the fifteen in answer g, in that order.
- Product: the heroine's own colour, different from the peer's. Box plain. The shoe at hand scale, then foot scale. Her old shoes are off and visible in the room.
- Keyframe (heel slides in): "Macro at floor level in her living room: a bare heel halfway into the collar of OUR SHOE in navy_blue, knit and heel counter sharp, wood floor, warm lamp light."
- Motion: "Locked-off camera. The heel slides down into the shoe and settles; the knit flexes around the ankle."
- Keyframe (stand): "Same living room, full figure. The heroine stands beside her armchair in the beige sweatsuit and OUR SHOE in navy_blue, hands free, looking down at her feet. Open box and tissue on the table, her old white trainers on the floor by the chair."
- Motion: "Locked-off camera. She shifts her weight from one foot to the other, lifts her eyes and breathes out."

**12. The wins**
- Where: after the try-on. Measured: P159 to P190 (5:19 to 6:16), O108 to O132, A166 to A184.
- Shots: per win, 3 to 6 shots of 0.9 to 2.5 s: M her in the place doing the thing, INS her shoes there, INS or flash of the old support unused, CU her face. A time caption on the first shot of each.
- Product: on her feet in the place of each win; one insert per win.
- Keyframe (steps): "Her front steps in morning light, full figure coming down toward the camera, right hand hanging free beside the wooden rail, not touching it, OUR SHOE in navy_blue. Same sweatsuit."
- Motion: "Locked-off camera. She walks down three steps at an even pace, straight toward the camera, looking ahead."

**13. A pain beat**
- Where: the before, at each pain line. Measured: A25 to A30 (0:36 to 0:46), O9 to O11, N66 to N68.
- Shots: INS the named body part with her hand on it, 1.3 s. INS the support her other hand takes, 1.0 s. M she rises or moves with effort, 1.8 to 1.9 s. CU her face, 1.5 to 2.1 s. One part per beat.
- Product: her old shoes, on if she is out, off and in frame if she is at home or sitting to rest.
- Keyframe (knees): "Close on her lap in the aircraft seat: both hands pressed on her knees over beige sweatpants, old chunky trainers on the floor below. No face."
- Motion: "Locked-off camera. Her hands knead the knees once and press down as if to stand."

**14. Arrival at the door**
- Where: the entrance of a visiting friend or relative. Measured: O49 to O56 (1:20 to 1:33, 8 shots).
- Shots: M the visitor outside with arms wide, 2.0 s. INS the suitcase wheeled over the porch, tag visible, 1.6 s. M she leans in at the door, 1.1 s. M over her shoulder the heroine peers round the door, 1.2 s. CU the visitor's face falls, 2.5 s. MCU she asks, 1.4 s. MCU the heroine fakes a smile, 1.6 s. W 2S the visitor walks in past her with the suitcase, 1.3 s.
- Product: the visitor's shoes on her feet in the full-figure shots, in her colour. The pair she brings stays in the suitcase until its own scene (O93 to O98).
- Keyframe (last shot): "The heroine's hallway from inside, front door open to daylight. The visitor from the character sheet steps over the threshold pulling a navy suitcase with a luggage tag, OUR SHOE in purple on her feet. The heroine holds the door, left of frame."
- Motion: "Locked-off camera. The visitor walks in past the heroine, the suitcase rolls over the threshold, the heroine turns to watch and pushes the door shut." The suitcase keeps this colour in every later shot.

**15. The offer in the pack-shot world, then one more story beat**
- Where: the last 40 s. Measured: P264 to P281 (8:20 to 9:02), S28 and S31.
- Shots: PRODUCT pair on plain grey, a tag swings in, 2.9 s. PRODUCT front view, a badge pops on, 2.7 s. INS a foot stepping at home, 2.9 s. PRODUCT pair on a rug in warm light, 2.2 s. Then a short P.S. scene of about 30 s that ends on her walking, with the logo over the last shot.
- Product: the hero colour, clean, studio light, slow drift. Props for ours **[user rule]**: an HSA/FSA card that looks like a real benefits card with no numbers, set squarely beside the pair; the guarantee as a certificate-style "30-day money-back guarantee" badge. One prop per shot.
- Keyframe (guarantee): "Studio, plain light-grey sweep. OUR SHOE in navy_blue from the front, centred, filling half the frame height. Beside it stands a small cream certificate with a ribbon seal reading '30-day money-back guarantee'."
- Motion: "Slow push-in of a few percent. The certificate tilts upright into place and settles. The shoe does not move."

### Checks these recipes add to the scene bible

1. Mark each scene as an anchor scene (one set, at least 20 shots) or a memory location (1 to 3 shots). An ad with no anchor scene is a slideshow. [R from b]
2. Per anchor scene, one line each: who is left, who is right, who sits on what, what each person holds, which shoes are on whose feet and in which colour, where the old shoes are lying. [M from b]
3. Every change of posture, every entrance and every exit has its own row in the shot list. [M]
4. Every product shot names its type from the catalogue in answer f and its scale anchor (hand, ankle, floorboard, bench). A product shot with no anchor is not generated. [M/R]
5. Count the seconds in which our shoe is the subject. HIKE: 21 to 29 % of the ad. Our 1:50 to 2:10 ads would carry about 25 to 35 s. [M for HIKE; the target is my reading]
6. Run the motion test on our own cut before delivery: no shot may come back as a still unless it is a flat insert under 1.5 s or the end card. [M method; rule is the user's]

## Where this meets rules we already have

- **Competitor logo.** User rule 2026-12-03: the actual Hoka with its logo. None of the six winners shows a logo on the rival; Orthora draws the Bondi's shape and says the name. Our rule is stricter than the market. Whether a visible competitor logo is acceptable to Meta or to counsel is outside this study and I have not checked it.
- **Bunions in the rival's toe box, and a top view of the rival.** User rule. Not in any of the six; the winners show the narrow toe by comparison of shapes. Ours will be an addition.
- **HSA/FSA card and certificate badge.** User rule. No model in the six; HIKE's tag and badge show the treatment.
- **Hook label, captions only.** All five story ads here carry one caption and nothing else, which agrees with the 2026-12-02 rule and the Loom rule.
- **Push-in limit** (2026-12-02 rule 18: at most 3 shots in 10). Healthy Feet pushes in on 88 % of shots and ranks well. Its push is slow and sits on top of character animation. The rule stays; the exception is noted.
- **Minimum shot length.** Product inserts of 0.8 to 1.3 s are normal in all three HIKE ads, in line with the 2026-12-02 rule 13.
- **"Different colours per character."** One of three HIKE ads does it (plane). It is the user's rule and it is achievable; it is not the norm.

## What I could not get

- Sound. Whether the sung ads are sung throughout, and how the mix moves, is not known from this study.
- Spend, hook rate, hold rate. Only Atria's rank.
- A fully accurate transcript of the two sung HIKE ads; lines are quoted from the captions.
- Every cut. The finder under-counts fast pop-ins and same-colour cuts (Stepprs in particular).
- Glitches inside shots. I saw the first, middle and last frame of each shot, not every frame.
- ComfoFeet, Oobend and Viasox were not studied: the two searches returned no ComfoFeet cartoon, Viasox's are sock ads, and Oobend's talking-shoe ad (covered on 2026-12-01) has no scenes with people to study.
