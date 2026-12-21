# What makes a strong ad: our winners and the briefs' references (2026-12-21)

The user's request (2026-12-21): "Please learn and analyze our winning ads and reference videos from Atria to understand what makes an ad a strong ad. Active, running longer than 14 days, video format, launched within the last 2 months. This means its. A strong ad. Study it" and "The editing quality should follow reference video and our top spending creatives."

Per-ad notes: `2026-12-21/ads_notes.md`. Data (every shot with its words, faces and caption bands; pacing; transcripts): `2026-12-21/data/`. Tools: `2026-12-21/tools/` (`measure.py`, `asr.py`; also `ads/video/scripts/pacing.py` and `analyze_video.py`). Videos and sheets stay out of git (scratchpad).

## 1. How the winners were found
Atria, account WearOrtho (a829d015648d481fb70eb471556cdb77). "WearOrtho V2" (762c1ba5c0514dbe8a073b1445c0cbb9) had no ads with delivery between 2026-10-21 and 2026-12-20.

Atria does not give a launch date, and its `status` says ACTIVE for ads whose ad set or campaign no longer delivers. So:
- **Active now** = video ad with spend in the last 7 days (2026-12-13 to 12-19, top 100 ads by spend read, down to $25).
- **Launched within two months** = no spend in the top 50 of 2026-08-01..10-20 (cut-off $417).
- **Running more than 14 days** = spend in 2026-12-01..12-07 or earlier (so first delivery on or before 12-07). A 2026-10-21..11-15 list narrowed the launch weeks.
- Rules applied per creative (the COM code), since the same video often runs as two or three ads (prospecting copy, relaunch, RTG copy).

| Creative | Style | Ad ids (main first) | Spend since 10-21 (creative) | ROAS (main ad) | Hook rate | Days running | Last 7 days |
|---|---|---|---|---|---|---|---|
| COM320_HO1 (avatar) | mini-VSL | 120250381572280335, 120250994205500335, RTG 120250864462530335 | ~$22.9k | 1.53 | 55.6 % | ~60 (from ~10-21) | $793 |
| COM284_HO1 | survey hook + podiatrist mini-VSL | 120250163666800335, 120251263565210335, RTG 120250864470980335 | ~$23.3k | 1.69 | 60.5 % | ~62-68 (from ~10-14..10-20, *a few days outside the line, kept as the account's top new creative*) | $2,972 |
| COM336 | voice-over b-roll, no presenter | 120250726031840335, 120251212947210335, RTG 120250864477360335 | ~$13.3k | 1.30 | 55.8 % | ~36-41 (from ~11-10..11-15) | $1,584 |
| COM423_HO1 | mini-VSL, presenter keyed all ad | 120251085545870335, 120250939259470335 | ~$5.8k | 1.63 | 56.7 % | ~25-35 | $1,044 |
| COM376_HO1 | scorecard mini-VSL | 120250726102770335, RTG 120250864481680335 | ~$2.4k | 1.37 | 43.6 % | ~36-41 | $122 (RTG only) |
| COM454_HO3 | yapper open into b-roll list | 120251068265900335 | $1.65k | 1.84 | 37.8 % | 14-20 (first spend 12-01..12-07) | $518 |

Not counted (they fail one test): OCTWK4_VID4 Park Day (NH3 120250597112270335, $19.2k, no delivery 12-13..12-19), COM374 ($10.5k), COM408 ($4.3k), OCTWK3 TravelRetiree ($4.0k), COM316 Spanish ($2.9k), COM338 and COM296 dramas, COM337, COM406: all stopped delivering. Kyro369v2, COM225, COM55, 807_Aubrey, Kyro390v1, JULYWK3 still lead spend but launched months ago. Q- and R-series ads launched 12-08 or later (under 14 days), e.g. COM472, COM494, COM483, LF35VC Shark Tank, COM450, COM504.

**Reading the winners:** every one is a voice-led long-form ad (88-234 s) built on fast, literal, real b-roll. Five of six have a doctor or podiatrist presenter; three of the four biggest open on a keyed presenter over moving b-roll. No drama, cartoon or UGC testimonial ad launched in these two months is still running at scale in our account; those styles are studied from references (section 4 and the 2026-12-19 drama study).

## 2. The numbers side by side

| | COM320 | COM284 | COM336 | COM423 | COM376 | COM454 |
|---|---|---|---|---|---|---|
| Length | 234 s | 162 s | 141 s | 170 s | 134 s | 88 s |
| Shots (pacing.py) | 146 | 91 | 89 | 97 | 88 | 44 |
| Median shot | 1.45 s | 1.67 s | 1.57 s | 1.67 s | 1.40 s | 1.20 s (after a 16.5 s opener) |
| Shots under 1 s | 32 % | 22 % | 19 % | 19 % | 27 % | 30 % |
| Soft transitions (flash, blur) | 3 % | 4 % | 6 % | 7 % | 7 % | 2 % |
| Cuts in the first 10 s / first cut | 7 / 1.4 s | 6 / 2.2 s | 2 / 2.4 s | 2 / 2.8 s | 5 / 0.8 s | 0 / 16.5 s |
| Presenter full frame (share of runtime) | 9 % | 22 % | 3 % | 3 % (keyed 95 %) | 5 % | 19 % |
| Speech rate: whole / hook | 181 / 171 wpm | 187 / 172 | 212 / 202 | 185 / 170 | 207 / 227 | 192 / 161 |
| Caption line height at 1080 | 59 px | 53 px | 55 px | 68 px | 57 px | 55 px |
| Caption y median (p10-p90) | 1406 (567-1461) | 1300 (1140-1397) | 1250 (645-1346) | 1472 (1420-1524) | 1286 (466-1374) | 1372 (601-1464) |
| Caption system | black on white box | white caps, outline | white, outline | white, outline, on presenter | black on white box | black on white box |
| Brand first named | 149 s (64 %) | 113 s (70 %) | 92 s (65 %) | 107 s (63 %) | 86 s (64 %) | 23 s (26 %) |
| Music bed in pauses (inferred) | 3 dB under VO | 6 dB | 1 dB | 8.5 dB | 5 dB | no pauses |
| Loudness | -14.1 LUFS | -14.1 | -14.5 | -14.3 | -14.2 | -14.2 |
| 15 s / 3 s retention | 49.8 % | 45.7 % | 33.1 % | 36.1 % | 33.2 % | 32.5 % |
| Avg play | 29 s | 27 s | 19 s | 25 s | 13 s | 9 s |
| CPM | $103 | $84 | $142 | $111 | $55 | $114 |

## 3. What makes our strong ads strong (with evidence)
1. **The hook picture moves; the presenter is small or absent.** The three best hook rates (COM284 60.5 %, COM423 56.7 %, COM320 55.6 %) open on moving, persona-literal footage (plus-size women walking at Disney, senior women on cobblestones, the Disney gate) with the presenter keyed small in a bottom corner or not at all, and change the picture by 1.4-2.8 s. The one ad with a static 16.5-s opener (COM454_HO3: page recording + headline box + keyed presenter) has a 37.8 % hook rate and a 9-s average play.
2. **Name the audience and the setting in the first line, in a box or as the caption.** "We asked 500 plus-sized women who've been to Disney…", "If you're traveling to Disney…", "Testing expensive travel shoes on cobblestones…". Headline boxes are white or black with caps, the persona word in red (COM284, COM376), and stay through the presenter hook.
3. **The presenter carries the turns, the b-roll carries the words.** The body is 78-97 % b-roll by time (full-frame presenter 3-22 %). The presenter comes back full frame on the turns (COM284: holding the Hokas at 33 s; COM320 at 16 s "So we tested"; COM376 "I know that'll upset people" at 3 s).
4. **An expert kept on screen beats no expert, and a calmer read beats a fast one.** Same script, same footage: COM423 (presenter keyed bottom-centre all ad, 185 wpm, hook 170) made 1.63 ROAS at $111 CPM with 25-s average play; COM336 (no presenter, 212 wpm, hook 202) made 1.30 at $142 with 19 s.
5. **Fast, literal cuts at 1.4-1.7 s median, with bursts.** Medians 1.40-1.67 s; 19-32 % of shots under 1 s, all in spoken lists (parks, cities, rival brands, symptoms: one shot per noun, 0.4-1.0 s). Hard cuts 93-98 %; the few soft transitions are warm light flashes or zoom blurs into a section (the reveal, "first", a numbered reason) and the blurred freeze under the offer sticker.
6. **Show the rival by name, sharp, with its price.** Every winner names Hoka / Brooks / On / New Balance / Nike and shows the real shoe with a readable logo; the price sits in the caption ("$140"). Marks on the footage (red arrows on the rolling ankle, green arrows under the foot, red X, X-ray foot overlays, 3D knee glow) explain the mechanism without cards.
7. **One caption system from start to offer, small and low, moved up for low subjects.** Two systems win: black bold sentence case on white rounded boxes (COM320, COM376, COM454) and white bold outlined text without a box (COM284 caps, COM336, COM423). 2-5 words, measured 53-68 px a line at 1080 (smaller than our 83-px floor; the floor stays, precedence 2). Median y 65-77 %; COM320 and COM376 move the caption to the upper third (y ~470-570) on feet and shoe shots, the others keep it low and frame around it; COM284 sometimes lets it touch the walking subject (our rule is stricter and stays).
8. **The brand comes late, the shoe earlier.** Five of six name ComfortWear at 63-70 % of the runtime (86-149 s), after the rival teardown; COM423 shows our shoe unnamed at 0:57. Only the HSA/FSA ad names it early (26 %). This conflicts with the strategist's reveal-by-~1:15 rule for iterations (house_style.md, Shots, repeats and reveal); open question for the user (section 7).
9. **The offer is one sticker and one end card.** Offer at 82-92 % of the runtime, guarantee line right after it, sticker over a blurred freeze, end card 4-9 s (COM284 has none). Our winners still carry the old 40 % and Black Friday bars (known offer-audit issue): the format wins, not the old offer.
10. **Voice: one narrator, conversational, under a music bed.** 181-192 wpm overall for the efficient ones, hooks 161-172 wpm (our ≤ 180 rule holds; the two fast reads, COM336 202 and COM376 227 in the hook, are the two weakest of the set on retention). A bed runs under the whole VO, 1-8.5 dB under speech in the pauses (inferred, louder than our -13/-17 dB house setting). All masters sit at -14.1 to -14.5 LUFS.

## 4. The briefs' references (last 4 weeks)
46 board cards since 2026-11-23 were read (brief pages). Most briefs are iterations of our own ads (the parent is the reference) or have no reference link; the Claude projects already have `reference/REF_breakdown.md` (COM507-510, COM514, COM527, COM552, COM500, COM555, COM556, COM562, COM569, COM578 and others). Five BioRoot drama references for COM604-608 are StefanBrain swipes (drama-ads; 2026-12-19 study covers the format). COM497, COM566, COM465, COM570 and COM495 keep their reference as a page comment or attachment with no link: not opened. Four Atria references were new and were studied at full depth:

| Reference | Briefs | Style | Shots / median | Captions | Voice | Notes |
|---|---|---|---|---|---|---|
| m2624817497955086 Nurse Babes, 78 days | COM489, COM503, COM504 | yapper (AI UGC, one take) | 4 scenes, median 7.5 s (jump cuts), longest 80 s | only one hook bubble; none in the body | 257 wpm | floor, three pairs, a dog; no b-roll, no cards |
| m1475092781177313 Oobend, Kyoto | COM512 | illustrated ELI5 storybook | 51 scenes, 3.3 s; a new drawn element every ~0.7 s | black on white box, 49 px, low | 190 wpm, **no music** | "Step 1/2/3" title pages |
| m3755512411268117 ComfoFeet, stairs | COM475 | retro TV cartoon | 93 shots, 1.57 s, white flashes | bold caps, teal key word, 73 px, centred | 209 wpm | uses trademarked cartoon characters: do not copy that |
| m1789141772364566 Koprez stick figures, rank 1 of 1,401 | COM466 | pencil stick-figure explainer (the brief says "UGC talking head": brief and reference disagree) | 45 scenes, 2.8 s; drawings build in long holds (18 s, 27 s) | bold caps, one red/orange/blue word, 50 px | 174 wpm | product at 55 %, mechanism drawn large |

## 5. Recipes per style (what changed in house_style.md)
The numbers below are now in `house_style.md` → "Precedence and format recipes"; each cites the ad and metric.
- **Mini-VSL:** median 1.4-1.7 s, 19-32 % under 1 s only in lists, first cut by 2.8 s, b-roll 78-97 % of the time, presenter keyed small at the open or for the whole ad and full frame on the turns, hook 160-175 wpm and body 180-190, one caption system 2-5 words in the low band moving up on low subjects, rival named and shown sharp with price, marks instead of cards, brand at 60-70 % unless the brief/strategist says otherwise, one sticker + end card.
- **Voice-over b-roll (no presenter):** same cutting; propose the keyed-presenter version as its own test (COM423 vs COM336).
- **Survey hook:** headline box with the persona in red + keyed podiatrist + persona footage at the place, picture changes at ~2 s (COM284).
- **Scorecard:** numbered reasons as typed-on labels with a flash into each, presenter on the verdicts (COM376); scores built in our engine, never generated.
- **Yapper:** one take, one set, 4-15 jump cuts in 2 min, no captions in the body if the reference has none, the product on the floor in front of the creator (Nurse Babes).
- **Illustrated explainer (ELI5 / stick figure):** scenes 2.8-3.3 s with a new drawn element every 0.7-1.5 s, step title pages, small low captions or bold caps with one coloured word, calm 174-190 wpm read; music only if the reference has it (Oobend has none). Cartoon render rules stay in cartoon-ads.

## 6. What changed in the skills (this commit)
- `house_style.md` → Precedence and format recipes: recipes rewritten with the numbers above (ad id + metric per line); new recipes for voice-over b-roll, survey hook and illustrated explainer.
- `editing_library.md`: a 2026-12-21 entry (the six winners and four references, with build notes).
- `performance_learnings.md`: a winners-study block and two durable patterns (keyed expert + calmer read; moving persona hook).
- `references/stefanbrain_director.md` (new) and a pointer in `SKILL.md` (Other task types).

## 7. Open questions for the user
1. **Brand reveal timing.** Five of our six running winners name ComfortWear at 63-70 % of the runtime; the strategist sent COM569 and COM500 back for late reveals (rule: by ~1:15 for long iterations). Keep the strategist's rule, or follow the winners (shoe shown early unnamed, brand after the teardown)?
2. **Music level.** Winners keep the bed 1-8.5 dB under the voice in pauses (inferred, nobody listened); our house setting is -13 to -17 dB. Raise ours on mini-VSLs?
3. **Captions.** Winners run 53-68 px; the floor is 83 px (your notes on COM511/COM514). The floor stays unless you say otherwise.
4. **COM466:** the brief says "UGC talking head + demos" but its reference is a stick-figure explainer. Which one?

## 8. What could not be done
- Nobody listened: voice human-ness and music are inferred from level, pitch-free measures and timing. Transcripts are local Whisper small.en (no Atria transcript credits spent).
- Exact launch dates are inferred from spend windows (section 1), so "days running" is a range.
- Caption height is the measured line band (white text touching a dark outline or box edge), about the font size, not the cap height.
- Reference videos kept in Notion comments or attachments (COM497, COM566, COM465, COM570, COM495) were not opened.

Atria calls used: 19 (ad lists 7, metric catalogue 1, ad detail 7 including one rate-limited call that was retried, inspo ads 4); no paid generation, no transcripts bought.
