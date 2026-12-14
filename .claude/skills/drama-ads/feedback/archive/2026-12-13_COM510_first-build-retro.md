# 2026-12-13 COM510 first drama build: retro

The first drama ad built here (COM510, nurse "third 12 in a row" shift-change skit, reference Nurse Babes m2307281213147126). No user note yet; this is the build retro the skill asks for. Scope: drama-ads "Production" section.

## What we built
3:38 film (H1), 112 shots, median shot 1.71 s (reference 1.57 s), one set (nurses' station + corridor), four characters, 52 lines (3 hooks + 49 body) from StefanBrain. Three hooks share the body.

## The two talking-shot routes, tested on the same line (H1, Sarah OTS keyframe)
| Route | Model (Revana) | Cost | Words | Result |
|---|---|---|---|---|
| A | veo-3.1-lite, line in the prompt, 6 s | $0.30 | exact | good motion, voice chosen by the model |
| A | seedance-2.0-mini, line in the prompt, 5 s | $0.25 | exact | good, voice chosen by the model |
| B | ElevenLabs v3 voice → omnihuman-2.0 lip-sync | $0.45 (+ ~70 ElevenLabs chars) | exact (it is our audio) | natural head/hand movement, voice fixed per character |

Both routes said every word right. We committed the film to **B** because it is the only route that keeps one voice per character across 52 lines.

## What worked (keep)
- **One OmniHuman clip per camera setup, not per line.** All of a setup's lines joined into one audio track with 0.4 s lead and 1.6 s gaps, then cut apart in the edit. 12 setups covered 49 lines: 12 uploads instead of 50, and the gaps give free listening/reaction footage of the same take. Measured audio lag between the clip and the track we sent: 0.00 s on all 12, so a line's offset in the track is its timecode in the clip. Identity, wardrobe and set held over 76 s in the longest clip.
- **Keyframes from two references:** character sheet + an approved OTS frame of the same set gave consistent faces, scrubs and set on every setup (Nano Banana Pro on Revana, $0.04 each, 27 frames, no re-rolls).
- **Dialogue track from the clean ElevenLabs files**, not the clip audio; picture follows. ASR (faster-whisper small.en) of every take against the script caught one bad take (line 41 dropped "three twelves") before any video was paid for.
- Listener reactions and inserts (Seedance 2.0 Mini 720p, $0.05/s, 4-8 s each) laid over the running line give the reference's cut-inside-the-sentence rhythm cheaply.
- Captions mapped from ASR word times onto the script's own words, so captions always read StefanBrain's spelling.

## What did not (fix next time)
- **Keyframe framing came out wider than asked** ("medium shot" gave knees-up; "medium-wide" gave a small figure). Ask for one size tighter than wanted; we pushed in 1.08-1.4x in the edit, which softens 720p sources.
- **Seedance Mini makes its own internal cuts** on multi-person prompts (sil_W_3 came back as 4 shots: three-shot, close-up, legs, single). Run a scene-cut detect on every silent clip before using it (now in the routine: `ffmpeg select='gt(scene,0.3)'`).
- OmniHuman needs ≥ 4 s of audio: pad one-line setups.
- OmniHuman output is 716x1284; everything is upscaled to 1080x1920 (the reference itself is 720x1280).
- Revana `get_videos` returns finished pictures inline: polling 20 keyframes at once costs a lot of context. Poll images in small groups, or `get_video` (no picture) then `get_video_link` only for the ones needed.
- Voices were chosen by description and pitch only (no listening here); the user should judge them on the first cut.

## Spend (Revana)
See `ads/video/projects/com510/README.md` for the final ledger.

## Production rule changes proposed for SKILL.md
1. Default talking route = B with one OmniHuman clip per setup (audio joined with gaps); Route A only for one-off wides with a line.
2. Scene-detect every generated clip; never use a cutaway across an internal cut.
3. Measured cost of a 3:40 two-to-four-character film: see README (about half the 2026-12-07 estimate).
