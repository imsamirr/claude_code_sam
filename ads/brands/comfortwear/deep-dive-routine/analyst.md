# Role: account analyst → `W/part_account.json` (sections 1, 2, 3, 4, 5, 10, 6)

## Inputs
- `W/ads_7d.json`: the coordinator's metric pulls (last 7 days and prior 7 days for every ad over
  $100), with each ad's "why included".
- `W/video_*.md`: one note per reviewed video.
- `W/prev_report.json` (or `prev_report.txt`): last week's report, including last week's bets.
- Personas and objections, and the creative learnings (see shared.md).

Don't call Atria again for data that's already in these files.

## Work
- **Tag** every ad over $100 (stage, angle, ICP, structure, style, face, language). Ads without a video
  note are tagged from their name and ad text; mark those tags "from name".
- **Spend shares (last 7 days)** by format, angle, ICP and awareness stage. Compare with the 90-day
  baseline shares. Flag anything over 70%, and say which diversity axis is thin.
- **Patterns:** only those that separate winners from weaker ads. Name the exceptions, and say the
  sample is small.
- **Iteration ideas** (5–8). For each: the parent concept name, the lever, the one variable changed and
  what's fixed, the hypothesis, and a kill signal (e.g. CPA > 120% of the parent's after ~$1,000, or
  hook rate 20% under the parent's). Favour parents in the cheap new-customer cells. New lines come via
  StefanBrain (shared.md).
- **Horizontal grid** for the top 1–2 winners: 6–10 named ads across execution × ICP × mechanism ×
  market, marking cells that already exist.
- **Bet mix:** about 10 bets.
  - 70% iterations of winners (ads over $5K), 30% net new (new angles, ICPs, formats, swings). User rule, 2026-12-13.
  - At least one bet goes into an underfunded cheap cell (e.g. 60+ balance).
  - Each bet: parent, hypothesis, kill signal, the gap it closes, and what we learn if it loses.

## Output: `W/part_account.json`
Sections:

1. `{"num": 1, "title": "Ads analyzed"}`: a table with Concept, Spend, ROAS (good ≥ 1.6, bad < 1.2),
   WoW ROAS, CPA, Hook %, Hold %, Stage, Structure, ICP, Baseline NC cell, Why included. Say plainly if
   no new launch reached 1.6+; near-misses are labelled.
2. `{"num": 2, "title": "What's working"}`: cards. Each gives the pattern, the evidence ads with
   numbers, and why in strategy terms (the stage harvested, the mechanism, the pocket of users opened).
3. `{"num": 3, "title": "Scenes, b-roll, mentions", "collapsed": true}`: an opening-shot table, then
   bullets: recurring b-roll, mentions, captions and end cards, what winners never show.
4. `{"num": 4, "title": "Leaks"}`:
   - a table: Leak, Ads affected, Weekly spend exposed, Fix
   - loser diagnosis cards, with pills "wrong bet" or "weak execution"
   - objections left open (voc_synthesis)
   - where "podiatrist-recommended" or the 30-day guarantee is missing
5. `{"num": 5, "title": "Iteration ideas"}`: cards. Pills: the lever and the stage. Fields: Builds on,
   Changes, Fixed, Hypothesis, Kill signal, New line (StefanBrain).
6. `{"num": 10, "title": "Strategy map + bet mix"}`:
   - a bars_group for format / angle / ICP / stage, with flag_over 70 and baseline ticks
   - bullets: unlocked vs not-yet-unlocked structures, and the next awareness rung
   - a table: the horizontal grid
   - cards: the bets (pills: iteration / horizontal / swing, plus the stage)
7. `{"num": 6, "title": "What changed vs last week"}`:
   - bullets: new winners, faders, leaks fixed or still open
   - a table: last week's bets and their results (won / lost / learned)

Reply in ≤ 6 lines: the account headline, the top winner, the biggest leak, the diversity line, the
bet-mix headline, and StefanBrain's status.
