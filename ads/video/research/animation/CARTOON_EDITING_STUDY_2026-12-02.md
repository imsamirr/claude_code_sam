# Cartoon / Pixar-style ad editing study: hooks and scene changes (2026-12-02)

Why: user review of COM471–473: "I am still fairly unhappy with the editing quality of our pixar/animation/cartoon style ads… We are making lot of mistakes, not focusing on the hook scenes properly, and not transitioning scenes properly."

Scope: 9 competitor ads from Atria (5 HIKE Footwear, 4 other brands from the Ad Maker trending wall filtered to 3D cartoon / 2D animation) and our three finished cartoon ads (H1 cuts). This builds on the 2026-12-01 entry in `.claude/skills/dr-video-editing/references/editing_library.md` (Orthora m1966759870979131, Healthy Feet m5400400963519929 and m1881242109965910, Oobend m1683855676858264), which are cited as extra evidence but were not re-watched.

Sheets kept: `ads/video/research/animation/study_2026-12-02/` (per ad: `*_hook_4fps_first5s.jpg`, `*_cuts_3before_3after.jpg`, for eight ads `*_1fps_first96s.jpg`; all numbers in `metrics.json`).

## The three findings that matter most

1. **We dissolve every cut; the winners cut hard.** 78–94 % of our cuts are a 4-frame cross-dissolve (`engine4.py` line 41, `DISSOLVE = 4`). In the nine competitor ads 85–97 % of cuts have no mixed frame at all, and none of the 85 competitor cuts I looked at frame by frame is a cross-dissolve (the only soft ones: Traya's two whip-blurs and Thesis's one rewind effect). On stylised characters the blend shows as a ghost (two faces on one body: ours COM472 0:04.5, COM471 0:49.3).
2. **We cut at the end of the sentence; the winners cut inside it.** On the sampled cuts the caption is the same on both sides of the cut in 6 of 9 (HIKE parking lot), 8 of 9 (HIKE "fell apart"), 9 of 9 (HIKE reunion), 7 of 8 (Harvest Fusion). Ours: 4 of 10 in each ad. Their picture changes two or three times per sentence with the voice running over it; ours changes when the sentence changes, which reads as a slideshow.
3. **Our frame 1 is a postcard; theirs is the conflict already happening.** HIKE opens on the husband walking away from her (parking lot) or out of the door with a suitcase (hallway), with the sting as the first words at 0.0–0.3 s. COM473 opens on a smiling family walking for 4.3 s; COM471 on two tourists in front of the Colosseum; in all three of ours the voice spends the first 3–5 s on the setting before the sting.

## Method

- Atria: `inspo_advertiser_resolve` ("Hike Footwear" → m275270825974823), two `inspo_ad_search` calls scoped to the advertiser with `visual_styles` = 3d_cartoon / 2d_animation / claymation / anime (60 distinct creatives; ordered by longest-running and by impression rank), `ad_maker_video_ad_trending_page_open` with the same styles (12 ads returned, most shown first), `inspo_ad_get` ×9, `inspo_ad_transcript_get` ×2. 15 calls.
- Per video (ffmpeg + numpy/OpenCV, scripts in the session scratchpad, not in the repo):
  - 4 fps sheet of 0–5 s; 1 fps sheets of the whole ad; for 10 cuts spread through the ad, the 3 frames before and 3 after at 30 fps.
  - Cut finder: same frame-difference + histogram method as `ads/video/scripts/pacing.py`, streamed so 9-minute ads fit in memory.
  - **Dissolve test (new):** for every cut, the frames around it are fitted as a mix of the outgoing and incoming shot; a cut with ≥ 3 mixed frames counts as a dissolve, ≤ 1 as clean. Fast motion inside a shot can trip it, so the competitor figures are upper bounds.
  - Camera per shot: feature tracking between the start and end of each shot ≥ 0.6 s (scale > 1.02 = push-in, < 0.98 = pull-out, shift > 3 % = pan/track, else static).
  - Audio: energy bursts within ±0.2 s of each cut against 400 random moments (a whoosh or hit on cuts would show as a share well above 10 %), first sound, loudness per 10 s.
- Limits, stated plainly:
  - I cannot listen. "No whoosh on cuts" and "loudness moves with the story" are measured from the waveform; what the music does musically is inference.
  - Transcripts fetched for two ads only (HIKE talking shoe, HIKE parking lot); for the rest the first words are read from the burned-in captions. Hook rates and spend of competitor ads are not available; ranking is Atria's impression rank inside each advertiser.
  - Viewed at full sheet size: every hook sheet, every cut strip (HIKE talking shoe: first five cuts only), the first 96 s of every ad except Rife and Traya (hook and cut strips only), and the whole of HIKE parking lot and HIKE history. The later 1 fps sheets of HIKE "fell apart", HIKE reunion, Harvest Fusion and Thesis were generated but not all viewed.
  - The cut finder over-counts on the two 2D ads (HIKE history, Rife): build-on drawings and pop-ins register as cuts. Their shot numbers are left out of the rules.
  - Sub-0.4 s "shots" in the 3D ads include some pop-ins; read the medians, not the minimums.

## Ads studied

| # | Brand | Atria | Style | Length | Rank / longevity | Why chosen |
|---|---|---|---|---|---|---|
| 1 | HIKE Footwear, "he left me cause I got slow" (Target parking lot) | https://app.tryatria.com/ad/m1444337187285929 | 3D | 9:02 | best #171 of 2,081, rising, live since 2026-11-19 | best-ranked HIKE 3D drama; relaunched 2026-11-28 as m2414430339384257 (#307 of 1,683 after 3 days) |
| 2 | HIKE Footwear, "He left me, and I fell apart" | https://app.tryatria.com/ad/m2590349628147652 | 3D | 7:43 | best #221 of 1,695 | same story engine, different staging: tests which choices repeat |
| 3 | HIKE Footwear, class-of-1976 reunion ("I did not survive two teenagers") | https://app.tryatria.com/ad/m40414798204772019 | 3D | 6:15 | best #224 of 1,599 | lyric-led, slow-cut version; saved by the team on 2026-11-16 |
| 4 | HIKE Footwear, "What 50 years of shoes did to your feet" | https://app.tryatria.com/ad/m1137746288771004 | 2D storybook | 5:09 | best #49 of 1,729, 20 days | best-ranked HIKE animation of any kind |
| 5 | HIKE Footwear, talking shoe "Don't get scammed" | https://app.tryatria.com/ad/m2624998257923571 | 3D mascot | 1:26 | #344 of 1,683 now | the only short one; closest to our length |
| 6 | Harvest Fusion, "His own mother knew" | https://app.tryatria.com/ad/m1118226224476559 | 3D | 4:16 | #1 of 119, 48 days | longest-running on the trending wall |
| 7 | Thesis, "She hasn't seen her ex-husband in months" | https://app.tryatria.com/ad/m1438989161649291 | 3D | 3:38 | #1 of 261, first on the wall | dialogue drama, different house style |
| 8 | Rife's Secret For Parasites (calminity.com), "explained like you are 5" | https://app.tryatria.com/ad/m1765590161199333 | 2D | 3:25 | #1 of 14, 37 days | explainer format; editing only, its claims are not a model |
| 9 | Traya.women, talking hair strand (Hindi) | https://app.tryatria.com/ad/m3758427984311081 | 3D + real photos | 0:34 | #1 of 329, 27 days | short mascot ad with stylised transitions |
| A | ours COM471 H1 (Rome) | ads/video/projects/com471/out/COM471_H1_final.mp4 | 3D | 1:53 | | |
| B | ours COM472 H1 (ICU nurse) | ads/video/projects/com472/out/COM472_H1_final.mp4 | 3D | 1:56 | | |
| C | ours COM473 H1 (theme park) | ads/video/projects/com473/out/COM473_H1_final.mp4 | 3D | 2:07 | | |

## Measured numbers

| Ad | Shots | Median shot (p10–p90) | < 1 s | > 4 s | Clean cuts | Dissolves (≥ 3 mixed frames) | Push-in / static shots | Cuts in first 5 s | Median brightness jump at cuts (0–255) | Loudness per 10 s, min–max |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 HIKE parking lot | 306 | 1.63 s (0.73–2.75) | 23 % | 3 % | 97 % | 1 % | 24 % / 46 % | 2.57, 4.53 | 13.5 | 0.09–0.18 |
| 2 HIKE fell apart | 305 | 1.47 s (0.33–2.59) | 33 % | 2 % | 93 % | 5 % | 15 % / 57 % | 1.73, 4.60 | 7.0 | 0.07–0.20 |
| 3 HIKE reunion | 113 | 3.43 s (0.33–6.83) | 29 % | 39 % | 95 % | 4 % | 26 % / 44 % | 3.23 | 9.5 | 0.05–0.20 |
| 4 HIKE history (2D) | n/a | about one new drawing per 1–2 s (1 fps sheet) | n/a | n/a | n/a | n/a | n/a | 1.93, 3.77, 4.97 | n/a | 0.12–0.14 |
| 5 HIKE talking shoe | 35 | 1.17 s (0.33–6.47) | 43 % | 20 % | 91 % | 0 % | 45 % / 45 % | 1.13, 4.20 | 3.4 | 0.12–0.14 |
| 6 Harvest Fusion | 101 | 2.40 s (1.17–4.17) | 8 % | 14 % | 86 % | 11 % | 48 % / 36 % | 3.13 | 22.1 | 0.10–0.18 |
| 7 Thesis | 149 | 1.00 s (0.33–3.11) | 48 % | 3 % | 85 % | 9 % | 11 % / 83 % | 1.67, 4.83 | 7.3 | 0.06–0.15 |
| 8 Rife (2D) | n/a | n/a | n/a | n/a | 96 % | 3 % | 16 % / 80 % | 3.40 | 2.0 | 0.10–0.15 |
| 9 Traya | 21 | 0.87 s (0.40–3.57) | 52 % | 10 % | 85 % | 10 % | 23 % / 54 % | 1.57, 2.13, 2.90, 3.70, 4.90 | 6.8 | 0.10–0.15 |
| **A COM471** | 32 | **2.83 s** (2.07–6.10) | **0 %** | **34 %** | **10 %** | **87 %** | **53 % / 16 %** | about 2.2 and 4.7 (both dissolves) | 14.2 | 0.16–0.18 |
| **B COM472** | 35 | **2.87 s** (1.75–5.91) | **0 %** | **23 %** | **6 %** | **94 %** | **54 % / 31 %** | 1.73, 4.60 | 25.6 | 0.17–0.19 |
| **C COM473** | 41 | **2.70 s** (0.67–6.13) | 15 % | **27 %** | **23 %** | **78 %** | **63 % / 24 %** | **4.33** | 19.9 | 0.14–0.19 |

Reading the dissolve column: the 9–11 % on Harvest Fusion and Thesis is the test tripping on fast motion; every one of their cuts I viewed is clean except Thesis 0:30 (a deliberate rewind effect).

Sound on cuts (share of cuts with a high-frequency burst above the 90th percentile of random moments; 10 % = chance): HIKE 13 %, 10 %, 14 %, 0 %; Harvest 11 %; Thesis 12 %; Rife 13 %; Traya 15 % (low-frequency hits 35 %); ours 3 %, 6 %, 3 %. Nobody puts a whoosh or hit on ordinary cuts, us included. Voice starts at 0.0–0.3 s in all twelve.

## Per-ad notes

### 1. HIKE "he left me cause I got slow" (m1444337187285929)
- **Frame 1:** wide, sunset parking lot. He strides ahead screen-right; she trails two steps behind, head down, in chunky white sneakers and a shapeless beige sweatsuit. The problem (she is slow, he is leaving her behind) is the picture. One caption, one line in a small white box with magenta text at about 62 % of the height. No hook label.
- **0–1 s:** the two walk; the camera travels with them. First words at 0.0 s: "He left because I got slow".
- **1–3 s:** same shot to 2.57 s, then a hard cut to the pair standing at the car boot (he looks away, she looks at him). Same two people, same outfits, she is still on the left and he on the right.
- **3–5 s:** 4.53 s, hard cut to a store aisle: she is bent over a cart, he walks beside her, same left/right. Three set-ups in three places in five seconds, each the same idea, one per clause ("…I got slow / …I got heavy / …shopping carts like walkers").
- **0:08–0:10:** three inserts of about 1 s (a rail, her hand gripping it, the steps) on "like walkers… like lifelines".
- **0:13–0:17:** "But five years later" on his face, then the after-state walks into the wide shot (long hair down, cream off-shoulder top, jeans). The transformation is on screen by 0:14 of 9:02.
- **Product:** the new shoes are on her feet, unnamed, at 0:45–0:48 (his eyes go down, cut to her legs, four ~1 s shots). Named at 4:15 (47 %) with a pair on a wooden deck. Features 4:16–4:50, one close-up each: zero drop, toe box seen from above on soil, two hands bending the sole (4:27), a foot icon with a green tick (4:30), tread (4:36), a balance beam (4:32–4:38).
- **Scene changes:** hard cuts throughout. Patterns on the sampled cuts: location change that keeps the two-shot arrangement (2.57); close-up → two-shot of the same moment (53.87); insert first, then the wide that explains it (hand on banister → her on the stairs, 125.93); person → the thing she touches (197.50); shoe on a foot → the same shoe as a pair (255.50); she looks down → her foot (319.57); his shocked face → the wide that shows who has arrived (379.97).
- **Coverage:** the aisle meeting at 0:39–0:55 is 14 shots from one set: two-shot, his face ×3, her face ×2, her legs ×4, his face, her face, his face, two-shot. The same two-shot returns at 0:27, 0:39 and 0:54.
- **Colour as state:** before = beige sweatsuit and a bun in every flashback; after = cream top and jeans; the mentor (Carol) is the only saturated colour (orange jacket, 2:14–2:59). Flashbacks of "before" women in the close are graded almost grey (5:31–5:35, 8:07–8:17).
- **Mechanism:** one separate look entered once and held: bare feet on a black mirror floor under stars, then on mossy stones, 3:55–4:11 (about 12 shots), one per clause.
- **Camera:** 46 % of shots static, 24 % push-in, 17 % pull-out, 13 % pan/track.
- **Captions:** 1–3 words, one line, white box, magenta text; they do not change on the cut.
- **Sound:** no cut effects; loudness drops by a third at 4:10–4:40 (product explanation) and climbs to the end.
- **Close:** "you" section 8:07 with grey "before" women; pack shot with an "up to 50% OFF" tag 8:21; a "30-day guarantee" badge 8:25; a P.S. scene (his text message, she puts her shoes on and walks out) 8:31–8:56; the logo fades in over the last walking shot and holds across the cut to the pack shot (8:56–8:57); stars and SHOP NOW to 9:01.

### 2. HIKE "He left me, and I fell apart" (m2590349628147652)
- **Frame 1:** hallway. She stands centre-left in the beige sweatsuit, frightened; he, in a navy suit, is already pulling a suitcase out of the door and is gone by 1.5 s. Caption, one line at about 70 %: "He left me, and I fell apart." No label.
- **0–5 s:** 1.73 s, hard cut to her alone on a bed against a cold blue-grey wall, crying; 4.60 s, hard cut to her on a plastic chair in a yard at dusk. She is centred in all three, same outfit; each set-up is a step further down.
- **After-state by 0:23–0:26** (long grey hair, olive shirt, at a school gate) and the ex with a younger woman. His look down at her shoes 1:05.
- **Flashbacks are black-and-white** (0:51–0:54, 1:12–1:20), not a dissolve.
- **Scene changes (sampled):** same action from further back on the same axis (doorway, 158.47); two-shot → the listener alone (356.53); woman walking → her foot on the same pavement (319.50); two-shot → reaction close-up (56.20).
- **Pace:** median 1.47 s, 33 % under 1 s; the last minute runs at 0.68 s median (a montage).
- **Product:** shoes in close-up from 3:47; pack shot "from HIKE" on plain grey at 6:52; ends on a child holding her hand, then the shoes in a pink glow.

### 3. HIKE class-of-1976 reunion (m40414798204772019)
- Lyric-style lines in white capitals, two lines at about 68 %, no box ("I DID NOT SURVIVE TWO TEENAGERS, THREE RECESSIONS, AND MENOPAUSE TO FALL ON THE FIFTY-YARD LINE."). Not transcribed; whether it is sung is an inference from the line form and the slow cutting.
- **Frame 1:** from behind, a woman in a purple cardigan at a sunny kitchen table reading an invitation. 3.23 s: hard cut to her face over the card, which is readable ("CLASS OF 1976 REUNION"), with a mug reading "Still Got It". The prop sets the stakes without a label.
- **Deadline device:** a calendar circled in red (0:09–0:13), a "6 WEEKS TO GO" card (2:55–2:59).
- **Time jumps use a white flash** (1:09, 1:26, 1:53, 2:49). Everything else is a hard cut.
- **One colour runs through the ad:** purple cardigan, purple school colours, purple shoes.
- Rival shoes shown and named on a table and a floor (1:56–2:02, "the cloud sneakers", "the pharmacy pair"). Box opens at 3:00 (48 %).
- Median shot 3.43 s, 39 % over 4 s: a music-led ad cuts slower than a voiced one.

### 4. HIKE "What 50 years of shoes did to your feet" (m1137746288771004), 2D
- **Hook:** three tableaux on the same cream paper, one per rival, about 1.9 s each (cuts at 1.93, 3.77, 4.97): "Crocs gave you clenched toes" / "Skechers gave you weak feet" / "Hokas gave you the wobble". The rival shoe is drawn recognisably in each. Caption = the spoken line, white with a dark outline, mid-frame.
- **Every picture shares the paper background,** so every cut is invisible as a cut: only the subject changes.
- **Chapter cards** ("Chapter 3: The 1980s and 90s. The marketing machine") at 0:09, 0:35, 1:04, 1:35, 2:01, 2:25, 2:59, 3:31, 4:01: nine in five minutes. Product at 4:03 (79 %). The logo fades in over the last shot (5:03).

### 5. HIKE talking shoe (m2624998257923571)
- The product, with a face and arms, is the presenter in frame 1: "Don't get scammed". 1.13 s: hard cut to a phone showing a knock-off listing; a red X draws on at 2.7 s; back to the mascot at 4.2 s.
- Features 0:28–0:40: one shot each on plain backgrounds (glowing toe outline from above, green arrows along the flat sole, a hand folding the sole, a step-in). Offer 0:50–1:14 with the mascot holding the box. Same format as Oobend (2026-12-01 entry).

### 6. Harvest Fusion "His own mother knew" (m1118226224476559)
- **Frame 1:** medium shot, a smiling older woman buttering a slice of bread at a kitchen table; caption "His own mother knew". The picture is calm; the line makes it sinister. 3.13 s: hard cut to a macro of the knife on the same bread ("She'd been eating her bread for months").
- **One insert per noun:** bread loaf 0:37, tea towel 0:40, lavender soap 0:45, the note on the table 0:53, the clock 1:05, each about 1–2 s, in the light of the scene it belongs to.
- **Palette = whose scene it is:** the narrator's scenes are cold blue (night car park, office, 0:06–0:22, 1:36–1:55); the rival's are warm gold (1:18–1:34). The median brightness jump at cuts is the highest of the nine (22) and it is deliberate.
- Clean hard cuts (86 % with zero mixed frames, the rest fast motion). Push-in on 48 % of shots: the one winner that moves the camera as much as we do, at a 2.4 s median.
- Product at 2:33 (60 %); ends back on the narrator on her couch with the cup.

### 7. Thesis "She hasn't seen her ex-husband in months" (m1438989161649291)
- **Hook device:** the film plays inside a mock social post for the first 28 s; the post's text is the hook ("She hasn't seen her ex-husband in months, and now he looks like THIS??"). Inside it: wide of the ex-wife and him on airport seats, 1.67 s hard cut to his slumped close-up.
- **The only stylised transition** is at 0:30: a rewind glitch with a ◀◀ icon and "3 MONTHS AGO..", into full frame. One time jump, one effect.
- Dialogue, no narrator; one-word captions low in the frame. The bar conversation (1:48–2:40) is classic shot / reverse shot from one set: wide of both at the bar, his single, the friend's single, back to the wide at 1:51, 2:09 and 2:29. 83 % of shots are static.
- Wide → close-up of the speaker is the standing pattern (176.47, 201.67, 215.13).

### 8. Rife's Secret For Parasites (m1765590161199333), 2D
- Frame 1: the character in bed, gritting her teeth and scratching, with her gut drawn visible through her body; a title sits at 15–25 % from the top for the whole opening. 3.40 s: cut to the inside of the gut on "it's parasites".
- The character is always in the centre, always walking screen-right; only the background changes behind her (41.87, 111.50, 124.37). Position and direction carry every cut.

### 9. Traya talking hair strand (m3758427984311081)
- Frame 1: a frightened hair strand clutching fallen hairs; 0–2.9 s is one continuous push-in, then before/after photo cards pop in above it. Whip-blur transitions at 12.7 s and 22.1 s (the only competitor that uses a blur between scenes, twice in 34 s, both at topic changes). Word-by-word highlighted captions. Real customer photo grid at 29.9 s.

### A–C. Ours (H1 cuts)
- **COM471 (Rome):** frame 1 is a wide of the couple at the Colosseum with a hook label at the top and a two-line caption (about 11 % of the frame height against HIKE's about 4.5 %). They read as happy tourists; the limp in the keyframe prompt does not read. The voice takes until about 4.5 s to reach the sting ("Outside the Colosseum my husband David said kindly, 'Maybe wait at the hotel tomorrow…'"). Her tears come at 0:05.
  - 27 of 31 cuts are dissolves. Ghosts: 2.25 s, 4.75 s, 6.9 s, 34.2 s, 49.3 s (mentor and heroine blend into a different garden mid-phrase), 100.7 s.
  - One framing held 6–7 s: 0:22–0:28 (the same sneaker close-up, with an internal jump), 0:36–0:42 (her from behind with the phone).
  - The feature shot at 0:54–0:57 shows a teal-caged shoe on a dark bokeh street between two shots of the purple knit shoe in a sunny garden (0:51, 0:58): the product changes design and the light changes with it.
  - The x-ray shot at 0:29–0:30 is a dark frame between two daylight shots.
  - Our shoe first appears at 0:51 (45 %); the after-state first appears at 1:15.
- **COM472 (ICU):** the best of our three hooks: nurses running at camera under a red alarm light, cut at 1.73 s to the charge nurse stopping her. But it carries a three-line label plus a caption, and the cut is a dissolve.
  - 32 of 34 cuts are dissolves; at 4.5 s a dissolve between two versions of the same framing makes a nurse fade out of the shot.
  - 0:26–0:31: one static break-room group shot for six seconds while four rival products are named. 0:36–0:42: the low point (crying in the car) is one shot for seven seconds.
  - Brightness jumps at cuts are the largest of all twelve ads (median 25.6): teal store room 0:15, black car interior 0:23 and 0:36, pale mechanism shot 0:56.
- **COM473 (theme park):** frame 1 is a smiling family walking toward camera; the shot holds 4.33 s while the voice sets the scene. The line that hurts is spoken over a happy picture; the bench two-shot arrives at 4.3 s.
  - 31 of 40 cuts are dissolves. 0:19–0:25 is one sneaker close-up with jump cuts inside it at 20.0 and 24.1 s.
  - 0:26–0:27 x-ray foot with flames on black, between a sunny path and a warm wooden floor.
  - 0:52–0:55 and 1:02–1:04: the sister is framed without a head for about 7 s in total.
  - 1:05–1:08 shows a silver and teal layered shoe; 1:09–1:15 shows a grey knit one. Two products.
  - Push-in on 63 % of shots.
- All three: loudness is flat from first second to last (0.14–0.19); the offer banner pops on at a cut instead of arriving over the last story shot.

## Gap list (ours → the model)

Hook
1. **Frame 1 shows a place, not the problem.** COM473 0:00–0:04.3 (smiling family walking). Model: HIKE parking lot 0:00 (he walks ahead, she trails with her head down); HIKE "fell apart" 0:00 (he leaves with the suitcase).
2. **The sting is spoken at 3.5–5 s, after the setting.** COM471 0:00–0:04.5. Model: HIKE parking lot first words at 0.0 s; Harvest Fusion caption at 0.0 s "His own mother knew".
3. **Two text blocks in the hook (label + large two-line caption).** COM472 0:00–0:02.8 (three-line label and caption). Model: HIKE parking lot and "fell apart" 0:00–0:05 (one one-line caption, nothing else).
4. **Hook shots repeat the same place and size.** COM471 0:00 → 0:02.2 (wide two-shot → slightly closer two-shot, same spot). Model: HIKE parking lot 0:00 / 0:02.57 / 0:04.53 (car park, car boot, store aisle; same pair, same sides).
5. **No sight of the after-state until the last third.** COM471 first after-state shot 1:15 of 1:53. Model: HIKE parking lot 0:14 of 9:02; HIKE "fell apart" 0:23.
6. **First cut too late.** COM473 4.33 s. Model: eight of nine competitors cut by 3.3 s (HIKE "fell apart" 1.73 s, Thesis 1.67 s).

Scene changes
7. **Dissolve on every cut.** COM472 0:01.7, 0:04.6, 0:14.5… (32 of 34). Model: HIKE parking lot 0:02.57 and every sampled cut after it (97 % clean).
8. **Cuts fall on sentence ends.** COM471 0:22.2 ("…convinced they'd protect me" | "But ancient cobblestones"). Model: HIKE "fell apart" 1:49.4 (the caption "stopped doing" runs across the cut from the porch to the bathroom mirror).
9. **One shot per scene.** COM472 0:36–0:42 (the low point, one seven-second shot). Model: HIKE parking lot 0:39–0:55 (14 shots from one aisle set); Thesis 1:48–2:40 (bar, shot / reverse shot).
10. **Lists spoken over one static picture.** COM472 0:26–0:31 (four rival products, one group shot). Model: HIKE parking lot 0:08–0:10 (rail, hand, steps: one ~1 s insert per noun); Harvest Fusion 0:37–0:53 (bread, towel, soap, note).
11. **Jump cuts inside one clip.** COM473 0:20.0 and 0:24.1 (same sneaker close-up re-entered). Model: HIKE parking lot 0:45–0:48 (four leg and shoe shots, each a different size or angle).
12. **Position jumps under a blend.** COM471 0:49.3 (the two women re-arrange into another garden mid-phrase). Model: HIKE parking lot 0:02.57 (place changes, she stays left and he right); Rife 0:41.87 (background changes, the figure keeps its place and stride).
13. **Lighting and palette lurch for one shot.** COM473 0:26–0:27 (black x-ray frame between sunny and warm shots); COM472 median brightness jump 25.6. Model: HIKE parking lot 3:55–4:11 (the metaphor world is entered once and held for about 12 shots); Harvest Fusion (cold = her, warm = the rival, held per scene).
14. **The product changes design between shots.** COM471 0:54–0:57 (teal-caged shoe) against 0:51 and 0:58 (purple knit); COM473 1:05–1:08 against 1:09. Model: HIKE parking lot 4:15–4:50 (the same beige shoe in every feature close-up); HIKE talking shoe 0:28–0:40.
15. **The camera pushes in on almost everything.** COM473 63 % of shots. Model: HIKE "fell apart" 15 % push-in, 57 % static; Thesis 83 % static.
16. **Shots too long and too even.** COM471 median 2.83 s, none under 1 s, 34 % over 4 s. Model: HIKE parking lot 1.63 s, 23 % under 1 s, 3 % over 4 s.
17. **Time jumps look like every other cut.** COM471 1:17 ("Four months later", same dissolve as everywhere). Model: HIKE reunion white flash at 1:09, 1:26, 1:53; Thesis rewind at 0:30; HIKE "fell apart" black-and-white flashback 0:51.
18. **Flat sound.** COM471–473 loudness 0.14–0.19 throughout. Model: HIKE reunion 0.05–0.20 (drops for the phone call at 2:20–2:50, back up for the box); HIKE parking lot dips at the product explanation and climbs through the close.
19. **Cropped characters.** COM473 0:52–0:55 (the sister without a head). Model: every HIKE character shot shows the face, or is a deliberate insert of feet or hands of about 1 s.
20. **The offer pops on at a cut.** COM471 1:48.4. Model: HIKE parking lot 8:56–8:57 and HIKE history 5:03 (the logo fades in over the last story shot and holds across the cut).

## Rules for our next cartoon ad

Each rule is a check an editor can run on the sheets before delivery. **[M]** = measured in this study; **[J]** = my judgement from the sheets. Rules that touch an existing rule are marked ⚠ and listed under "Conflicts".

Hook (0–5 s)
1. **Frame 1 shows the problem as an act between two people or between her and a thing, with her "before" posture.** Test: mute it, show frame 1 to someone for one second, ask what is wrong. If the answer is a place name, re-do the keyframe. [J] Evidence: HIKE parking lot 0:00, HIKE "fell apart" 0:00, Rife 0:00, Traya 0:00, Orthora (feet on his lap, 2026-12-01). ⚠
2. **The first cut is no later than 3.3 s and the first 5 s hold 2 or 3 set-ups.** [M] HIKE parking lot 2.57 / 4.53; HIKE "fell apart" 1.73 / 4.60; Thesis 1.67 / 4.83; HIKE history 1.93 / 3.77 / 4.97; HIKE reunion 3.23; Harvest Fusion 3.13.
3. **Each hook set-up is a different place or a clear step closer, with the same people in the same outfits on the same sides of the frame.** [J] HIKE parking lot (three places, she left, he right), HIKE "fell apart" (three places, she centred), Harvest Fusion (woman → her bread), HIKE reunion (her back → her face and the card).
4. **Voice from 0.0–0.3 s, and the sting is the first sentence.** The fact to give StefanBrain: "the line that hurts must be complete by 2.5 s; the place is shown, not said". [M first sound; J on the line] HIKE parking lot, HIKE "fell apart", Harvest Fusion, HIKE history.
5. **One text element in the hook: the caption.** No hook label on a story ad. A headline is allowed only as a format device that is the hook itself (Thesis's mock post, Rife's title). [J] No label: HIKE parking lot, HIKE "fell apart", HIKE reunion, Harvest Fusion, Orthora, Healthy Feet NYE. ⚠
6. **The after-state (or the deadline) is on screen by 0:25.** [J] HIKE parking lot 0:14, HIKE "fell apart" 0:23, HIKE reunion 0:09 (calendar).
7. **Her old shoes are on her feet and visible in frame 1; our shoe is on feet, unnamed, in the first 15 % of the ad.** [J] HIKE parking lot (white sneakers 0:00, new shoes 0:45 = 8 %), HIKE "fell apart" (0:00, 1:05 = 14 %), Healthy Feet scam (shoe in frame 1).

Scene changes
8. **Every cut is a hard cut: zero mixed frames.** Check: run the dissolve test; a 3D cartoon ad must show ≥ 85 % clean cuts and no ghost frame on any sheet. [M] All nine competitors 85–97 %; ours 6–23 %. ⚠
9. **A stylised transition is allowed only on a jump in time, and only one kind per ad:** white flash, a black-and-white or grey grade for the flashback, a rewind effect, or a chapter card. [J] HIKE reunion (flash ×4), HIKE "fell apart" (B&W), Thesis (rewind ×1), HIKE history (chapter cards).
10. **Cut inside the phrase.** On at least 6 of 10 sampled cuts the caption is the same on both sides. Shot anchors go on the noun or verb the new picture shows, not on the first word of a sentence. [M on sampled strips] HIKE parking lot 6/9, HIKE "fell apart" 8/9, HIKE reunion 9/9, Harvest Fusion 7/8; ours 4/10.
11. **Every cut changes the shot by a clear step:** another size (wide ↔ close-up ↔ insert) or another subject. No cut between two parts of the same clip at the same framing. [J] HIKE parking lot 0:39–0:55 and 0:45–0:48, Thesis 1:48–2:40, HIKE "fell apart" 2:26–2:47.
12. **Every scene that carries a story beat has coverage: a master (wide or two-shot), each face, and 2–3 inserts; the master may return.** A beat told in one shot longer than 4 s fails. [J/M] HIKE parking lot 0:39–0:55 (14 shots), Thesis bar scene, Orthora couch scene (11 s, 8 set-ups). > 4 s shots: HIKE dramas 2–3 %, ours 23–34 %. ⚠
13. **When the line names an object or a body part, cut to an insert of it for 0.7–1.5 s in the light of the scene.** A list gets one insert per item. [J] HIKE parking lot 0:08–0:10 and 0:45–0:48, Harvest Fusion 0:37–0:53, Healthy Feet NYE (finger on the part named). ⚠
14. **No character jumps position without a camera change.** Across a cut inside a scene each person stays on their side; across a location change the heroine stays in the same third and keeps her direction of travel. [J] HIKE parking lot 0:00–0:05, HIKE "fell apart" 0:00–0:05, Rife 0:41.87 and 1:51.5.
15. **Colour carries state and is held.** One "before" outfit and one "after" outfit for the heroine; the mentor in the ad's one saturated colour; flashbacks in one grade. [J] HIKE parking lot (beige / cream and jeans / orange mentor), HIKE "fell apart" (beige / olive / B&W), HIKE reunion (purple), Harvest Fusion (cold / warm).
16. **Mechanism and metaphor shots live in one separate look that is entered once and held for at least 4 shots.** No single dark x-ray frame between two daylight shots. [J] HIKE parking lot 3:55–4:11, Orthora 2:15–2:31 (four glowing-bone shots in a row), Elias pimple explainer (one cross-section set).
17. **The product is the same object in every shot.** Check every product shot against the reference photo on one contact sheet; a feature overlay (arch, layers) is drawn on that shoe, not on a new design. [J] HIKE parking lot 4:15–4:50, HIKE talking shoe 0:28–0:40, Healthy Feet scam 0:26–0:37.
18. **The camera is locked off on at least 4 shots in 10; push-ins on no more than 3 in 10,** kept for faces on the lines that hurt and for reveals. [M] HIKE parking lot 46 % static / 24 % push; HIKE "fell apart" 57 % / 15 %; HIKE reunion 44 % / 26 %; Thesis 83 % / 11 %. Harvest Fusion (36 % / 48 %) is the exception.
19. **Pace for a voiced story: median 1.4–1.9 s, 15–30 % of shots under 1 s (inserts and reactions), under 5 % over 4 s. For a song: median 2.4–3.5 s.** [M] HIKE parking lot 1.63 s, HIKE "fell apart" 1.47 s, Orthora 1.1 s, Healthy Feet NYE 1.82 s; song-type: HIKE reunion 3.43 s, Harvest Fusion 2.40 s. ⚠
20. **No whoosh or hit on ordinary cuts; the music level moves with the story** (down for the low point and for the product explanation, up for the payoff and the close): the quietest 10 s at most half the loudest. [M loudness; J on cause] HIKE reunion 0.05–0.20, HIKE "fell apart" 0.07–0.20, HIKE parking lot 0.09–0.18, Thesis 0.06–0.15.
21. **Captions: one line of 1–4 words (two short lines for a song), box height about 4–5 % of the frame, at 62–70 % of the height; the caption changes on the word, never on the cut.** [J, sizes read off the sheets] HIKE parking lot and "fell apart", Harvest Fusion, Orthora, Healthy Feet scam.
22. **The offer arrives over the last story shot** (logo or badge fades in, holds across the cut to the pack shot). [J] HIKE parking lot 8:56, HIKE history 5:03, HIKE talking shoe 1:20.
23. **No character shot crops the head unless it is a deliberate insert of feet or hands of ≤ 1.5 s.** [J] HIKE parking lot 0:45–0:48 and 5:00–5:20, HIKE "fell apart" 3:47.

## How to build these in our pipeline

- **Engine:** `engine4.py` line 41 `DISSOLVE = 4` applies to every cut. Cartoon EDLs need 0 (a per-EDL switch), plus one `flash` option for time jumps. Not changed in this study (no video project was edited).
- **Scene list:** write scenes as coverage sets, not as one clip per line. Per story beat: one master keyframe; then the close-ups and inserts are generated with the master keyframe as a reference ("same room, same light, same outfits; the camera is now close on her face / on her left shoe"). Mark in the scene list which side each character stands on and keep it for the whole scene.
- **Motion prompts:** default "locked-off camera, no camera movement; she does X". "Slow push-in" only where rule 18 allows it. Drop the engine's 1.0 → 1.035 zoom on shots that already move.
- **Shot list:** anchors on the word the picture shows; two or three anchors per sentence; inside a coverage set anchors may sit 0.7–1.2 s apart.
- **Captions:** cue by phrase from the word timings, independent of shot boundaries; one line.
- **Hook:** three keyframes in three places for the first three clauses, the same pair in each, sides fixed; frame 1 passes the one-second mute test.
- **Music:** ask for a bed with a low section and a lift, and ride the level in the mix at the low point, the product explanation and the payoff.
- **Checks before delivery:** the dissolve test, the caption-across-cut count on 10 strips, the product contact sheet, the camera split, shot-length percentiles.

## Conflicts with rules we already have

Both sides are kept; the user decides.
1. **4-frame dissolve** (`house_style.md` "The cut lands in the pause before the word, with a 4-frame dissolve"; `SKILL.md` "Scene changes are never abrupt… 4-frame dissolve"; from the 2026-11-28 note on COM458, a live-action ad: "The scenes are changing too abruptly") against rule 8 (hard cuts). In cartoon ads the dissolve is the visible defect; the winners avoid abruptness with continuity (rules 11, 14, 15), not with a blend.
2. **Minimum shot 1.2–1.6 s** (`house_style.md` "drop any shot that can't hold ~1.5 s"; `animation_kie.md` v2 step 6 "anchors ≥ 1.6 s apart"; ledger "≥ 1.2 s minimum") against rules 13 and 19 (inserts of 0.7–1.2 s inside a covered scene; 23–33 % of HIKE's shots are under 1 s).
3. **"Cut in the breath before the word"** (`SKILL.md`, `house_style.md`) against rule 10 (cut inside the phrase, on the word the picture shows).
4. **"No recognisable shot twice in one ad"** (`house_style.md`) against rule 12 (the master shot returns inside a scene: HIKE parking lot 0:27 / 0:39 / 0:54; Thesis 1:51 / 2:09 / 2:29).
5. **"One 8 s clip per entry, staged as two beats… two ~3–4 s shots"** and "scenes every 3–4 s" (`animation_kie.md` v2 step 3, `hook_learnings.md`) against rules 12 and 19 (coverage sets, median 1.4–1.9 s).
6. **Hook = "wide shot of persona + place, then the two-shot of the sting line"** (`animation_kie.md` v2 step 3; `hook_learnings.md` rule 1, from our live-action hooks) against rule 1 (frame 1 is the conflict; a wide of persona and place only passes if the problem is readable in it).
7. **Small hook label for 0–3 s** (`animation_kie.md`, user rule 2026-11-30: "Hook text small, gone by 0:03") against rule 5 (no label on a story cartoon). Rule 5 is stricter, not opposite: the user rule caps the label, it does not require one.
8. **Budget:** coverage means more keyframes and more short clips per ad than the 28–31 of v2. Inserts without faces fit the 20-credit model and stills, so it should stay inside the 2,000-credit ceiling, but it is unlikely to fit under 1,000. Not tested.
