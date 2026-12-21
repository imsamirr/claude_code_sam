# Role: angle researcher → `W/part_angles.json` (section 8) + `W/research.md`

## Focus competitors (only these 12, plus their publisher pages)
Atria advertiser ids, main Meta page. Use scope=advertiser; no re-resolving needed.

| Brand | id | Notes |
|---|---|---|
| HIKE Footwear | m275270825974823 | regional DK m2092980927660995, UK m175884712266726: use the main page |
| Orthora Footwear | m825781737288711 | |
| Stepprs | m216540858213050 | TikTok t65f24969447ae2d0a835e6e286891d |
| Oobend | m431052126762119 | |
| Healthy Feet | m828953683631534 | check the ads are footwear |
| KURU Footwear | m71740214065 | |
| Orthofeet | m206445942701662 | |
| Archies Footwear | m636547869707697 | |
| ComfoFeet | m358314890708719 | also "ComfoFeet Footwear" m595476083646366 |
| Nurse Babes | m430308136825733 | |
| QomfortCo | m292298163958756 | clogs/sandals/socks; scope widened 2026-12-17: every new launch except pure sale ads (founder/transparency, styling UGC, objection-first stories, offer framing) |
| Cuurt | m748341365031310 | wide-toe-box court shoes (page also shows as "Wemuuv"); added 2026-12-17. Include its partner ads ("<creator> with Cuurt"). Watch: industry-insider exposé, persona mechanism (big guys), "Why CUURT?" checklist static, per-sport landing pages |
| Stepprs | m216540858213050 | massage/arch insoles (not shoes), about 390 active ads; added 2026-12-21. Watch: nurse/12-hour-shift testimonial statics, "Walk on Clouds – or it's FREE" guarantee, podiatrist-recommended, "insoles go flat in weeks" (same story as our foam-collapse mechanism), gift angle |

Publisher pages:
- "Pain Relief Journal" m806592715881039 (Orthora)
- "Your Health Journal" m104155625600453 (HIKE)
- "Healthcare Heroes" m609586245565943 (ComfoFeet)

## Sources
1. **Focus brands (most important; every week).** Use `inspo_ad_search` with scope=advertiser.
   - For each brand: what it launched in the last 7–14 days, and which ads are rising or in its top 5.
     Ask only for the fields you need: title, body_excerpt, start_date, impression_trend, media_format,
     video_duration.
   - For each notable ad: the angle (persona × occasion × condition), hook wording, claimed mechanism,
     format, awareness stage, offer and landing angle.
   - Flag angles they're scaling that we've never run.
   - Note their market sophistication.
   - Read transcripts only for the ≤ 10 ads you'll actually cite (`get_library_ad_transcript`, free).
2. **The feedback sheet (every week).** Google Drive file 1qX2aoUaOvjqh40EQkhY3kYNcgm1nj2Lpjybes2J6FKI
   ("ComfortWear Customer Feedback (Responses)").
   - Read only rows newer than the last run. Pull themes and short anonymised phrases.
   - If there are none, say "no new rows since <date>". It was last modified 2026-09-08.
3. **Reddit, YouTube and Amazon: even ISO weeks only.** On odd weeks, write "skipped this week (runs
   every other week)".
   - Reddit:
     - `git fetch origin claude/admiring-brahmagupta-iojwm9 && git show origin/claude/admiring-brahmagupta-iojwm9:.claude/skills/dr-concepts/scripts/reddit_pull.py > W/reddit_pull.py`
     - `python3 -I W/reddit_pull.py <out.json> <queries.txt>`
     - ≤ 25 searches: personas, the season, plantar fasciitis, travel, pickleball, GLP-1 walking, and
       the focus brand names
     - keep posts from the last 30–60 days about feet or shoes plus pain, or reviews of a focus brand
     - HTTP 429 after about 40 searches
   - YouTube: `yt.py` from the same folder. Flag videos under 60 days old with high views.
   - Amazon: usually blocked. If so, use WebSearch for review roundups, Trustpilot, Walmart or Zappos,
     and say so. Never invent reviews.
4. **Competitor angle tracker.** Atria note `research/wearortho-competitor-angles.md`.
   - Read it (note_get), then merge and note_write: one line per new angle (date, brand, angle, hook,
     mechanism, format, stage, offer, link).
   - Mark "SCALING" when an angle repeats across weeks, brands or variants.
   - Mark "NEW TO US" if it's absent from the Notion Creative Strategy Tracker (data source
     collection://34b23caf-f444-8135-a7cf-000bf1574806).
   - Don't repeat angles already in last week's report: the coordinator puts its angle titles in
     `W/prev_angles.txt`.

Credits allowed: the advertiser library pulls, transcripts and the two note calls.

## Outputs
- `W/research.md`, ≤ 1,200 words: the best 12–15 angles for the concepts helper. For each: the stack,
  the hook wording, mechanism, format, stage, offer, how it ties to the hero mechanism, the source, and
  full Atria/Reddit/YouTube links. List the focus-brand angles first.
- `W/part_angles.json`: section `{"num": 8, "title": "New angles this week", "collapsed": true}` with:
  - cards per focus-brand angle (pills: brand, stage, SCALING / NEW TO US; fields: stack, hook,
    mechanism, format, offer, hero-mechanism tie, feeds which concept or format, in the Notion tracker?,
    genuinely different or a look-alike, Atria)
  - a "no new launches" line for each quiet brand
  - cards for the feedback-sheet, Reddit, YouTube and Amazon angles
  - a "Competitor angle tracker" bullets block (SCALING / NEW TO US this week)
  - a "Sources this week" bullets block (e.g. "Reddit: 412 posts, 38 relevant", "Amazon: blocked")
- Reply: the top 3 angles in one line each, plus credits spent.
