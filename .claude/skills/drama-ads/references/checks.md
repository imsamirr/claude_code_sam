# Checks before delivery

Run on the rendered files, every hook version. Write the results in `edit/CHECKS.md`.

1. **Opening:** motion in the first frame; first line inside 2 s (or by 5 s when the wound is shown in pictures); no headline, logo or voice-over in the opening scene.
2. **Beats:** all eight are present; product first seen between 30 % and 65 % (or as the reference has it); the brand name not said before the product is seen; the failed fixes taken apart and the lead's objections answered in the peer scene; the callback mirrors the opening.
3. **Faces:** contact sheet of every shot of each character side by side: same face, hair, build, outfit per scene. Re-make any that drift.
4. **Voices:** one voice per character from first line to last; each line is word for word the script (listen with the script open; a transcript diff catches changed words).
5. **Lips:** every speaking shot watched at full speed; mouth matches the audio, no talking from a character who has no line, no line over a closed mouth unless it is deliberately off-screen. Plus a frame-difference jump scan of every lip-sync clip (any frame diff > 4x the clip median and > 8): a 3 fps sheet hid OmniHuman jumps on COM514; keep OmniHuman segments under 8 s (user, 2026-12-15: "Make sure there are no glitches when AI avatar is speaking").
6. **Screen direction:** within a scene each character keeps her side and eyeline; an establishing shot opens every new place.
7. **Continuity:** props, who sits and stands, shoes on or off, shoe colour, daylight, against `edit/bible.md`, pair by pair.
8. **Glitches:** hands, extra limbs, morphing backgrounds, garbled signs or labels, frozen extras. Any text inside the picture is readable and correct or removed.
9. **Product:** our shoe matches the product photos in every shot it appears in; label or silhouette clear in one close insert; rival shoes follow the rule in SKILL.md.
10. **Pacing:** `pacing.py`: median shot 2–3.5 s; no shot over 6 s except the to-camera close and at most three holds planned in `edit/shots.md`; a new place at least every 45 s.
11. **Captions:** one style throughout, line height 2–3 % of the frame, baseline 60–72 % from the top and inside y 285–1635, never over a mouth or the shoe, matching the spoken words. No speaker names; no end card, button or offer text on screen; the offer is spoken by a character holding the shoe in the last scene, understated.
12. **Claims and tone:** every claim is on the brand's approved list; the guarantee is the one in its profile (ComfortWear: 30 days); one offer; no profanity or sexual content unless the task asked; nothing presents a character as a real customer; no line tells the viewer what is wrong with her.
13. **Sound:** dialogue clear over music at phone volume; room tone or a bed under every second (silencedetect −45 dB / 0.4 s finds nothing outside black cards); music down under the long explanation, up for the wordless beats; no cut-off words at cuts.
14. **Copy source:** every spoken and written word traces to StefanBrain's script in `edit/script.md`.
15. **Cut pairs:** run `ads/video/research/drama/cut_pairs.py`-style before/after sheets on the render and look at every pair: hard cuts inside scenes, a change of size or angle, nothing popping in or out; at every change of place or time the reference's join (default: one dip-to-black or dissolve style of 0.4–0.6 s; a hard cut with carry-over and establishing shot only for continuous action) used the same way through the film; no flash, light leak or glitch; time cards on live picture or as chapter cards inside a dip. Strip every scene change frame by frame (`ads/video/research/drama/2026-12-19/tools/strip.py`): scene detectors miss dips and dissolves.
16. **Frame quality:** one full-resolution frame from every shot on a sheet: skin, hands, light direction, grade match within the scene; no shot that opens on a frozen pose.
