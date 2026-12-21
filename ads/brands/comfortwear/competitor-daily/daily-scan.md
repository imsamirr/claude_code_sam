# Daily competitor launch scan (user, 2026-12-09; coverage rules updated 2026-12-21)

Goal: every day, find ads the competitors below **launched in the last 14 days**, with the ones gaining
impression momentum first. Study them, and say what concept each one launched that's **unique**. Deliver
a short Slack DM to Samir only (U04PZNV9FV0). Keep it cheap: text only, no video frames, small context.

## Brands (Atria advertiser ids, Meta pages)
| Brand | advertiser_id |
|---|---|
| HIKE Footwear | m275270825974823 (main page; ignore the DK and UK pages) |
| Oobend | m431052126762119 |
| Cuurt | m748341365031310 (added 2026-12-17; page also shows as "Wemuuv"; includes "<creator> with Cuurt" partner ads) |
| QomfortCo | m292298163958756 (added 2026-12-17; skip pure sale ads) |
| ComfoFeet | m358314890708719 |
| Orthora Footwear | m825781737288711 |
| OrthoFit Store | m109264244009092 (re-added 2026-12-21 at Samir's request; skip any ads that aren't footwear and say so) |
| Stepprs | m216540858213050 (added 2026-12-21; sells insoles, not shoes, so compare against our mechanism and claims; about 60 launches in 14 days, mostly offer recuts — one line each) |

**Every brand gets its own section in every message.** (Rule added 2026-12-21: Samir was only seeing
HIKE and Oobend.) The advertiser ids were re-verified on 2026-12-21. They're correct, so never tell
Samir to "check the ids".

## Steps
1. **Already reported.** Read the Slack DM with Samir (slack_read_channel, channel_id U04PZNV9FV0,
   concise, limit 15, `oldest` = the Unix timestamp of today − 14 days). If the result is still too big,
   use slack_search_public_and_private for "Competitor launch scan" in that DM instead. Collect the Atria
   ad ids (`app.tryatria.com/ad/<id>`) from messages from the last 14 days that start with "Competitor
   launch scan". Don't study those ads again. If one climbed sharply, list it under "↑ still climbing"
   in one line.
2. **Pull.** One `inspo_ad_search` per brand (Atria MCP, load with ToolSearch), so 8 searches a day.
   **Don't filter on impression_trend or an absolute rank.** Atria tags most new ads "stable" even
   while they climb. Big pools (Cuurt 3,000+ ads, Qomfort 4,000+, HIKE 1,600+) also never put a new ad
   in an absolute top 25. Those two filters are why Cuurt, Qomfort, ComfoFeet, Orthora and OrthoFit
   showed up as "quiet" before 2026-12-21: Cuurt alone had launched 35 creatives in 14 days.
   - scope=advertiser, advertiser_id
   - launched_after = today − 14 days, status=[active]
   - collapse_variants=true, order=most_impressions, page_size=10
   - fields: ad_id, title, body_excerpt, start_date, media_format, video_duration, impression_rank,
     impression_rank_momentum, impression_trend, creative_duplicates, link_url

   **Momentum** (from impression_rank_momentum; a negative rank_delta means the ad climbed):
   - *climbing*: rank_delta_7d ≤ −20, or percentile_change_7d ≤ −0.01, or impression_trend = rising
   - *new*: launched in the last 3 days, too early to show momentum. Report it if the concept is new.
   - everything else: *steady*

   Note each brand's number of creatives launched in the window (page.total). A brand is "quiet"
   **only** when the search returns 0 ads.
3. **Shortlist.** Keep at most 3 new ads per brand, and at most 15 in total. Every brand with launches
   gets at least 1 entry, even if it's only an offer recut (say so in one line, with no study). Rank by
   momentum (climbing first, then new concepts, then steady), then by more creative_duplicates (a brand
   cutting many variants = a bet it's scaling). Collapse variants of one concept into one entry and give
   the variant count.
4. **Study each shortlisted ad** that isn't an offer recut.
   - Videos: `inspo_ad_transcript_get`, **one call at a time** (parallel calls hit "Too Many
     Requests"; retry a failure once). Read at most 8 transcripts a day, the most interesting first. If
     there's no transcript, you may use `inspo_ad_transcript_generate` for at most 3 ads a day. Every
     Atria call costs about 1 credit, reads included.
   - `inspo_ad_tagging_get` for the hook, persona, angle and USP: one batched call if the tool
     accepts several ids. If it returns "analysis_failed", work from the copy and transcript.
   - Work out:
     - the angle: persona × occasion × condition
     - the hook: its first line, quoted
     - the mechanism claimed
     - the structure: ranking, teardown, drama → mechanism, timeline, song, skit, testimonial, founder,
       myth-bust, advertorial…
     - the visual style
     - the awareness stage
     - the offer and landing angle
   - **What's unique:** compare with (a) the brand's own older ads (is it a new concept for them, or a
     recut?) and (b) what ComfortWear runs. Our main formats are podiatrist/expert teardowns and
     comparison tests, "We asked 500…" surveys, rankings and AI-avatar presenters. Our angles are travel
     and Disney, nurse/work shifts, plus-size and 60+. Our hero mechanism: soft foam collapses by
     afternoon; our arch support holds and the rocker sole takes the pounding.
   - Say plainly when an ad is just a recut or an offer change, not a new concept.
   - Cuurt sells court shoes (pickleball, tennis). Flag when it moves into our territory: occupations
     on their feet all day (e.g. teaching pros), daily walkers, 50+, plus-size or "big guys".
5. **Our move.** For the 1–3 most interesting concepts, one line each on how ComfortWear could answer:
   the angle, our format, and which of our winners it builds on. No new copy lines (copy goes through
   StefanBrain in the weekly run).

## Slack message (Samir only, channel_id U04PZNV9FV0)
Use slack_send_message, in Slack markdown, under ~4,000 characters. Always send it. If every brand
returns 0 launches, send one line: "Competitor launch scan – <date>: no new launches". If the message
runs long, shorten the study lines, but never drop a brand's section.

```
*Competitor launch scan – <date>* (launched <date−14>–<date>)
*Most interesting:* <1–2 sentences: the standout new concept and why it matters to us>

*<Brand>* — <n> creatives launched in the window, <n> climbing
• *<concept name you give it>* (<n> variants, launched <date>, rank <x> of <pool>, ↑<rank climb over 7d>): <angle> · <structure> · <stage>. Hook: "<first line>". Unique: <what's new>. <https://app.tryatria.com/ad/<id>|Atria>
• <offer-only or recut entries: one line, no study>
…
(one section per brand, in this order: HIKE, Oobend, Cuurt, QomfortCo, Stepprs, ComfoFeet, Orthora, OrthoFit)
*↑ still climbing:* <already-reported ads that climbed sharply>
*Quiet:* <only brands with 0 launches in the window>
*Our move:* • … • …
_Atria credits this scan: <n>_
```

Rules:
- Never create, pause or edit ads.
- Credits only for the 8 searches, ≤ 8 transcript reads, tagging and ≤ 3 transcriptions above. Count
  every Atria call; each costs about 1 credit (roughly 13–21 a day).
- Don't save ads to boards.
- Never invent ad content: quote only what the transcript or copy says.
