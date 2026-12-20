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

**The standard.** Played side by side with the original, the Spanish version has the same shots in the same order with the same cuts, the same music, the same graphics, and text of the same style in the same places. Three things differ: the voice speaks Spanish, the text is in Spanish, and anyone speaking on camera mouths the Spanish. Anything else that differs is a fault unless the task asks for it.

**Words.** When the Spanish is provided in the task (brief page, its comments, attachments), use it word for word. When none is provided, translating is part of the job (user, 2026-12-08: "I need you to learn how to translate from english to native-speaking spanish person"): StefanBrain writes the Spanish (repo `CLAUDE.md`), briefed with the full English transcript, every on-screen text element, the audience (viewers from Latin America; native everyday Latin American Spanish, not Spain usage, not word for word) and each line's time span; you check it against the English line by line for meaning, claims and offer and send problems back in the same chat. For provided Spanish: Do not translate, tighten or improve it. If a line is missing, cut off, or names an offer or claim that conflicts with the repo `CLAUDE.md` claims list or the current offer, do not rewrite it: record it and report it. Two exceptions, both written by StefanBrain (repo `CLAUDE.md`) with the smallest change to the provided wording, and both shown in the delivery as provided → as used: a line that names an offer that is no longer current is adjusted to the current offer (user, 2026-12-06, COM391: "translate it yourself to 60% off and holiday sale. Ill let you use Stefanbrain to adjust it"), and a line that is missing or cut off is completed. The end card and offer stickers carry the same current offer in the original's design.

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
When StefanBrain writes the Spanish (none provided): record the voice once, measure each sentence against the room before the next English sentence, and send every line that does not fit at a natural pace back to StefanBrain in the same chat with a word budget per line (room x the voice's words per second). On SPANISH3 the first draft ran 20-28 % longer than the picture; one tightening round made every sentence fit with no picture slowed. `rows.md` shows the first draft beside the line used; the delivery lists where the meaning shifted.

### 3. Voice → `edit/voice.md`
Same gender as the original, close in age and tone, and a Latin American speaker: the voice must sound like someone from Latin America, never like someone from Spain (user, 2026-12-09: "change the voiceover to sound like someone from latin america rather than someone from Spain. Our viewers are from latin america"). Reject any voice with Spain markers: "c/z" spoken as "th", the hissed Castilian "s", "vosotros" forms. Prefer a neutral Latin American or Mexican accent; write the accent of the chosen voice in `edit/voice.md`. Test at least three voices on the first two sentences, pick the most human one and write why. You cannot hear: say in the delivery that the voice is not confirmed by ear.

Speech-to-speech carries the source's prosody, including pitch jumps between separately recorded lines (user on DOCSWAP1, 2026-12-15: "There is a big issue here with the voiceover when the doctor is is naming the shoe brands, Her tone of voice changes"). Before using it, measure the source's per-phrase pitch (brand names, scores, offer lines); if any phrase sits far from the body, record one consistent TTS read of the whole script (same voice, one take per sentence with previous_text/next_text, speed per sentence to fit its span) and lip-sync every speaking shot to it. Pitching the source down before conversion did not hold.

Brand words and prices (Mica on COM563, 2026-12-18: "It must be HOH-kah in every version", "\"Comfortwear\": one word, said the same way every time", prices read as "ciento cincuenta / ciento sesenta y cinco / ochenta dólares"): send "Comfortwear" to the voice as one word, never split; for eleven_v3 Spanish spell Hoka "Hóhkas" ("Hokas" came out English "hawkas", "Jokas" as "Yokas"); write prices out in words. Check every brand and price per take with Whisper medium before lip-sync.

### 4. Timing
When the strategist gives a new script or a length target for the Spanish version (COM563, 2026-12-18: "need to be under 4:00"), that wins over the original's timing: use only the new lines, cut the B-roll to them, keep no line the new script dropped. The rest of this step is for a Spanish version of the same script.
The picture keeps its original timing. Fit each Spanish sentence into its original span: pad with silence when shorter; speed the voice only as far as it still sounds natural (about 185 words per minute). If a sentence still does not fit, do not drop or trim a scene and do not rewrite the line: slow that sentence's picture just enough, and list every stretched span with its factor in the delivery, with the total change in length. Tell the strategist on the first read when the provided Spanish will not fit the original length: count the provided words against the picture in the first 10 minutes (a need of ~250 wpm is the warning sign; COM498's 568 words for 136 s ran 2:54). When picture must stretch, anchor on groups of 1-4 sentences that make one visual beat rather than on single sentences: COM498's per-sentence slow-downs of 1.6-1.9x fell to 1.64x at most (mostly 1.2-1.4x). Lengthen the music bed by repeating a middle stretch with a crossfade, never by slowing it (a 0.78 tempo drags).

### 5. Picture
For a presenter swap on a Spanish ad (a new person on camera, as on DOCSWAP1), follow `.claude/skills/dr-video-editing/references/presenter_swap.md` together with this skill's voice and mouthing rules.

Unchanged: same shots, in-points, cuts, transitions, speed (apart from step 4), music stem at its original level, sound effects. Do not add b-roll, swap shots, restyle or "fix" the original. **Anyone speaking on camera must mouth the Spanish, not the English** (user, 2026-12-09: "ensure that the avatar is mouthing the lines in spanish and not english. That's crucial"). This applies to every shot where a mouth is seen speaking: avatar, doctor, presenter, UGC, picture-in-picture. How:
- Re-sync the mouth of the original shot to the final Spanish voice with a video lip-sync model (video + audio in, same video out with only the mouth area changed). The face, framing, background, clothes, gestures, cut points and length of the shot stay the original's. Do not regenerate the person or the shot from a keyframe: that changed the doctor on COM391 v1 and was rejected ("Keep the EXACT ad the same").
- Lip-sync last: after the Spanish voice and every stretch factor are final, because a new take or timing changes every mouth shape. Work on the caption-free clean plate, then put the Spanish text on top.
- If the avatar was generated by us and its keyframe and settings are in the project, re-running the same avatar model on the same keyframe with the Spanish audio is allowed, provided the result matches the original shot side by side.
- Check each lip-synced clip at 3 fps for teeth, jaw and face-edge glitches and beside the original for identity. A shot the model cannot do cleanly (mouth covered, extreme profile, very small face) is listed in the delivery with its time; do not deliver English mouthing without saying so.
- Skechers shots reused from the original get the logo blur even when the original showed the logo (`dr-video-editing/references/skechers_blur.md`; user on DOCSWAP1, 2026-12-15: "Can you blur skechers go walk the S in the logo"). Check every Skechers cut-out and shot before the first review.
- Run a frame-difference jump scan on every lip-synced clip as well (`presenter_swap.md` step 4).
- Before any lip-sync, run Whisper medium on every take and compare numbers and prices word by word: eleven_v3 read "$165" ("ciento sesenta y cinco dólares") as "ciento cinco" and Whisper small missed it (COM563 retro). Volcengine "server busy": a retry loop got every job through on the first retry (COM498 `gen/lip/retry.sh`). A small face (the doctor under an animation) can be cropped and upscaled 2x before lip-sync and pasted back.
- No lip-sync model reachable or none gives a clean result: stop and tell the dispatcher before delivering. This rule is not optional.

### 6. Text
Each Spanish text element takes the original element's position, font, size, colour, box, case, alignment, line count and timing. When the Spanish is longer, keep the style and position and reduce the size only as far as needed to fit the same box or line count; list those elements. The English text must be completely gone: where the original has burned-in text, cover or remove it so no English shows, without a box that is visibly bigger than the original's. Graphics with text (lower thirds, stickers, end card) are rebuilt in Spanish in the same design.

**No visible blur or patch where English was removed** (user, 2026-12-08, SPANISH3: "Only 1 issue was the blur effect that you left on the Traveling Spanish ad where we can visibly see the blur"). A smudge left by inpainting is a fault, exactly like leftover English. How each kind of text is covered:
- Captions on a label (white or dark box): the Spanish label covers the English label; inside a dark translucent label, inpaint the letters only (the label is flat, so nothing shows). Keep the label inside the frame.
- Captions drawn straight on the footage (outline text, no label): build a clean plate first (`spanish3/cleanband.py`): fill the letters with real picture from nearby frames that show a different caption (a presenter layer continues across cuts; b-roll only inside its shot), accept a source only where it agrees with this frame around the letters, and only then fall back to a spatial fill with the neighbouring grain copied in. Give the Spanish caption the original's soft shadow and the English caption's width so it sits over the same picture.
- Graphics on a flat or soft ground (title boxes, tickets, cards): solid or smoothed plate in the ground's own colour. Graphics with a glow (banners): redraw the glow under the Spanish. Small words inside a sticker ("OFF"): a clean shape in the sticker's own style (white pill), never a ragged inpaint.
- Animated intros (end cards that fade, zoom, slide or spin in): track each piece and replace it with the same motion and opacity.
- Original captions copied rather than redrawn (user on DOCSWAP1, 2026-12-15: "Certain times, the caption is glitching as well. Example: 0:20. This happens many time in the video."): build masks per caption state, never per OCR sample (merge a line's words into one box; one box per state, tightened to its white region; `ads/video/projects/docswap1/edit/capstates.py`). Before the render, check one tile per state on a neutral ground and the frames on each side of every caption change.
- Text printed in the footage itself (website screenshots, cards, calendars, shoe boxes) is footage: leave it, exclude its region from caption detection, and report it.

### 7. Checks → `edit/checks.md`
| # | Check | Pass |
|---|---|---|
| 1 | Cut list of the Spanish version beside the original's | Same shots, same order; any stretched span listed |
| 2 | One frame per text element, original beside Spanish | Same position, style, size (or listed), line count, timing |
| 3 | OCR of the finished cut for leftover English (`com391/edit/qa_english.py`) on every 5th frame, not every 10th: leaks at caption changes and dissolves last 1-2 frames (COM391 v2, SPANISH3) | None |
| 4 | Transcription of the Spanish voice against the provided words | Word for word |
| 5 | Voice gender, tone and accent beside the original | Same gender; Latin American accent, no Spain markers (check the voice's accent label and listen for "th" on c/z in the transcription test words such as "zapatos", "gracias"); stated as not confirmed by ear |
| 6 | Music and loudness beside the original | Same bed, same balance |
| 7 | Whole cut watched beside the original once more | Nothing differs but voice, text and the speakers' mouths |
| 9 | Every shot with a speaking mouth, at 3 fps and beside the original | Mouth follows the Spanish words; same person, no glitches; exceptions listed with times |
| 8 | Every place where English was removed, looked at at full size and in motion: crops of the covered region at output resolution for every caption style and every graphic, original beside Spanish, on at least 3 consecutive frames each and on every shot where the caption sits on moving footage (`spanish3/qa_cover.py`) | No smudge, blur, ghost of the English, ragged edge or clipped label visible; anything that cannot be made clean is listed in the delivery, not shipped silently |

### 8. Delivery
Masters are 1080x1920 even when the original is smaller (user, 2026-12-08: "kind of blurry. Can you upscale it?"): enlarge the finished frame and draw the Spanish captions at the output resolution (`render.py` with `UPSCALE=1.5` writes the 720 and the 1080 master in one pass); say what the source resolution was. Drive's player shows 360p until Google has processed an upload: tell the user to download to judge quality.
Review platform, Drive folder "(in review)", card to In Review, Notion comment: the review link, the voice chosen, stretched spans, text elements resized, lines that differ from the provided Spanish and why, claims or offer conflicts found in the provided words, words not confirmed by ear. Mechanics (review rows, Drive scripts, board stages) are in `.claude/skills/dr-video-editing/references/board_workflow.md` and `review_platform.md`.

## Tools
- Original cut with our engine (`ads/video/projects/<code>/edit` exists): copy that project, keep its shot list and in-points, replace the voice script and the text strings. Rebuild from the original EDL rather than covering captions on the master: same sources and in-points, each cut anchored on the matching Spanish words (`ads/video/projects/com563/edit/edl563.py`), so no English pixels ever exist; Kie volcengine on the original kling renders gives mouth-only Spanish at ~8 credits/s. Copy the source project's `.gitignore` before the first commit (COM563 committed a 528 MB master and pushes timed out until it was amended).
- Captions on labels over a finished MP4: size each Spanish label to the union of the English labels under that Spanish caption (COM498: no clean plate needed for 100 captions); where a lone word touches white shoes or walls and is not detected, borrow the nearest detected frame. Limit each graphic detector to its known time window (a later blue shot was taken for the navy headline). Paint English out under an end card with inpaint + scrim, not a median fill (grey patch); over a drawn animation label inpaint only the letters, not a rectangle.
- Only a finished MP4 exists: `ads/video/projects/com391/edit` is a working example (`transcribe_ref.py`, `ocr_ref.py`, `rows.py`, `build.py`, `make_vo_es.py`, `mix.py`, `qa_english.py`). Separate the voice from the music with Demucs and keep the music stem.
- Only a finished MP4 exists, several ads or no Spanish provided: `ads/video/projects/spanish3` is the current pipeline, one set of scripts for any ad (README.md there lists the order): `ocr_ref.py` + `elements.py` (every caption with its words, lines, box, style and frames; footage text excluded by region), StefanBrain brief (`build_brief*.txt`, answers in `stefanbrain/`), `voicetest.py` (voices chosen by pitch and transcription), `make_vo.py` (one take per sentence), `mix.py`, `cleanband.py`, `gfx.py` + `gfx_specs.py` (static, tracked and animated graphics, ribbons, end-card intros), `render.py`, `qa_english.py`, `qa_cover.py`, `checks.py`. Its retro (`feedback/2026-12-08_SPANISH3_retro.md`) lists the traps.
- Voiceover: ElevenLabs `eleven_v3` with `language_code: "es"`. The key cannot read the voice library, so only stock voices can be tried; try only voices whose label says Latin American (Mexican, Colombian, neutral Latin American), never a Spain/Castilian one; choose by measurement (median pitch and pitch movement against the original, whisper word match) and say it is not confirmed by ear.

## When the user gives feedback
**When the user corrects you** (user, 2026-12-20: "When I correct you: fix it, find the instruction that caused it, and write the new rule into your skill file. In the same answer"). Do all of this in the same turn, before you reply: (1) fix it; (2) find the instruction that caused the mistake, i.e. the line in a skill file, reference, brief template or prompt you followed, and quote it with its file and line (if none existed, name the gap that let it through); (3) rewrite that instruction, or add the new rule, in the skill file where the step is done (SKILL.md, house_style.md or the reference that step reads), as a gate or check rather than a note at the bottom; (4) log the note in `feedback/<date>_<CODE>_<slug>.md` (quote, cause, fix, rule, where it now lives), then commit and push at once. Your answer states all three: what you fixed, the instruction that caused it, and the rule you wrote (file and line). The rule itself never waits for the nightly merge; only the ledger entry does. Their newest instruction wins over anything written here.

## Weekly update
Every Monday after the ad-account deep dive the dispatcher notes here which English winners are worth a Spanish version and how the live Spanish ads performed (`.claude/skills/dr-video-editing/references/weekly_update.md`). Rules in this skill change only from the user's notes.

### Week ending 2026-12-06 (deep dive; written 2026-12-07)
- Live Spanish: COM225 Spanish /10 ladder 1.73 → 1.46 ROAS, new-customer CPA $78. Its VO still says 45 días and it lands on the teachers page. A Spanish VO that says 45 días is a stale offer line: fix it in any re-edit (ledger 2026-12-07 stale-offer rule; offer audit in dr-video-editing house_style).
- English winners worth a Spanish version: JULYWK3 NurseNotRunners (cheapest new customers, $40, 2.95; no presenter, so only VO and on-screen text change) and Kyro390v1_H5 nurse scorecard ($53, 1.95; the AI doctor's speech would need a Spanish lip-synced take). COM498 (COM55 Spanish) is already in Writing.
- Iteration idea 5 in `.claude/skills/dr-video-editing/references/iteration_playbook.md` retells COM225 for kitchen, factory and housekeeping workers: that changes the persona and b-roll, which this skill's "the ad stays exactly the same" rule does not cover, so it needs the user's OK first.
- This week's Spanish notes are the four 2026-12-06 files in feedback/ (COM391 offer lines, v2 rebuild, Spanish as its own skill); SKILL.md already cites COM391. No rule changes.

### Week ending 2026-12-13 (deep dive; written 2026-12-14)
- Live Spanish: COM225 Spanish 1.46 → 1.35 on $3,905 (the #2 spender; hook 39.8 %, hold 27.9 %, CPM about half the account's). Its VO still says "45 días" while its end card says 30, the end card is in English, and it still lands on the teachers page (fifth week). SPANISH3 Seniors ES 1.00 on $163 (hook 37.9 %). The other two SPANISH3 ads did not reach $100.
- The deep dive's bet 2 is a COM225 recut (a nurse call-out before the first score; iteration_playbook entry 2) and bet 5 a Spanish COM320_HO1 avatar teardown (entry 9). Both put an on-camera doctor in Spanish, so both need the two 2026-12-09 rules: a Latin American voice and the speaker mouthing the Spanish. The mouth-only lip-sync method is still untested on our accounts: test it on one shot before quoting a delivery date.
- English winners worth a Spanish version this week: COM483 (2.89, doctor keyed, Disney plus-size; the deep dive's horizontal grid lists it), JULYWK3 NurseNotRunners (2.78 three weeks running; no presenter, so only VO and text change, the cheapest to make). Kyro390v1_H5 fell to 1.22, so it drops off last week's list.
- Notes this week: the two 2026-12-09 rules (Latin American voice; speakers mouth the Spanish) are already in this file (step 3, step 5, checks 5 and 9). No new Spanish notes since. No rule changes.
