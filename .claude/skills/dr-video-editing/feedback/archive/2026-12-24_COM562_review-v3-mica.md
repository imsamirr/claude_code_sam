Brand: ComfortWear
date: 2026-12-24 (comment of 2026-12-23 14:22 UTC)
task: COM562 v3 (H1-H3; timestamps from V3), Revision Round 2
source: Notion card comment by Mica (strategist), relayed verbatim by the dispatcher. Fixed in v4 (95.0 s), Drive folder 1WJugbjucpba3G8nKCgodC1vrOGvkZ3HL, files COM562_H{1,2,3}_v4.mp4 + .srt.
H = `.claude/skills/dr-video-editing/references/house_style.md` (line numbers after this commit; "was" = before it). B3 = `ads/video/projects/com562/edit/build.py` as it stood for v3.

## Must fix
1. quote: "Glitch at ~0:37 (Vionic): leftover text ("Toe box … narrow") shows behind the "4/10". Remove it completely."
   fix: COM55's burned caption survived inside the Vionic lip-sync clip, softened to grey; `clean_caption_soft` now removes it on every lip-sync frame. OCR of the v4 master at 2 fps: no text that is not ours.
   cause: H was:59 scoped the OCR text gate to "Every TikTok/YouTube/Drive ... clip", so a cut made from a parent ad never ran it; B3:154 detected caption text as `white = band.min(2) > 200`, which a lip-sync model's softened text fails.
   rule: H:61 "The OCR gate runs on every master, whatever its sources" + clean the caption before lip-sync or with a detector that does not need pure white; SKILL.md:44 "Master gates by script, on every master".
2. quote: "Doctor cutout/neckline (0:03–0:51): there's a jagged notch on the left side of her V-neck. Clean it up in every doctor shot."
   fix: the scrub patch follows each side of the V-neck on every frame (template match, sub-pixel, smoothed), wider feather; checked on an enlarged neck crop of every rival shot and five frames of one clip.
   cause: H was:163 "A patch on a presenter's body is one sharp frame, aligned and grade-matched once per clip" (the v3 fix for the user's "shaky" note): a still patch on a moving body steps across the neckline.
   rule: H:167 rewritten: the patch must follow her (tracked to the outfit edge beside it, smoothed), or the new cut-out covers the old one.
3. quote: "Competitor logos: only Skechers is blurred. Blur the logos on Hoka, New Balance, Brooks, Vionic and Ortho Feet too. Make the Skechers blur cleaner, as it currently looks like a smudge."
   fix: other brands NOT blurred (user rule 2026-12-14 and 2026-12-17 on this card: "ONly shoe that needs logo to be blurred is Skechers"); said so on the card and listed for the user. Skechers: new whole cut-out with plain mesh where the logos were and a light feathered blur over those places.
   cause: skechers_blur.md step 6 (from COM569, 2026-12-17) spoke only of patches we make; COM562 reused COM55's own burned blur (README v1: "Skechers is COM55's cut-out with only the logo blurred"). Same note twice in a week: the rule failed.
   rule: skechers_blur.md:26 step 7 "A blur burned into a parent ad's Skechers cut-out is never reused".
4. quote: "Badges covering faces: move "500,000+ Women Switched" (~1:24) and "HSA/FSA Eligible" (~1:31) so they don't cover the women's heads or faces."
   fix: 500,000+ below the walker and above the caption; HSA/FSA on a legs-only shot; seal top right, gone before the face close-up; face detector under every overlay box: no hits.
   cause: no rule existed for badges, stickers and seals (H had face rules for hook text and captions only); B3:513/519 centred every badge at y 360-380 whatever the shot.
   rule: H:53 "No overlay on a face" with the detector check (`com562/edit/qa_v4.py` gate 3).
5. quote: "Blurred patch at 1:05–1:07 (toe box shot, bottom left): crop it out or use a clean clip."
   fix: the patch was the inpaint smear where COM55's caption was painted out over the rug; the letter strokes are now replaced by the same rug from 175 px higher, sharp.
   cause: B3:171-180 `clean_caption_band` (inpaint of a dilated text box) on a patterned background; no rule said to look at what the clean-up leaves.
   rule: H:61, last sentences (stroke-only mask and texture clone, or a clean clip).
6. quote: "End card: the red arrow overlaps the "SHOP NOW" button. Move the arrow below it."
   fix: rows laid out top to bottom, arrow under the button, all inside 4:5.
   cause: B3:380-381 placed the button at y 1360 (about 150 px tall) and the arrow at y 1475; nobody added the heights. No rule on end-card overlaps.
   rule: H:144 "No end-card element overlaps another ... look at the end-card still before render".

## Voiceover and captions
1. quote: "~0:42: make sure the VO says "cramming your toes together". It may be saying "jamming""
   fix: it did say "jamming" to large-v3 (the raw take says "cramming"); the pause trim cut the onset. Trim now keeps 0.07 s before a word after a pause, same line length; large-v3 on the line and on the master: "cramming".
   cause: `com562/edit/make_vo.py:23` (v3) `pieces.append(a[int(s*sr): ...])` cut at Whisper's word start; H Voice gate asked for a "Whisper medium word check", and small/medium pass a clipped word from context.
   rule: H:157 "Word check on the FINAL audio, with the large model"; H:158 "Word gate on the master".
2. quote: "~1:42: add the caption "The link is below" on the end card."
   fix: captioned under the arrow (her words verbatim; the VO's own line).
   cause: H "no captions over the hook card or the end card" (Captions) made the engine stop captions at the end card.
   rule: H:144 "The spoken CTA is captioned on the end card when the reviewer asks".
3. quote: "Keep the captions in a consistent position during the b-roll. They currently jump between the top, middle and bottom."
   fix: one caption y in the b-roll (1385); low subjects reframed instead. OCR of the master: every b-roll caption line between y 1340 and 1448.
   cause: H was:51 already said "the caption stays low ... reframe the shot"; B3:56 gave every b-roll shot its own `cap_y` (520 / 760 / 1385) and B3:532 moved the offer captions to 1560. An existing rule not followed, so it is now measured.
   rule: H:52 "One caption position per section, measured" (`qa_v4.py` gate 2).

## Pacing
1. quote: "The video is 1:48, while the COM55 reference is around 1:16. Please tighten it to about 1:30: cut the pauses between lines and speed up the voiceover slightly (around 1.1x), as long as it still sounds natural."
   fix: 1.1x on voice and doctor footage (one interpolation pass, no repeated frames), 0.05 s between lines. Result 95.0 s; read 214 wpm in the presenter section (COM55 206), 193 in the b-roll. Not pushed to 1.15x for 1:31: reported as a decision.
   cause: H "Reveal timing" asks to measure the base ad's wpm on day one; v1 measured nothing against COM55's length and set `GAP = 0.12` (B3:27).
   rule: H:159 "Length against the parent, on the plan".
2. quote: "Cut the pause at ~1:17 (almost 1s)."
   fix: the 0.85 s hold after "Slip-resistant sole." is gone; one wet-floor shot covers the line.
   cause: B3:39 `("o", 57.52, 58.74, None, 0.85)`, added in v2 so two shots could read.
   rule: H:159 (a gap over 0.1 s is fixed on the plan or reported).
3. quote: "The end card stays on screen about 5s, the last 3 with no voice. Trim it to 1–2s after the VO ends."
   fix: the file ends 1.7 s after the last word.
   cause: H was:142 "held through the spoken CTA line plus 3–7 s (COM451: 10 s)" and B3:79 `END_HOLD = 4.0`. The COM538 retro line (H End card, 2026-12-23) spoke only of a silent borrowed end card.
   rule: H:144 "plus 1-2 s after the last spoken word" (`qa_v4.py` gate 4).

## B-roll to replace (all six: one cause, one rule)
quotes: "0:58 "Firm arch support": she's pointing at the side of the shoe. Show hands pressing the built-in arch support inside it." / "1:02–1:04: the walking clip is blurry and shaky. Use a sharp shot of a woman's foot stepping down." / "1:08–1:09 "stiff arthritic joints": the dancing clip doesn't match. Use a close-up of feet relaxing or walking comfortably in the shoes." / "1:10–1:11: the black-and-white pain clip with the red glow plays while we describe the benefit. Replace it with a positive product shot." / "1:12–1:15 "Lightweight": instead of the scale (the numbers are confusing), show the shoe lifted with two fingers." / "1:18–1:20 "Stretch knit": she's adjusting the laces. Show hands stretching the knit upper."
fix: `ads/video/projects/com562/qa/visual_ticks.md`, one row per action with the clip and what its frame shows: fingers on the insole inside the shoe, then a thumb pressing the insole's arch; a steady low-angle foot stepping down; feet relaxing in the shoes; a smiling woman holding the navy shoe; the shoe lifted with two fingers (generated from real product frames: no real footage of that action); two hands pulling the knit collar open.
cause: H was:119 "The brief's per-cut "Search" / per-part "Visual" lines are a shot list: tick each one on the contact sheet before delivery" existed since Mica's v1 note on this same ad; v2 ticked it from file names ("arch support with fingers.mov", "stretching knit upper.mov") and thumbnails, and three of the brief's part-5 actions were never on screen. Same note twice: the rule failed.
rule: H:121 "This came back on the same ad two rounds later ..." (`qa/visual_ticks.md` with a full-size frame per action; a file name is not evidence; no problem or stylised pain footage under a benefit line; every new clip sharp and steady at full size).

scope: all live-action (iterations of a parent with burned captions and overlays, presenter cut-outs, offer overlays, end cards, cloned voice)
