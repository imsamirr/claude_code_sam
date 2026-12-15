# DOCSWAP1: Los zapatos de enfermería favoritos de 2026 (Spanish), female doctor

Notion: https://app.notion.com/p/43623caff44481dca0f4f837fcb982dd · Source: the finished Spanish MP4 (COM225 Spanish, 1:32, 720x1280), Drive folder "DOCSWAP1 - Los zapatos de enfermeria favoritos de 2026 (source)".
User (2026-12-14): "take this EXACT same script, video creative, but change the AI avatar to a woman around that same age (late 40s, early 50s). Make the woman wear a white lab coat as well."
Skills: spanish-ads (same ad, only X changes; Latin American voice; speaker mouths the Spanish), dr-video-editing (avatar remakes).

## What changed, what did not
- Changed: the doctor (a Latina woman about 50, white lab coat over a light-blue blouse, same office set, same seated pose) and the voice (a woman's, same words and timing).
- Same frame for frame: every cut, b-roll shot, punch-in (1.27x at 6.07-8.20 and 12.73-15.23), shoe cut-out (position, pop-in animation, timing), caption (copied pixel for pixel from the original), PiP shot positions, end card, music stem, length (92.2 s).

## Pipeline (run from this folder)
1. `src/original.mp4` from Drive; Demucs (`htdemucs --two-stems=vocals`) -> voice stem + music stem.
2. `edit/transcribe.py`, `edit/ocr_caps.py` (caption track), `reference/cuts.txt` / scene list.
3. Keyframe: Kie nano-banana-pro edit of the original frame at 61.5 s (`gen/keys.json`, K_woman_a chosen), registered to the original background (`gen/keys/K_office.jpg`), rembg isnet cut-out on green (`K_green.jpg`).
4. Voice: ElevenLabs speech-to-speech on the original voice stem (`edit/voice.md`).
5. Avatar: Kie kling/ai-avatar-pro, one job per avatar span of the original (`gen/make_avatar.py`, `gen/avatar/segments.json`, tasks + urls in `gen/avatar/tasks.json`): F1-F9 on the office keyframe (full-frame shots), P1-P3 on the green keyframe (PiP shots).
6. Measurement: `edit/framing.py` (punch-ins), `edit/shoes.py` + `edit/track_shoes.py` (shoe cut-outs and their per-frame scale/position), `edit/capbox.py` (caption boxes), `edit/pip_place.py` (man's PiP scale/position from YuNet faces), `edit/pip_fit.py` (woman's extra scale/shift so she covers his silhouette).
7. `edit/render.py <f0> <f1> <out>` in 4 chunks -> `out/parts`, joined with the mix (`out/mix.wav`) -> `out/DOCSWAP1_ES_final.mp4` (1080x1920) + `out/DOCSWAP1_ES.srt`.
Rebuild in a fresh container: Drive download, Demucs, then the clips from the URLs in gen/avatar/tasks.json and gen/keys/_kie_log.json; every script above is deterministic.

## Known limits
- PiP shots: the woman is drawn 10-20 % larger than the man and ~35 px higher so she covers his silhouette (his shoulders and ears were wider). Small pockets beside her neck that she still does not cover are filled from the surrounding b-roll (inpainting + grain).
- The foot model from the office set came along in the green keyframe; it is masked out of the PiP layer.

## v2 (2026-12-14, user: "Fix both in v2")
- Lines 76.9-82.3 s: StefanBrain's "Además, te damos 30 días para probarlos. / La mayoría de las marcas no los aceptan usados." (`stefanbrain/offer_fix.md`); voice `edit/make_vo2.py` (ElevenLabs multilingual_v2 Matilda at speed 1.1, then speech-to-speech), track `edit/vo2/vo_v2.wav`; new lip-sync F8b (Kie 193 credits).
- Captions: "45"→"30" redrawn in place; "se asustan a los 30." → "no los aceptan usados." on the same baseline (`edit/v2_prep.py`, TikTok Sans 700 matched by ink density).
- End card: "40% OFF SITEWIDE" → "60% OFF SITEWIDE" (StefanBrain), `edit/banner6.py` + `edit/banner_track.py`; render.py with `V2=1` redraws the "6" per frame through the pill's outline (separate x/y scale during the pop-in).
- Rebuild: `V2=1 python3 edit/render.py 2306 2767 …`, v1 parts for 0-2305, `V2=1 CONCAT=out/concat_v2.txt OUTV=out/video_cap_v2.mp4 python3 edit/cap_pass.py`, mix from vo_v2.wav.

## v3 (2026-12-15, user: voice tone changes on the brand names; captions glitching, e.g. 0:20)
- Voice: one consistent ElevenLabs TTS read (Matilda, eleven_multilingual_v2, sentence takes with neighbouring text, speed 1.0-1.2, tempo ≤ 1.12): `edit/vo3/script.json`, `edit/make_vo3.py`, `edit/place_vo3.py` → `edit/vo3/vo3_track.wav`. Brand call-outs 184-224 Hz vs 199 Hz median (v2: 280-360 Hz). `edit/flatten_brands.py` is the failed attempt (pitch-flattening the source before speech-to-speech does not hold).
- Lip-sync: all 12 shots re-made on the v3 voice, `AVDIR=gen/avatar3`.
- Captions: `edit/capstates.py` → `edit/caprects.json` (boxes per caption state); render.py copies them with 11 px corners; `edit/qa_caps_v3.py` checks every frame (0 flagged).
- Render: `V2=1 AVDIR=gen/avatar3 python3 edit/render.py <f0> <f1> <out>` (4 chunks), mix `out/mix_v3.wav`, SRT `out/DOCSWAP1_ES_v3.srt`. The man's PiP masks are cached in work/manmask/.
