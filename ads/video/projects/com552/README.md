# COM552: Expert-Recommended_16 as an AI baby doctor (baby format iteration)

Notion: tracker https://app.notion.com/p/43623caff44481eca162f1e2529e9cb7 · board card https://app.notion.com/p/43623caff4448148aeabdf25e1de429e
Source: Expert-Recommended_16_ORIGINAL.mp4 (1:44, 720x1280, 30 fps), Drive folder "SOURCE - Expert-Recommended_16 (doctor rates nurse shoes)".
Reference format: Atria m1681895426951793 (photoreal AI baby doctor rating products out of 10), see reference/REF_breakdown.md.
User (2026-12-14): "convert into ... a baby format rating shoes ... Keep the script the exact same." Sister iteration: COM553 (woman 45-55, other editor).
Skill: dr-video-editing (photoreal reference, so not cartoon-ads); pipeline adapted from projects/docswap1 (avatar swap on a finished ad).

## What changed, what did not
- Changed: the presenter (a photoreal baby boy about one year old, black glasses, white lab coat over blue scrubs, at the same desk in the same foot-chart office), his voice (adult man's voice like the reference, ElevenLabs speech-to-speech), the guarantee lines and the end-card offer (SCRIPT.md).
- Same as the original: every cut and punch-in, every b-roll shot, the shoe cut-outs per score (same places and swap frames; they now sit at the baby's chest the way the reference baby holds each product), the corner PiP over b-roll (now the baby), the captions (copied pixel for pixel from the original, except the two guarantee lines, re-set in the same Montserrat SemiBold box style), the ORDER NOW pill and arrow, the music.
- End card: the original card from its settled frame (99.5 s on), so its intro never flashes the old 40 % / 45-day offer; headline, offer bar and badge patched (edit/endcard.py). Length 102.4 s (original 104.3 s; 1.9 s of card intro dropped).

## Pipeline (run from this folder)
1. `src/original.mp4` from Drive; Demucs htdemucs two-stem -> work/voice_orig.wav + work/music.wav.
2. `edit/transcribe.py` (faster-whisper medium) -> edit/transcript_src.json; scene cuts by ffmpeg scene filter (listed in edit/pip_place.py).
3. Keyframes (Kie nano-banana-pro, gen/keys*.json): K_baby_b (baby in the office from the 71.6 s frame + the reference baby), K_office (ring removed), K_green2 (same baby on green).
4. Voice (edit/voice.md): ElevenLabs STS `eleven_english_sts_v2`, voice Will, on the original voice stem; the new guarantee line by TTS in the same voice, slotted at 89.05 s; -> edit/vo/vo_final.wav, mix with the music stem -> work/mix.wav.
5. Lip-sync: Kie kling/ai-avatar-pro, one job per presenter span (gen/make_avatar.py, gen/avatar/segments.json, tasks + result URLs in gen/avatar/tasks.json): F1-F6 office, P1-P5 green.
6. Measurement: edit/framing.py (punch-ins, all centred 1.0-1.2x), edit/clip2base.py, edit/shoes.py + the Skechers/Nike re-fit (cut-outs from nano-banana isolations; Brooks from isnet, because its green accents would key out), swap frames 0/212/457/654/956/1146 by frame differencing (edit/shoe_track.json), edit/pip_place.py (the doctor's PiP face per shot), edit/ocr_caps.py (caption track, reference/ocr.json).
7. `edit/render.py <f0> <f1> <out>` in 4 chunks -> out/parts, joined and muxed with the mix -> out/COM552_H1_final.mp4 + out/COM552_H1.srt.

## v2 (2026-12-14, user rule "you do not need to blur other brands. ONLY skechers")
- The winner's blur on Hoka (side panel), Crocs (strap rivet), Nike (swoosh) and Brooks (chevron + midsole) is gone: nano-banana restored each real logo on the same shoe (gen/clean_shoes.json, 72 Kie credits), fitted onto the v1 places by edit/clean_shoes.py (IoU 0.89-0.99 with v1); Brooks masked from its v1 silhouette (magenta key), the tie remnant above its tongue cut out. Skechers unchanged. Only 0-40 s re-rendered.

## v3 (2026-12-14, user: "around the text there is some blur from the previous video ... the shoe style look too small ... The quality needs to match the original video")
- Captions are no longer copied from the 720p source (soft text, slivers of the old presenter at the box edges): every caption is redrawn at 1080 in the original's style from an OCR track of the original with frame-accurate timing (edit/cap_track.py; spellings H0kas / Cr0cs / Sketch3rs / N!ke / Bro0ks / curly quotes as in the winner). ORDER NOW pill and arrow redrawn per frame at the original's pulsing size and position.
- Shoes rebuilt at 1080 straight from the 2K cut-outs (edit/shoes_hd.py), about 1.4-1.7x the original's size, in the baby's chest band (top y=705 of 1280); captions sit just below them during 0-40 s.

## Known limits
- PiP shots: the doctor's silhouette is removed with one mask per shot (union of 3 isnet masks, grown 9 px); where the baby does not cover it the b-roll is inpainted. The baby PiP ends at the same hard bottom edge as the doctor's PiP (y = 1040 of 1280).
- The voice was chosen by measurement (pitch 112 Hz vs the reference's 131 Hz; the original doctor was 161 Hz) and by a word-for-word transcript; nobody has listened to it.
- The free-shipping badge on the end card keeps the winner's typo "FOR ALL ODERS".
