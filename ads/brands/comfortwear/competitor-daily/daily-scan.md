# Daily competitor launch scan (user, 2026-12-09)

Goal: every day, find ads the competitors below **launched in the last 7–14 days that are gaining
impression momentum**. Study them, and say what concept each one launched that's **unique**. Deliver a
short Slack DM to Samir only (U04PZNV9FV0). Keep it cheap: text only, no video frames, small context.

## Brands (Atria advertiser ids, Meta pages)
| Brand | advertiser_id |
|---|---|
| HIKE Footwear | m275270825974823 (main page; ignore the DK and UK pages) |
| Oobend | m431052126762119 |
| ComfoFeet | m358314890708719 |
| QomfortCo | m292298163958756 (added 2026-12-17; skip pure sale ads) |
| Cuurt | m748341365031310 (added 2026-12-17; includes "<creator> with Cuurt" partner ads) |
| Orthora Footwear | m825781737288711 |

## Steps
1. **Already reported.** Read the Slack DM with Samir (slack_read_channel, channel_id U04PZNV9FV0,
   concise, limit 15, `oldest` = the Unix timestamp of today − 14 days). If the result is still too big,
   use slack_search_public_and_private for "Competitor launch scan" in that DM instead. Collect the Atria ad ids (`app.tryatria.com/ad/<id>`) from messages from the last 14
   days that start with "Competitor launch scan". Don't report those ads again, unless one jumped
   sharply in rank (then mark it "↑ still climbing", in one line, with no re-study).
2. **Pull.** One `inspo_ad_search` per brand (Atria MCP, load with ToolSearch):
   - scope=advertiser, advertiser_id
   - launched_after = today − 14 days, status=[active]
   - impression_trend=[rising], collapse_variants=true, order=most_impressions, page_size=15
   - fields: ad_id, title, body_excerpt, start_date, days_running, media_format, video_duration,
     impression_rank, impression_rank_momentum, impression_trend, creative_duplicates, link_url

   If a brand returns nothing rising, rerun once without impression_trend but with max_impression_rank=25.
   Report "quiet" if it's still empty.
3. **Shortlist.** Keep at most 4 new ads per brand, and at most 12 in total. Rank by momentum
   (impression_rank_momentum, a climbing impression_rank), then by more creative_duplicates (a brand
   cutting many variants = a bet it's scaling). Collapse variants of one concept into one entry and give
   the variant count.
4. **Study each shortlisted ad.**
   - Videos: `inspo_ad_transcript_get`, **one call at a time** (parallel calls hit "Too Many
     Requests"; retry a failure once). If there's no transcript, you may use
     `inspo_ad_transcript_generate` for at most 3 ads a day. Every Atria call costs about 1 credit,
     reads included.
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
5. **Our move.** For the 1–3 most interesting concepts, one line each on how ComfortWear could answer:
   the angle, our format, and which of our winners it builds on. No new copy lines (copy goes through
   StefanBrain in the weekly run).

## Slack message (Samir only, channel_id U04PZNV9FV0)
Use slack_send_message, in Slack markdown, under ~3,500 characters. Send only when there's at least one
new ad. On a fully quiet day, send one line: "Competitor launch scan – <date>: nothing new rising".

```
*Competitor launch scan – <date>* (launched <date−14>–<date>, rising)
*Most interesting:* <1–2 sentences: the standout new concept and why it matters to us>

*<Brand>* — <n> new rising
• *<concept name you give it>* (<n> variants, launched <date>, rank <x>, ↑<momentum>): <angle> · <structure> · <stage>. Hook: "<first line>". Unique: <what's new>. <https://app.tryatria.com/ad/<id>|Atria>
…
*Quiet:* <brands with nothing new>
*Our move:* • … • …
_Atria credits this scan: <n>_
```

Rules:
- Never create, pause or edit ads.
- Credits only for the searches, tagging and ≤ 3 transcriptions above. Count every Atria call; each
  costs about 1 credit.
- Don't save ads to boards.
- Never invent ad content: quote only what the transcript or copy says.
