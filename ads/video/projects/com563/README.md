# COM563: COM483 in Spanish (3 hooks, v1)

Card: https://app.notion.com/p/43923caff4448173a5fbf0b0acd2e60f · Brief: https://app.notion.com/p/43723caff4448163b974ff2662755489 · Strategist: Mica · Persona: plus-size women planning a Disney trip.
Original: COM483 H2 (298.1 s, "plus-sized women STOP packing Hokas for Disney"), our own engine cut in `../com483`. Study: `reference/ORIGINAL_breakdown.md`.

## What changed and what did not
- Same 101 shots, same sources and in-points, same order, same music bed and level, same text system (`edit/edl563.py` = COM483's EDL with each cut anchored on the matching Spanish words; the 4 shots COM483 itself dropped under 1.5 s are dropped here too). Four anchors were moved a word or two so no extra shot fell under 1.5 s (P3 "se aprietan con", P4 "de lado a", P7 "suela acolchada absorbe" +0.5 s, "constante del concreto" +0.4 s).
- Voice: Spanish, ElevenLabs Eric (COM483's own doctor voice) with a Mexican-Spanish accent tag (`edit/voice.md`). Takes split as in COM483 (`edit/make_vo_es.py`). P4's price line was re-recorded and spliced (`edit/splice_fix.py`): the first read said "ciento cinco".
- Words: the brief's Spanish (StefanBrain's translation), approved by StefanBrain with one change (Part 12, no rocker sole): `stefanbrain/approval.md`, `edit/rows.md`.
- Doctor mouths the Spanish in every on-camera shot: COM483's own kling renders re-mouthed with Kie `volcengine/video-to-video-lip-sync` (lite), mouth only (`gen/mk_lip.py`, `gen/lip_seq.sh`, jump scan `gen/jumpscan.py`). Hook PiP: H1 on COM483's H2 green take, H2 and H3 on its H3 green take (each long enough for the Spanish hook).
- Text: hook supers in red, same place and style (brief wording, capitals as given); rival labels unchanged; "1. SOPORTE DE ARCO", "2. PUNTA ANCHA", "3. AGARRE ANTIDESLIZANTE"; end card "60% DE DESCUENTO + ENVÍO GRATIS / GARANTÍA DE 30 DÍAS / ELEGIBLE PARA HSA / FSA / TOCA EL ENLACE ABAJO 👇" (no holiday wording), same card size. Spanish subtitles drawn fresh at 1080 (no English pixels ever in the picture).
- New hooks H2 and H3 reuse COM483's own opening shots (park walk, Hoka on a table, Crocs in hand, crowd, sore-leg rub); the rival on screen matches the rival named.
- Skechers: only Skechers logos are blurred (COM483's seeds, same in-points).

## Rebuild
1. `python edit/fetch_all.py` (TikTok via yt-dlp, Drive library, Kie renders by task id; media is not in git).
2. Music: `gen/music/_log.json` URLs, crossfade bed_0 + bed_1 into `build/music.wav`.
3. `python edit/make_vo_es.py`, `python edit/splice_fix.py`; `cd edit && python plan.py`; `python gen/mk_lip.py`; `gen/lip_seq.sh`.
4. `cd edit && python textscan.py H1 H2 H3 && python engine4.py H1` (H2, H3), `python deliver.py H1 H2 H3`.
5. Checks: `edit/checks.md`.

## Delivery (v1, 2026-12-18)
- Drive "(in review)": https://drive.google.com/drive/folders/1sr-HXa8S1GhPwgKadgXeRdFoRevR2bm2 (COM563-ES-H1/H2/H3.mp4 + .srt; replaced in place with `edit/drive_replace.py` + `drive_deliver.py`).
- Review rows COM563-H1/H2/H3-v1 point to the Drive files (platform store full). Card In Review, Frame Link set, comment posted, "Delivered" added to the brief page.
- Spend: Kie 576 credits (volcengine lip-sync, 10 spans + one P4 redo after the price fix). Revana $0 (about $0.05, treated as empty). VidLab $0. ElevenLabs ~6,000 characters. StefanBrain 1 turn.
