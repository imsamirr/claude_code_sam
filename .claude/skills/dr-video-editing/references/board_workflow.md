# Board workflow, delivery and the daily routine

## Where things live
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
(If SQL is rate-limited, use view mode on the Board view and filter rows yourself.) The user may also just write "Claude" in the task title or Assignee; check `"Task" LIKE '%Claude%'` as well.

## Stage handling
| Stage | What I do |
|---|---|
| **To Do** (V-Editor = Claude) | Move to **In Progress**. Run the full pipeline (SKILL.md). When the 3 hooks are mastered: upload review copies, set Frame Link = review platform link with `#<CODE>-H1-v1`, move to **In Review**, comment on the task with the review link, hook list, decisions and open questions (claims, licences). |
| **In Review** | Read the review platform notes for its ads (and the task's Notion comments). New open notes from the user → treat as a revision (below). No notes → nothing to do. |
| **Under Revision** (or open notes) | Move to **In Progress**, Revision Round +1. Fix every open note, reply on each note in the platform ("Fixed in v2: …"), set the note status to "fixed", upload v(n+1) and mark v(n) "superseded", update Frame Link, move back to **In Review**, comment a summary. Add each note to feedback_ledger.md. |
| **Ready to Launch** | Upload the full masters (H1–H3 `_final.mp4`) + SRTs with `scripts/drive_deliver.py "<CODE> - <concept>" …`, verify the sizes match, comment the Drive folder link on the task ("Full versions are uploaded: …"). Mark the ads "approved" on the review platform. Don't move the card further (Done is the media buyer's). Free local disk afterwards (masters are in Drive). |
| Backlog / Waiting for UGC / Done | Ignore. |

If local masters are gone (fresh container), re-render them from the committed EDL (`engine4.py <H> && deliver.py <H>`). The footage comes back with `library_pull.py`, the TikTok sources with `tt_pull.sh` from tiktok/sources.tsv, and gen/ clips from their Atria/Kie URLs (gen/*_urls.json).

## Notion comment template (In Review)
"Ready for review: <review link>. Hooks: H1 … / H2 … / H3 …. Length m:ss. Decisions: … Needs before launch: creator licences (list in out/<CODE>_H1_asset_sources.csv), claims to confirm: …"

## Daily routine (fresh session every day at 9:58 PM America/New_York)
Scheduled task "Daily video edit board check (Claude)", id trig_01EJf69bvUdzf7p9QavcaR2i. It needs the Notion, Google-Drive, Atria-MCP and Slack connectors attached (added by the user in claude.ai's scheduled-task settings; a session can't attach them). If a run starts without Notion tools, say so at the top of the report and stop after reading the review platform notes.
The environment's setup script installs faster-whisper, rapidocr, OpenCV, soundfile and yt-dlp.
1. Clone/checkout the repo branch that holds this skill (see CLAUDE context of the routine prompt) and read SKILL.md + the ledger.
2. Query the board (above). Read the review platform `notes` collection for every ad (ArtifactData list).
3. Act on each card per the Stage table, oldest due date first: revisions before new edits, Ready to Launch uploads first of all (they block the media buyer).
4. Refresh performance_learnings.md if a new Monday deep dive exists.
5. Commit + push. End with a short report: cards touched, what moved where, links, credits used (Atria, Kie, ElevenLabs), anything blocked.
Long renders: a full 3-hook edit takes hours; keep working in the same run (the session doesn't time out while tools run). If a fresh container lacks tools, install them first (`pip install faster-whisper rapidocr-onnxruntime opencv-python-headless soundfile yt-dlp`).
