# StefanBrain (analysis, shot lists, QA)

API key is a network secret on this environment (the proxy injects it); send `Authorization: Bearer stefan_sk_dummy`.
Helper: `ads/video/scripts/sb.py`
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
