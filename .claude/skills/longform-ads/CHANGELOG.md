# longform-ads skill changelog

## 2026-12-22: prices and discounts in numerals
User: "when mentioned price or discount, rather than writing out the full price number or discount amount, put 60%, 30-days, etc." Scroll-video scripts (`scroll_videos.md`, `SKILL.md` §2.3 brief line, both brands' `WRITER_SPEC.md`) now write prices, discounts, the guarantee, the customer count and offer dates as numerals with $ and %; other numbers stay spoken. ElevenLabs reads the numerals aloud correctly. Older scripts are converted mechanically with `ads/brands/comfortwear/output/scroll_videos/scripts/numerals.py`.

## 2026-12-20 (later): no short cuts
User: "Let's skip the short-cuts." `SKILL.md` §2.3 and playbook §9: the 4–7k short cut is no longer briefed or built beside a concept. Each concept is a main 8–12k cut, plus a 15–20k long cut only for a real lay or witness story. `copy_length.py` keeps the `short` cell for measuring only.

## 2026-12-20: copy length and texture study; 10-story breakdown (user: "understand the length of the copy as well")
Evidence:
- `ads/brands/comfortwear/research/learning/2026-12-20_copy_length_study.md`, with data in `2026-12-20_copy_length_sample.csv`: 431 live long-copy image ads across 38 wellness, footwear and dental queries; 251 at 14+ days, 64 at 120+.
- `2026-12-20_longform_breakdown_10_stories.md`: 10 stories from BioRoot Labs, Kaori, Nova, MendMD, Healthy Petz, Auniva and Aurlux, with their images.

Changes:
- `SKILL.md` §2.3 Length: rewritten.
  - Cells are main 8–12k (default), short 4–7k beside it, and long 15–20k only for a real lay or witness story. Don't default into 12–15k: survival to 120 days drops from 31% at 8–12k to 14% at 12–16k and 11% at 16–22k.
  - New texture targets: 10–16 words per paragraph, 30–60% short paragraphs, about 9 words per sentence, grade 3–6, brand at 50–72%, a 2.5–4k pitch on a main cut.
  - Every concept is measured with the new `ads/copy_length.py`. Anything flagged goes back to StefanBrain with the numbers.
  - The brief carries the cell and the targets. The P.S. is optional.
- New script `ads/copy_length.py` (also in `scripts/`): it measures the length, texture, brand position and story/pitch split of a copy file or a StefanBrain JSON, and flags anything outside the targets. Checked against LF41–45, which came in at 13.0–13.5k with 21–30 words per paragraph and 12–15 words per sentence, so all were flagged.
- `references/playbook.md`:
  - §9 adds the 2026-12-20 length study (survival by band, story vs pitch, texture, P.S. use, footwear 5.0k median at 60+ days).
  - §10.27 adds the 10-story patterns: the checklist messenger outside the medical system, the failed cheap version, one skeleton across pages, drama first, the anti-brand hook, and the hook that points at the image.
- `references/image_prompts.md`: new "Image roles" section, a table of 10 roles with evidence and Comfort Wear versions, plus a `"role"` field in specs.
- `references/direct_response.md`: the readability line and scorecard item 10 now use the measured texture ranges.
- `references/copy_template.md`: the fidelity check pastes the `copy_length.py` line.
- Applies to every brand that uses this skill, including DentalPULSE: its Thursday routine reads this branch, and its "8–13k" line was updated to point to the cells.

## 2026-12-14: bright native images (user feedback)
Evidence: `ads/brands/comfortwear/research/2026-12-14_native_background_study.md` and its contact sheet: 24 top-impression Atria image ads with 700+ and 3,000+ character copy (TrendTrack wasn't connected). Their images sit at mean luma 100–200; our LF35V–LF40V backgrounds were 31–89, which Samir called "way too dark".
- `references/image_prompts.md`: new section, "Bright native look": the evidence, 5 rules (bright by default, luma QA ≥95 with a 110–200 target, text readable without darkening, a person in the scene, how to refresh the research in TrendTrack or Atria), and 4 new failure rows (too dark, feed-screenshot UI, shop signs, finger over the lens or awkward point of view).
- `scripts/longform_images.py` and `ads/longform_images.py`: the STYLE now asks for bright, evenly exposed daylight, one subject large in the frame, never a social-post screenshot, no shop signs; each saved image prints its luma and flags anything under 95.
- `scripts/scroll_video.py` and `ads/scroll_video.py`: the IMG_STYLE is the bright native snapshot style (replacing "low-key, moody… lower half darker"); render brightness went from -0.06 to 0; each background prints its luma and flags anything under 95.
- `references/scroll_videos.md`: retired the mid-to-dark background and "darker lower half" rules.
- `SKILL.md` non-negotiable 9: images are bright and daylit, for statics and scroll backgrounds.

## 2026-11-12
- Scroll videos: HQ still-image mode is the default (1080x1920, 50 fps, 1 px/frame, light background blur, CRF 27). Notion gets 30 s full-quality hook previews; the user uploads full files to the Drive folder. Reason: the user rejected the 720p/19MB renders as poor quality.
- Added the weekly Monday market study plus skill-update loop (scheduled task trig_011ZJquwEETg3Es2LQseZ9jj).
- **Merged the ComfortWear and DentalPULSE copies of this skill into one** (branch claude/awesome-ride-mnjwdt, merged from claude/blissful-ptolemy-3oupr1). Both brands' scheduled tasks and the Monday market study now use this one skill.
  - From DentalPULSE: product reference photos for images (`"ref"`), per-concept `specs_*.json`, parallel image renders with retries, `"audio": "music"` specs, and an auto-generated Suno music bed when `--music` is omitted.
  - From ComfortWear: HQ still-image scroll videos (now also used for `"audio": "music"` and `background_image` prompt specs), Veo QA checks, and the Notion hook-preview delivery.
- Delivery: full scroll videos now go as download cards in the Claude chat (the user's choice). Notion cards carry the 30 s hook preview plus a note pointing to the chat; no Drive step.
- ElevenLabs voice-over (env ElevenLabKey) for 1–2 concepts per run, hard-capped at 5,000 credits per run in scroll_video.py (Turbo v2.5, about 2,000 credits per video). Everything else stays music-only.
- Full scroll videos now upload to Google Drive with `ads/drive_upload.py` (Drive API with the user's OAuth app; env GDRIVE_*), and each Notion card gets a per-video Drive download link. Chat download cards are the fallback.
- Merged the DentalPULSE chat's parallel scroll-video work into the shared branch: 60 fps whole-pixel render, ease-in, ElevenLabs sections with a 5k cap and ledger, and the Drive uploader with --folder-id/--names/--replace. Added ComfortWear compatibility (background_image_prompt, voiceover, el_voice, --no-voice, --folder <id>, path::name) and fixed the default Rachel voice ID.
- Added references/direct_response.md: awareness and sophistication, one belief, mechanisms, 6 lead types, proof, objections, offer value equation, DR tags, and the copy scorecard (ship at 16/20 or above). SKILL.md now requires DR tags and a scorecard grade for every concept, plus a results loop by DR tag.

## 2026-11-16: first weekly market study
Evidence: `ads/brands/comfortwear/research/learning/market_study_2026-11-16.md` (39 ads, 22 brands, all in `hook_loop_bank.csv`). The Meta Ad Library returned 403, so the study is Atria only.

**SKILL.md**
- New non-negotiable 11: re-hook a proven body before replacing it, and re-cut it as a music-only scroll video. Evidence: Jessica Whitney 132–140 days with 3 openers; Volosso 284–306 days with 3+ openers, and its RV body relaunched after 294 days; Naturva 197-day static and 188-day video; Estella #1 of 551 at 106 days.
- Length: allow one 18–22k long cut against a 9k cut per batch. Evidence: Julia Bennett 31.6k active at 268 days; EverWell 22.8k and PhotoStick 16.3k at rank 1.

**playbook.md**
- Hooks 15–19: sunk-cost object, insider voyeur, hard deadline + found object, professional irony, historical secret + heirloom, plus 3 video-only hook types. Added "hook iteration on a fixed body".
- Open loops 11–12: the silent-spouse loop (Volosso) and the failed-fix refrain (Sculptara 21k, rank 2).
- Results: "week one, nothing" softened for products you feel at once. Use a reframed first result instead (Orthora relaunch, rising; Koprez, rank 1).
- Bridges: feature-as-reveal (Koprez), tag read aloud (Volosso), and criteria → late EDIT (Orthora blog). The measured median brand position is 59%; footwear tends to name the brand late or never.
- Length: the "past ~18k, returns diminish" rule is softened to a warning (31.6k at 268 days, 17.1k at 197 days, 16.4k at 172 days).
- Long-runner rule 8: the problem is the anti-doctor stance, not profanity (Naturva profane static 204 days; Julia Bennett 238 days).
- New long-runner rules 11–13: winners recycle the body; footwear long-copy statics are fragile (Stepprs ≤2 days, Hike ≤38 days, Orthora none over 2k); a list of ads that died fast.
- Mechanism: the self-test is both the discovery and the CTA (use our own test, never Orthora's thumb press), and measurement and logs work as proof.

**scroll_videos.md**
- New section on how the long-running scroll videos are built. Mode B is a full-static re-cut: about 4–4.5 words a second, music only, the full story in the primary text, and a calm on-topic still. Mode A is our 700-word, 2.5 words-a-second script. The 1–3 sentence caption rule now applies to Mode A only.

**scroll_video.py** (ads/ and skill scripts/)
- New `--px-per-frame` flag. The default is 1 (Mode A); 2 gives Mode B at 120 px/s with whole-pixel steps.

## 2026-11-19 (DentalPULSE Thursday run)
- `scroll_video.py`: still background and text layer decoded once and cached with the `loop` filter (pixel-identical output, ~40× cheaper filter; renders were running at ~1 fps). New `SCROLL_X264_PRESET` env override (default medium).
- `scroll_video.py`: logs ElevenLabs `character-cost` per voice section to `<ID>/el_costs.txt`, because the key can't read `/v1/user/subscription`.

## 2026-11-23: second weekly market study
Evidence: `ads/brands/comfortwear/research/learning/market_study_2026-11-23.md` (27 new ads from 19 brands, plus a 7-day re-check of all 57 earlier rows in `hook_loop_bank.csv`). The Meta Ad Library returned 403 again, so the study is Atria only (MCP plus the Open API).

**SKILL.md**
- **Non-negotiable 4:** a market ad's first-week rank is not evidence. Count an ad as evidence only after 14+ days, or when the advertiser's earlier ads ran 60+ days in that format. Why: 7 of the 11-16 study's rank-1 launches died within 10 days (EverWell 3 days, PhotoStick 5, Koprez 10, Volosso RV relaunch 5, Whisp 6, Inflammation Fix 6, Sculptara Airbnb 3).
- **Non-negotiable 11:** if a concept with a proven back half dies fast, keep the back half and rewrite the trigger and the front 30%. Why: PhotoStick m1521996796617216 (dead at 5 days) was relaunched as m1127648890268432 with the same back half and a universal trigger.
- **§2.3 length:** the 15–20k long cut beside the current cut is now a standard test in every batch, no longer an optional one. Why: the Auniva page network's 15.4–24k bodies ran 120–145 days, and Elvera's 12.5k and 16.7k cuts of one hook each ran 145–180 days.

**playbook.md**
- **Sources:** a "how to weigh market evidence" rule (14+ days); rules that rest only on launch rank are marked *unproven*.
- **§1:** the prophesied timeline. The messenger predicts the quiet start and the guarantee reuses it (Elvera m28161283220215359, urologist m1618765572775417; launches).
- **§2:**
  - **Hook type 20, dated domestic incident / someone else's moment.** This one has long-runner proof: Auniva pages, 124–144 days; Pet Organica 24.3k, active at 107 days; with the 0-day "mother's pickles" counter-example.
  - **Types 21–24 (launches):** point-of-no-return near-miss, rule-break stress test in a static, anonymous benefactor, sale spotted in the wild.
- **§3:**
  - **Loops 14–16:** prophesied timeline, concealment → confession, public record → new record.
  - **Silent-spouse loop marked unproven:** Volosso m2196690051278068 died after 1 day.
- **§4:** on-off-on proof (Miracle Sheets m1914741186628481) and disaster confirmed after the rescue (PhotoStick).
- **§5:** 4 new bridges (second-hand expert chain, two-messenger split, a tradesman whose trade is the analogy, the villain's playbook as scorecard). Measured brand position: median 56% across 21 statics.
- **§9:** long-runner evidence for 15–24k bodies. The long cut is a standard test for proven bodies.
- **§10:**
  - **Rule 14:** a dead ad is not a dead body (PhotoStick; the Nerve Support relaunch).
  - **Rule 15:** the footwear update. Orthora's 4 blog stories are active at 12 days, its tier lists died again (7 cuts at 0–1 days), and ComfoFeet's insider ranking video has run 42+ days.
- **§11:** the Auniva pattern. One mechanism block runs across many conditions and pages, and one body ran on 2 pages for 139–144 days each.

**scroll_videos.md**
- **New 2026-11-23 section:**
  - The Mode B pace band is 2.5–4.5 words a second. Two new music-only scrolls run at 2.5–2.8 (Susan Miller m1662443618619314, rank 1/34; Ageless Beauty m1543429487624419, rank 7/310), and Estella's 4 words a second is still #1/549 at 113 days.
  - 1:1 square scroll via a center crop.
  - Mode C, "chapter one": a voice-over of the opening 20–25% with the full story in the caption (New World Publications, 5 duplicates in its top 10).
- **Older 4–4.5 words-a-second rule:** softened to match.

**Mirrored:** playbook changes into `ads/research/long-form-copy/PLAYBOOK.md`. Rebuilt `ads/research/long-form-copy/longform-ads-skill.zip`.
- Playbook: added the Cuurt November-wave case study (witness-buyer narrator, behavior-first mystery, evidence device as results log, free at-home test, 3 hand-checks, kill the cheap copy, mirror story). Backlog: 5 test ideas for Comfort Wear.
- Witness format added to SKILL.md §2.3, with LF15 (Prague step counter) as the model; the 2026-11-26 batch has been reworked to 7 witness concepts plus 3 first-person controls.

## 2026-11-30: third weekly market study
Evidence: `ads/brands/comfortwear/research/learning/market_study_2026-11-30.md`. 51 new ads from 38 pages are in `hook_loop_bank.csv`, and all 84 rows from 11-16, 11-19 and 11-23 were re-checked. The Meta Ad Library returned 403, so the study is Atria only.

**SKILL.md**
- **Non-negotiable 4:** read Atria's `last_seen_date`, not `status`, and judge the body, not the ad id. At least 8 "dead" ids had the same body alive at #1–2 on a sibling id. This also corrected several 11-26 "active" readings.
- **Non-negotiable 11:** more re-use levers with long-run proof:
  - a same-day length grid (Healyn: 15, 25 and 28.5k × 3 openers, all 68–71 days)
  - a new video skin over the same caption (Kathy Miller: a static ran 59 days, then a typewriter scroll 50+ days)
  - porting the body to a new condition (SmoothSpine, 232–254 days)
  - relaunching on a new ad id before killing a concept
- **§2.3 length:** footwear caveat. No footwear long copy over ~12k has survived past 3 weeks this month (Sculptara's 9–21k batch died in ≤7 days; Cuurt's 7.5k story at 18 days). Orthora's 1.8–7k stories are alive at 18 days. Each concept now gets a 2–5k short cut; the 15–20k cut stays a test.

**playbook.md** (mirrored into `ads/research/long-form-copy/PLAYBOOK.md`)
- **§1 prophesied timeline:** downgraded. Elvera died at 3 days and the urologist at 0. The proven form is a line-1 prediction (Nuflos, 154 days).
- **§2, hooks 25–30:**
  - 25, gender double standard (Radiancy, 246–325 days)
  - 26, quoted forum post, real and verified posts only (Radiancy, 249–261 days)
  - 27, prediction to the reader (Nuflos, 154 days)
  - 28, industry defiance (SmoothSpine, 232–254 days)
  - 29, conditional ritual callout (3 advertisers; launches)
  - 30, same-blood comparison (HIKE; launch)
  - Also: the investor anti-sell (60 days vs the founder version's 32), a "retire these" trope list, and Healyn's length grid added under hook iteration.
- **§3, open loops 18–22:** ledger with a planted clue, anomaly messenger, relapse as proof, too-late narrator + proxy, and the self-test refrain (SelenePets, 77 days).
- **§5:** 11-30 bridges: seed-the-gift purchase, witness chorus, planted object as the analogy, one analogy per failed fix, guilt-release closer, keep-your-current-treatment de-risk. Measured position is 55–71%. "Never named" is a proven pattern for article-LP funnels (109–254 days).
- **§9:** length evidence on both sides (Healyn's long cuts equal its short cut; Sculptara's long bodies lose in footwear), plus the ad-id survival bands, with the body-vs-id caveat.
- **§10:**
  - **Rule 8 sharpened:** industry defiance can last (254 days); telling people to stop care is what burns.
  - **Rule 12:** footwear's long runners are short (Stepprs 488 days, Orthora 223, BWS 220, HIKE 164), and Hike's statics ran 42–45 days.
  - **Rule 15:** Orthora's stories alive at 18 days.
  - **New rules 16–19:** judge bodies and last-seen dates; re-skin and port; footwear video says "support causes falls", so add a belief-split beat; this week's fast deaths.
- **§11:** the Niptic pattern (one block, one device per front half, plus objection cards that ran 134–153 days).
- **§13:** compliance additions (copper and grounding claims, fall statistics, "orthopedic expertise", medication percentages, fake *Shark Tank*, profession-switching persona pages).

**scroll_videos.md**
- **New 11-30 section:**
  - Four long runners: Estella 120 days; Ageless at 2.8 words/s, 112 days; Kathy Miller's typewriter scrolls, 50–51 days.
  - **Paper skins** are the fresh variant with proof.
  - Full voice-over is an exception to watch (North Ridge), not a rule change.
  - Re-skin, don't rewrite.
  - The 2–3-minute voice-over plus short-caption lane is footwear's longest-running video shape (HIKE 164 days, BWS 220).
- **Withdrawn:** the 11-23 square 1:1 tip. Its only example died at 5 days.

**scroll_video.py** (ads/ and skill scripts/)
- New `"text_color": "ink"` for paper skins: dark serif (DejaVu Serif, or env `SCROLL_SERIF_FONT`) with no outline. Checked by rendering a text layer. White and yellow are unchanged.

## 2026-12-07: fourth weekly market study
Evidence: `ads/brands/comfortwear/research/learning/market_study_2026-12-07.md`. 77 competitor ads from about 45 brands are in `hook_loop_bank.csv`, and 110 earlier rows were re-checked by id. The Meta Ad Library returned 403, so the study is Atria only.

**SKILL.md**
- **§2.3 footwear length, rewritten.** The 11-30 caveat ("no footwear long copy over ~12k has survived past 3 weeks") is withdrawn. Why: Cuurt's Active Court page holds 12.6–14.8k stories at 36–55 days (m1037192322676083, m2579691852551144, m2096154951013839) and HIKE's 15.5k story is at 23 days, rank 6 of 480 (m2282934529162188). What dies is the expert-lecture narrator (Sculptara, three waves, ≤7 days). Each concept now gets a 4–7k short cut (Cuurt 4.3k at 54 days; 5.2k at 128–147 days), and a 12–15k long cut is a normal cell for a lay or witness story.
- **§2.3 witness format:** evidence note added (Cuurt's witness and lay-narrator stories, 36–147 days).
- **References line:** the playbook now lists 35 hook formulas.

**playbook.md** (mirrored into `ads/research/long-form-copy/PLAYBOOK.md`)
- **§1:** two structure variants. Results before the mechanism (Metabolae m1757522315517439, 68 days; Koprez m2542112076283008, 24 days). A slow, pain-free opening as a test (HIKE m2282934529162188, 23 days).
- **§2, hooks 31–35:**
  - 31, one-line anti-sell (Metabolae 68 days; Koprez 24 days)
  - 32, post-purchase panic diary (Petmizer m1804981020477477, 191 days)
  - 33, dated symptom log (Cuurt m1854713415972486, 54 days)
  - 34, witnessed trial (Auniva, 13 days; unproven)
  - 35, out-of-character oath (HIKE; launch)
  - Also: number-gated advice, the foreign-practice insider, review as line 1, the caption-to-photo opener.
  - Evidence updates: hook 30 now proven (HIKE m1067875769161186, 126 days, #1 of 1,404); hook 28 crowding (5 advertisers in a week, no port past 14 days); hook 20 crowding.
  - Retire list refreshed ("What changed?", 2–3 a.m. timestamps, the recliner, the parked car, "not on Amazon", the cast analogy and more). The receipt trope is marked tired, not dead.
  - "Line 1 ≤ 15 words" softened to a default (Travel Insider, 40–58-word openers at 104–114 days).
- **§3, loops 23–25:** the log as hook and payoff (Cuurt, 54 days); the clock test (ComfoFeet m1688291755543225, 172 days); a planted maxim becomes the mechanism (Cuurt m2096154951013839, 36 days).
- **§5:** 12-07 bridges: described before named, lost and found, the offer spoken by a character (HIKE, 23 days), brand-first forms that last, a bundle justified by a cycle, the analogy from the listener's trade, a self-measured guarantee. Measured position: statics median 64%; voice-over videos 30–58%.
- **§8:** reading level note (footwear survivors at grade 2–4; Travel Insider's grade 8–10 exception at 104–114 days).
- **§9:** the footwear length line is withdrawn, with the Cuurt and HIKE evidence and Nature's Paw's 22k bodies at 170–201 days.
- **§10:**
  - **Rule 9:** continuity errors marked as hygiene, not a predictor (SmoothSpine 232 days and Metabolae 68 days both carry paste errors).
  - **Rule 12:** the scroll-text gap note updated (one 15-day ComfoFeet test).
  - **Rule 18:** "support is the cause" has 126–219-day proof; the split is by buyer, so the belief-split beat is for balance angles only.
  - **New rules 20–23:** the narrator decides whether a long footwear static lives; the short-caption voice-over video is footwear's deepest lane; lasting stories run on being counted out; this week's fast deaths.
- **§11:** the HIKE pattern (one back half, an insider world per front half, a short cut from the long one) and the Nature's Paw grid. The Niptic pattern is marked as still launch evidence (its page went dark on 11-30).
- **§13:** compliance additions (cancel-the-appointment lines, cure claims, instant comfort, size promises, stock and shipping lines, invented surveys, cross-brand lifted copy).

**scroll_videos.md**
- **New 12-07 section:**
  - Typewriter first (58 days; 19 days at #1; beat the ruled notebook on the same body). Wood chalkboard second (26 days).
  - A voiced Mode B cut is a fair test cell (Jessica Bennett body, 36 + 12 days).
  - The headline in caps as the scroll's first block (World Prepared, 14 days, #1 of 69).
  - Same-day skin and pace tests; chapter rules for very long bodies; one caption under many videos (Diana's Diaries, 140 days).
  - A build sheet for the footwear short-caption voice-over lane (HIKE 126 days, ComfoFeet 172–219 days).
- **11-16 gap note:** updated for the one ComfoFeet scroll test.

**No script changes.** The bottom fade mask seen in one scroll is not implemented.

## 2026-12-14 (weekly market study, `ads/brands/comfortwear/research/learning/market_study_2026-12-14.md`)
- **playbook.md §2 hooks:** added 36 calm exclusion ("I smiled. I understand."; Luhxe m1612958897062530, 98 days; video m969732162789051, 119 days), 37 lost role (Primal Remedies m2963808370666153, launch) and 38 professional confession (Erae m1758516102360929, #1 of 388, launch; marked expert voice, not for our narrators). Added "also seen" (hidden expert in an ordinary job, trade insider who sees residue, reunion deadline, a composite said so in line 3). Evidence updates: anti-sell is escalating to name rivals (we never do); the diary body was read (Petmizer 197 days); "In Germany" and hook 5 / "three quiet warnings" are crowded. New retire list (the Luhxe/HIKE close wording, "three quiet warnings", "In Germany", "Let me back up."). Heading now says 15–38.
- **playbook.md §3 loops:** added 26 clock ladder of the symptom (Erae, launch), 27 pass-it-on close (HIKE m1729743512047270, 17 days, rank 3 of 590), 28 relapse on the untreated spot (Petmizer m1804981020477477, 197 days; long-run proof for loop 20).
- **playbook.md §5 bridges/closes:** new 2026-12-14 table: the mirror + tally "Your move." close (source Luhxe 98–119 days; HIKE florist 30 days, rank 5 of 590; now at 3+ advertisers so keep the function, not the wording), the post-purchase "what to expect" bridge with troubleshooting and split close (Petmizer 197 days), a guarantee measured by the symptom (Orthora, launch), a re-check object at the close (Visiovance, launch). Measured brand position for 18 statics (median ~56%).
- **playbook.md §9 length:** 2026-12-14 note: HIKE's 14–16k cuts hold (30 and 17 days) while its 7.1k short cut died at 3 days; the long-run anchors are 6.9k (197 days) and 21.0k (98 days), so the engine, not the length, separates them; a one-paragraph body can run 197 days.
- **playbook.md §10 long-runners:** rule 24 (counted out and the post-purchase diary now have long-run proof; both are "what happens next" stories with lay narrators), rule 25 (the ex-Sculptara page moved to a lay nurse narrator; launch, agrees with rule 20), rule 26 (a proven close or list reaches other niches within weeks; treat wording at 3+ advertisers as spent).
- **scroll_videos.md:** new 2026-12-14 section: Kathy Miller's same-body pace test (~3.0 w/s cell alive at rank 2 of 78; ~1.2–1.3 w/s cells dead in 3–5 days), typewriter now at 3+ advertisers and paper skins fading after ~3–4 weeks per id, long caption under a silent subtitle drama (Luhxe), HIKE's 3D film #1 of 590 at 47 days, ComfoFeet's rubber-hose cartoon (launch), runtime grids on one short caption (Aerion 9 cuts, Vibit 9+ ids), and Orthora saying our mechanism on camera.
- **SKILL.md non-negotiable 11:** added Luhxe (21.0k static 98 days → same story as a video 119 days) as evidence for "a new video skin over the same caption".
- **Not changed:** no claims or offers; brand.json untouched. Softened nothing this week; the 12-07 footwear-length rewrite is confirmed by the HIKE and Cuurt re-checks.
- Mirrored into `ads/research/long-form-copy/PLAYBOOK.md`; portable zip rebuilt.

## 2026-12-15: HIKE and Cuurt image ideas
- `longform_images.py`: specs can set `"style": "archival"` for an old film-print look (HIKE's insider-world main images).
- `image_prompts.md`: new section on the image ideas behind HIKE's and Cuurt's longest-running statics (Atria pull 2026-12-15).

## 2026-12-15: market research widened to health & wellness (user request)
- User: "The most important is knowing what the other brands are doing... do not limit yourself with what brands in our niche are doing... explore other health & wellness brands like supplements... very important to keep learning this skill."
- SKILL.md non-negotiable 4: market research is now the top input; at least half of each market study's ads come from health & wellness outside footwear (supplements first); new `research/learning/brand_watchlist.md` re-checked weekly.
- SKILL.md §4 learning loop and research_sources.md: wellness query terms, watchlist fields, weekly re-check.
- Monday market-study scheduled task prompt updated to match.

## 2026-12-21 (weekly market study, `ads/brands/comfortwear/research/learning/market_study_2026-12-21.md`)
- **playbook.md §2 hooks 39–43** (header now "15–43"):
  - 39 result-first good problem (Nivara m1103696526012601, #1 of 74; launch)
  - 40 grandchild's verdict, paid off as the last line (Luvana, Elvera (original 198 d), Auniva m1635200981242245 (#1 of 237), HIKE Disney)
  - 41 physics reframe of the comfort object (Volosso m1487215600285154, #1 of 25; the advertiser's earlier bodies ran 284–306 d)
  - 42 glamorous "darling" insider memoir (Golden Years Solutions/HIKE m3964842370329432; launch)
  - 43 one step past the trend (Konjoun m4694822524129412; launch)
- **playbook.md §3 loops 29–31:**
  - 29 age ledger (Luvana m1170722532434402; launch)
  - 30 third-person projection log (Noverly m1154361207205072; gone in 3 d, so hook cell only)
  - 31 one personal loop left open on purpose (Golden Years Solutions; launch)
- **playbook.md §5:** new 2026-12-21 table:
  - narrator recognises the shoe on a stranger (HIKE Disney, on the skeleton at 37 d)
  - feature-to-symptom "If your knees…" mirror (HIKE ×4)
  - safety P.P.S. (Riverside m1434634812075192, #1 of 1,090; page bodies at 114–121 d)
  - EDIT-line brand reveal (Uvola)
  - hook-mirror last line (Elvera)
  - homework relapse test as the CTA (HIKE m2179650429354686)
  - measured brand position (median ~60%)
- **playbook.md §9:** 2026-12-21 note: footwear 12–18k statics now 7 of 15 alive (47%, up from 29%); Auniva 16.9–19.1k at 33–34 d. The length cells stand.
- **playbook.md §10:**
  - rule 28: a 30-day skeleton gets ported to new worlds in days (HIKE florist m2282934529162188 at 37 d, rank 4 of 936 → Disney, salon and flight-attendant worlds plus a third page, 12-19/20)
  - rule 29: "soft isn't safe" has a long-run advertiser outside footwear (Volosso), and Orthora says it in short copy at 22–39 d; our proof device keeps it ours
  - rule 30: every 12-14 novelty format died in 3–9 days (silent drama, rubber-hose cartoon, runtime grids, AI talking head, insider-residue, clock ladder, lost role); the founder anti-sell ended at 18 d
- **scroll_videos.md:**
  - new 2026-12-21 section: HIKE's 3D film is #1 of 936 at 54 days and HIKE launched 2 more, so it is our drama slot
  - don't test silent drama or runtime grids until one survives 14 days
  - a typewriter body lives about 2 months (Kathy Miller 65 d; Orgatics 22.7k at 48 d; new Orgatics body #1 of 460 at 2.77 w/s)
  - pace band 2.4–3.0 w/s confirmed
  - **Softened:** the 12-14 "long caption + silent drama" point is marked unproven, and the 12-14 "skins fade after 3–4 weeks" estimate is replaced with about 8 weeks for the typewriter.
- **image_prompts.md:** new section with image ideas from this week's launches (HIKE's stranger-at-a-low-point main image, after-profile photos, an empty hospital room, the candle symbol, a POV airplane seat, the line-1 trigger object, archival sepia). New rule: the image may show a stranger from the story at their low point.
- **SKILL.md non-negotiable 11:** two lines added:
  - port a proven body to several worlds on the same day (HIKE, 37 d → 4 worlds in 48 h)
  - a 3D Pixar film with VO and burned captions is the drama skin with footwear proof (HIKE m2635021410284670, 54 d, #1 of 936); the silent drama and vintage cartoon died
- **Not changed:** claims, offers and brand.json.
- Mirrored into `ads/research/long-form-copy/PLAYBOOK.md`; portable zip rebuilt.
