Brand: ComfortWear
date: 2026-12-24 (comments left 2026-12-24 00:26-00:36 UTC)
task: COM467 v1 (3D animated neighbour story, 3 hooks), Frame.io project COM467_Claude_RetiredWomanCartoon https://next.frame.io/project/fad328a1-8a8f-43a7-b48b-47c24e656e27
source: Frame.io comments, read by the nightly run 2026-12-24. Author on every comment: ComfortWear Team <editingteam@comfortorthowear.com> (the shared Frame.io account). The user's "Left notes" comment on the Notion card followed at 00:36 UTC, so these are read as the user's (Samir's) notes.
Timecodes are source SMPTE at 30 fps (HH:MM:SS:FF). H2 has no comments. Body notes on H1 apply to all three hooks (shared body; shift by each hook's length). Status: CLOSED by the COM467 editor 2026-12-24 (v2). Was: every entry is closed by the editor of v2 (dr-video-editing/references/frameio.md "Learn from every Frame.io comment").
scope: animation

## 1. COM467_H1_v1.mp4 (file 2ae4909c-c62f-45bc-bf2e-f89935c54de5) · 00:01:30:13 (1:30.4)
- author: ComfortWear Team (shared account), 2026-12-24 00:26 UTC
- comment id: ac6f3694-ef12-4521-8432-f6134d1125de
- quote: "Can you pronounce it like "Hokas""
- on screen: the hallway shot of the three rival shoes in a row (Hoka, grey slip-on, Nike), caption "Skechers, and Nikes,"; the voice has just said the rival names and "Hokas" sounds like "Hokus"
- changed: v2: the voice gets the word as written ("Hokas") in the body and "Hoh-kahz" in Hook 3; the first body half and Hook 3 re-recorded, three takes each, and only takes that two transcribers both write as Hokas/Hoka's/Hocas were eligible (body take 3, Hook 3 take 2; build/brandword.json). No words changed.
- cause: cartoon-ads/SKILL.md Gate 7, old line "Run two different transcription passes; where a word is in doubt, respell it phonetically and regenerate. You cannot hear: say in the delivery which words nobody has confirmed by ear": it let a failed word be listed instead of fixed. Also ads/video/projects/com467/edit/make_vo.py say(): the respelling "Hoh-kuhs" copied from COM508.
- rule written: cartoon-ads/SKILL.md:103 (Brand-word gate) and references/checks.md:26 (check 20); tool ads/video/projects/com467/edit/brandword.py; pick_vo.py only picks passing takes.

## 2. COM467_H1_v1.mp4 (file 2ae4909c-c62f-45bc-bf2e-f89935c54de5) · 00:01:43:06 (1:43.2)
- author: ComfortWear Team (shared account), 2026-12-24 00:27 UTC
- comment id: 6a17f9c6-f980-4aba-b60c-6f97b31f2ea5
- quote: "This is not realistic at all. The doctor should take out the insole from the Hoka shoes and show that its completely flat"
- on screen: the podiatrist, waist up, squeezing an unbranded white sneaker whose sole squashes like a sponge, caption "flattens out under your weight,"
- changed: v2: new shot b23: the podiatrist in her white coat holds the Hoka Bondi (wordmark readable) and pulls its insole out; it is thin and completely flat. The next two lines stay on that Hoka: the flat insole laid on the counter and her finger on its heel end (b24), then her hands pinching the Hoka's narrow front (b25). The skeleton model and the white stand-in shoe are gone.
- cause: my own scene direction, ads/video/projects/com467/edit/scenes467.py rows b23_foam and b24_model (v1), which followed dr-video-editing/references/house_style.md:103 ("a thumb pressed into the worn rival foam") with a generic shoe; cartoon-ads Gate 5 already said a rival's failure shows its insole going flat and I did not build it that way.
- rule written: cartoon-ads/SKILL.md:78 (a rival's failure is shown on that rival's own shoe: insole out, flat) and references/checks.md:27 (check 21).

## 3. COM467_H1_v1.mp4 (file 2ae4909c-c62f-45bc-bf2e-f89935c54de5) · 00:01:48:24 (1:48.8)
- author: ComfortWear Team (shared account), 2026-12-24 00:27 UTC
- comment id: fcf60b7d-08d2-4dde-ae0d-5823d556868b
- quote: "Why is there 3 hands here? "
- on screen: the counter close-up with the foot-skeleton model: one hand on top of the model, one pointing finger, and a third forearm in a white sleeve coming in from the right, caption "and a narrow toe box squeezes"
- changed: v2: the shot is replaced (b24, b25 above); every hands-only close-up now says "exactly two hands, both hers, forearms from the frame edge" in the keyframe and motion prompts and was counted frame by frame on its scan sheet (build/scan_v2a.jpg, scan_v2c.jpg): two hands in every frame. All other v1 shots with hands were recounted on the v1 scan sheets: no other miscount.
- cause: no rule existed: cartoon-ads/references/checks.md check 3 lists "extra fingers" but no hand or arm count, and my clip log (com467/edit/takes.md) accepted b24_model.
- rule written: cartoon-ads/SKILL.md:88 (Hands, wardrobe, limbs: count before a clip is accepted) and references/checks.md:25 (check 19).

## 4. COM467_H1_v1.mp4 (file 2ae4909c-c62f-45bc-bf2e-f89935c54de5) · 00:01:59:18 (1:59.6)
- author: ComfortWear Team (shared account), 2026-12-24 00:27 UTC
- comment id: bb89e9d6-fedd-4fde-b29a-b86fa468cdeb
- quote: "Doctors lab coat dissapeared. Can you fix"
- on screen: the two-shot where the podiatrist hands Brenda the navy shoe: she is in the teal blouse only, the white coat she wears in every other shot is missing, caption "feet,"
- changed: v2: b27 re-made with the coat named in the prompt in capitals (Kling 3.0 pro after Veo refused it twice); the coat is on in every podiatrist shot of the scene (b21, b22, b23, b26, b27). Also found on the same pass: her hands in the kept insole close-up (b28) were lighter than her skin, so b28 was re-made with matching hands.
- cause: an existing rule that failed: cartoon-ads/references/checks.md check 4 (continuity: "what each wears") was in force and my edit/checks.md said "outfits hold"; the coat was only on the character sheet and in the shared POD description, and I did not lay the scene's shots side by side.
- rule written: replaced with a stronger check: cartoon-ads/SKILL.md:88 (signature garment named in every keyframe prompt; all shots of one scene side by side) and references/checks.md:25 (check 19).

## 5. COM467_H1_v1.mp4 (file 2ae4909c-c62f-45bc-bf2e-f89935c54de5) · 00:02:16:04 (2:16.1)
- author: ComfortWear Team (shared account), 2026-12-24 00:28 UTC
- comment id: 4e37f901-f458-45a2-9ced-7b7b6a173e86
- quote: "put our website page here on her ipad: https://comfortorthowear.com/products/comfortwear-ortho-stretch-cushion-shoes-of1 "
- on screen: over the narrator's shoulder: a tablet with a generated picture of a burgundy shoe and a green button, no real page, caption "my own pair in Burgundy that"
- changed: v2: the tablet shows a live capture of https://comfortorthowear.com/products/comfortwear-ortho-stretch-cushion-shoes-of1 taken 2026-12-24 (Burgundy/"Red" selected, countdown bar cropped off), pinned frame by frame onto a green-screen tablet clip at 1080p (edit/tablet_page.py). The capture shows the page's own price line ($150.00 / $59.95), small on screen.
- cause: my own scene direction, scenes467.py row b31_order (v1): "shows only a large photo of one burgundy shoe ... with a plain green button shape under it and no words". No rule existed for device screens in cartoon ads.
- rule written: cartoon-ads/SKILL.md:79 (a screen that shows our product shows the real page, captured and pinned in the edit) and references/checks.md:27 (check 21).

## 6. COM467_H3_v1.mp4 (file 30807b36-e1ff-4b3b-b1db-c16435295866) · 00:00:09:07 (0:09.2)
- author: ComfortWear Team (shared account), 2026-12-24 00:36 UTC
- comment id: 8a8018f1-8560-4a12-a9b9-59cb853f86df
- quote: "The leg at the top right is sort of blending with trees"
- on screen: H3: two women's legs walking past at sidewalk level (Hoka and Nike on their feet); tree foliage sits behind the upper right leg and its edge reads as part of the leg, caption "her feet, she wasn't wearing"
- changed: v2: h3_rivals re-made against open sky, road and far houses, with no trees or bushes behind or beside the legs; checked on its scan sheet (build/scan_v2a.jpg). The other legs-only shots (h3_feet, b07_navy, b29_heel, b30_toes, b34_pov) were looked at again for the same fault: none.
- cause: no rule existed: the keyframe prompt (scenes467.py row h3_rivals, v1) put the legs on the tree-lined STREET set, and no check covered a limb against a busy background.
- rule written: cartoon-ads/SKILL.md:88 (legs-only shots against plain ground, road and sky) and references/checks.md:25 (check 19).
