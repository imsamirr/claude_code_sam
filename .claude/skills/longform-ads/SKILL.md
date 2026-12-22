---
name: longform-ads
description: Long-form static Meta ads for any brand. Each ad is one realistic phone-photo image plus a 5–14k character first-person story in the primary text. Covers onboarding a new brand, research (the brand's own top prospecting ads in Atria with transcripts, same-category competitors' long-form, the library's newest long-form, customer feedback, Reddit), an ideas table, writing (hook and open loops first, the winning angle's DNA, dated offers), 4 story images per concept with Kie.ai, Notion cards and a weekly schedule. Use for "long form copy", "long-form statics", "advertorial primary text", "turn our winners into long copy", "set up long-form for <brand>", "this week's long-form batch", or any long-copy request for a brand under ads/brands/.
---

# Long-form statics

A long-form static is **one image plus a long story in the primary text**. The story is a first-person narrator who hits rock bottom, meets a messenger, learns why the usual fix fails, finds the product through a person or a checklist, and pays off every loss set up earlier. The opening matters most.

All brand facts live in `ads/brands/<brand>/brand.json`. Nothing brand-specific is hard-coded here.

**Scripts:** in this repo, use `ads/atria_pull.py`, `ads/longform_images.py` and `ads/copy_length.py` (length and texture check, no dependencies). Portable copies are in `scripts/` for use in another repo: put them in `<repo>/ads/` with the `ads/brands/<brand>/` layout. They need `requests`, `python-dotenv` and `pillow`, plus `ATRIA_API_KEY` and `KIE_AI`.

**References** (read when the step says to):
- `references/direct_response.md`: **read first for every concept.** Awareness and sophistication, the one belief, problem and solution mechanisms, the 6 lead types, proof stacking, objections, the offer value equation, DR tags, and the **copy scorecard** (ship at 16/20 or above).
- `references/playbook.md`: the craft, from about 95 winning long-form ads, a swipe file and the weekly market studies. Structure with % positions, 35 hook formulas, open-loop patterns, mechanism and bridge patterns, length norms, and what separates long runners from short-lived ads.
- `references/brand_config.md`: the `brand.json` fields this skill reads, and how to fill them for a new brand.
- `references/copy_template.md`: the exact file layout for one concept, including the fidelity table.
- `references/research_sources.md`: exact Atria, Drive and Reddit calls, filters and fallbacks.
- `references/image_prompts.md`: the image style, prompt recipe, overlay use, and the failure list for QA.
- `references/scroll_videos.md`: the **scrolling long-form video** format (a background loop, the story scrolling bottom to top, a voice-over and music) built with `ads/scroll_video.py` and Kie.ai Veo and Suno. Use it for "text scrolling video", "long form copy in a video", "make videos of our top video ads".

## 0. Non-negotiables

These are the lessons learned while building this program. Each one came from a correction.

1. **The angle comes from the brand's own winners, ranked by data.** Never pick an angle from a keyword the user mentions. Find where that keyword sits in the ranked winners, then use its winning **format**. Building on the weak cuts of a theme, or dropping the format (for example a competitor-teardown test), is the most common failure.
2. **Prospecting ads only.** Retargeting ROAS reflects a warm audience, not the angle. Group hook variants into script families: videos by transcript, statics by headline plus copy. Never group by shared primary text alone, because many different videos share one caption.
3. **Look at lifetime winners too.** A 90-day window can hide the brand's biggest historical angle (in Comfort Wear's case, Europe travel at about $370k lifetime). Read `research/data/video_transcripts.md` or pull lifetime winners.
4. **Knowing what other brands run is the most important input (user, 2026-12-15).** Study same-category competitors' long-form every run (`competitors_longform`) **and, just as much, the whole health & wellness market**: supplements (joint, nerve/neuropathy, sleep, gut, menopause, metabolism, brain), pain-relief and mobility devices, hearing and vision, skincare and anti-aging, and other 50+ wellness products. Do not limit research to footwear: at least half of every market study's ads come from outside our niche, because the long-copy formats that win there (lay or witness narrators, insider confessions, diaries, scroll videos) reach footwear weeks later. Track the brands worth following in `research/learning/brand_watchlist.md` and re-check them every week, plus the new long-form launched in the library. Borrow formats, never their lines or story details. A competitor ad launched days ago is a format test, not a proven winner: **its first-week impression rank is not evidence** (market study 2026-11-23: 7 of the previous week's rank-1 launches were dead within 10 days, among them EverWell 22.8k at 3 days, PhotoStick at 5 and Koprez at 10). Count a market ad as evidence only after 14+ days, or when the same advertiser's earlier ads ran 60+ days in that format. **Read Atria's `last_seen_date`, not `status`** (it leaves `status=active` on ads it no longer sees), and **judge the body, not the ad id**: at least 8 "dead" ids in the 11-30 re-check had the same body alive at #1–2 on a sibling id (e.g. Jessica Bennett m4558126647808484 → twin #1/333; Nerve Support → relaunch #1/168).
5. **The hook and the opening open loops get the most effort.** Write the first 10 lines last, after the story works. Give 3 alternate hooks.
6. **The story is new; the DNA is kept.** Every enemy and its failure mode, the mechanism, the features mapped to each failure, the price inversion and the outcome lines carry over in the winners' own wording. Vary the narrator, age, job, setting, season, family situation, hook type and image scenes across a batch.
7. **Real offers, no placeholders.** Use `brand.json → offers` for the launch date, name the end date, and add ready-to-paste swaps for every later sale. Follow each offer's combination rules (for example "never combine 60% with gifts"). If a detail is missing, write the line without it and ask. Never put a bracketed placeholder in deliverables.
8. **Claims come from `confirmed_claims` only.** No doctor or specialist personas unless the brand's `confirmed_claims` allows them (Comfort Wear: doctor and podiatrist narrators, "doctor-recommended" and "podiatrist-recommended" are allowed since 2026-11-18 because the brand is endorsed by doctors), no cure or treatment claims, no unconfirmed counts or star ratings. Don't promise a feature customers complain about (check the feedback research). Never imply the reader's religion, health condition or other personal attribute (Meta's personal-attributes policy). Tell it as the narrator's story.
9. **Images must look like real phone photos, bright and daylit** (user feedback 2026-12-14: long-copy native ads use bright, flat, everyday snapshots, mean luma 100–200; ours at 31–89 were "way too dark"; see `references/image_prompts.md`, bright native look). This applies to static images and scroll-video backgrounds alike. Each one shows a different story moment. No logos (product, competitor or car), no characters, no fake app interfaces, and season and clothing must match the story. Look at every image and re-render the failures.
10. **Show the user the copy.** When they ask, paste the full primary text in chat. Every file and card includes the full text.
12. **StefanBrain writes every word of copy (user rule 2026-11-18: "whenever copy needs to be written, it ALWAYS goes through StefanBrain").** Long-form primary text, headlines, CTAs, alternate hooks, offer swaps and scroll-video scripts come from StefanBrain (§2.3). Claude researches, plans, briefs, grades, lays out and QAs; it never writes or rewrites the copy itself (send it back instead).
11. **A proven body is an asset: re-hook it before replacing it** (market study 2026-11-16). Once an LF concept has spend and ROAS above the bar, its next iterations should include the **same body with only lines 1–2 changed** (3 new hook types), and a **music-only scroll-video re-cut of the full body** (Mode B in `references/scroll_videos.md`). The evidence is the market's long runners: Jessica Whitney's body ran 132–140 days with 3 openers; Volosso's ER-nurse body ran 284–306 days with 3+ openers, and its RV body was relaunched after 294 days; Naturva's 17k static ran 197 days and its video re-cut 188 days; Estella's re-cut is #1 of 551 at 106 days (still #1 at 113 days on 2026-11-23). If a concept with a proven back half dies fast, keep the back half and rewrite only the trigger and the front 30% (PhotoStick m1521996796617216 → m1127648890268432, 2026-11-23). **More levers with long-run proof (market study 2026-11-30):**
   - a same-day length grid of one body (Healyn: 15k, 25k and 28.5k × 3 openers, every cell 68–71 days)
   - a new video skin over the same caption (Kathy Miller: a 22.6k body, 59 days as a static, then 50+ days as a typewriter scroll; Luhxe: a 21.0k static ran 98 days and the same story as a video ran 119 days, market study 2026-12-14)
   - porting the skeleton to a new life situation (SmoothSpine's 232–254-day body moved to a new condition)
   - **porting it to several new worlds at once** (market study 2026-12-21): HIKE's lay-insider florist body reached 37 days, rank 4 of 936. Within 48 hours HIKE launched the same skeleton as a Disney cast member, a salon owner and a flight attendant (3–4 ids each) and put it on a third page. When an LF body clears the bar, brief 3 worlds of it for the same launch day.
   - for video, a 3D Pixar-style film with voice-over and burned captions over the story is the drama skin with footwear proof (HIKE m2635021410284670: 54 days, #1 of 936; two more films launched 12-17/19). The silent drama (3 days) and the vintage cartoon (9 days) died.
   - relaunching a stalled body on a new ad id before calling the concept dead

## 1. Onboard a new brand (once)

1. **Create the brand folder** by copying `ads/brands/_template/` to `ads/brands/<brand>/`. Fill `brand.json` (product, price, audience, personas, `prompt_rules`, `claims_to_avoid`, `confirmed_claims`, `offers`) and its `longform_program` block, following `references/brand_config.md`. Ask the user for anything you can't find:
   - the Atria ad account name
   - the confirmed guarantee, customer count and other claims
   - the sale calendar with exact wording and combination rules
   - the Notion board
   - the feedback sheet
   - direct competitors
   - schedule, batch size and split
2. **Check access:**
   - `ATRIA_API_KEY`, and that the `atria_pull.py` account resolves
   - the Atria MCP (`list_ad_accounts`, `search_library_ads`)
   - `KIE_AI` (`GET https://api.kie.ai/api/v1/chat/credit`)
   - Notion (fetch the board's data source)
   - Drive (`search_files` for the feedback sheet)

   Report anything missing.
3. **Baseline research,** following `references/research_sources.md`:
   - `python ads/atria_pull.py longform --brand <brand> --transcribe`, plus lifetime top videos
   - saved long-form ads (scope=saved, image, min_body_length 2000)
   - competitors' long-form
   - feedback sheet mining with a subagent
   - Reddit with a subagent

   Write:
   - `research/longform_angles.md`: ranked angles with spend, ROAS, CPA, and the angle DNA quoted from the transcripts
   - `research/learning/feedback_angles.md`
   - `research/learning/reddit_angles.md`
4. **First batch:** the ideas table (§2.2). Write after the user approves it or asks you to proceed.
5. **Schedule it,** if the user wants a recurring batch (§5).

## 2. A batch run (weekly or on request)

### 2.1 Research (every run)
- **Our winners:** `python ads/atria_pull.py longform --brand <brand> --transcribe`. Update `research/longform_angles.md`: the angle table, the angle DNA, angles below the bar, and claims conflicts.
- **Market long-form:**
  - new image ads with at least 2k characters of copy, launched in the last 7 days
  - new video ads of 60s+ in the category and adjacent categories (transcript: `get_library_ad_transcript` first; `transcribe_library_ad` only if missing, and only when the user has authorized credits)
  - saved ads
  - `competitors_longform`

  Log each ad's hook, first 10 lines, open-loop type and run days to `research/learning/hook_loop_bank.csv`. Re-check earlier entries at 7, 14 and 30 days; the survivors are the signal.
- **Avatar and personas (Comfort Wear, user rule 2026-11-18):** read `research/avatar_personas.md` and `research/customer_survey_digest.md` before planning; every narrator fits one of those personas and the copy respects their expectation-gap rules. Then `research/voc_synthesis.md` (Trustpilot, Facebook/Instagram ad comments, Reddit, Amazon, YouTube: objections ranked, why they buy competitors, features, benefits, persona notes; sources in `research/voc/`): put the objection each concept answers and the competitor it beats into the StefanBrain brief.
- **Customer voice:** the feedback sheet (`feedback_sheet`) and reviews. **Reddit:** `reddit.subreddits` (see the access notes).

### 2.2 Ideas table (show it to the user before writing a new batch)
Use the `longform_program.split` mix (default for a 10-concept batch: **6 iterations + 4 net-new**). One row per concept:

| ID | Type | Angle (source ads: spend · ROAS) | New story | Hook | Image scenes A/B/C/D |
|---|---|---|---|---|---|

- **Iterations:** spread them across the top angles by spend. Each one keeps its source's DNA in a different story. A competitor's proven format applied to our angle counts as an iteration.
- **Net-new:** directions never tested, checked against every LF file, `longform_angles.md` and account ad names. Each needs evidence: feedback counts, Reddit quotes or library long-runners. Score them on evidence, audience size, mechanism clarity and claims fit.
- **Variety check:** note the hook type of each concept. Don't repeat a narrator, setting or season within a batch or against earlier batches.
- **Save the table** to `research/learning/ideas_backlog.md` under the batch date, with the backlog below it. If the user swaps an idea, update the row and move the old idea to the backlog.

### 2.3 Write
**Witness format (learned from Cuurt, 2026-11-24; model `ads/brands/comfortwear/output/longform/LF15_europe_prague_step_counter.md`):** a buyer narrator watches the sufferer. It opens on a behavior mystery, uses an evidence device that becomes the results log, a free at-home test, three checks, a cheap-copy kill, a mirror line and a social-repair payoff. Use it for most iterations, keep 2–3 first-person controls per batch, and tag `narrator=witness|self`. *Evidence 2026-12-07:* Cuurt's witness and lay-narrator stories are the footwear long statics with real runs (4.3–14.8k at 36–147 days), so this format stays the default.


**StefanBrain writes it (non-negotiable 12).** For each concept in the approved ideas table, write a brief file `output/longform/stefanbrain/briefs/<date>_<IDs>.md` (1–3 concepts per brief, under 31k characters) with the FACTS StefanBrain can't see, not a framework or sample lines: the concept id, persona (from `research/avatar_personas.md` where the brand has one) and narrator details, the source winner's DNA in its own wording (enemies with prices and failure modes, mechanism, feature-to-failure map, price inversion, outcome lines, from the transcript), the format (test, graded closet, organic post…), the story setting and season, the hook type and open-loop type planned, the lead type and DR tags, the live offer with its end date plus the later sale swaps, the confirmed claims and claims to avoid, the brand-position target (50–72%), the length cell and texture targets from the Length bullet below (main 8–12k and, where it applies, the 15–20k long cut, no short cuts; about 9 words per sentence, 10–16 words per paragraph, 30–60% short paragraphs, grade 3–6, pitch about 2.5–4k), "3 alternate hooks", and for the scroll video "650–720 words following WRITER_SPEC.md: prices, discounts and the guarantee in numerals ($165, 60%, 30-day; user rule 2026-12-22), other numbers as spoken, no other symbols, paragraphs ≤35 words". Then run, in parallel for all briefs (background, ~10–25 min each):
`python ads/stefanbrain.py write --brand <brand> --session <brand>-longform-<date>-<n> --brief <brief> --kind longform --out output/longform/stefanbrain/<date>_<n>.json`
Lay each concept out per `references/copy_template.md` with StefanBrain's `primary_text`, `headline`, `cta`, `alternate_hooks` and `scroll_script` pasted verbatim (record `copy_source: stefanbrain` and the chat link). Grade with the scorecard below and check facts, offer dates and claims. Anything under 16/20, with a 0 on items 1–4, flagged by `ads/copy_length.py`, or breaking a rule goes back in the same chat: `python ads/stefanbrain.py followup --brand <brand> --chat <chat> "LF07: <score items missed / rule broken>. Rewrite and return the full JSON for LF07."` Never rewrite it yourself. Only if StefanBrain is unreachable (401/403 or 50+ min), write it yourself, mark `copy_source: claude`, say so at the TOP of the summary, and send those concepts to StefanBrain for a rewrite at the start of the next run.

The method below is how you plan the brief and grade the result (and what StefanBrain is graded against), not a script for you to write:

**Before writing each concept,** decide and record its DR tags (`references/direct_response.md` §9): awareness level, lead type, one-belief sentence, problem and solution mechanisms, messenger, proof and offer. **After writing,** grade it with the scorecard (§10). Rewrite until it scores 16/20 or above with no 0s on items 1–4, and put the score and tags in the file and on the Notion card. Rotate lead types across the batch.

Follow `references/playbook.md` and lay out each file exactly as in `references/copy_template.md`.
- **Format:** if the source winner is a test or comparison, the story *is* a test (one failed product per day, a graded closet, a bin of dead pairs). Don't let a mentor character replace the format.
- **Narrator and messenger:** the narrator comes from the winning persona. The messenger is from the narrator's world (a coworker, patient, stranger, group post) and says the mechanism close to the winners' wording.
- **Enemies:** every enemy appears with its price and failure mode, as the narrator's failed fixes.
- **The product:** brand at 50–65% through, handed over by a person or a criteria check, or held back to a late "EDIT:" in an organic-post format. Give the price and the price inversion.
- **Results:** day by day or shift by shift, with an honest week one. Pay off each loss set up earlier, then reverse the opening image.
- **Close:** the live offer with its end date, the confirmed guarantee, count and other claims, and 3 P.S. lines (a self-test, a second unit or gift, a share). Then **offer swaps** by date, **3 alternate hooks**, and the **fidelity table**.
- **Length and texture (rewritten 2026-12-20 from the length study: 251 live long-copy image ads at 14+ days, 64 at 120+; `ads/brands/comfortwear/research/learning/2026-12-20_copy_length_study.md`).** Long runners have two length peaks with a dip between: under 3k (a presell, the landing page tells the story; 40% reach 120 days) and **8–12k** (a full story; 63% reach 60 days and 31% reach 120). Ads at 12–22k survive less (14% and 11% reach 120 days) unless the extra length is real story (22k+ fiction: 25%). Longer ads get longer by **stretching the story**; the pitch (brand name to the end) levels off at about 5.5k. So every concept is briefed and graded in **cells**:
  - **main 8–12k**: the default cell for every concept.
  - **No short cuts (user, 2026-12-20: "Let's skip the short-cuts").** Don't brief or build 4–7k short cuts beside a concept. Each concept is one main cut, and a long cut only where the rule below allows it. (For reference only: the 60+-day footwear median is 5.0k, e.g. Cuurt 5.2k at 156 days, so a short cut is a lever the user can ask for later.)
  - **long 15–20k**: only for a lay or witness story with real material (Nova 15.9k at 79 days, Auniva 19.1k at #1; for a proven body, one per batch beside the current cut, as before). The extra length goes into the story, never into the pitch.
  - **Do not land on 12–15k by default.** LF41–45 all came in at 13.0–13.5k with 4.4–5.7k pitches; that is the weakest band.

  **Texture targets** (identical at every run length in the study, so they are part of the brief and the grade):
  - median **10–16 words per paragraph** (limit 8–22)
  - **30–60% of paragraphs at 12 words or fewer**
  - about **9 words per sentence** (limit 7–12)
  - **grade 3–6**
  - brand first named at **50–72%**; exceptions are anti-brand hooks ("X is a SCAM", 0%) and drama-led stories (Kaori, 35–45%)
  - **pitch (brand to end) about 2.5–4k for a main cut**, and at most about 5.5k for any cut

  The 200+-day stories are the most broken-up: Healthy Petz and both Kaori stories run 8–9 words per paragraph, about 70% short paragraphs and grade 2–3. Ours ran 21–30 words per paragraph, 12–31% short and 12–15 words per sentence.

  **Measure every concept** with `python ads/copy_length.py --brand-name "<brand as written>" --cell main|long <file or StefanBrain json>`. Put its line (chars, words, words per paragraph, short-paragraph %, words per sentence, grade, brand %, story and pitch chars) in the file and on the Notion card. Anything it flags goes back to StefanBrain in the same chat with the number and the target (e.g. "LF07 is 13.4k with 24 words per paragraph and 14.7 words per sentence; the main cell is 8–12k at about 9 words per sentence and 10–16 words per paragraph; cut the pitch to about 3.5k and break the lines"). Never trim or re-break it yourself. A P.S. stack is optional: only 31% of 120+-day ads use one.

  *Footwear history:* long footwear statics survive when the narrator is a lay person or a witness (Cuurt's Active Court page 12.6–14.8k at 36–55 days: m1037192322676083, m2579691852551144, m2096154951013839; HIKE's 15.5k florist at 23 days, rank 6 of 480, m2282934529162188). What dies is the expert lecturing in the first person with statistics (Sculptara 11–21k, nothing past 7 days).

### 2.4 Images (4 per concept)
Write specs in `<output_dir>/images/specs.json` (`<ID>_A` main, `_B`, `_C`, `_D`), one story moment each. Then:

```bash
python ads/longform_images.py --brand <brand> <IDs>
```

The script uses Kie.ai `nano-banana-pro` with an iPhone-realism prompt, renders at 3:4 and crops to a 4:5 1080×1350 JPEG. Use the spec's `overlay` for exact on-image text such as a text-message thread. Build a contact sheet, **look at every image**, and fix it against the failure list in `references/image_prompts.md`.

### 2.5 Notion
Create one card per concept in `longform_program.notion.data_source`. Use the title format and properties from the config. The body, in order:
1. type and sources, headline, CTA, landing page, live offer
2. the 4 images: upload each with `notion-create-file-upload`, POST the file, then put each `![…](file-upload://…)` on its own line with blank lines around it
3. the full primary text
4. the offer swaps
5. the alternate hooks

Existing image blocks can't be matched by `update_content`. To replace images, add a new images section above the old one and relabel the old one as superseded. Plain-text edits, like changing an offer line, match fine.

### 2.6 Deliver
Commit and push to the session branch. Reply with:
- a table: LF id, type, angle and source ad, the story in one line, the hook
- a contact sheet of the images (send it with SendUserFile)
- Notion links
- claims or offer questions
- data gaps and credits used

## 3. Updating live copy
When an offer, claim or calendar changes:
1. Update `brand.json` first.
2. Update every copy file, both the live close and the swaps.
3. Update the matching text on the Notion cards with `update_content`.
4. Confirm no placeholders remain (`grep -n "\[" <file>`).
5. Commit.

## 4. Learning loop
- **DR results:** once concepts have spend, compare results by DR tag (awareness, lead, mechanism) and record what wins for each brand in `research/longform_angles.md` under "What wins (DR tags)". The data overrides the frameworks.
- **Weekly market study (Mondays, a scheduled task):** the skill's main way of learning. Find other brands' long-form ads launched in the last 7 days in Atria, at least half of them from health & wellness outside footwear (supplements first), and re-check every brand in `research/learning/brand_watchlist.md` (static ads with 2k+ characters of copy, 60s+ story videos, and especially scrolling-text videos). Study each brand's other ads in Atria or the Meta Ad Library, and re-check older hook-bank ads at 7, 14 and 30 days. Write `research/learning/market_study_<date>.md` and add test ideas to `ideas_backlog.md`. Then **update this skill** (playbook.md, scroll_videos.md, and SKILL.md for strongly evidenced rules only), citing evidence for every change, and log it in `CHANGELOG.md`. Thursday's batch reads the newest study.
- **Ad names:** LF IDs go in ad names, so the next `longform` pull ties results back to each copy.
- **Each run:** mark backlog ideas as `written`, then add next batch's table.
- **Weekly:** fold what's working in `hook_loop_bank.csv` into `references/playbook.md`. That means hook types and open-loop types that survive, and which formats beat which in our account.

## 5. Scheduling
Use `mcp__claude-code-remote__create_trigger` with `create_new_session_on_fire: true` and a standalone prompt that includes:
- the clone and branch steps
- "follow the longform-ads skill for brand <brand>"
- reading the plan from `ideas_backlog.md`
- the research steps, batch mix, offers, images and Notion steps
- "say clearly if Notion is unavailable"

Start early enough to finish by the requested time (a 10-concept batch with 40 images takes about 2 hours), and keep the minute off :00. Connectors can't be attached from a session without them. Tell the user to add the Notion, Atria MCP and Google Drive connectors to the routine in claude.ai, and store the trigger ID in `longform_program.schedule_trigger_id`.
