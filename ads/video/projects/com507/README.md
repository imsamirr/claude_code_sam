# COM507: two nurses, same 12-hour shift (claymation), v1

Brief: Notion COM507 (Samir). Reference: Hollow Socks, Atria m1001297932604734 (reference/REF_breakdown.md; its text-system notes were written for the live-action plan and are superseded by the cartoon rules).
User note 2026-12-09: "Here it needs to also be animation/cartoon style" → built with the cartoon-ads skill, not as live action (the brief's editor note asked for real actors).

- Script: the brief's, word for word (edit/vo_script.json). StefanBrain (project Comfortorthowear Launch, chat_e226e69826254f35938e8e61c397882e) flagged Hoka by name, "Doctors call it Plantar Fasciitis" and "until December 31st"; reported, not applied. End-card line is StefanBrain's: "HOLIDAY SALE: 60% OFF + FREE SHIPPING".
- Voice: ElevenLabs eleven_v3 "Eric" at speed 1.1, chosen by measurement against the reference narrator (edit/make_vo.py), not heard.
- Picture: 54 generated shots (edit/scenes507.py: character sheets, keyframes on Nano Banana, motion on Veo 3.1 Lite and Kling 3.0 pro). Sarah teal scrubs + All Black; Lisa lilac scrubs + Hoka Bondi. Scene bible, script table, takes log and checks in edit/.
- Edit: edit/edl507.py (one shot per scene row, cut on the first words of its line, clean windows per clip, dissolves at place changes), edit/engine4.py, captions `text376.cap507`. Music: Atria instrumental bed (task 7904166a967743c8bf537296c887137a) at -17 dB.
- Credits: Kie 5,527 (44,201.6 → 38,674.6). Atria: 3 call credits + 6 for music. StefanBrain: 1 turn.
- Rebuild: `python edit/scenes507.py`, `python ../../scripts/kie.py jobs gen/jobs_sheet.json gen` (then jobs_kf, jobs_vid), `python edit/tools/chain.py`, `python edit/make_vo.py H1 H2 H3 A B tl`, music to build/music.wav, `python edit/engine4.py H1 && python edit/deliver.py H1`.
- Not used: the owned live-action footage pulled before the user's note (index in build/, tools edit/thumbsheet.py, edit/pull_rx.py, edit/libindex.py).
