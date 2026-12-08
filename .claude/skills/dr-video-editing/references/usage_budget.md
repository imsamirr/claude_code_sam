# Usage budget: where to look hard and where to let scripts look (all four video skills)

User, 2026-12-07, after the model's usage limit nearly ran out: "Whats the best way to be more token-friendly for this video editing task?" and then "For the look at fewer frames, I need you to always analyze the reference video to see what type of quality we are aiming for in terms of editing and animation/scene selections" and "ensure the quality remains the same".

Reading images is the most expensive thing an editor does. Spend it where it sets the quality target; let scripts do the measuring everywhere else. Quality does not drop: every check in each skill's checks file still runs.

## Never trimmed: the reference study (the user's rule)
Every task starts with the full study of its reference video, at the depth the skill already asks for (contact sheets of the whole ad, the hook at 2 fps or finer, the shot list with shot size, movement and what each scene shows, the caption and text system, transitions, pacing numbers). This is how you know what quality the user is aiming for in **editing, animation and scene selection**. Write it down (`reference/REF_breakdown.md` or the skill's equivalent) with: the quality bar in a few lines (how finished the animation is, how literal the scenes are, how the product is shown), and the three things this reference does that our cut must also do. Compare the finished cut against that file before delivery.
- A remake, an iteration or a Spanish version has a reference too: the original ad. Study it the same way.
- A revision re-reads the breakdown; it does not redo the study unless the note says the cut missed the reference.

## Trimmed: looking at our own work in progress
1. **Measure with scripts, read the numbers.** Shot lengths and medians (`scripts/pacing.py`, `cut_pairs.py`), freezes and stills, loudness, leftover or burned-in text (OCR: `textscan.py`, `qa_english.py`), caption position against the 4:5 area, duplicate shots, dropped shots, file sizes. Open pictures only for what a script flags.
2. **One contact sheet per section, small.** Preview checks use 1 frame per 2 s, tiled at thumbnail size (about 270 px wide per frame), one sheet per section of the ad. Zoom to full size only on a frame that looks wrong or that a script flagged.
3. **The 3 fps glitch scan is for generated footage only** (AI clips and lip-sync), and only for clips that are new or changed in this version. Library and creator footage does not need it.
4. **Revisions check what changed**, plus one whole-ad sheet of the final master. Unchanged sections were checked in the last version; say in the report which sections were re-checked.
5. **Three hooks share a body.** Check the body once, then each hook's own opening and its join to the body.
6. **Never skipped:** the final master pass before delivery (whole-ad sheet, every item of the skill's checks file recorded, the comparison with the reference breakdown), StefanBrain for every word, and a re-check of every user note against the new cut.

## Trimmed: reading and reporting
- Read the skill files your task type names, not every reference in every skill. A cartoon editor does not read the Spanish skill.
- The dispatcher puts the user's exact words in your brief. Do not read the dispatcher's transcript to verify them unless a quote is missing or looks wrong.
- Keep tool output short (`| tail`, `-q`, counts instead of listings). Do not print whole logs, whole JSON results or directory trees into the conversation.
- Final report to the dispatcher: links, what changed, decisions the user must make, credits, blockers. Detail goes in the project README and the feedback file, not the message.

## Dispatcher
- The dispatcher thread stays small: it relays, routes and keeps the skills. When it has been summarised more than twice, write a fresh `ads/video/DISPATCHER_HANDOVER.md` and tell the user it is time for a new thread.
- Editors and study sessions run on Fable 5.2 at medium effort (user, 2026-12-08: "You can use Fable 5.2 (medium) as we want to perfect this", then "For all moving forward for now"). Set `model: "claude-fable-5-2"` and `effort: "medium"` on every `create_session`; change it only when the user names another model.
