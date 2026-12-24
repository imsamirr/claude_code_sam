# Weekly skill update (Mondays, after the ad-account deep dive)

User, 2026-12-06: "I also want you to update your skills after the MOnday scheduled routine of the ad account deep dive is completed so you know how the account is performing, what other brands are doing to perform well, and learnings from my notes + iteration ideas that can perform well."

Who: the dispatcher thread, fired by the scheduled task "Weekly video-skill update after the deep dive" (Mondays 11:17 AM America/New_York). The deep dive itself ("WearOrtho weekly creative deep dive") fires Mondays 7:43 AM Toronto time and posts to the Slack DM with Samir (D04Q2766RPW): one first message starting "WearOrtho weekly creative deep dive – week ending <date>" and its thread.

Brands: this routine is ComfortWear's (the WearOrtho deep dive). For every other brand whose profile (`ads/brands/<brand>/video/brand.md`) names a weekly deep dive or an Atria account with video spend, run steps 1 to 4 for that brand as well: its numbers and what was watched go into that profile's evidence section and a dated file under `ads/video/research/weekly/<brand>/<week ending date>/`, not into `performance_learnings.md`, `editing_library.md`, `hook_learnings.md` or `iteration_playbook.md`, which hold ComfortWear's evidence. A craft rule changes for all brands only on a user note or on evidence from the brand concerned; the report says which brand each number is from. On 2026-12-22 only ComfortWear qualifies, so the routine is unchanged.

If there is no deep-dive message dated today, say so in the report, do steps 3 and 5 only, and let the nightly run retry step 1 and 2.

## 1. Read the whole deep dive
`slack_read_channel` for the newest first message, then `slack_read_thread` for every reply (all ten sections). Take from it:
- **Account:** spend, ROAS, CPA, CPM against last week; every winner, fader and near-miss by concept name, with hook rate, hold rate, when the shoe is first named or shown, and the peak-hold section.
- **Leaks** (section 4): which are editing faults (late reveal, missing end card, wrong guarantee, stale offer, weak hook, no proof shot) and which are not ours (landing page, ad text).
- **Other brands** (sections 7, 8, 9): what each focus competitor launched or is scaling, the format and structure, the Atria links, the weekly picks board.
- **Iteration ideas and bet mix** (sections 5 and 10): each idea's parent concept, lever (A retell / B recut / C swap), the one variable changed, and the hypothesis. These are the briefs that will reach the board next.

## 2. Watch, don't only read
- Our top 3 videos by spend with ROAS at or above target, and the worst fader: `analytics_ad_get` → video → 2 fps hook sheet, 1 fps body sheets, `scripts/pacing.py`, transcript. Skip any ad already in `editing_library.md`.
- 3–5 competitor ads the report marks rising or top-5, weighted to formats we have on the board (expert long-form, cartoon drama, song): `inspo_ad_get` → same sheets. Note the editing, not the angle: shot length, joins, caption system, hook layout, how the product and the expert are shown.
- Budget about 25 Atria calls; free transcript reads first. Sheets go in `ads/video/research/weekly/<week ending date>/`.

## 2b. Patterns, not only examples
User, 2026-12-24: "please continue learning from the ad account weekly review to understand the patterns of our winning ads and also the patterns of competitors winning ads". Each week, after watching, write two short tables into `performance_learnings.md` under "Latest week" and compare them with the last three weeks:
- **Our winners:** for each of the top spenders at or above target ROAS: style, hook type and layout, first-cut time, median shot, b-roll share, caption system, when the brand and the offer first appear, expert or presenter use, length, hook rate and hold rate. Then one line: what the winners share that the faders do not.
- **Competitor winners:** the same columns (no hook or hold rate) for the 3–5 rising or top-5 competitor ads, plus days running. Then one line: what they do that we are not doing yet.
A pattern seen three weeks running in either table moves to "Durable patterns" and into the format recipes in `house_style.md`; a pattern only competitors show becomes an entry in `iteration_playbook.md` as a test to propose, not a house rule. This is a standing part of every Monday run and is not skipped when the week was quiet.

## 3. The user's notes of the week
Read every feedback file dated in the last 7 days in all four skills (`dr-video-editing/feedback/` and its `archive/`, `cartoon-ads/feedback/`, `drama-ads/feedback/`, `spanish-ads/feedback/`) the Frame.io comments of the week (the `*_frame-notes.md` files, and a fresh `read_comments` on every card In Review or Under Revision so none is missed; `frameio.md` → Learn from every Frame.io comment; user, 2026-12-24) and the old review platform's notes (ArtifactData `notes`). Count them by kind (transitions, text, scene choice, glitches, voice, claims, product accuracy). Any kind that came up on two or more ads this week, or that came up again after a rule already existed, gets a stronger rule or a new check, not another reminder.

## 4. Write
- `references/performance_learnings.md`: replace "Latest week"; move anything seen three weeks running into "Durable patterns"; delete a durable pattern the numbers now contradict, saying why.
- `references/editing_library.md`: a dated entry for what was watched, each technique with evidence and how to build it in engine terms.
- `references/iteration_playbook.md`: for every iteration idea and bet in the deep dive, the editing plan an editor needs when that card arrives: parent concept and where its masters and EDL are, what stays frame for frame, the one thing that changes, which skill builds it, footage or generation needed, and the risk the week's notes point at. Drop entries whose card is done or whose idea the next deep dive no longer lists.
- `references/hook_learnings.md`: add any ad of ours that crossed 45 % hook rate, and any hook that lost it.
- `references/house_style.md` and `SKILL.md`: change a rule only with evidence (an ad and its numbers, or a user quote). A user note always outranks a number.
- `cartoon-ads` (`references/winners.md`, `scene_recipes.md`, `SKILL.md`, `references/checks.md`): competitor cartoon and song ads watched this week, how our cartoon ads performed, the week's cartoon notes.
- `drama-ads` (`references/examples.md`, `references/beat_map.md`, `SKILL.md`): the newest and top-ranked drama ads from the advertisers listed in `examples.md`, how any drama ad of ours performed, the week's drama notes.
- `spanish-ads/SKILL.md`: which English winners are worth a Spanish version this week and how the live Spanish ads performed; rule changes only from notes.
- `CHANGELOG.md` in each skill touched: date, what changed, the evidence.
No ad copy is written here; hook lines and scripts stay with StefanBrain.

## 5. Tell the editors and report
- `git pull --rebase`, commit, push to `claude/sleepy-goodall-a21k60`.
- `send_message` to every child editor that is working on a card: one paragraph with the rules that changed and the file to re-read.
- Report in the thread, short: how the account did, what other brands are doing that we are not, which notes repeated, what changed in which skill, the iteration ideas now planned, Atria credits used, anything blocked.

Usage: follow `usage_budget.md`. Watching winners and competitor ads is reference study and is done in full; keep to the Atria call budget and tell the user the credits spent.
