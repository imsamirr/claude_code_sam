# Scheduled-task prompt template

Scheduled runs check out the repo's default branch, which doesn't have these skill files. So the
prompt must be self-contained, apart from the files it `git show`s from the skill branch (the
playbook, the report template, the build script and the data schema). Fill every
`<…>` from the brand's `video_deep_dive` block and the latest report, then pass it to `create_trigger`
(or `update_trigger`).

The live ComfortWear task (`trig_01UpF6xwkG3g2yKYVtQ4LznX`) is a filled-in example. Read it with
`get_trigger`.

---

<Brand> weekly creative deep dive for the <Atria account name> Meta ad account, delivered to Slack.

## Scope and cost
- Analysis window: the **last 7 days**. Use the prior 7 days only for new-launch detection and
  week-over-week.
- No 14/30/90-day or lifetime ad-account pulls, no Triple Whale (`tw_*`) pulls, and no reading
  dashboards. The baselines below are fixed reference text.

## Report files (fetch first)
```
B=<skill branch>; S=.claude/skills/video-ad-deep-dive
git fetch origin $B
for f in references/creative-strategy-playbook.md references/report-data-schema.md assets/report-template.html scripts/build_report.py; do
  mkdir -p <scratch>/dd/$(dirname $f); git show origin/$B:$S/$f > <scratch>/dd/$f; done
```

## Data source
Use the Atria MCP tools (load them with ToolSearch). The ad account is "<Atria account name>" (Atria account id <atria_account_id>, Meta <meta_ad_account_id>, currency <currency>).<Optional: Do NOT use "<dead duplicate account>" (no spend).> Windows are UTC days; presets end yesterday.

## Which ads to analyze
1. Account summary for last_7d, plus the prior 7 days (custom window, days 8–14 back) for week-over-week (spend, ROAS, CPA).
2. Top spenders: list_ad_account_ads sorted by spend for last_7d, with metrics spend,roas,purchases,cost_per_purchase,aov,ctr_link,cpm,thumbstop_ratio,hold_rate,video_play_avg_time,frequency. Include every ad with more than $<top_spend_min> spend in the last 7 days.
3. New launches: ads launched in the last 7 days with spend over $<new_launch_min_spend> and a ROAS of <new_launch_min_roas> or higher (inclusive).
   - Identify launches by comparing last_7d against the prior 7 days (custom window, days 8–14 back). An ad is new if it had no spend, or only a trivial amount, in the prior week.
   - Also check a custom window that includes today.
   - If none qualify, say so plainly and analyze the closest near-misses, labelled as near-misses.
4. Add 1–2 comparison ads: the most efficient video ad at meaningful spend (over about $<comparison_min_spend> in the last 7 days) and any notable fader (big week-over-week ROAS drop).
5. Show week-over-week ROAS trend for winners (prior 7d vs last 7d).

## How to analyze each video
- get_ad_account_ad for creative: ad text, headline, CTA, landing URL, video URL, video_id. Also pull retention metrics: video_play_rate_p25,p50,p75,p95, hold_rate, thumbstop_ratio.
- Script word for word: try get_ad_account_video_transcript (free cache lookup) first. If it isn't cached, do NOT spend Atria credits. Instead download the mp4 and transcribe locally with faster-whisper ("small", int8, CPU; pip install faster-whisper if missing), piping audio via ffmpeg to a numpy float32 array (PyAV file opening is broken in this environment). Use language auto-detect for non-English ads.
- Frames: download each mp4 to the scratchpad. Use ffmpeg to extract the hook at 2 fps for 0–6s (with timestamp overlay) and the body at 1 frame per 4s. Tile into contact sheets and view them with Read.
- Note:
  - hook visuals and text
  - when the <expert> first appears
  - when the <product> first appears
  - b-roll types
  - <how-it-works / medical> graphics
  - pain-acting and payoff shots
  - on-screen captions
  - end card

## Creative strategy lens (apply every run)
- Read the playbook (fetched above) first. These principles shape every judgement in the report:
  creative is the targeting; there are two diversity axes (market and executional); climb the
  awareness ladder one rung at a time; new-customer efficiency beats ROAS alone; every loser is a
  wrong bet or weak execution; one variable per iteration with a named lever; scale horizontally;
  the 60–70 / 20–30 / ~10 bet mix; the opportunity map before ideas.
- Tag every analysed ad, and every ad over the new-launch minimum in the 7-day list, with:
  - awareness stage: unaware / symptom / cause / alternative / product
  - angle and sub-angle (mechanism)
  - ICP stack
  - script structure: teardown, ranking, survey, timeline, drama→mechanism, skit, song, yapper,
    testimonial
  - visual style: expert on location, creator UGC, AI animation, AI VO + b-roll, static
  - face, and language
- **Andromeda diversity.** Meta's retrieval treats ads with the same argument in the same format as
  one ad, so creative is the targeting. Report the last-7-day spend share of the top format, angle, ICP
  and awareness stage. Flag anything over ~70%, and say whether market diversity (angles,
  mechanisms, ICPs) or executional diversity (structures, styles, faces) is thin.
- **Awareness ladder.** The more aware the stage, the easier it is to win but the lower its spend
  ceiling. Small brands harvest with product-aware, alternative-aware (ranking, teardown) and timeline
  ads, then climb toward cause, symptom and unaware stages. Unaware or drama openings must hand off
  to the mechanism, then the alternatives, then us.
- **New-customer reference (fixed baseline; no Triple Whale pulls).** <Baseline from brand.json → video_deep_dive.incrementality: account NC CPA, the cheapest and most expensive concepts, angles, ICPs and structures, with the window and end date.>
  - Use it only to prioritise iterations, scaling moves and bets: favour the cheap cells, and be wary of scaling expensive ones on ROAS alone.
  - Label it "<N>-day baseline". Never present it as this week's numbers.
- **Ascension.** Note any ad that crossed $<tier1> in 7-day spend, or a concept family whose new variant joined its winners. Don't pull lifetime spend. When an ad fails, call it a wrong bet (good hook and hold but no conversions) or weak execution (weak hook or hold).
- **Iteration levers.** Label every idea with one lever:
  - A retell: new format, narrator, story or audience
  - B recut: new opening, rewritten hook (first ~25%), lead with the peak-hold section, new editor
  - C swap: recast the face, relocate, new voice, EN↔ES

  Change one variable per idea.
- **Horizontal scaling ("Battleship").** Spread a winner across execution, ICP, mechanism and market,
  one transfer at a time. One winner should become 20–30 diverse ads.
- **Timeline / goal-gradient script** for new formats. The hook is "A [persona] who [pain] tried
  [product] for 30 days. Here's what happened." Then:
  - Day 1: instant payoff plus an objection handled
  - the mechanism line
  - Day 7: a belief flip plus a failed alternative
  - Day 15: the benefit plus bonus benefits
  - Day 30: full transformation and belief reversal
  - the offer

  Brief it as 3 hooks × 1 body, with the hooks as different story frames: standard, friend
  recommends, stakes.
- Every week the only acceptable outcomes are winners or acquired intelligence.

## Report content
1. Ad table using the FULL Atria ad names (never short codes alone), with last-7-day spend, ROAS,
   week-over-week ROAS, CPA, hook and hold rates, plus awareness stage, script structure, ICP and
   the baseline new-customer cell (cheap / average / expensive).
2. What's working: patterns among winners, explained in strategy terms (the stage harvested, the
   mechanism, the pocket of users).
3. Patterns in scenes, b-roll and things said, across the frames.
4. What's missing or leaking:
   - landing page and ad-text mismatch with the video's occasion/audience
   - offer and guarantee inconsistencies
   - late product reveal versus p95 retention
   - missing proof/reviews
   - weak hooks
   - fatigue
   - each loser diagnosed as a wrong bet or weak execution
5. Diversity and coverage map:
   - last-7-day spend shares against the baseline shares, with anything over 70% flagged
   - the TOF/MOF/BOF split
   - ads that crossed an ascension tier this week
   - unlocked vs not-yet-unlocked structures (DTC-wide → category → at most 5 direct-competitor
     formats)
   - the next awareness rung to climb
6. Prioritized iteration ideas. Each names:
   - the exact full Atria ad name and concept code it builds on
   - the lever (A/B/C)
   - the one variable changed
   - the hypothesis and kill signal
7. Horizontal scaling grid for the top 1–2 winners: 6–10 named ads to make across execution, ICP,
   mechanism and market.
8. Next week's bet mix:
   - a table by angle/market, ICP, format and awareness stage
   - about 60–70% iterations, 20–30% horizontal or new-market, ~10% swings
   - each bet's parent, hypothesis and kill signal, and what we learn if it loses
9. "What changed vs last week": new winners, faded winners, leaks fixed or still open, and how last
   week's bets did.

## Baseline
Before writing the report, find the previous weekly report in the Slack DM with <first recipient name> (<first recipient id>): the most recent message starting with "<Brand> weekly creative deep dive". If it links an artifact, read that page with the Artifact tool (action "read") and parse the JSON inside `<script id="report-data">`. Otherwise it's an older threaded report; read its thread. Use it as the baseline for section 9.

If there is no previous report, use this baseline (<date>):
<3–6 bullets: winners with full ad names, top spender + ROAS, winning pattern, main leaks>

## Delivery (artifact + short Slack DM)
1. Write the report as JSON per `<scratch>/dd/references/report-data-schema.md`, using its section order and block types. All substance goes in the page: every table row, idea, bet and full Atria link.
2. Build the page: `python3 -I <scratch>/dd/scripts/build_report.py <scratch>/dd/assets/report-template.html <scratch>/report.json <scratch>/<brand>-deep-dive-<YYYY-MM-DD>.html`. Fix any data problems it reports and rebuild.
3. Publish it with the Artifact tool, as a new artifact each week:
   - file_path = the built page
   - icon "chart"
   - description "<Brand> creative deep dive, week ending <date>"

   Keep the URL.
4. Send one Slack message, with no thread, to each recipient: <each recipient: name (ID)>, using slack_send_message with channel_id = the recipient ID, in Slack markdown. It starts with "<Brand> weekly creative deep dive – week ending <date>", then:
   - 5–8 summary bullets
   - "Full report: <artifact URL>"
   - the Atria credits line
5. If publishing fails, say so at the top of the message and fall back to posting the sections as threaded replies (each ≤ ~5,000 characters).
- Do not send to anyone else.
- Do not create, pause or edit any ads, and do not spend Atria credits.
