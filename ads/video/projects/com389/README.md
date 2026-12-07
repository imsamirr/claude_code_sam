# COM389: RTGv1_B6 travel shoe iteration (v1)

Brief: Notion COM389 (Mica). Base ad: RTGv1_B6 (reference/REF_breakdown.md). Three hooks, one body, about 2:04.

- Script: the brief's, word for word, except the lines StefanBrain rewrote for the current offer (chat_c24dc271a8fc488b9980bc17375886ba, project Comfortorthowear Launch): Hook 2, the "zero pain" sentence, the whole offer paragraph, the end card and the offer sticker. Persona 8 (European / Cobblestone Traveler). `edit/vo_script.json`.
- StefanBrain flags reported and not applied (the lines are the brief's): "plantar fasciitis" in the call-out (Meta may flag a named condition) and "still look and feel brand new" (durability expectation). Its hook label lines are not on screen: the base ad uses the caption as hook text.
- Voice: ElevenLabs eleven_v3 "Jessica", speed 1.12, pauses capped at 0.30 s, tempo 1.12 (`edit/make_vo_v3.py`). Chosen by measurement (186 Hz against the base ad's 168 Hz; `edit/pitch.py`), not heard.
- Picture: owned footage only (`edit/edl389.py`): Drive "MISC B-ROLL/Others/Europe B-Roll", the traveller clips in "MISC B-ROLL/Others", the categorized library. One owned animation (cramped toes). Live product page captured on 2026-12-07 (`gen/site_shot.js`), ship-date rows painted out. No AI footage, no TikTok clips.
- Edit: `edit/build.py` (hard cuts on the phrase, captions as in the base ad at 62 px, green keywords in the hook, one flash into the body, red X on the running shoes, offer sticker, end card). Music: Atria instrumental bed at -19 dB.
- Rebuild: `scripts/library_pull.py pull misc "Others/Europe B-Roll"`, `pull lib` folders 01-04 and 12, `edit/pull_named.py` (commands in the git log of this file's commit), `node gen/site_shot.js`, `python edit/make_vo_v3.py H1 H2 H3 bodyA bodyB`, `python edit/build.py render H1` (H2, H3), music from the Atria task in build notes.
