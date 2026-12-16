# Checks before delivery

Run on the rendered files, every hook version. Write the results in `edit/CHECKS.md`.

1. **Opening:** dialogue starts inside 2 s; no headline, logo or narrator before the product scene.
2. **Beats:** all eight are present; product first seen between 45 % and 65 % (or as the reference has it).
3. **Faces:** contact sheet of every shot of each character side by side: same face, hair, build, outfit per scene. Re-make any that drift.
4. **Voices:** one voice per character from first line to last; each line is word for word the script (listen with the script open; a transcript diff catches changed words).
5. **Lips:** every speaking shot watched at full speed; mouth matches the audio, no talking from a character who has no line, no line over a closed mouth unless it is deliberately off-screen. Plus a frame-difference jump scan of every lip-sync clip (any frame diff > 4x the clip median and > 8): a 3 fps sheet hid OmniHuman jumps on COM514; keep OmniHuman segments under 8 s (user, 2026-12-15: "Make sure there are no glitches when AI avatar is speaking").
6. **Screen direction:** within a scene each character keeps her side and eyeline; an establishing shot opens every new place.
7. **Continuity:** props, who sits and stands, shoes on or off, shoe colour, daylight, against `edit/bible.md`, pair by pair.
8. **Glitches:** hands, extra limbs, morphing backgrounds, garbled signs or labels, frozen extras. Any text inside the picture is readable and correct or removed.
9. **Product:** our shoe matches the product photos in every shot it appears in; label or silhouette clear in one close insert; rival shoes follow the rule in SKILL.md.
10. **Pacing:** `pacing.py`: median shot inside the target, no shot over 6 s outside the to-camera close, a new place at least every 50 s.
11. **Captions:** one style throughout, inside y 285–1635, never over a mouth or the shoe, matching the spoken words.
12. **Claims and tone:** every claim is on the approved list; the guarantee is 30 days; one offer; no profanity or sexual content unless the task asked; nothing presents a character as a real customer; no line tells the viewer what is wrong with her.
13. **Sound:** dialogue clear over music at phone volume; room tone under every scene; no cut-off words at cuts.
14. **Copy source:** every spoken and written word traces to StefanBrain's script in `edit/script.md`.
15. **Cut pairs:** run `ads/video/research/drama/cut_pairs.py`-style before/after sheets on the render and look at every pair: a hard cut, a change of size or angle, nothing popping in or out, the lead carried across each scene change, time cards on live picture.
16. **Frame quality:** one full-resolution frame from every shot on a sheet: skin, hands, light direction, grade match within the scene; no shot that opens on a frozen pose.
