Brand: ComfortWear
date: 2026-12-24 (comments left 2026-12-24 00:04-00:14 UTC)
task: COM538 v1 (podcast clip, 3 hooks), Frame.io project COM538_Claude_PodcastHokasDisney https://next.frame.io/project/1187bcb4-d453-4da2-bb82-6e41ddaa705a
source: Frame.io comments, read by the nightly run 2026-12-24. Author on every comment: ComfortWear Team <editingteam@comfortorthowear.com> (the shared Frame.io account). The user's "Left notes" comment on the Notion card followed at 00:15 UTC, so these are read as the user's (Samir's) notes.
Timecodes are source SMPTE at 30 fps (HH:MM:SS:FF). H2 has no comments. Body notes on H1 apply to all three hooks (shared body; shift by each hook's length). Status: CLOSED by the editor of v2 on 2026-12-24 (was OPEN: every entry is closed by the editor of v2 (frameio.md "Learn from every Frame.io comment")). Sorted by timecode.

## 1. COM538_H1_v1.mp4 (file 072925b2-0c9b-4d14-b518-fe058c68ae1b) · 00:00:08:10 (0:08.3)
- author: ComfortWear Team (shared account), 2026-12-24 00:05 UTC
- comment id: 14a7da6f-556e-47cc-96ff-a4178140fa8a
- quote: "The background does not seem like a proper podcast studio and when the doctor comes in, the bacground seems different"
- on screen: H1 v1 0:08.3: the host, medium shot, beige wall with framed vacation prints, a suitcase shelf and string lights; Dr. Paul's shots (from 0:12.7) sit in a different room (black foam, a window, a bookshelf). Two keyframes prompted separately.
- changed: v2: one studio. A wide two-shot of a real podcast set (charcoal acoustic panels, oak slats with an LED glow, two broadcast mics on boom arms, headphones, one walnut table) was generated first and both singles and the shoe-reveal frame were derived from it as second camera angles; all 16 presenter spans re-lip-synced from them.
- cause (file:line, or "no rule existed"): no rule existed for a two-presenter set; the editor's own keyframe prompts (com538/gen/keys.json, v1) described two different walls, and the delivery check compared each presenter with the reference, never with each other.
- rule written (file:line): .claude/skills/dr-video-editing/references/house_style.md:23 (Podcast clip recipe, point 1: one wide master, singles derived from it, side-by-side background check before lip-sync).

## 2. COM538_H1_v1.mp4 (file 072925b2-0c9b-4d14-b518-fe058c68ae1b) · 00:00:14:06 (0:14.2)
- author: ComfortWear Team (shared account), 2026-12-24 00:04 UTC
- comment id: fd7e5a78-9a13-4fe3-9bbb-ef872d3668e1
- quote: "the voiceover here sounds like a robot"
- on screen: H1 v1 0:14.2: Dr. Paul on camera, "to be skeptical" (his first line; ElevenLabs "Eric", per-turn read, slowed 5 % and pause-capped).
- changed: v2: the whole conversation re-voiced in ONE eleven_v3 text-to-dialogue generation per take (the host and Dr. Paul answer each other), four candidate doctor voices, "Chris" chosen on pitch range and pause spread; no time-stretch, no pause cutting; every presenter span lip-synced again. Both speakers redone, not only this line.
- cause (file:line, or "no rule existed"): .claude/skills/dr-video-editing/references/house_style.md:153 (v1 numbering) "Voice gate ... Make at least 3 takes ... pick by numbers, recorded in the project README": a gate that was only numbers in a README; the v1 Dr. Paul takes missed its own pause-spread line on 4 of 6 turns and went to lip-sync anyway, and com538/edit/make_vo.py time-stretched 8 takes (atempo 0.88-0.95) and cut pauses to reach the wpm line. Third note of this kind (COM483, COM527, COM538): the rule failed.
- rule written (file:line): .claude/skills/dr-video-editing/references/house_style.md:156 (Voice gate, enforced by a script: ads/video/scripts/voice_gate.py must exit 0 before lip-sync and render; atempo and pause cutting banned; multi-speaker ads in one dialogue generation) and SKILL.md:42. The v1 takes fail the new gate; the v2 takes pass. Limit stated in the rule: the script cannot hear.

## 3. COM538_H1_v1.mp4 (file 072925b2-0c9b-4d14-b518-fe058c68ae1b) · 00:00:15:21 (0:15.7)
- author: ComfortWear Team (shared account), 2026-12-24 00:05 UTC
- comment id: 530661ef-cb42-478e-83de-f15a9c42f46e
- quote: "Can you put scene of Hokas here"
- on screen: H1 v1 0:15.7: a white chunky shoe lifted out of a box (creator @mayganhi), flower embroidery, no readable logo, under "Thick running shoes feel like pillows".
- changed: v2: a Hoka held up with the HOKA logo filling the frame (creator @juicyjuicingj) for the whole line; the unbranded box shot is gone.
- cause (file:line, or "no rule existed"): .claude/skills/dr-video-editing/references/house_style.md:99 (v1 numbering) Rival model gate: the rule existed ("the shoe's recognisable design ... and the Hoka logo"); the editor trusted a sourcing note that said "white Hoka Bondi" and never checked the logo on the output frame.
- rule written (file:line): .claude/skills/dr-video-editing/references/house_style.md:102 (Rival model gate, "Logo check": the brand word must be found by OCR on every rival shot's output frame, com538/edit/shotcheck.py).

## 4. COM538_H1_v1.mp4 (file 072925b2-0c9b-4d14-b518-fe058c68ae1b) · 00:00:42:27 (0:42.9)
- author: ComfortWear Team (shared account), 2026-12-24 00:08 UTC
- comment id: b3171e49-a67a-42e6-b009-fa100cba4ff3
- quote: "Can you put a scene of insole going flat"
- on screen: H1 v1 0:42.9: rear view of a heel in a white running shoe on a deck, under "When soft foam squishes flat".
- changed: v2: hands flexing a flattened, worn insole (Drive, BROKEN INSOLES_1) for "When soft foam squishes flat", then a bare arch settling on a flat insole for "your arch drops right with it".
- cause (file:line, or "no rule existed"): .claude/skills/dr-video-editing/references/house_style.md:98 (v1 numbering) Literal B-roll named places, brands and conditions only; a mechanism phrase had no example, so a shoe under load passed as "foam going flat".
- rule written (file:line): .claude/skills/dr-video-editing/references/house_style.md:101 (Literal B-roll, "Mechanism and feature words are nouns too").

## 5. COM538_H1_v1.mp4 (file 072925b2-0c9b-4d14-b518-fe058c68ae1b) · 00:00:48:22 (0:48.7)
- author: ComfortWear Team (shared account), 2026-12-24 00:08 UTC
- comment id: 56aadcb1-ae90-44c9-8ebc-be077f420c7b
- quote: "Here we should put a scene of woman walking with overpronation (wobbly)"
- on screen: H1 v1 0:48.7: front view of legs standing in white running shoes on a deck, under "your ankles can feel wobbly".
- changed: v2: a woman walking away from the camera with overpronation, feet and ankles from behind (Drive, Brenda Romanowski "Fulton explainer overpronation", Broll 4.0).
- cause (file:line, or "no rule existed"): same line as note 4; the library's overpronation folder was never searched (the editor searched the index for "ankle" style words only after the note).
- rule written (file:line): .claude/skills/dr-video-editing/references/house_style.md:101 (same sentence; names the Drive clip so the next editor finds it).

## 6. COM538_H1_v1.mp4 (file 072925b2-0c9b-4d14-b518-fe058c68ae1b) · 00:01:09:28 (1:09.9)
- author: ComfortWear Team (shared account), 2026-12-24 00:09 UTC
- comment id: b3d1572c-d78c-4a64-b56a-3c44b9b0c9d8
- quote: "This should show the arch support of the shoe (you can use animation graphics if needed), but the importance should be the insole arch support. 

"arch support insole" not "arch-support insole" "
- on screen: H1 v1 1:09.9: close-up of the footbed logo "ComfortWear" inside a white shoe; caption "arch-support insole".
- changed: v2: the insole's arch support itself: fingers pressing the insole inside our navy shoe, a foot settling on our insole from the side with the arch held, then the arch-support animation (foot skeleton in our shoe, Drive "scene revise 4"). Caption now reads "arch support insole"; the voice is unchanged.
- cause (file:line, or "no rule existed"): .claude/skills/dr-video-editing/references/house_style.md:98 (v1 numbering) Literal B-roll, as note 4; the hyphen came from the brief's script text, which the caption track copies word for word.
- rule written (file:line): .claude/skills/dr-video-editing/references/house_style.md:101 (same sentence) and ads/brands/comfortwear/video/brand.md:68 (On-screen product wording: "arch support insole", no hyphen; CAPTION_FIX in the EDL).

## 7. COM538_H1_v1.mp4 (file 072925b2-0c9b-4d14-b518-fe058c68ae1b) · 00:01:32:03 (1:32.1)
- author: ComfortWear Team (shared account), 2026-12-24 00:11 UTC
- comment id: b900b3a1-6ae1-4a42-9f25-c8048b06e3d0
- quote: "Why is there a zoom in here? "
- on screen: H1 v1 1:32.1: the host mid-question ("Is there a particular brand you recommend?"), punched in about 1.3x from her previous framing.
- changed: v2: no zoom, punch-in or reframing on any presenter shot in any hook; each presenter take is held as shot, like the reference.
- cause (file:line, or "no rule existed"): .claude/skills/dr-video-editing/references/house_style.md:68 "The picture changes by 3 s whatever the text does: no hook shot over 3 s" read as a licence for jump-zooms on the presenters, against .claude/skills/dr-video-editing/references/house_style.md:13 (a house element goes in only if the reference uses it: the reference has no zooms). A second zoom layer came from cropping a kling edge artefact.
- rule written (file:line): .claude/skills/dr-video-editing/references/house_style.md:23 (Podcast clip recipe, point 2: presenters held static; the 3 s rule is met by a cut, never by a zoom).

## 8. COM538_H1_v1.mp4 (file 072925b2-0c9b-4d14-b518-fe058c68ae1b) · 00:01:44:15 (1:44.5)
- author: ComfortWear Team (shared account), 2026-12-24 00:12 UTC
- comment id: 7b732ce0-e602-465f-9dff-f1df53110cca
- quote: "Can we focus more on the cushioned heel here"
- on screen: H1 v1 1:44.5: an empty brick path with bare trees; the walker's legs enter only after the words "a cushioned heel" are nearly over.
- changed: v2: the heel-cushion animation (heel bone landing on the glowing heel pad, Drive "Broll Anim 1 render revise 5"), framed on the heel, starting 0.2 s before the words.
- cause (file:line, or "no rule existed"): no rule existed that a short feature shot must show its subject on the first frame; the shot check looked at three frames per shot but nobody read the first tile of this one.
- rule written (file:line): .claude/skills/dr-video-editing/references/house_style.md:101 (same sentence: feature shots under 2 s have the feature in frame on their first frame; first tile checked).

## 9. COM538_H3_v1.mp4 (file eaede48e-2f99-4891-ba58-502b838b6a54) · 00:00:08:04 (0:08.1)
- author: ComfortWear Team (shared account), 2026-12-24 00:14 (edited 00:14) UTC
- comment id: 9dfca53a-801b-48d9-9ded-a36bbfddac21
- quote: "Here, let's keep the scene to the podcast host and just put a product image (no background) of Hokas, Nikes, and Brooks"
- on screen: H3 v1 0:08.1: a full-screen b-roll shot of a cream Hoka held in a hand, under "running shoes like Hokas"; Nike and Brooks followed as 0.8 s and 1.0 s b-roll shots.
- changed: v2 (H3): the host stays on camera from "Dr. Paul will tell you why" to the end of the hook and each brand appears as a whole-shoe cut-out with its real logo (Hoka, Nike, Brooks; made on chroma green from real product frames, keyed), below her face and above the caption, one per name.
- cause (file:line, or "no rule existed"): .claude/skills/dr-video-editing/references/house_style.md:110 (v1 numbering) had this rule for "when a presenter names a rival shoe on camera"; the editor followed the reference's b-roll bursts instead and did not apply it to a hook list.
- rule written (file:line): .claude/skills/dr-video-editing/references/house_style.md:23 (Podcast clip recipe, point 4). H2 names Hokas, Brooks and On Clouds the same way, so it gets the same cut-outs over the host (no b-roll bursts) under this rule.

## Found by the editor while building v2 (not user notes)
- Two of 16 kling lip-sync clips (hH3a, hH3b) had fake subtitles drawn in from 1.2 s. Covered with a plate from each clip's first second; rule added to references/house_style.md:23 (end of the Podcast clip recipe) and "no captions, no subtitles, no on-screen text" added to the prompt in com538/gen/avatar.py.
- H1 was first cut as one 13.5 s host shot and H2 held the host for 5 s, against point 2 of the new recipe (the 3 s rule is met by a cut). Both now cut to park b-roll inside the hook; H1 also shows the Hoka cut-out on "Hokas".
