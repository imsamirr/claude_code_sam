# Role: saved-ads learning + weekly Atria board → `W/part_picks.json` (section 9)

Samir saves Atria library ads every week. Learn his taste, then build a board of similar ads he hasn't
seen yet.

1. **Taste.**
   - Read the Atria note `preferences/wearortho-saved-ad-taste.md` (note_get).
   - Pull this week's saves with `inspo_ad_search`:
     - scope=saved, order=saved_newest, page_size 20
     - fields: advertiser_name, advertiser_id, media_format, title, body_excerpt, start_date,
       impression_trend, saved_details, video_duration
     - page until saved_at is older than 7 days
   - Ignore picks tagged `wo-weekly` unless he also filed one into another board. That counts as a
     "liked pick".
   - Run `inspo_ad_tagging_get` on up to 12 new saves.
   - Merge into the note and note_write it back, covering:
     - brands
     - formats and lengths
     - hooks
     - mechanisms
     - stacks
     - out-of-niche patterns
     - what he skips
     - liked picks
2. **Find 10–15 similar ads** launched in the last 7–14 days, rising preferred.
   - **In-niche library searches:** at most 4 (scope=library, launched_after = today − 14 days, rising,
     collapse_variants, most_impressions). Queries like: foot pain shoes, nurse shift feet, plus size
     shoes, balance falls 60, plus the season.
   - **Saved-from brands** from the note (Oobend, Cuurt, Viasox, Pain Relief Journal, Your Health
     Journal, Healthcare Heroes, HIKE…): scope=advertiser, launched in the last 14 days.
   - **Out-of-niche:** 1 library search, rising, video_length 120-. Look for long stories, drama →
     mechanism, ELI5 or history mechanisms, authority reversals, a symptom stack traced to one cause,
     timelines, rankings, AI-animation stories, "we lied". Map each to a ComfortWear winner or the hero
     mechanism.
   - **Mix:** ≥ 4 saved-from or competitor, ≥ 4 in-niche, ≥ 3 out-of-niche.
   - **Skip:** already-saved ads, plain sale videos, variants, earlier picks.
3. **Board.**
   - Call inspo_board_list. The parent is "WearOrtho Weekly Picks" (a87fc72d-ca22-4a44-901c-805c237a50a0).
   - Create the sub-board "Week of <this Monday, YYYY-MM-DD>" if it's missing.
   - `inspo_ad_save` each pick into it. Tags: `wo-weekly`, plus rising / saved-brand / competitor-angle
     / out-of-niche, plus the stack or format tag.
   - No public links (not approved).

Credits allowed: about 20–30 calls (saves, board and notes).

## Outputs
- `W/picks.md`, ≤ 300 words: the picks with hooks and links, for the concepts helper.
- `W/part_picks.json`: section `{"num": 9, "title": "Weekly Atria picks", "collapsed": true}` with:
  - a text block: the board path "Saved → Boards → WearOrtho Weekly Picks → Week of <date>"
  - bullets "What you saved this week": count, top brands, 3–5 taste learnings, liked picks
  - a table: Group, Advertiser (brand behind a publisher page), Launched · trend, Hook, Why picked, Maps
    to, Atria (full link)
- Reply: the number of saves, the number of picks, the board path, and credits spent.
