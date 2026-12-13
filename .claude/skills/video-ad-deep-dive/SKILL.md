---
name: video-ad-deep-dive
description: Weekly creative deep dive on any brand's Meta ad account through the Atria MCP, with creative strategy applied by default. Focuses on the last 7 days: top spenders (default over $5K in 7 days) and new launches (default over $100 spend and 1.6+ ROAS). Reads every script word for word and reviews the videos frame by frame. Reports what's working, patterns in scenes/b-roll/mentions, what's missing or leaking (landing page, ad text, offer, reveal timing, proof, hooks, fatigue), and iteration ideas named by concept code. Then the strategy layer: awareness stage per ad, Andromeda diversity and coverage gaps, new-customer efficiency against fixed baselines, wrong bet vs weak execution, iteration levers (retell, recut, swap), a horizontal-scaling grid, and next week's bet mix. Delivers the report as an Artifact page with the data (tables, spend-share charts, idea cards) plus a short Slack DM with the link, or in chat. Can set up a weekly scheduled task per brand. Use for "deep dive on <brand>'s ad account", "analyze our top ads", "what are the winners doing", "weekly creative report", "set up the Monday deep dive for <brand>", or a scheduled deep-dive run.
---

# Video ad deep dive

One brand per run. Per-brand settings live in `ads/brands/<brand>/brand.json` under `video_deep_dive`
(see §0). Read that block first. If it's missing, run §0 before anything else.

Helpers in this skill's `scripts/` folder:
- `contact_sheets.sh <video.mp4> <out_dir> [label]`: writes a hook sheet (0–6s at 2 fps, timestamped)
  and a body sheet (1 frame every 4s).
- `transcribe.py <lang|auto> <video.mp4>…`: free local transcription. Use it only when Atria has no
  cached transcript.

- `build_report.py <assets/report-template.html> <data.json> <out.html>`: builds the report page
  (§4). The data format is in `references/report-data-schema.md`.

Strategy frameworks (Andromeda diversity, the awareness matrix, incrementality, ascension rate,
iteration levers, horizontal scaling, the goal-gradient script, the weekly bet mix) are in
`references/creative-strategy-playbook.md`. Read it every run.

Put all downloads in the scratchpad, never in the repo. Scheduled runs check out the repo's default
branch, not the branch these files live on, so they `git show` the files they need from that branch.
`references/routine-prompt-template.md` says which ones.

## Creative-strategy principles (always on)

These shape every judgement in this skill, not only the strategy sections. The playbook has the detail.

1. **Creative is the targeting (Andromeda).** Meta retrieves by what an ad says and shows. Ads with the
   same argument in the same format count as one. Judge a new ad by the pocket of users it opens, not
   by whether it beats its parent.
2. **Diversity has two axes.**
   - Market: angles, mechanisms, ICPs, awareness stages. Thin market diversity caps scale.
   - Executional: structures, visual styles, faces, languages. Thin executional diversity causes
     fatigue.

   Always say which one is thin.
3. **Climb the awareness ladder one rung at a time.** Product- and alternative-aware ads (ranking,
   teardown, timeline) win fastest but have the lowest spend ceiling.
   - New angles enter product- or mechanism-aware.
   - Unaware and drama openings must hand off inside the ad: cause, then the alternatives, then us.
4. **Efficiency at acquiring new customers beats ROAS alone.** Favour concepts, ICPs and structures
   with the cheapest new-customer CPA in the brand's fixed baselines, and flag warm-harvest ads that
   look good on ROAS only.
5. **Every loser is a wrong bet or weak execution.**
   - Wrong bet: good hook and hold, no conversions. Change the angle.
   - Weak execution: weak hook or hold. Recut or recast.
6. **One variable per iteration, with a named lever:** A retell, B recut, or C swap. Lead-with-the-peak
   recuts cite the retention point.
7. **Scale horizontally.** Spread each winner across execution × ICP × mechanism × market, one
   transfer at a time, and aim for 20–30 diverse ads per winner.
8. **Weekly bet mix:** 70% iterations of winners (ads over $5K), 30% net new (new angles, ICPs, formats, swings); user rule 2026-12-13. Every bet has
   a parent, a hypothesis, a kill signal, and what we learn if it loses. The only acceptable weekly
   outcomes are winners or acquired intelligence.
9. **Opportunity map before ideas.** Go from DTC-wide structures scaling now, to the category, to at
   most 5 direct-competitor formats. Prefer a structure we haven't unlocked that fits the angle.
10. **Research and scripts.**
    - One angle per research doc, written in customers' verbatim words.
    - Timeline (goal-gradient) scripts run Day 1 → 7 → 15 → 30.
    - Brief them as 3 hooks × 1 body, and close every escape route (objection).

## Cost and scope defaults

- **Window: the last 7 days.** The prior 7 days are used only to spot new launches and for
  week-over-week trends.
- **Off by default:**
  - 14/30/90-day or lifetime ad-account pulls
  - Triple Whale (`tw_*`) pulls
  - reading dashboards

  Use the fixed baselines in `brand.json` → `video_deep_dive.incrementality` (and the playbook's
  tables) as reference, labelled "N-day baseline". Never present them as this week's numbers.
- Turn any of these on only when `brand.json` → `video_deep_dive.scope` allows it or the user asks
  in this conversation.
- Keep frame review to the ads that qualify (§1). Tag the rest from names, ad text and metrics only.
- **Scheduled runs use a coordinator plus helpers (§6).** Most of a long run's cost is the session
  re-reading its own growing context: the 12-07 run reached ~530K tokens and cost ~$62. Keep the
  coordinator small, give each heavy job to a fresh helper agent, and merge the parts into one report.

## 0. Onboarding a brand (first run, or when `video_deep_dive` is missing)

1. `list_ad_accounts` (Atria MCP). Pick the account by name and check it actually spends:
   `get_ad_account_summary` for last_14d. Some brands have a dead duplicate account (e.g. "WearOrtho V2"
   has no spend). Record the Atria `id`, the Meta `ad_account_id`, currency and timezone.
2. Ask the user, in one AskUserQuestion call or one short message, for anything not already given:
   - **Top-spender threshold.** Default: over $5,000 in the last 7 days. Scale it to the account's
     spend: about 10–15% of 7-day spend is a sensible default if the user has no number.
   - **New-launch rule.** Default: launched in the last 7 days, spend over $100, ROAS 1.6+ (inclusive).
   - **Expert or authority figure, and product name**, to track in frames (e.g. "podiatrist" and
     "ComfortWear shoe"; "dentist" and "DentalPULSE pod").
   - **Delivery**: an Artifact report page (default), plus a short Slack DM with the link, or chat only.
     For Slack, take names and resolve them with `slack_search_users`. Never guess an ID. If a name
     isn't found, say so and ask; don't substitute a lookalike. Artifacts are private to their owner,
     so tell the user to share each week's page with the other recipients, or give them access.
   - **Baselines** (optional, once): if the brand has a Triple Whale-linked dashboard or a one-off
     90-day pull is approved, record the account's new-customer CPA and its cheapest/most expensive
     concepts, angles, ICPs and structures in `video_deep_dive.incrementality`. Weekly runs then use
     these as fixed reference instead of pulling.
   - **Schedule** (optional): weekday and time, with timezone. Default Monday 7:43 AM in the account's
     timezone.
3. Save the answers in `brand.json` → `video_deep_dive` (same shape as `ads/brands/comfortwear`), then
   commit and push.

## 1. Pick the ads

Use the Atria MCP. Windows are UTC days; presets end yesterday. Ask for these metrics:
`spend,roas,purchases,cost_per_purchase,aov,ctr_link,cpm,thumbstop_ratio,hold_rate,video_play_avg_time,frequency`.

1. `get_ad_account_summary` for last_7d, plus the prior 7 days (`period=custom`, days 8–14 back) for
   week-over-week: spend, ROAS, CPA.
2. **Top spenders.** Run `list_ad_account_ads` with `sort_by=spend` for last_7d (limit 25). Keep every ad
   over the threshold.
3. **New launches.** Atria has no launch date, so infer it:
   - List last_7d by spend (offset 0, then 25, until spend falls below the minimum).
   - List the prior 7 days: `period=custom`, days 8–14 back.
   - An ad is **new** if it had no spend, or a trivial amount, in the prior week. Meta ad IDs from the
     same upload batch share a prefix, which helps date a batch.
   - Also check a custom window ending today. Recent days settle late, so an ad may only cross the bar
     once today's data is in. Report both numbers.
   - Keep new ads with spend > min and ROAS ≥ the bar (inclusive).
   - If none qualify, say so plainly, then analyze the 2–3 closest near-misses, labelled as near-misses.
4. **Comparison ads (1–2).** Add the most efficient video ad at meaningful spend (about 1.5–2% of
   7-day spend), and any sharp fader (big week-over-week ROAS drop). They sharpen the patterns.
5. **Week-over-week ROAS** for each winner: prior 7d vs last 7d.
6. Static/image ads have no frames or script. Analyze them briefly (image, headline, ad text) and note
   how retargeting statics compare.

Rate limits: `get_ad_account_ad` can return "Too Many Requests". Batch about 5 calls, and retry the
failures once.

## 2. Pull creative and scripts

For each video ad:
1. **Creative.** `get_ad_account_ad` with the same metric list plus
   `video_play_rate_p25,video_play_rate_p50,video_play_rate_p75,video_play_rate_p95`. Record:
   - ad text (`body`), `title`, CTA, `link_url`
   - video `url`, `duration`, `video_id`
2. **Script.**
   - First, `get_ad_account_video_transcript` (cache only, free).
   - If it isn't cached, **don't** call `transcribe_ad_account_video`: it spends Atria credits. The
     exception is when the user has explicitly authorized credits.
   - Otherwise, download the mp4 (`curl -sS -o <scratch>/vids/<label>.mp4 <url>`) and run
     `python3 -I scripts/transcribe.py auto <file>`.
   - Gaps in Atria transcripts are usually transcription artifacts, not cut audio. Before calling
     something an audio problem, check it by re-transcribing that span locally.
3. **Frames.** `scripts/contact_sheets.sh <mp4> <scratch>/vids <label>`, then Read both sheets.
   Body frame k is at second 4×(k−1).

## 3. Analyze

Read `references/analysis-checklist.md` and work through it for every ad. It covers:
- the hook (first 3s)
- when the expert first appears and when the product first appears, against p25/p95 retention
- teardown and mechanism structure, mentions and numbers
- b-roll types, captions, end card
- message match across video, ad text, headline, landing page and offer

Then compare winners against the weaker ads in the same set. A pattern counts only if it separates
them. Name the exception when one breaks a pattern, and say the sample is small.

**Strategy layer.** Read `references/creative-strategy-playbook.md`, then:
1. **Tag every ad** (analysed ads, plus every ad over the new-launch minimum in the 7-day list) on:
   - awareness stage: unaware / symptom / cause / alternative / product
   - angle and sub-angle (mechanism)
   - ICP stack
   - script structure (teardown/comparison test, ranking/scorecard, survey "we asked N", timeline,
     drama → mechanism, skit, song, yapper, testimonial, myth-bust)
   - visual style (expert on location, AI avatar presenter, creator UGC, AI animation, b-roll + VO,
     static)
   - face or creator
   - language

   Use the concept code to group variants. Ads you didn't frame-review are tagged from their name, ad
   text and headline; mark those tags "from name".
2. **Diversity.** Report the last-7-day spend share by format, angle, ICP and awareness stage. Compare
   it with the fixed baseline shares in the playbook §1 or `brand.json`. Flag anything over ~70%, and
   say whether market or executional diversity is the thin one.
3. **New-customer efficiency (fixed baselines; no Triple Whale pulls by default).**
   - Use the baselines in `brand.json` → `video_deep_dive.incrementality`: the account's new-customer
     CPA, and the cheapest and most expensive concepts, angles, ICPs and structures. Use them to
     prioritise:
     - iterate and scale parents in the cheap cells
     - route horizontal bets into underfunded cheap cells
     - be wary of scaling the expensive ones on ROAS alone
   - Label them "<N>-day baseline (to <date>)". Never present them as this week's numbers.
   - If ROAS is strong but the concept sits in an expensive new-customer cell, or it's clearly
     retargeting-style (offer-only, returning-customer language), call it a likely warm harvest.
   - **Only when `scope` allows it or the user asks**, pull `tw_ncpa, tw_new_customer_roas,
     tw_new_customer_orders, tw_new_customers_percent, tw_pixel_new_visitor_percent` with `spend`
     (`analytics_ad_list` or `analytics_ad_account_breakdown_get`, max 20 metric ids per call), then
     apply the playbook §3 calibration:
     - ≤ 85% of the account's NC CPA = incremental winner
     - ≥ 120% = expensive
     - in prospecting, NV% < ~85% or NC % < ~80% = warm harvest
4. **Ascension rate.** Use the baseline table in the playbook §4 or `brand.json`; don't pull lifetime
   spend weekly. In the report, note any ad that crossed a tier this week: 7-day spend over the first
   tier, or a concept family whose new variant joined its winners.
5. **Coverage gaps.** Compare the account's structures and stages with the opportunity map:
   DTC-wide formats, then category, then at most 5 direct-competitor formats scaling now. Use the
   focus competitors in `brand.json` and the saved-ads board; don't spend new credits just for this.
6. **Diagnose each loser.** Wrong bet (good hook/hold, no spend or conversions) or weak execution
   (weak hook/hold)?

## 4. Report

Sections, in this order:
1. **Ads analyzed**: a table with the **full Atria ad name** (never only a short code like "HF7"), Meta
   ad ID, why it's included, spend, ROAS, CPA, hook and hold rates, **awareness stage, script
   structure, ICP**, week-over-week ROAS, and the concept's **baseline new-customer cell** (cheap /
   average / expensive, labelled as baseline). Add NC CPA, NC % and NV % columns only on runs that
   pulled them. State plainly when thresholds were missed.
2. **What's working**: patterns among the winners, each backed by specific ads and numbers. Say
   *why* in strategy terms: the stage it harvests, the mechanism it uses, and the pocket of users it
   opens.
3. **Scenes, b-roll and mentions**:
   - opening-shot table (expert in first 3s? → ROAS)
   - recurring b-roll
   - recurring spoken and on-screen mentions
   - caption and end-card style
   - what the winners never show
4. **What's missing or leaking**:
   - landing page and ad text vs the video's occasion and audience
   - offer and guarantee consistency
   - reveal timing vs p95
   - missing proof
   - weak hooks
   - credibility slips
   - fatigue
   - for each loser: **wrong bet or weak execution**
5. **Diversity and coverage map**:
   - last-7-day spend share by format, angle, ICP and awareness stage, against the baseline shares,
     with any over ~70% flagged
   - the TOF/MOF/BOF split
   - ads that crossed an ascension tier this week
   - the **unlocked vs not-yet-unlocked** structures against the opportunity map
   - one line on where the account sits on the awareness ladder, and the next rung to climb
6. **Iteration ideas, prioritized.** Each idea gives:
   - the exact full ad name(s) and concept code it builds on (the `COM###` / `OCTWK#_VID#` /
     `Kyro###` style part of the name)
   - the **lever**: A retell (format, narrator, story, audience) / B recut (opening, hook, lead with
     the peak, new editor) / C swap (face, location, voice, EN↔ES)
   - the **one** variable that changes, and what stays fixed
   - the hypothesis and the kill signal

   Lead-with-the-peak ideas cite the retention point (p25/p50) that shows the peak.
7. **Horizontal scaling grid** for the top 1–2 winners: execution × ICP × mechanism × market cells,
   with 6–10 named ads to make. Mark which cells already exist in the account.
8. **Next week's bet mix**:
   - a table by angle/market, ICP, format and awareness stage, at 70% iterations of winners and
     30% net new (user rule, 2026-12-13)
   - each bet's parent ad, hypothesis and kill signal
   - the coverage gap it closes
   - what we'll learn even if it loses
9. **What changed vs last time** (scheduled runs): find last week's report and say what's new, what
   faded, which leaks are fixed or still open, and **how last week's bets did** (won, lost, or what
   we learned). It's the most recent Slack DM to the first recipient starting with
   `<Brand> weekly creative deep dive`; it has the artifact link. Read the page with the Artifact
   tool (`action: "read"`) and parse its `report-data` JSON. Older reports are full Slack threads;
   read those with `slack_read_thread`.

**Delivery** (default: artifact + Slack link)
1. **Write the data.** Write the report as JSON per `references/report-data-schema.md`, in its
   section order and block types. Put the substance in the page: every table row, idea, concept, bet
   and full Atria link.
2. **Build the page:**
   `python3 -I scripts/build_report.py assets/report-template.html <scratch>/report.json <scratch>/<brand>-deep-dive-<week_ending>.html`.
   Fix any reported data problems and rebuild.
3. **Publish** with the Artifact tool:
   - `file_path` = the built page (a new page each week, so past weeks stay viewable)
   - `icon: "chart"`
   - `description`: "<Brand> creative deep dive, week ending <date>"

   Keep the returned URL. If publishing fails, say so in the Slack message and fall back to the old
   threaded Slack report, so the week isn't lost.
4. **Slack:** `slack_send_message` to each recipient in `video_deep_dive.slack_recipients`, as one
   message each, with no thread. It starts with `<Brand> weekly creative deep dive – week ending <date>`,
   then:
   - 5–8 summary bullets: account numbers, winners, new launches, the biggest leak, the diversity and
     awareness headline, the bet-mix headline
   - the artifact link
   - the Atria credits line

   Send only to the configured recipients.
5. The artifact is private to the account that published it. Say so the first time, so the owner
   can share it with the other recipients.

- **Chat:** build and publish the same page and give the link, plus the summary bullets in chat.
  Offer to write briefs for the top ideas.

Never create, pause or edit ads, and never spend Atria credits without explicit approval.

## 5. Scheduling it weekly

1. Build the prompt from `references/routine-prompt-template.md`. Fill in:
   - the account IDs and thresholds from `brand.json`
   - the expert and product names
   - the recipients
   - a baseline summary of the latest report, used only when no Slack report exists yet
2. Call `create_trigger` with:
   - `create_new_session_on_fire: true`
   - `cron_expression: "CRON_TZ=<tz> <min> <hour> * * <dow>"`, staggering brands about 15 minutes apart
   - `initiation: human_request`
   - `notifications: {"push": true}`
3. If the result warns that the task stores no connectors, tell the user plainly. They must attach the
   **Atria MCP** and **Slack** connectors to the scheduled task in claude.ai, or the run can't read data
   or post. Once they've done that, confirm with `get_trigger` that `mcp_connections` lists both.
4. Record the schedule and trigger ID in `video_deep_dive.schedule`, then commit and push.
5. To change a live task's prompt later, use `update_trigger` with the full new prompt. Connectors
   survive prompt updates; check with `get_trigger`.

## 6. Running a weekly run cheaply (coordinator + helpers, one report)

One scheduled task, one artifact and one Slack DM. Inside the run:
1. **The coordinator** (the scheduled session):
   - fetches the skill files and the brand's role files (`ads/brands/<brand>/deep-dive-routine/*.md`)
   - pulls the 7-day and prior-7-day ad lists itself into `W/ads_7d.json`, and picks the ads (§1)
   - reads last week's report into `W/prev_report.json`

   It never views frames, transcripts or library ads itself.
2. **Helpers** (Agent tool, each in a fresh context), launched in parallel where they're independent:
   - video reviewers: 1–2 ads each, at most ~6 videos in total
   - the angle researcher
   - the picks/board builder

   Then the account analyst (sections 1–6 and 10) and the concepts writer. Each one reads
   `shared.md` plus its role file, writes its notes or report part to `W/`, and replies in ≤ 6 lines.
3. **The coordinator** writes `W/head.json`:
   - kpis, summary bullets (from the helpers' replies), flags, footer, `section_order`
   - then runs
     `python3 -I scripts/merge_report.py W/report.json W/head.json W/part_*.json`
   - then runs `build_report.py`, publishes, and sends the Slack DM (§4)

   A failed helper becomes a flag on the page, not a failed week.

The role files carry the brand-specific detail (competitors, claims, copy rule, baselines). The
scheduled prompt only orchestrates. ComfortWear's are in `ads/brands/comfortwear/deep-dive-routine/`.

