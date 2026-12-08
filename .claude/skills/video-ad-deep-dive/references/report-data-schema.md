# Weekly report artifact: data format

The weekly report is a single HTML page published with the Artifact tool. You write the data as JSON;
`scripts/build_report.py` puts it into `assets/report-template.html`, which renders it. Don't hand-edit the
HTML.

```bash
python3 -I scripts/build_report.py assets/report-template.html <scratch>/report.json <scratch>/<brand>-deep-dive-<week_ending>.html
```

The script refuses bad data (missing keys, unequal table rows, non-numeric bars). Fix the JSON and rerun it.

## Top level

```json
{
  "brand": "WearOrtho",
  "week_ending": "2026-12-13",
  "page_title": "WearOrtho Deep Dive Dec 13",
  "title": "WearOrtho weekly creative deep dive – week ending 2026-12-13",
  "period": "Dec 7–13, 2026 (last 7 days) vs Nov 30–Dec 6",
  "currency": "CAD",
  "generated": "2026-12-14",
  "flags": ["Run-level warnings, e.g. **StefanBrain unreachable**: hook lines are placeholders"],
  "kpis": [
    {"label": "Spend 7d", "value": "$44,040", "delta": "−13% vs prior 7d", "tone": "bad"},
    {"label": "ROAS 7d", "value": "1.54", "delta": "1.63 prior", "tone": "bad"}
  ],
  "summary": ["5–9 finding-first bullets: the headline of each section, with numbers"],
  "sections": [ { "...": "see below" } ],
  "footer": "Atria credits charged this run: ~40. Sources: Atria ad account (last 7d), 90-day Bet Board baseline (fixed)."
}
```

- `page_title` is 2–4 words. It's the browser-tab and gallery name.
- `tone` is `good`, `bad` or omitted. It colours only the delta line.
- In any text string, `**bold**` renders bold, and `https://…` URLs become links. Atria ad links
  are shortened to `atria/<id>`. No other markup is supported, and HTML is shown as plain text.

## Sections

```json
{"id": "ads", "num": 1, "title": "Ads analyzed", "lead": "One-line takeaway for the section.",
 "collapsed": false, "blocks": [ ... ]}
```

Use this section order (it mirrors the old Slack thread):
summary → 9 Weekly Atria picks → 1 Ads analyzed → 2 What's working → 3 Scenes, b-roll, mentions →
4 Leaks → 5 Iteration ideas → 10 Strategy map + bet mix → 6 What changed → 8 New angles →
7 New concepts. Set `"collapsed": true` on the long ones (3, 8, 7, 9) so the page opens scannable.

## Block types

Each block has an optional `title`.

**text**: `{"type": "text", "text": "Paragraph.\n\nSecond paragraph."}`

**bullets**: `{"type": "bullets", "items": ["…", "…"]}`

**table**: sortable when the header is clicked. Each `columns` entry is a string or `{"label", "num": true}`
(right-aligned, sorted as numbers). A cell is a string, `{"text": "1.54", "tone": "bad"}`, or a list of pills.

```json
{"type": "table", "columns": ["Concept", {"label": "Spend", "num": true}, {"label": "ROAS", "num": true},
  {"label": "WoW", "num": true}, "Stage", "Structure", "ICP", "Why included"],
 "rows": [["COM454_HO3 — HSA/FSA deadline", "$480", {"text": "2.40", "tone": "good"},
   {"text": "new", "tone": "good"}, "product", "offer/deadline", "General 45+", "New launch 1.6+"]]}
```

**bars**: spend-share chart, one bar per item. `value` is a number. `flag_over` paints bars above that value
red (the ~70% concentration flag). An item's `baseline` draws a grey tick and a "was X%" note.

```json
{"type": "bars", "title": "Format share of 7-day spend", "caption": "AI avatar is now nearly half of spend",
 "flag_over": 70, "baseline_label": "90-day baseline",
 "items": [{"label": "AI avatar", "value": 47, "baseline": 34}, {"label": "B-roll + VO", "value": 30, "baseline": 39}]}
```

**bars_group**: several bars charts side by side: `{"type": "bars_group", "charts": [<bars>, <bars>]}`.
Use it for format / angle / ICP / awareness stage in section 10.

**cards**: one card per idea, concept, bet or pick. `pills` are tags (string or `{"text", "tone"}`; tones
`accent`, `good`, `bad`, `warn`). `fields` is an ordered list of `[label, value]` pairs; empty values are skipped.

```json
{"type": "cards", "items": [{
  "pills": [{"text": "B recut", "tone": "accent"}, "cause-aware", {"text": "NEW", "tone": "good"}],
  "title": "COM454_HO3 → lead with the FSA deadline line at 0s",
  "body": "Optional short paragraph.",
  "fields": [["Builds on", "COM454_HO3 (TOFV1_XX | COM454_HO3 …full Atria name)"],
             ["Changes", "Opening 4s only; script, VO, offer fixed"],
             ["Hypothesis", "…"], ["Kill signal", "CPA > 120% of parent after ~$1,000"],
             ["Hook (StefanBrain)", "…"], ["Atria", "https://app.tryatria.com/ad/m123 · https://app.tryatria.com/ad/m456"]]
}]}
```

## Which block for which section

| Section | Blocks |
|---|---|
| 1 Ads analyzed | one table: concept name, spend, ROAS, WoW ROAS, CPA, hook %, hold %, stage, structure, ICP, why included. Tone ROAS cells good/bad against target |
| 2 What's working | cards (pattern → evidence ads + numbers → why in strategy terms) or bullets |
| 3 Scenes | table for the opening-shot comparison, then bullets |
| 4 Leaks | table: leak, ads affected, weekly spend exposed, fix. Then cards or a table for loser diagnoses, with pills "wrong bet" / "weak execution" |
| 5 Iterations | cards: pills = lever + stage; fields = builds on, changes, fixed, hypothesis, kill signal, new line (StefanBrain) |
| 10 Strategy map | bars_group (format, angle, ICP, stage, with the 90-day baseline ticks), bullets on unlocked vs not-yet-unlocked structures and the next rung, a table for the horizontal grid, and cards or a table for the bet mix (tier pills: iteration / horizontal / swing) |
| 6 What changed | bullets, plus a table of last week's bets → result |
| 8 New angles | cards per angle (pills: source brand, stage, SCALING / NEW TO US), then a "sources returned" bullet list |
| 7 New concepts | cards, 15 of them (pills: NEW/RETEST, stage, structure, source); fields include an "Atria" line with full links |
| 9 Weekly picks | bullets ("what you saved"), then a table of picks with full Atria links |

Privacy: the page is private to its owner until shared, but treat it like Slack. Never put customer names,
emails or order numbers from the feedback sheet into it.
