# Pipeline commands (long-form ad with 3 hooks)

> Brand: the commands are the same for every brand. The reference projects, the Drive footage library, the voices and the logo seeds named below are ComfortWear's; another brand takes its library, voices, StefanBrain project and Drive folder from its profile (`ads/brands/<brand>/video/brand.md`; env: `SB_PROJECT`, `BRAND_FULL_VIDEO_FOLDER`, `VIDEO_BRAND`).

All paths are relative to `ads/video/`. The reference implementation is `projects/com369/edit/` (the most recent and most complete). Older projects (com429 AI-heavy with a lip-synced presenter, com459 with a doctor avatar, com458) show other variants.

## 0. Setup in a fresh container
- `pip install faster-whisper rapidocr-onnxruntime opencv-python-headless soundfile yt-dlp` (skip the ones that import).
- Disk is a fixed allowance (check with `du`, not `df`). Delete `projects/*/build/shots` and old `out/*_final.mp4` that are already in Drive before big renders.
- Footage: `python scripts/library_pull.py find "<words>"`, then `pull lib "<folder>"` / `pull misc "<folder>"` / `pull new "2025/<creator>"`. Library keys used in EDLs are paths under `projects/sciatica_v1/assets/`.

## 1. Project + reference
- `python scripts/new_project.py com512` creates projects/com512/{reference,edit,gen,build,out,tiktok,stock} and copies the engine files.
- Reference: `mcp__Atria_MCP__inspo_ad_transcript_get(ad_id)` (free) gives the transcript and video URL → `curl -o reference/REF.mp4 <url>`.
- Sheets: `python3 /tmp/dense.py`-style 1 fps tiles (or ffmpeg `fps=1,scale=180:-2,tile=6x4`) and LOOK at them. Pacing: `python scripts/pacing.py reference/REF.mp4`.
- Atria competitor study: `inspo_ad_search` (each MCP call costs 1 Atria credit once the plan's calls run out: batch your questions).

## 2. Script and VO
- `edit/vo_script.json` = `[{id: "H1", text}, …, {id: "P1", text}, …]`, the brief's words verbatim, body split into 8–10 sections at natural beats.
- `edit/make_vo_v3.py`: set VOICE (ComfortWear's approved voices: Sarah `EXAVITQu4vr4xnSDxMaL` = approved "natural woman doctor"; Matilda `XrExE9yKIg1WjnnlVkGX` = warm nurse), TAKES (bodyA/bodyB ≤ ~2,500 characters each), `say()` replacements (numbers spoken out, brand pronunciations), optional v3 tags `[softly]`, `[warmly]`, `[slowly, dismissive]`.
  `VO_SPEED=1.0 python edit/make_vo_v3.py H1 H2 H3 bodyA bodyB` → vo3/<take>_final.wav/json. Check: wpm (hooks ≤ 180), "unaligned" count, mid-sentence gaps, and that no tag word was spoken (whisper the finals).
- ElevenLabs key: env `ElevenLabKey`. The key can't list voices or make music (missing permissions).

## 3. Direction + sourcing
- StefanBrain direction (stefanbrain.md) → `edit/sb_shots.json`.
- Split shots into sourcing groups (`sourcing_list_<G>.md`) and launch parallel sourcing agents with `edit/SOURCING_BRIEF.md` (one continuous take ≥ 2 s per shot, tt_pull.sh, ≤ 25 downloads per group, faces of real named people only faceless). They write `edit/sourcing_<G>.json`.
- Free-licence stock (real actors): Mixkit `https://mixkit.co/free-stock-video/<query>/` → `https://assets.mixkit.co/videos/<id>/<id>-720.mp4` into stock/. Pexels/Pixabay need API keys (not configured).
- Music bed: Atria `ad_maker_video_ad_media_music_generate` (ComfortWear's project 22d464a7-e8cc-4602-8d1e-ded899a1a1f4, instrumental, ~6 credits) → `build/music.wav` (crossfade-loop it with ffmpeg acrossfade if shorter than the ad).

## 4. EDL + render
- `edit/edl<code>.py` (copy com369's structure): OWN map `shot → (src, in, extra)`, SKIP set, KEEP set, SUPERS, HOOK_TEXT, END_CARD, LOGO (logo seeds; ComfortWear: Skechers), `build_shots(hook)` + `sections()`. `edit/edl4.py` adapts it for the engine.
  Extras: `fx` (horizontal crop position 0–1 for 16:9 sources), `crop` (x, y, w, h fractions: keep part of the frame, e.g. faceless crops or dropping a caption band), `z` (zoom), `keep_text` (don't clean burned-in text, e.g. website/offer screens).
- `python edit/textscan.py H1 H2 H3` (OCR of burned-in text, needed for cleaning) → `python edit/engine4.py H1 --preview` → contact sheet 1 frame / 2 s and look at all of it.
- Final: `python edit/engine4.py H1 && python edit/deliver.py H1` (and H2, H3) → out/<CODE>_H*_final.mp4 (−15 LUFS), _preview540.mp4, .srt, _asset_sources.csv (licence sheet). deliver.py deletes the raw render.
- `python scripts/pacing.py out/<CODE>_H1_final.mp4`: median shot within 1.5–1.9 s.

## 5. QA + delivery
- `python edit/qa_table.py H1 > build/qa_H1_table.md` → StefanBrain QA → fixes → re-render.
- Competitor logos (ComfortWear: Skechers): skechers_blur.md.
- Review platform + board: review_platform.md, board_workflow.md. Commit code/JSON/MD (media is gitignored) and push.

## Gotchas
- PyAV can't open files here: pipe audio through ffmpeg into numpy for faster-whisper.
- A waiter that greps the render log for "Error" fires on harmless ffmpeg "Broken pipe" lines; wait for "wrote" or for the output file instead.
- Worker restarts kill background shells: write logs to files, and make waits resumable.
- Atria Kling with `audio_references` needs 5–30 s voice references; `sync/lipsync-v3` isn't callable.
- Kie balance is shared with other routines; check it first.
