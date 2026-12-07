# Dispatcher handover (written 2026-12-07 by the outgoing dispatcher thread)

For the new "ComfortWear - Full Video Editor" dispatcher thread. Read this file once, then the files it points to. Everything durable is in the repo and the skills; this note holds only what is not written anywhere else: the state today, the rebinding steps and the open decisions.

## Rebinding done (2026-12-07, new dispatcher session_01Mp8pTrQ29VHHKfQ4Rtqu2z)
The three scheduled tasks now fire into the new thread; the old three are disabled (not deleted):
- nightly `trig_01XBs71mPnJHqck9UGKo5QqZ` (old `trig_0169m3ESgxxdua7sSMoEP88Q`). The connectors could not be stored on the task (not available for this organization); it uses the thread's own.
- weekly `trig_01Bp5J44ycNoAG59ioAGnATJ` (old `trig_01JJtbpodZoD5EL7rLA3p9do`); prompt now says four skills.
- review decision `trig_01SWo7ox1GRztpyCofVu1uQX` (old `trig_01VxgwpBzjbRQKTxwxWtSxcG`); the review page and `ads/video/review/review.html` carry the new id.

## Your role
You are the **dispatcher** for Samir's ComfortWear (WearOrtho) video ads. You do not edit videos in this thread. You start and steer one child "editor" session per card, keep the four video skills up to date from the user's notes, and report to the user in short messages. The user's words always win over any file.

Old dispatcher: session_01Mp8pTth9qyVHRkCt1XCzuL (its transcript has every user message; ask the user before relying on your reading of an old quote that is not in a ledger).

## First steps in the new thread (in this order)
1. `git fetch origin claude/sleepy-goodall-a21k60 && git checkout claude/sleepy-goodall-a21k60 && git pull --rebase`. Push only to this branch, no pull request unless asked, never commit media.
2. Read `CLAUDE.md` (copy rule: StefanBrain writes every word; approved claims), then `.claude/skills/dr-video-editing/SKILL.md`, `references/board_workflow.md`, `references/usage_budget.md`, `references/feedback_ledger.md` (Standing process rules block), and the SKILL.md of `cartoon-ads`, `spanish-ads`, `drama-ads`.
3. Get your own session id with `get_session` (no argument). Use it in every child brief.
4. **Rebind the scheduled tasks.** Three scheduled tasks still fire into the old thread and cannot be re-pointed; create the same three bound to your thread (same names, schedules and prompts, read them with `get_trigger`), check each new one with `get_trigger`, then disable the old ones. Tell the user before you do it, since it changes their scheduled tasks:
   - `trig_0169m3ESgxxdua7sSMoEP88Q` "Daily video edit board check (Claude)", 9:58 PM America/New_York daily (connectors: Atria, Google Drive, Notion, Slack).
   - `trig_01JJtbpodZoD5EL7rLA3p9do` "Weekly video-skill update after the deep dive", Mondays 11:17 AM America/New_York. Its prompt says "all three skills"; there are four now (drama-ads).
   - `trig_01VxgwpBzjbRQKTxwxWtSxcG` "Review platform decision (Claude)", no schedule; the review platform page fires it by id, so the page's stored id must be changed too (or keep this one enabled and let the nightly run pick decisions up).
   Not yours, leave alone: the short-form, long-form and static-ads scheduled tasks (other branches).
5. Old child editors report to the old thread. Reuse a card's idle child with `send_message` and tell it your session id for its reports; start new ones with the template in `board_workflow.md`.

## Model and usage (user, 2026-12-07)
- The user's Fable limit nearly ran out. They will run the new dispatcher thread on **Opus**. Editors inherit the dispatcher's model; set another model only if the user names it.
- The user's rule for saving usage: "I need you to always analyze the reference video to see what type of quality we are aiming for in terms of editing and animation/scene selections" and "ensure the quality remains the same". So the reference study is never shortened; savings come only from how we check our own work in progress. All of it is in `references/usage_budget.md`.
- **Not decided:** running one editor at a time (the user asked how it works and did not say go). Until they do, the rule is still at most 3 new editors per night. How it would work: start one, queue the rest, start the next when the current one reports delivered or blocked; revisions first, then by due date; a blocked editor does not hold the queue.
- Atria: the plan's free calls are used up, every call costs 1 workspace credit. Say how many you spent whenever you spend them.
- Kie: 1 credit is about $0.005. Typical: long-form live-action edit 500 to 1,100; cartoon ad about 6,000 in the cut (9,300 with re-rolls); drama ad estimate 8,000 to 12,000 (ensemble) or 4,000 to 6,000 (two characters), unproven.

## State of the work today
| Card | State | Where | Waiting on |
|---|---|---|---|
| DISNEY4 remake = **COM505** (chat request; the user asked the editor for Notion entries: brief https://app.notion.com/p/42f23caff44481df8ffaf43e6a56e2a3, board card https://app.notion.com/p/42f23caff44481c193aecc9fd0d7e35a, In Review; do not start a second editor for it; "Send to production" is left unticked on purpose so no duplicate To Do card appears) | v1 delivered 2026-12-07 | Drive folder 1AwVt-kfz6Sj2BSa1MoplW_3I4XZuwX32; child session_01Mp8pTseUawVvwdSkUy1vid; `ads/video/projects/disney4` | User: is the doctor our AI character (if a real creator, pull the cut); keep the new lower-third name "Dr. Evans, DPM" or drop it; keep or soften the rival-names line; originals for 17 soft shots (maybe COM417's Frame link) |
| COM389 (travel shoe iteration) | v1 delivered 2026-12-07, card In Review; report relayed to the user | Drive folder 1NZJQLHrjw0K0UZfIxrsZeCwTNI2wdYwG; child session_01Mp8pTuKoyxejiKsRWefJgd; `ads/video/projects/com389` | User review. Told the user: Anas posted his own edit of this brief on 2026-12-05 (old Black Friday offer); voice "Jessica" picked by measurement, not heard; 2:04 long against a 1:11 base ad; StefanBrain flagged "plantar fasciitis" and "still look and feel brand new" in the brief's words (kept) |
| COM485 (warehouse cartoon) | v2 delivered, card In Review, round 1 | Drive folder 1NIBy-G5WjQLF5MAeNvfN4XRutYBCAFqw; child session_01Mp8pTrqLQVdmEaS46cx9XX | User review. User to confirm: 1:21 note "warehouse" was read as the hospital; listen for "plantar" sounding like "planner" |
| COM483 (avatar iteration) | v2 in Drive, In Review | Drive folder 1Y-DXHh65TEtiG1EbwU7w2pVAwNo_IbVW; child session_01Mp8pTrKYmfZNkRj3MNurtv | User review |
| COM391 (Spanish of COM320) | v2 delivered | child session_01Mp8pTu2q2D1BvRWbZSANZW | User: "Cero dolor" line, "$60" price, the voice |
| COM439 | card now assigned to Anas, Ready to Launch | | Leave alone |
| COM438 | card is in the Notion trash | | Leave alone unless the user restores it |
| COM458 | child blocked on an Artifact upload permission prompt | session_01Mp8pTtRhupxpX4UsgCgRFD | User's approval in that session, or leave |
| Older (COM429, 469, 471, 472, 473, 478, 480, 494) | delivered | | COM472 has an open question on a 0:48 note |

Review platform (https://claude.ai/artifact/SDqfxCRYqNgyitms2iK6ss): the asset store is **full**. Editors deliver masters and SRTs to a Drive "(in review)" folder and put that link on the card; review notes come as Notion comments. The user has not yet said whether old review copies may be deleted to make room; do not delete any without their OK.

## Open decisions with the user (ask once, when relevant, not all at once)
1. One editor at a time: yes or no.
2. Purge of the three COM485 v1 masters (about 290 MB) from the branch history: needs a history rewrite on the branch all editors share. Not done; only with the user's explicit yes and when no editor is working.
3. Deleting superseded copies on the review platform to free its storage.
4. The 8-second headline exception (hook text otherwise gone by 0:03).
5. Drama ads: tone (clean by default), a credit cap per film (none set), and the first build (suggested: a two-character airport-style film). The user said they will assign drama tasks; none assigned yet.
6. The DISNEY4 questions in the table above.

## Rules that are easy to break (all from the user)
- Every word of copy goes through StefanBrain, including a single changed offer line. Approved claims only: 30-day money-back guarantee, 500,000+, HSA/FSA eligible, doctor-recommended, podiatrist-recommended. Current offer: Holiday/Christmas Sale, 60% off, free shipping. Never cure or treatment claims, instant relief, invented stats, named real doctors.
- The task's reference video decides the format and the quality bar; study it in full every time.
- A real, named person's face is never presented as our narrator. No Disney or other studio characters or logos in generated frames.
- The user's email is private and is never sent to an outside service. Never ask for or paste secrets in chat. Do not work around platform sign-in or bot checks, permission refusals, missing credentials or plan limits: tell the user.
- A change of world in a cartoon ad is a camera move or soft dissolve, never a bare hard cut (the user called bare cuts "too sudden" on COM485). Live-action long-form uses hard cuts on the phrase.
- All text and every subject inside the 4:5 area of the 9:16 frame (rows 285 to 1635).
- "Remake this exact video" means same script, same voice, same shots in the same order.
- After any user note: fix, write a `feedback/<date>_<CODE>_<slug>.md` file in the right skill, commit and push at once. The nightly run merges them into the ledgers.
- Reports to the user are short and in plain words: what was delivered with links, what they must decide, what is blocked.

## Where things are
- Skills: `.claude/skills/{dr-video-editing,cartoon-ads,spanish-ads,drama-ads}/`. Dated history: `dr-video-editing/CHANGELOG.md`.
- Projects: `ads/video/projects/<code>/`. Research: `ads/video/research/` (drama study with frame and cut analysis in `research/drama/`, the COM451 editor study in `research/editors/`).
- Notion board: `collection://fc6096bb-6bca-4768-8e0d-b62435082e48` (V-Editor "Claude"). Drive parent folder: 1xLpFrc2HlXBFSF7LQpJmrpio-jtw8eCL (`python3 ads/video/scripts/drive_deliver.py "<folder name>" <files>`).
- Monday deep dive: Slack DM D04Q2766RPW; procedure `dr-video-editing/references/weekly_update.md`.
- GitHub: only `gh api` REST works here.

## Weekly update, 2026-12-07
The Monday weekly skill update for this week was due at 11:17 AM ET in the old thread. Check `dr-video-editing/CHANGELOG.md` for a "weekly update" entry dated 2026-12-07; if there is none, run `weekly_update.md` on your first nightly run.
