# COM553: Expert-Recommended_16 with a woman presenter (late 40s to early 50s), English

Notion tracker: https://app.notion.com/p/43623caff44481ceac63c6b562bab22a · Board card: https://app.notion.com/p/43623caff44481ccb873dba5f0631119
Source: Expert-Recommended_16_ORIGINAL.mp4 (1:44, 720x1280), Drive folder "SOURCE - Expert-Recommended_16 (doctor rates nurse shoes)".
User (2026-12-14): "Turn it into a woman rating the shoes (late 40s, early 50s, attractive) ... Keep the script the exact same."
Method: DOCSWAP1 (the Spanish female-doctor swap of the same script), adapted to the English source. Sibling: COM552 (baby format, another editor).

## What changed, what did not
- Changed: the presenter (a new woman, about 50, shoulder-length honey-brown hair, pearl studs, white lab coat over a light-blue blouse,
  same office, same seated pose with hands clasped) and the voice (ElevenLabs Matilda, same words and timing).
- Copy changes, only the offer (stefanbrain/copy_changes.md): "45 days" -> "30 days" (approved guarantee); "Most brands panic at 30" ->
  "Most brands won't take them worn." (StefanBrain); end card "DISCOUNTS / 40% OFF / 45 DAYS" -> "THE HOLIDAY SALE / 60% OFF / 30 DAYS"
  plus a new "HSA/FSA ELIGIBLE" badge (StefanBrain's words).
- Same frame for frame: every cut and punch-in (0.91x-1.09x zooms measured per frame), b-roll, shoe cut-outs (pop-in and position),
  captions (copied pixel for pixel; the two changed ones redrawn in the original's font and box), ORDER NOW pill, PiP positions,
  end-card animation, music stem, length (104.2 s). The captions' own spellings ("H0kas", "Sketch3rs", ...) are kept (script unchanged).
- Logos (user rule 2026-12-14, relayed by the dispatcher: "you do not need to blur other brands. ONLY skechers"): the source's Hoka, Crocs,
  Nike and Brooks cut-outs carried a burned-in logo blur; each was restored on Revana (nano-banana-pro edit of the same cut-out, logo back,
  everything else unchanged) and registered onto the original outline (`edit/clean_shoes.py`). The Skechers cut-out keeps its covered logo.

## Pipeline (run from this folder)
1. `src/original.mp4` from Drive; Demucs `htdemucs --two-stems=vocals` -> `src/voice_stem.wav`, `src/music_stem.wav`.
2. `edit/transcribe.py` -> reference/transcript_orig.*; script in reference/script.md; scene cuts reference/cuts.txt.
3. Woman: Revana nano-banana-pro edit of the 77 s frame (gen/keys/K_woman_a, prompt in the delivery notes); `gen/make_wide_key.py` puts her
   into the original's wide framing (registration + isnet mattes, the original office kept) -> K_office; `gen/make_green_key.py` -> K_green.
4. Voice: ElevenLabs speech-to-speech (`eleven_english_sts_v2`, Matilda) on the voice stem (edit/voicetest/ for the 5-voice test);
   the changed line = TTS (male "Chris", multilingual v2) -> STS Matilda, spliced at the original's sentence times (edit/vo/newline_times.json).
5. Lip-sync: Kie kling/ai-avatar-pro, `gen/make_avatar.py`, one job per span (gen/avatar/segments.json; tasks + URLs in gen/avatar/tasks.json).
6. Measurements: edit/framing.py (zoom per frame + which frames are office shots), edit/clip2base.py, edit/shoes.py + edit/track_shoes.py,
   edit/ocr_caps.py + edit/capbox.py (caption boxes), edit/pip_place.py (YuNet; model in work/, from opencv_zoo), edit/endcard.py (tracking cached in edit/endcard_track.json).
7. `edit/render.py <f0> <f1> <out>` in 6 chunks -> out/parts, joined with out/mix.wav (voice +6 dB over the music stem, loudnorm -14.2 LUFS like the original).

## Known limits
- 84.3-88.9 s has no PiP in the source, so P5 was only needed for 82.1-84.3 s (about 4.6 s of lip-sync billed but unused).
- End card: one blurred frame (98.1 s) of the headline flying in still holds the old second line; unreadable at speed.
- Voice chosen by measurement (pitch, word accuracy), not by ear.

## v2 (2026-12-14, user note: "the shoe style look too small ... quality needs to match the original video")
- Captions and the ORDER NOW pill/arrow are redrawn crisp at 1080 (Montserrat SemiBold, like COM552 v3) from edit/cap_track.json
  (OCR track of the original, reference/ocr_full.json = COM552's OCR of the same source); old burned-in box edges that stick out in b-roll
  frames are inpainted. edit/captions.py (v1 glyph patch) is no longer used.
- Shoes: edit/shoes_hd.py -> 1080p layers ~1.45x the source size (480 px wide in 720 space, band y 615-855 under her chin), from the 1K
  logo-restored images (isnet mattes) and COM552's 2K Skechers / ComfortWear cut-outs (gen/shoes/shoe_*.png, from its Kie jobs). No new generation.
- Render: out/parts2, master out/COM553_H1_final.mp4 (v2); review row COM553-H1-v2, v1 superseded; Drive master replaced.

## H2: Black woman presenter, Southern accent (user request 2026-12-15)
- Same edit, script, captions, HD shoes and end card as v2; only the presenter and voice changed.
- Voice: ElevenLabs "Grace" (premade, Southern American female) TTS of the script (edit/vo_bw/script.txt), fitted phrase by phrase to the original timing (edit/vo_bw/fit_take.py -> vo_bw.wav). Mix: +9.9 dB to match vo_final, then the v1 recipe (+6 dB over the music stem, loudnorm -14.2).
- Presenter: Kie nano-banana-pro keys (gen/keys_bw.json, 36 credits), wide/green keys via make_wide_key.py / make_green_key.py.
- Lip-sync: gen/make_avatar_bw.py -> gen/avatar_bw (13 clips, 2,035.78 Kie credits). Revana had $0.05, too little for the job.
- Render: `AVDIR=gen/avatar_bw C2B=edit/clip2base_bw.json python edit/render.py f0 f1 out/parts_bw/p_f0.mp4` (6 chunks), master out/COM553_H1_BW_final.mp4.
- Delivered to the same Drive folder. Not on the review platform: its asset storage (1 GB) is full.

### H2 voice redo (user note 2026-12-15: "sounds very much like AI")
- Cause: Grace on eleven_multilingual_v2 at speed 1.08, then 12 of 42 phrases stretched more than 10% (up to 1.28x).
- Auditions (edit/vo_bw2/audition.py): 7 stock voices on eleven_v3 with a Southern-accent direction tag; user picked Grace v3.
- Takes (edit/vo_bw2/make_takes.py): two sections, two tries each; A_1 + B_0 used (word-perfect, near the original's length).
- Fit (edit/vo_bw2/fit_take2.py): tempo held to 0.95-1.12 (median 1.06; one word, "plus", at 1.25); a long phrase borrows up to 0.45 s
  from the pause before it; phrase edges bounded by its spoken words; number words and "Comfort Wear" normalised before matching.
- Lip-sync gen/avatar_bw2 (make_avatar_bw2.py, 2,035.78 Kie credits); clip2base_bw2.json; render out/parts_bw2 (chunk 1520-1830 in 3
  pieces after a container restart); mix out/mix_bw2.wav. Master out/COM553_H1_BW_final.mp4 replaced on Drive (old one trashed there).
