---
name: spanish-ads
description: Make the Spanish version of an existing ComfortWear (WearOrtho) video ad. Use for any Notion Creative Board task that asks for a Spanish translation or Spanish version of an ad (COMxxx Spanish, "translate to Spanish"), for revisions of one, and whenever the user gives feedback on a Spanish version. The ad stays exactly the same; only the voiceover and the on-screen text change. This skill replaces dr-video-editing's Spanish notes.
---

# Spanish versions of an ad (ComfortWear)

The user's rule, in their words (2026-12-06; first given 2026-11-29):

1. "Study the original ad"
2. "Keep the original ad the exact same but modify the voiceover to native spanish speaker. If original ad is a male voice, do male spanish, if its a woman voice, do woman spanish"
3. "Replace the english captions EXACTLY the same but with the spanish translation (we will provide you the words). But the exact way the layout of the text is done in the original ad must be the same with spanish version"
4. "Keep the EXACT ad the same, only modify voiceover + text"

Earlier (2026-11-29): the voice "always needs to sound like a real person".

**The standard.** Played side by side with the original, the Spanish version has the same shots in the same order with the same cuts, the same music, the same graphics, and text of the same style in the same places. Two things differ: the voice speaks Spanish and the text is in Spanish. Anything else that differs is a fault unless the task asks for it.

**Words.** When the Spanish is provided in the task (brief page, its comments, attachments), use it word for word. When none is provided, translating is part of the job (user, 2026-12-08: "I need you to learn how to translate from english to native-speaking spanish person"): StefanBrain writes the Spanish (repo `CLAUDE.md`), briefed with the full English transcript, every on-screen text element, the audience (US Spanish speakers; native everyday Spanish, not word for word) and each line's time span; you check it against the English line by line for meaning, claims and offer and send problems back in the same chat. For provided Spanish: Do not translate, tighten or improve it. If a line is missing, cut off, or names an offer or claim that conflicts with the repo `CLAUDE.md` claims list or the current offer, do not rewrite it: record it and report it. Two exceptions, both written by StefanBrain (repo `CLAUDE.md`) with the smallest change to the provided wording, and both shown in the delivery as provided → as used: a line that names an offer that is no longer current is adjusted to the current offer (user, 2026-12-06, COM391: "translate it yourself to 60% off and holiday sale. Ill let you use Stefanbrain to adjust it"), and a line that is missing or cut off is completed. The end card and offer stickers carry the same current offer in the original's design.

**Usage budget (all video skills):** read `.claude/skills/dr-video-editing/references/usage_budget.md`. The reference study is never shortened (user rule 2026-12-07: it shows the quality we are aiming for in editing, animation and scene selection); in-progress checks of our own cut use scripts and small contact sheets; the final master pass stays complete.

## The build, step by step

Each step leaves a file in `ads/video/projects/<code>/` so the next person can see it was done.

### 1. Study the original → `reference/ORIGINAL_breakdown.md`
Find the exact original named in the task (Drive, Atria, or our own project folder). Read the Notion task, the Brief page and the Brief page's comments first. Then record:
- every shot with its in and out time, in order (the cut list the Spanish version must reproduce);
- the voice: male or female, age, tone, pace in words per minute per section;
- every piece of on-screen text, one row each: time on and off, the words, position (x, y as % of frame), font, size in px at 1080 wide, colour, box or outline, number of lines and where they break, upper or lower case, how it appears and leaves;
- graphics that carry text (lower thirds, labels, stickers, end card);
- the music bed and its level against the voice;
- whether anyone speaks on camera (see step 5).

### 2. Map the provided Spanish to the original → `edit/rows.md`
One row per original sentence: the English, its time span, the provided Spanish, and every text element that sits in that span with its Spanish wording. Every English text element has a Spanish row; none is added and none is dropped. Compute the Spanish words per second each row needs to fit its span.

### 3. Voice → `edit/voice.md`
Same gender as the original, a native Spanish speaker (US-Latino unless the task says otherwise), close in age and tone. Test at least three voices on the first two sentences, pick the most human one and write why. You cannot hear: say in the delivery that the voice is not confirmed by ear.

### 4. Timing
The picture keeps its original timing. Fit each Spanish sentence into its original span: pad with silence when shorter; speed the voice only as far as it still sounds natural (about 185 words per minute). If a sentence still does not fit, do not drop or trim a scene and do not rewrite the line: slow that sentence's picture just enough, and list every stretched span with its factor in the delivery, with the total change in length. Tell the strategist on the first read when the provided Spanish will not fit the original length.

### 5. Picture
Unchanged: same shots, in-points, cuts, transitions, speed (apart from step 4), music stem at its original level, sound effects. Do not add b-roll, swap shots, restyle or "fix" the original. A person speaking on camera keeps their original picture unless the task asks for lip-sync; say in the delivery which shots show English lip movement.

### 6. Text
Each Spanish text element takes the original element's position, font, size, colour, box, case, alignment, line count and timing. When the Spanish is longer, keep the style and position and reduce the size only as far as needed to fit the same box or line count; list those elements. The English text must be completely gone: where the original has burned-in text, cover or remove it so no English shows, without a box that is visibly bigger than the original's. Graphics with text (lower thirds, stickers, end card) are rebuilt in Spanish in the same design.

### 7. Checks → `edit/checks.md`
| # | Check | Pass |
|---|---|---|
| 1 | Cut list of the Spanish version beside the original's | Same shots, same order; any stretched span listed |
| 2 | One frame per text element, original beside Spanish | Same position, style, size (or listed), line count, timing |
| 3 | OCR of the finished cut for leftover English (`com391/edit/qa_english.py`) | None |
| 4 | Transcription of the Spanish voice against the provided words | Word for word |
| 5 | Voice gender and tone beside the original | Same gender; stated as not confirmed by ear |
| 6 | Music and loudness beside the original | Same bed, same balance |
| 7 | Whole cut watched beside the original once more | Nothing differs but voice and text |

### 8. Delivery
Review platform, Drive folder "(in review)", card to In Review, Notion comment: the review link, the voice chosen, stretched spans, text elements resized, lines that differ from the provided Spanish and why, claims or offer conflicts found in the provided words, words not confirmed by ear. Mechanics (review rows, Drive scripts, board stages) are in `.claude/skills/dr-video-editing/references/board_workflow.md` and `review_platform.md`.

## Tools
- Original cut with our engine (`ads/video/projects/<code>/edit` exists): copy that project, keep its shot list and in-points, replace the voice script and the text strings.
- Only a finished MP4 exists: `ads/video/projects/com391/edit` is a working example (`transcribe_ref.py`, `ocr_ref.py`, `rows.py`, `build.py`, `make_vo_es.py`, `mix.py`, `qa_english.py`). Separate the voice from the music with Demucs and keep the music stem.
- Voiceover: ElevenLabs `eleven_v3` with `language_code: "es"`.

## When the user gives feedback
Write it to `feedback/<date>_<CODE>_<slug>.md` in their words first, then the rule, then where in this skill it now lives. Change a step or a check so the mistake cannot recur. Their newest instruction wins over anything written here.

## Weekly update
Every Monday after the ad-account deep dive the dispatcher notes here which English winners are worth a Spanish version and how the live Spanish ads performed (`.claude/skills/dr-video-editing/references/weekly_update.md`). Rules in this skill change only from the user's notes.

### Week ending 2026-12-06 (deep dive; written 2026-12-07)
- Live Spanish: COM225 Spanish /10 ladder 1.73 → 1.46 ROAS, new-customer CPA $78. Its VO still says 45 días and it lands on the teachers page. A Spanish VO that says 45 días is a stale offer line: fix it in any re-edit (ledger 2026-12-07 stale-offer rule; offer audit in dr-video-editing house_style).
- English winners worth a Spanish version: JULYWK3 NurseNotRunners (cheapest new customers, $40, 2.95; no presenter, so only VO and on-screen text change) and Kyro390v1_H5 nurse scorecard ($53, 1.95; the AI doctor's speech would need a Spanish lip-synced take). COM498 (COM55 Spanish) is already in Writing.
- Iteration idea 5 in `.claude/skills/dr-video-editing/references/iteration_playbook.md` retells COM225 for kitchen, factory and housekeeping workers: that changes the persona and b-roll, which this skill's "the ad stays exactly the same" rule does not cover, so it needs the user's OK first.
- This week's Spanish notes are the four 2026-12-06 files in feedback/ (COM391 offer lines, v2 rebuild, Spanish as its own skill); SKILL.md already cites COM391. No rule changes.
