# COM508: two plus-size friends at the theme park (3D animated), v1

Brief: Notion COM508 (Samir). Reference: Hollow Socks, Atria m1001297932604734 (same as COM507; reference/REF_breakdown.md).
Animated because the reference is animation (user on COM507, 2026-12-09: "Here it needs to also be animation/cartoon style"). 3D family-film look, distinct from COM507's claymation.
Generic invented theme park: no castle, mouse ears, characters or park logos on screen.

- Script: the brief's with StefanBrain's grammar fixes (edit/vo_script.json). StefanBrain (project Comfortorthowear Launch, chat_17438f4603d7442bb01704a064f2f6f7) flagged Hoka by name, "Disney" in VO/captions and the Dec 31 date; Hoka/Disney reported, not applied; the date dropped. End-card line is StefanBrain's: "HOLIDAY SALE: 60% OFF SITEWIDE". Persona: StefanBrain's 6 (plus-size) x 2 (high-step vacationer).
- Voice: ElevenLabs eleven_v3 "Eric" at speed 1.1 (edit/make_vo.py), about 2,100 characters. Music: Suno instrumental via Kie (edit/music.py).
- Picture: 52 shots (edit/scenes508.py). Sheets and all keyframes on Revana (Nano Banana Pro / Nano Banana 2); 16 clips on Revana (Veo 3.1 Lite, Kling 3.0) until its shared balance ran out, the other 36 on Kie (Veo 3.1 Lite, Kling 3.0 pro). gen/_revana.json, gen/_kie_log.json.
- Edit: edit/edl508.py (cut on the words, clean windows per clip from edit/takes.md, second windows as second angles, 5-frame dissolves at place changes), edit/engine4.py, captions text376.cap507, end card endcard507.
- Spend: Revana $6.95; Kie 2,216 credits for clips + the music bed; ElevenLabs ~2,100 characters; StefanBrain 1 turn.
- Rebuild: keyframes/clips from the Revana links in gen/_revana.json (30 days) or kie.py with gen/jobs_kie.json; `python edit/make_vo.py H1 H2 H3 A B tl`; `python edit/music.py` (or reuse song/); `cd edit && python engine4.py H1 && python deliver.py H1`.
- Delivery: review platform rows COM508-H{1,2,3}-v2 (v1 superseded; remarks edit/remarks_v2.md); Drive "(in review)" folder https://drive.google.com/drive/folders/1SQjMGgUJPNXQNqTR31K4nenXtTi1EI9_
