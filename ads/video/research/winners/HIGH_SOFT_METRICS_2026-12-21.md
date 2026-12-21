# High soft metrics: COM472_h1, COM494_H3, COM483_H2 (2026-12-21)

The user (2026-12-21): "COM472_h1 / com494_H3 / COM483_H2. These creatives are performing really well and the soft metrics are very strong. 45%+ for hooks and 30%+ for hold rate. Please study these ads and update your skills."

Same method as `WINNERS_STUDY_2026-12-21.md`: videos from Atria, hook at 4 fps (0-3.5 s) plus a 2 fps sheet (0-4 s), one frame per shot over the whole ad, 1 fps sheets (scratchpad, not committed), `scripts/pacing.py`, `2026-12-21/tools/measure.py` (faces, caption bands, wpm, music bed), local Whisper small.en. Data in `2026-12-21/data/com472|com494|com483.*`. Nobody listened: voice and music are inferred.

Definitions: hook rate = 3-s plays / impressions. Hold rate = 15-s plays / 3-s plays (Atria `video_retention_15s_3s`; ThruPlays here equal 15-s plays). Quartile survival = share of the people who reached 25 % who also reached 50 % / 75 %.

## 1. The numbers
All three launched 2026-12-08 or later (R-series, first spend after 12-07) and run in TOFV1. Totals are 2026-12-01..12-20; "week 1" = 12-01..12-13, "week 2" = 12-14..12-20 (week 2 = total minus week 1).

| | COM483_H2 (RG2 120251182959580335) | COM494_H3 (RH3 120251182981740335) | COM472_h1 (RE1 120251182880920335) |
|---|---|---|---|
| Who made it | Claude (iteration of COM387 H2 for Disney) | Claude (COM320 holiday Disney) | Michael (net new, Southern narrator) |
| Spend / purchases / ROAS / CPA | $783 / 19 / **2.87** / $41 | $823 / 9 / 1.55 / $91 | $880 / 17 / 1.69 / $52 |
| CPM / CTR | $60 / 7.0 % | $85 / 7.0 % | $71 / 4.9 % |
| Hook rate (wk1 → wk2) | **58.9 %** (59.1 → 58.8) | 52.7 % (53.5 → 52.4) | 45.4 % (46.6 → 45.0) |
| Hold 15 s/3 s (wk1 → wk2) | **38.4 %** (36.4 → 39.4) | 34.2 % (33.1 → 34.6) | 30.8 % (31.7 → 30.5) |
| ThruPlays / impressions | 22.6 % | 18.0 % | 14.0 % |
| Average play | 29 s | 25 s | 12 s |
| p25 / p50 / p75 / p95 play rate | 9.2 / 7.2 / 4.1 / 1.8 % | 11.4 / 9.8 / 7.7 / 3.0 % | 10.4 / 6.0 / 3.0 / 1.3 % |
| Survival p25→p50 / p25→p75 | 78 % / 45 % | 86 % / 67 % | 58 % / 29 % |
| ROAS wk1 → wk2 | 2.86 → 2.88 | 2.01 → 1.37 | 2.13 → 1.51 |
| Length | 298 s | 195 s | 130 s |
| Shots (pacing.py) / median | 125 / **2.43 s** | 123 / 1.50 s | 80 / 1.40 s |
| Shots under 1 s | 18 % | 29 % | 25 % |
| Soft transitions | 7 % | 1 % | 5 % |
| Quarter medians (scene cut) | 2.57 / 2.75 / 2.65 / 2.97 s | 1.73 / 1.56 / 1.40 / 1.75 s | 1.37 / 1.98 / 1.50 / 1.87 s |
| First cut / cuts in first 10 s | 2.57 s / 3 | 2.7 s / 5 | 2.17 s / 7 |
| Speech rate whole / hook (first 10 s) | **164 / 141 wpm** | 169 / 185 wpm | 189 / 170 wpm |
| Presenter | podiatrist keyed big bottom-left 0-13 s over 4 shots; full frame 13 times (11 s … 291 s), holds the rival shoes and ours | AI doctor keyed small bottom-left 0-2.7 s; full frame 13 times (6 s … 176 s) with a named lower third | nurse/clinician keyed bottom-right 0-5 s; full frame 3 times (47, 71, 73 s) |
| Captions | white, no box, thin dark edge, one line ~46 px band, y ~1300 (68 %) | black on white box, ~58 px, y 1410, up to y ~660 on low subjects | black on white box, ~57 px, y 1410, up to ~630 |
| Brand first named | 175 s (59 %) | 124 s (64 %) | **45 s (34 %)** |
| Offer / guarantee | 260 s / 275 s | 170 s / 180 s | 118 s / 114 s |
| Music bed in pauses (inferred) | 13 dB under speech (project: Suno bed 15 dB under) | 13 dB under (the original's bed, Demucs stem) | 8 dB under |

Week to week the soft metrics are stable (hook ±1.5 points, hold ±3) while ROAS moved for COM494 and COM472: the soft metrics are properties of the edit; ROAS also depends on the angle, the page and the offer (COM483 sends to the Disney page and is the only one whose ROAS held).

## 2. What the first 3 s do (all three cross 45 %)
Watched at 4 fps (`out/<ad>/hook_sheet.jpg`) and 2 fps:
- **COM483_H2 (58.9 %).** Frame 1: a plus-size woman walks toward the camera on a Disney path in sun; the podiatrist is keyed big bottom-left (about 40 % of the frame height), lifts a "stop" palm at 0.5 s and keeps it up. Red caps text with a dark outline, four short lines in the top third: "plus-sized women STOP packing Hokas for Disney" (audience + verb + rival + place). At 2.6 s a hard cut to Crocs standing in a red-tinted flooded puddle (the failure image) with the doctor still keyed and his palm still up; the subtitle starts at 3 s ("Skechers or Crocs for…"). Voice: "If you're a plus-sized woman packing Hokas, Skechers, or Crocs for your Disney trip, stop. As a podiatrist…" at 141 wpm.
- **COM494_H3 (52.7 %).** Frame 1: a low-angle walking shot of white running shoes in a packed holiday Disney crowd (red bows on the lamp posts); the doctor keyed small bottom-left. The white-box label changes every ~1.4 s on the same moving shot ("Biggest holiday Disney mistake" → "Running shoes fail in 2-hour lines" → low caption "We tested what actually survives" at 2.7 s). Voice: "The biggest mistake you can make at Disney this Christmas is packing running shoes. You're not going for a jog. You're trapped in two-hour lines…" (185 wpm in the hook).
- **COM472_h1 (45.4 %).** Frame 1: a plus-size woman in a hoodie, out of breath, walks toward the camera on a suburban sidewalk; a clinician in scrubs keyed bottom-right, talking with her hands. Boxed label mid-frame, black then red: "IF YOU'RE A BIGGER WOMAN / THIS ONE'S FOR YOU". At 2.2 s a lab shot: a gloved hand with calipers on a Hoka and a Brooks ("We test real shoes"), at 3.5 s a plus-size woman holding her back at a car ("on heavy women"), 4.5 s a slim runner with a red X ("not runners").

**What earns 45 %+ (common to all three, and to COM284/COM423/COM320 in the winners study):**
1. Frame 1 is the persona in motion toward or past the camera, in the place of the angle (Disney path, holiday crowd, a sidewalk), shot on a phone. Never a page recording, a product or a static stack (COM454_HO3, 37.8 %).
2. The expert is in frame from frame 1, keyed in a bottom corner, talking and gesturing (palm up, hands moving), not a static cut-out. COM483 keeps him big (≈40 % of the height); COM494 small. The face is never covered by text.
3. The words name the audience, the rival or the mistake, and the place, inside the first sentence, on screen and in the voice, but not as the same words at the same time (COM483 text "STOP packing Hokas" vs voice "If you're a plus-sized woman packing Hokas…"). A negative instruction or a "mistake" frame ("STOP", "Biggest … mistake", "not runners").
4. The first cut lands at 2.2-2.7 s on the failure or the test (Crocs in a puddle, running shoes in a 2-hour line, calipers on a Hoka): the second shot answers "why should I care".
5. Hook text is a compact block of 2-4 short lines in the top third or mid-frame with one colour accent (red), gone or replaced by 3 s (COM494 swaps it every ~1.4 s).
6. The hook read is slow: 141-185 wpm in the first 10 s (COM483, the best, at 141). The weak hooks of the winners study read fast (COM376 227 wpm, 43.6 %).

## 3. What keeps 30 %+ holding
Ranked by hold, the three line up by calm and by presenter returns, not by cutting speed:
- **COM483 (38.4 % hold, 29 s average play, 22.6 % ThruPlay/impression):** the slowest cut of any ad studied (median 2.43 s, quarter medians 2.6-3.0 s, only 18 % under 1 s), the slowest read (164 wpm), long literal park takes (2-4 s each: cobblestones, lines, rope drop, fireworks), the podiatrist back full frame 13 times, holding each rival shoe as a cut-out with a yellow name-and-price label ("On Clouds ($150)") and later our shoe; numbered feature labels ("1. ARCH SUPPORT") at the solution; red X-ray foot overlay on "zero arch support". It names nothing until 59 %, and its teardown block (Hoka → Skechers → On, foam flattened by hand) is where viewers stay (weekly deep dive: COM483's Hoka-to-Skechers block, Durable pattern 11).
- **COM494 (34.2 %):** COM320's structure with holiday footage: 1.5 s median, 169 wpm, the doctor full frame on "So we tested" and at every turn (13 returns), rival named with price ("Next, On Cloud, $180"), the flattest drop-off of the three (86 % of the 25 % viewers reach 50 %, 67 % reach 75 %).
- **COM472 (30.8 %):** the fastest read (189 wpm) and a fast list of five rivals in 6 s (Hoka, New Balance 990, Brooks Adrenaline, Skechers, Orthofeet at 0.8-1.5 s each), then foam-fail proofs (sole ripped off, insole flattened), 3D anatomy; brand named at 45 s (34 %). The steepest drop after the middle (58 % of 25 % viewers reach 50 %, 29 % reach 75 %): viewers leave once the brand is named early in a 130-s ad.

**What keeps holding (rules):**
1. A slower read: 164-169 wpm on the two best holds here, 189 on the weakest; hooks at 141-185. Across all nine ads, every hook that held 36 %+ read at 141-172 wpm, and the best bodies ran 164-187 wpm (COM320 181 wpm held 49.8 %), so the ceiling is about 175 in the hook and 190 in the body.
2. The expert comes back full frame at each turn (13 returns in COM483 and COM494 vs 3 in COM472), holding the thing being discussed.
3. Literal, longer park and proof takes in the teardown (2-4 s), with the rival's name and price on screen and a hands-on proof of the foam failing; bursts only inside spoken lists.
4. The brand comes after the teardown (59-64 % on the two best holds), with the shoe in the presenter's hands at the reveal.
5. A quiet bed (about 13 dB under the voice) and few accents (1-7 % soft transitions).

## 4. Against the six winners and the weak hooks
| | Hook | Hold | Hook read | Median shot | First cut | Frame 1 |
|---|---|---|---|---|---|---|
| COM284_HO1 | 60.5 % | 45.7 % | 172 wpm | 1.67 s | 2.2 s | plus-size women walking at Disney + keyed podiatrist + survey box |
| COM483_H2 | 58.9 % | 38.4 % | 141 | 2.43 | 2.6 | plus-size woman walking at Disney + keyed podiatrist, palm up + red STOP text |
| COM423_HO1 | 56.7 % | 36.1 % | 170 | 1.67 | 2.8 | senior women on cobblestones + presenter keyed all ad |
| COM320_HO1 | 55.6 % | 49.8 % | 171 | 1.45 | 1.4 | Disney gate + keyed doctor |
| COM336 | 55.8 % | 33.1 % | 202 | 1.57 | 2.4 | same as COM423, no presenter |
| COM494_H3 | 52.7 % | 34.2 % | 185 | 1.50 | 2.7 | walking shoes in a holiday crowd + keyed doctor + changing label |
| COM472_h1 | 45.4 % | 30.8 % | 170 | 1.40 | 2.2 | plus-size woman walking on a sidewalk + keyed clinician + boxed label |
| COM376_HO1 | 43.6 % | 33.2 % | 227 | 1.40 | 0.8 | worn Hokas close-up + red/black headline box (no person) |
| COM454_HO3 | 37.8 % | 32.5 % | 161 | 1.20 | 16.5 | page recording + headline box + keyed nurse, static |

- Every ad at 45 %+ opens on a person (the persona) in motion with the expert keyed in a corner; the two under 45 % open on a product close-up (COM376) or a static page (COM454).
- Hold tracks the read and the presenter's returns: the ads with a hook read ≤ 172 wpm and a presenter who returns hold 36-50 %; the fast reads hold 33 % (COM336 202, COM376 227). COM494 (185) and COM472 (170 hook but 189 body) sit at 31-34 %.
- A fast cut is not what holds: COM483 (2.43 s) holds better than every 1.4-1.5 s ad of this set; COM320 (1.45 s) holds best overall. The median band for strong ads is 1.4-2.5 s; the read speed and the presenter returns separate them.

## 5. Gates and rules written into the skills (this commit)
- `SKILL.md` step 6: a hook gate with numbers (persona in motion in frame 1; expert keyed in a corner from frame 1 when the format has one; first cut at 2.0-2.8 s to the failure or test; hook text gone or swapped by 3 s; hook read ≤ 175 wpm measured on the take) and a hold gate (body read ≤ 190 wpm; presenter back full frame at each turn; brand after the teardown unless the brief places it).
- `house_style.md` → Hook text: the persona-in-motion opener and the hook-read ceiling with the evidence; Precedence and format recipes: a Disney/persona "STOP" mini-VSL line (COM483).
- `hook_learnings.md`: the three ads with what their first 3 s do.
- `performance_learnings.md`: a soft-metrics block and a durable pattern (slow read + presenter returns hold).

## 6. Not measured
- No per-second retention curve in Atria's ad detail (only 3-s, 15-s, quartiles and average play), so "where the hold peaks" is read from the quartile survival and the weekly deep dive's block retention, not a curve.
- Nobody listened; voices and music inferred.
- Atria calls for this task: 7 (1 metric lookup, 3 lifetime ad details, 3 week-1 ad details; week 2 computed by subtraction). Atria now bills 1 workspace credit per call past the plan's included MCP calls: about 7 credits.
