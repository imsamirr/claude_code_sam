# On-camera speakers must mouth the Spanish

- Date: 2026-12-09
- Who: user (Samir), in the dispatcher thread, right after the Latin American voice note
- Scope: all Spanish translation tasks from now on
- Words: "Can you also ensure that the avatar is mouthing the lines in spanish and not english. That's crucial"
- Before: the skill kept the original picture of a speaker unless the task asked for lip-sync, and only listed the shots with English lip movement.
- Rule: every speaking mouth is re-synced to the final Spanish voice; only the mouth area changes (video lip-sync on the original shot, not a regenerated person). Lip-sync runs last; new check 9.
- Changed: SKILL.md standard, step 5 Picture, checks 7 and 9.
- Dispatcher's readings (not the user's words): "avatar" is taken to mean anyone speaking on camera; the COM391 v1 lesson (regenerated doctor rejected) still holds, so the method is mouth-only re-sync. Which model does this cleanly on our accounts is not tested yet (pipeline.md: Atria `sync/lipsync-v3` is not callable; Kie video lip-sync untested). Whether SPANISH3's three ads get redone was asked, not answered.
