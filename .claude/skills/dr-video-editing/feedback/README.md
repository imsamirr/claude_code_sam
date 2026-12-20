# Feedback inbox (shared by every editor session)

Several editor sessions work at once, so nobody edits `references/feedback_ledger.md` directly (simultaneous edits collide).
Instead, each note from the user becomes ONE new file here, named so it can never clash:

    feedback/<YYYY-MM-DD>_<CODE>_<short-slug>.md        e.g. 2026-11-30_COM512_hook-text-too-small.md

Write the rule into the skill file in the same answer as the fix (SKILL.md, "When the user corrects you"); this file records it for the ledger.

Contents (keep it short; add `cause:` = the instruction that caused it, file:line, and `rule:` = where the new rule now lives):

    date: 2026-11-30
    task: COM512 (H2 v1, 0:41)            # or "chat" if the note came in a chat thread
    source: review platform note <id> | chat
    quote: "the doctor appears too late"
    fix: moved the doctor intro to 0:06 in all hooks (v2)
    rule: Show the expert within the first 8 s when the brief has one.
    scope: all | long-form | spanish | animation | <angle>

Also add a self-review file at the end of every task: `feedback/<date>_<CODE>_retro.md` (3 lines: what StefanBrain caught, what you'd do differently, any new trick).

Every editor, before each cut and again before each render: `git pull --rebase` and read every file in this folder that is newer than the ledger's last consolidation date. These rules apply at once, before the nightly merge.

Nightly (the dispatcher in the "ComfortWear - Full Video Editor" thread): merge every file here into `references/feedback_ledger.md` (and general rules into `house_style.md`), dedupe, move the merged files to `feedback/archive/`, bump "Last consolidated" in the ledger, commit.
