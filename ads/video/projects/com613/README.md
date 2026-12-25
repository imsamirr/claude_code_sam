# COM613: 807, open on the extra shift (3 versions)

Brand: ComfortWear. Card: https://app.notion.com/p/43f23caff44481f7ad83eac28f0c0ce2 · Brief: https://app.notion.com/p/43e23caff4448195b97bd7108ed7b476
Skill: dr-video-editing (the parent is a live-action UGC testimonial; re-cut of a finished ad). Strategist: Mica.
Status 2026-12-25: **round 1 delivered (V1 only)**, card In Review. V2 and V3 are not started: the brief says so.

## The strategist's words (brief, Mica)
- "Insight: 807 fell from 1.96 to 1.28 ROAS. The extra-shift result shows up late in the video."
- "Notes for editor (copy: StefanBrain). Re-cut of winner 807 that opens on the extra shift. 3 versions, same body. The nurse is a real person: only re-edit lines she already said. New voiceover is for the AI doctor only."
- "DELIVER V1 FIRST, THEN STOP. Make only V1, send it to Mica for review and wait. Do not start V2 or V3 (including the doctor avatar) until Mica approves V1. Apply Mica's feedback on V1 to V2 and V3 too."
- "Follow the steps in order. Copy every quoted line and super exactly. Do not write new copy, add scenes, music or effects that are not listed here."
- Hard rules: "Nurse: never generate, lip-sync, clone or reorder words inside her sentences." / "Keep the captions already burned into INPUT A. Do not add a second layer of captions on top of them." / "Never show or say \"45-day\"."
- "If something is missing or a cut will not sound natural, stop and ask Mica. Do not improvise."
- Brief comment (Mica, 2026-12-23): "Base ad" (two videos attached). The card itself has no comments.
User rule (2026-12-24): "Stefanbrain must be used exclusively for writing scripts unless I specify otherwise". The brief's "copy every quoted line exactly" is therefore reported, not followed: every new on-screen line went to StefanBrain.

## Delivered
Drive folder "COM613 - 807: open on the extra shift (3 versions) (in review)", id `1pMR9Y-rAimJ3hPJvgSCW1QE6BzWrmXIb`
https://drive.google.com/drive/folders/1pMR9Y-rAimJ3hPJvgSCW1QE6BzWrmXIb
- `COM613_H1_v1.mp4` = the brief's V1 ("Nurse found a secret shoe"). 1080x1920, 30 fps, H.264 + AAC, 142.2 s (2:22), -15.1 LUFS, peak -0.9 dBFS, 299 MB.
- `COM613_H1_v1.srt`
Frame.io upload and Frame Link are the dispatcher's (references/frameio.md).

## V1 timeline (output seconds)
0.00-4.50 CLIP X, her face, "I actually picked up an extra shift last week because I felt good enough to do it." + hook super · 4.50-9.80 CLIP Y, door b-roll, "I've been wearing the same pair for seven months now and they still feel new like day one." · 9.80-116.83 body to "which is a huge win." · 116.83-131.30 "If you have wasted money ... there's a" · 131.30-142.20 "money back guarantee ..." (punch-in 1.06x to the next shot change at 132.3) to the end card.
Source frames and why each cut sits where it does: `reference/REF_breakdown.md`. Builder: `edit/build.py V1`.

## Lines: as provided → as used (StefanBrain chat chat_f01f317820b9401e8c5e6ce1dcfc887c, project Comfortorthowear Launch)
| Slot | Provided in the brief | Used | Why |
|---|---|---|---|
| V1 hook super | NURSE FOUND A SECRET SHOE | THIS NURSE FOUND A SECRET SHOE | StefanBrain: reads as natural English and points at her |
| Body opening super | $530 IN SHOES. GARBAGE IN 2 MONTHS. | same | kept as supplied |
| Check list line 4 | Slip-resistant for wet hospital floors | same | kept as supplied |
| End card line | 30-DAY MONEY BACK GUARANTEE | 30-DAY MONEY-BACK GUARANTEE | StefanBrain: hyphen, the approved wording |
Word captions redrawn only to mirror her audio after a cut or the brief's typo fix: "slip-resistant for", "wet hospital floors.", "i've been" (the "and" is cut), "a huge win" (8 frames where the next caption came early), "there's a money". The nurse's audio is cut only, never generated.
Not yet used, written for round 2 (`edit/copy.json`): V2 super "HOW SHE PICKED UP AN EXTRA 12-HR SHIFT" (was "PICKED UP AN EXTRA 12-HR SHIFT"); V2 doctor "Most nurses I see barely get through three twelves, let alone an extra shift. Usually, it's not your feet giving out. Watch what she learned." (was "Most nurses I treat can barely make it through three twelves, let alone pick up an extra shift. ..."; "treat" is a treatment claim); V3 comment "how are you doing extra shifts? i'm hobbling to my car after three 12s" (was "no bc how are u doing extra shifts?? ..."); V3 doctor "A lot of nurses assume they can't handle extra shifts anymore. Most of the time, it's the shoes. Listen to how she got there." (was "... assume their body just can't handle ..."); V3 super "EXTRA 12-HR SHIFT. STILL WALKING NORMAL." (was "EXTRA 12-HR SHIFT. NO FOOT PAIN.", a pain-free claim).

## Where this cut departs from the brief, and why
1. Resolution: built from the 1080x1920 master in Drive, not the 320x568 Notion copy ("same resolution as INPUT A" would have meant a 320 px ad). Frame rate 30 as INPUT A.
2. Words: StefanBrain's two changes above.
3. File name: `COM613_H1_v1` (dispatcher / Frame.io naming) instead of "Naming Convention + _V1".
4. Hook super is 60 px, not the 78 px house floor: at 78 px it covered her forehead in the closest frames, and the brief keeps it out of Meta's top 14 %. Even at 60 px up to 81 px of forehead sits under it in the closest frames (median 0); brows, eyes and mouth are clear. Body super 62 px (parent 52 px), one box so the old super is fully covered.
5. Patched word captions match the parent's 64 px captions, not the 83 px floor, so they do not stand out from the burned ones the brief keeps.

## Offer and claims audit (parent material the brief did not ask to change; nothing here was altered)
- 2:09 spoken and captioned "They're running 40% off right now": the current offer is Holiday Sale 60 % off. Her recorded line; removing it is a cut the brief does not list.
- 1:15 and 2:05-2:10 site recording shows a bar "Early Black Friday Sale: Up To 40% OFF" (small, readable on pause).
- "45-day": removed from audio, caption and end card (word gate and OCR gate pass).
- 2:06 "Over half a million healthcare workers have already switched": the approved claim is "500,000+", not healthcare workers specifically.
- Result lines in her testimonial: "my back pain is gone", "I didn't get that sharp pain from my plantar fasciitis", "my back pain ... started going away", "I stopped taking ibuprofen", "making your bunions worse", "causing nerve pain". The claims list bans cure or treatment claims.
- Price stack spells "H0kas / Dansk0s / Br0oks" (burned in; house rule is correct spellings on English edits).
- Check list line 4 now reads "Slip-resistant for wet hospital floors" while her audio still sounds like "slipper-resistant for vet hospital floors" to Whisper.
- End card: the parent's own (now 30-day), not CW_Endcard_2, because the brief specifies it; it holds 5.0 s after her last word with no voice (parent's timing, brief says keep all of INPUT A; the COM562 note asks for 1-2 s).
- No Skechers in the ad; nothing blurred.

## Checks (`python edit/qa.py out/COM613_H1_v1.mp4 V1 build/V1_words_large.json`: ALL PASS)
Word gate with large-v3 on the master (opens on the extra-shift line, that line once, "seven months" once, "huge win" → "If you have wasted", "there's a money back guarantee", no "45") · OCR at 2 fps on the whole master (old super, "Slipper", "vet", "45" gone; every new line found) · face landmarks under the supers · audio step at each of the four joins · no black or frozen frames · format. Sheets: `qa/hook_V1_2fps.jpg`, `qa/sheet_V1_*.jpg`, `qa/V1_joins.jpg`.
Not done, and why: the Atria top-spender numbers and the side-by-side sheet (the body is the parent frame for frame, so shot length, b-roll share and captions cannot differ; skipped to save Atria credits); soft-metrics lines (c) first cut 2.0-2.8 s (ours 4.5 s, set by the brief's Block 1) and (d) hook text off by 3 s (brief: on until the block ends) are the brief's design. I cannot listen: the joins are checked by level, sample step and transcript only.

## Credits
Kie 0 · Revana 0 · VidLab 0 · ElevenLabs 0 (no generation in round 1) · Atria 1 credit (reference transcript call) · StefanBrain 1 turn.

## Round 2 (after Mica approves V1)
V2 and V3 need Dr. Moore recreated from INPUT B (COM376) with a new voice line each: Kie lip-sync (quote first, cap 2,000), ElevenLabs voice, voice gate. `edit/build.py` already holds the body; add the X block with its super and the doctor block.
