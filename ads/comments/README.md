# Meta ad comment pull (Atria)

Scripts used to pull and code the comments on Comfort Wear's 2026 ads (launched in 2026, $5k+ spend).
The comment data itself is customer content and stays out of this public repo; it lives in the
Comfort Wear Google Drive ("Ad comments – coded").

Needs `ATRIA_API_KEY` in the environment. Every Atria call costs 1 credit.

1. `list_ads.py`: lists every ad, quarter by quarter, for both WearOrtho accounts. Saves each quarter
   as it goes (`quarters/`), so a crash costs one quarter, and stops at Meta's 37-month limit (error 50001).
   Merge the result into `ads.json` and select the ads to pull (e.g. `sel.json`, a list of ad IDs).
2. `pull.py sel.json [max_credits]`: pulls Facebook and Instagram comments for each ad. Resumable (`state.json`).
   Ads that share a post are pulled once: comment IDs are hashed per ad, so threads are matched on
   `created_at` plus the first 80 characters of text.
3. `clean.py`: drops page replies, name-only tags and duplicates, then writes `comments_clean.csv`.
4. Each comment is coded (stage, persona, conditions, objection, competitor, desire) into `coded*.jsonl`.
5. `aggregate.py`: joins the coding onto the clean rows (`comments_coded.csv`) and writes the totals (`digest.json`).

Note: Atria returns only visible comments, about a quarter of the count Facebook reports. The rest are most likely hidden by moderators.
