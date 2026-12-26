# StefanBrain (analysis, shot lists, QA)

> **Role (user, 2026-11-30):** StefanBrain writes the copy only (hooks, VO, on-screen words) and checks claims. Claude studies the reference, directs the scenes and QAs the cut. Sections below about asking StefanBrain for shot lists or visual QA are historical.

API key is a network secret on this environment (the proxy injects it); send `Authorization: Bearer stefan_sk_dummy`.
Helper: `ads/video/scripts/sb.py`
- Brand: run every request in the brand's StefanBrain project, `SB_PROJECT=<proj id from the brand's profile> python ads/video/scripts/sb.py ...` (repo `CLAUDE.md` lists ComfortWear's and DentalPULSE's). It is required for any brand other than ComfortWear: without it StefanBrain does not work from that brand's files.
- `python ads/video/scripts/sb.py ask new "<title>" <message.txt> <out_prefix>`: new chat; polls until done (5–15 min), writes `<out_prefix>_answer.md` + `_result.json` and prints the chat id and output files.
- `python ads/video/scripts/sb.py ask <chat_id> "<title>" <message.txt> <out_prefix>`: follow-up in the same chat (QA, fixes).
- `python ads/video/scripts/sb.py read <chat_id>:outputs/<file> <local_file>`: download a file it wrote (pages through `structured_content.hasMore/nextFrom`).

## What to send
1. **Direction request** (one message): the brief (editor note, hooks, full body), your REF_breakdown.md, the footage inventory (owned library keys with one-line descriptions, already-downloaded UGC, stock), the house rules (pacing, captions, supers, real people, no invented claims), and ask for:
   critique + edit-level moves; persona + voice; hook shot lists; the full shot list as `outputs/<CODE>_shots.json` (`{shot, sec, vo (exact contiguous words), visual, source: LIB:/TT:/MIX:/UGC:, must, super, card}`, every VO word covered once, ~5 words per shot); and `outputs/<CODE>_direction.md`.
   Verify coverage after downloading (concatenated vo per section == script words).
2. **QA request** (same chat): the cut table from `edit/qa_table.py H1` (shot, time, dur, VO covered, what's on screen, headline), your decisions (what you changed vs. its plan and why), and ask for a ranked issue list with exact fixes, a hook verdict for the first 3 s, and pacing problems. Apply its fixes unless they break a user rule (e.g. invented review cards, real doctors' faces); say which you overruled.
- Its claims are not facts: drop invented stats or reviews it proposes.
- Use it the same way for Spanish (translation alignment and meaning QA) and animation (style bible, scene list).

## Limits and attachments (learned 2026-11-30)
- `ask_stefanbrain` messages max **32,000 characters**. Put long material (QA tables, transcripts, briefs) in a file: REST callers upload free with `POST /api/developers/v1/files` (multipart field name `files`), then pass the returned ids in `file_ids`. `scripts/sb.py ask <chat> "<title>" <msg> <prefix> file1 file2…` does this. (Calling the `stage_file` tool over REST is refused.)
- StefanBrain can **watch video** from a public URL put in the message. For QA, upload the H1 preview with `scripts/kie.py upload <mp4>` (temp public URL) and include the link next to the shot table, so the review is of the real cut, not only the table.
- A StefanBrain REST ask needs a wallet hold of about $4.38 (COM616, 2026-12-25: the wallet held $0.80 and the ask was refused); the MCP connector runs on the plan allowance instead. Use the connector when the wallet is low and report the wallet balance.
