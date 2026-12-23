# Board workflow, delivery and the daily routine

## Where things live
Per brand: the board, briefs collection, strategist, review page and Drive folder are in the brand's profile (`ads/brands/<brand>/video/brand.md`). The values below are ComfortWear's and stay the default for COM tasks. A brand whose profile has no board (`ASK USER` or `none`) has no board routine: its tasks come from the user or the dispatcher. Its Drive uploads pass the profile's folder as `BRAND_FULL_VIDEO_FOLDER=<id>` to `drive_deliver.py` and `drive_folder.py`; unset, both use ComfortWear's folder.
- **Board:** Notion "👟 ComfortWear Creative Board", data source `collection://fc6096bb-6bca-4768-8e0d-b62435082e48` (view: https://app.notion.com/p/5478343f69a4490993d70aa51e3a1389?v=3f223caff44481d2bbec000c9213c2cb).
  - Columns (Stage): Backlog, Waiting for UGC, To Do, In Progress, In Review, Ready to Launch, Done, Under Revision.
  - Properties: Task (title, e.g. `COM369_I owe every patient an apology_Ortho_…`), V-Editor (select; mine = "Claude"), Strategist, Assignee, Frame Link (url), Revision Round (number), Brief (relation to Scripts 2026), Due Date, Media Buyer Approved.
- **Briefs:** "Creative Strategy Tracker" `collection://34b23caf-f444-8135-a7cf-000bf1574806` (the task's Brief relation, or search the ad code).
- **Review platform:** https://claude.ai/artifact/SDqfxCRYqNgyitms2iK6ss (references/review_platform.md).
- **Final delivery Drive folder:** "ComfortWear - Full Video" https://drive.google.com/drive/folders/1xLpFrc2HlXBFSF7LQpJmrpio-jtw8eCL, one subfolder per concept named `<CODE> - <concept>` (e.g. "COM458 - Hokas and On Cloud are the worst shoes for NYC").

## Find my tasks (SQL via notion-query-data-sources)
```sql
SELECT url, "Task", "Stage", "Revision Round", "Frame Link", "date:Due Date:start"
FROM "collection://fc6096bb-6bca-4768-8e0d-b62435082e48"
WHERE "V-Editor" = 'Claude' AND "Stage" IN ('To Do', 'Under Revision', 'Ready to Launch', 'In Review')
```
(If SQL is rate-limited, use view mode on the Board view and filter rows yourself. Another brand: the same query on the data source in its profile.) The user may also just write "Claude" in the task title or Assignee; check `"Task" LIKE '%Claude%'` as well.

## Stage handling
| Stage | What I do |
|---|---|
| **To Do** (V-Editor = Claude) | Move to **In Progress**. Run the full pipeline (SKILL.md). When the 3 hooks are mastered: upload review copies, set Frame Link = review platform link with `#<CODE>-H1-v1`, move to **In Review**, comment on the task with the review link, hook list, decisions and open questions (claims, licences). |
| **In Review** | Read the review platform notes for its ads (and the task's Notion comments). New open notes from the user → treat as a revision (below). No notes → nothing to do. |
| **Under Revision** (or open notes) | Move to **In Progress**, Revision Round +1. Fix every open note, reply on each note in the platform ("Fixed in v2: …"), set the note status to "fixed", upload v(n+1) and mark v(n) "superseded", update Frame Link, move back to **In Review**, comment a summary. Apply "When the user corrects you" (SKILL.md, Shared brain) to each note in the same answer: fix, the instruction that caused it, the rule written into the skill. |
| **Ready to Launch** | Upload the full masters (H1–H3 `_final.mp4`) + SRTs with `scripts/drive_deliver.py "<CODE> - <concept>" …`, verify the sizes match, comment the Drive folder link on the task ("Full versions are uploaded: …"). Mark the ads "approved" on the review platform. Don't move the card further (Done is the media buyer's). Free local disk afterwards (masters are in Drive). |
| Backlog / Waiting for UGC / Done | Ignore. |

If local masters are gone (fresh container), re-render them from the committed EDL (`engine4.py <H> && deliver.py <H>`). The footage comes back with `library_pull.py`, the TikTok sources with `tt_pull.sh` from tiktok/sources.tsv, and gen/ clips from their Atria/Kie URLs (gen/*_urls.json).

## Notion comment template (In Review)
"Ready for review: <review link> (the platform plays a small compressed preview; the master is 1080x1920 and goes to Drive at Ready to Launch). Hooks: H1 … / H2 … / H3 …. Length m:ss. Decisions: … Needs before launch: creator licences (list in out/<CODE>_H1_asset_sources.csv), claims to confirm: …"

## Platform decisions (Approve / Send notes buttons on the review platform, user request 2026-12-01)
Each hook is approved or sent back on its own. The page writes on `ads/<AD-ID>`: `decision: "approved" | "changes_requested"`, `decided_at`, `decided_by`, `handled: false`, and sets `status` to `approved` or `revising`. It then fires the scheduled task "Review platform decision (Claude)" (trig_01SWo7ox1GRztpyCofVu1uQX, no schedule, wakes the dispatcher thread) through the page's Claude Code Remote connector; if that call is not available to the viewer, the nightly run picks the decision up. Undo clears `decision` while `handled` is not true.
- **Masters go to Drive at In Review**, not at approval: `drive_deliver.py "<CODE> - <concept> (in review)" out/<CODE>_H{1,2,3}_final.mp4 out/<CODE>_H{1,2,3}.srt`. Editors do this before they report; the container that rendered the masters does not live long.
- **Approved hook:** write `drive_url` (the folder link) and `handled: true` on its row, and comment on the Notion task with that hook's file link (`drive_folder.py links "<folder>"`). The approved file is frozen: later notes on other hooks never change it, even notes on the shared body. Say so when a body note arrives for a sibling hook.
- **All current hooks of a code approved:** `drive_folder.py rename "<CODE> - <concept> (in review)" "<CODE> - <concept>"`, move the card to **Ready to Launch**, comment "Full versions are uploaded: <folder link>".
- **Send notes (`changes_requested`):** start or reuse ONE child editor for the card with that hook's open notes only; the card goes to In Progress, Revision Round +1; the new version of that hook replaces its file in the "(in review)" folder. Set `handled: true` once the editor has the notes.
- A card with some hooks approved and others in revision stays In Review / In Progress; it reaches Ready to Launch only when every hook is approved.
- Dragging a card to Ready to Launch by hand still works and means "all hooks approved".

## Corrections to the dispatcher
**When the user corrects you** (user, 2026-12-20: "When I correct you: fix it, find the instruction that caused it, and write the new rule into your skill file. In the same answer"). Do all of this in the same turn, before you reply: (1) fix it; (2) find the instruction that caused the mistake, i.e. the line in a skill file, reference, brief template or prompt you followed, and quote it with its file and line (if none existed, name the gap that let it through); (3) rewrite that instruction, or add the new rule, in this file or the skill it belongs to, as a gate or check rather than a note at the bottom; (4) log the note in `feedback/<date>_<CODE>_<slug>.md` (quote, cause, fix, rule, where it now lives), then commit and push at once. Your answer states all three: what you fixed, the instruction that caused it, and the rule you wrote (file and line). The rule itself never waits for the nightly merge; only the ledger entry does.

## Nightly dispatcher (9:58 PM America/New_York, fires into the "ComfortWear - Full Video Editor" thread)
Scheduled task "Daily video edit board check (Claude)" fires into the dispatcher thread. That thread is the **dispatcher**: it does not edit videos itself. The dispatcher thread is replaced from time to time to keep it small; the current state, the scheduled tasks to rebind and the open decisions are in `ads/video/DISPATCHER_HANDOVER.md` (read it first in a new dispatcher thread; since 2026-12-07 the dispatcher is session_01Mp8pTrQ29VHHKfQ4Rtqu2z; before that session_01Mp8pTth9qyVHRkCt1XCzuL). It:
1. Consolidates the feedback inbox: merge every `feedback/*.md` into `references/feedback_ledger.md` (+ general rules into `house_style.md`), dedupe, move the merged files to `feedback/archive/`, bump "Last consolidated", commit + push.
2. Weekly skill update: done on Mondays by its own scheduled task (`references/weekly_update.md`). The nightly run does it only if Monday's task did not (no entry for this week in CHANGELOG.md). The old description, kept for that fallback: weekly self-study (on the first run after a new Monday deep dive in the Slack DM D04Q2766RPW; user rule 2026-11-30: "learn from our winners, competitor winners, and view our competitors' editing to become better"):
   - Fold the deep dive's numbers, winners, faders and leaks into performance_learnings.md.
   - **Watch our winners:** the top 3 videos by spend/ROAS in the report (Atria analytics_ad_get → video URL → 1 fps + 2 fps hook sheets, scripts/pacing.py, transcript). Note hook, reveal time, B-roll types, captions, transitions and pace.
   - **Watch competitor winners:** 3–5 ads the report flags as rising or top-5 for the focus brands (inspo_ad_get → mp4 → same sheets). Note their editing, not just their angle: shot length, transitions, caption style, how they show the product, how they handle a demo or the expert.
   - Write a dated entry in references/editing_library.md (what's new, with Atria links, and "how we'd build it" in engine terms). Promote anything that is clearly better than our house style into house_style.md, citing the evidence.
   - Budget: ~25 Atria calls per week (each costs a credit); transcripts first (free).
3. Queries the board (SQL above) and the review platform's open notes, once for each brand whose profile names a board (`ls ads/brands/*/video/brand.md`; on 2026-12-22 that is ComfortWear only, so the run is unchanged).
4. Checks its child editors: `list_sessions` with `children: true` (titles "<CODE> – editor"). Never start a second editor for a card that already has a working/blocked child; a child that is idle and done is reused with `send_message` for that card's revisions.
5. For each card that needs work (To Do, Under Revision, open notes on an In Review ad, Ready to Launch), starts ONE child editor with `create_session`:
   - `title`: "<CODE> – editor", `tags`: ["<brand slug>-editor"] (ComfortWear: ["comfortwear-editor"]), `source_url`: "https://github.com/imsamirr/claude_code_sam", `source_revision`: "claude/sleepy-goodall-a21k60" `model`: "claude-fable-5-2", `effort`: "medium" (user, 2026-12-22: "Can we use Fable for editing until I switch back." Replaces Opus 5.5 of 2026-12-12 until the user switches back; earlier, 2026-12-12: "We will transition all video editing to Opus moving forward"; see usage_budget.md), environment inherited.
   - `prompt`: the child template below, filled in.
   Start at most 3 new editors per night (credit budget: Kie, Atria, ElevenLabs are shared), oldest due date first; Ready to Launch uploads and revisions before new edits.
5b. Cleans the review page: for every card in Done, deletes its videos from the page's storage as `review_platform.md` → "Clean up when a card is Done" says (user, 2026-12-23: "Can you make it a rule that once the task is moved to \"Done\" you can delete it from your space").
6. Reports in the thread: children started/reused (with links), what each is doing, review-page space freed and left, anything blocked.
Child sessions report back with `send_message` to the dispatcher; read those reports on the next run and when they arrive.

### Child editor prompt template
Dispatcher: never write "blur competitor logos" in a brief; only Skechers logos are blurred (user, 2026-12-14). Copy that rule as is. It is ComfortWear's logo rule: in another brand's brief copy the competitor-logo rule from that brand's profile instead, and if the profile says ASK USER, ask the user before the brief goes out.
Fill `<Brand>` and the profile path from the card's board (ComfortWear: "You are a ComfortWear video editor. Brand: ComfortWear, profile: ads/brands/comfortwear/video/brand.md ..."). A brand with no profile gets an onboarding session first (`brand_onboarding.md`), not an editor.
"You are a <Brand> video editor. Brand: <Brand>, profile: ads/brands/<brand>/video/brand.md (read it first: every brand fact comes from it and never from another brand's; a field marked ASK USER comes back to the dispatcher). Dispatcher session: <this dispatcher thread's own session id, from get_session> (send it your final summary with mcp__claude-code-remote__send_message; keep it to links, what changed, decisions for the user, credits, blockers).
The user's exact words for this task: \"<quote every relevant user message in full>\" (these are verified; do not read the dispatcher transcript for them).
Task: <CODE> — <Notion task URL> — stage <Stage> — <what to do: full edit / fix these open review notes: ... / Ready to Launch upload>.
First: `git fetch origin claude/sleepy-goodall-a21k60 && git checkout claude/sleepy-goodall-a21k60`, then follow the skill for this kind of ad: cartoon / animation / song ad = .claude/skills/cartoon-ads/SKILL.md; Spanish version of an existing ad = .claude/skills/spanish-ads/SKILL.md; drama ad (photoreal film with characters speaking on screen) = .claude/skills/drama-ads/SKILL.md; anything else = .claude/skills/dr-video-editing/SKILL.md (with every reference and every file in that skill's feedback/). Every task type also reads .claude/skills/dr-video-editing/references/usage_budget.md: the reference study is always done in full; work-in-progress checks use scripts and small sheets. Name the reference's style first (cartoon / drama / yapper / mini-VSL / UGC / scorecard), use only the elements the reference uses, pull our top-spend ads of that style from Atria, and pass the reference-match gate (side-by-side sheet) before delivery. Any brief line that conflicts with the reference or the floors goes to the dispatcher before footage. Work fully autonomously; never wait for approval. Push to claude/sleepy-goodall-a21k60 with `git pull --rebase` before each push. When the user or the strategist corrects you: fix it, find the instruction that caused it, write the new rule into the skill file and log it in feedback/, all in the same answer, and say all three in your report. Finish with: the review link, new board stage, decisions, credits used, blockers."

The repo's `.claude/settings.json` allows the tools an editor needs, so children run unattended. Connectors (Notion, Google Drive, Atria, Slack) must be on the parent thread/scheduled task; children get the connectors of the account's sessions.
