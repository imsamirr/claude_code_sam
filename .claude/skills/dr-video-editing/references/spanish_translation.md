# Spanish translation of a winning ad

User rule (2026-11-29): "Keep the EXACT same video and scenes, but change the voiceover only + captions (from english to spanish). The voiceover must always be the same gender as the original… It always needs to sound like a real person. Keep the SAME editing as the original video." The translation is provided in the task (never translate it yourself; if a line is missing, ask StefanBrain for that line and mark it).

## Case A: the original was cut with our engine (projects/<code>/edit exists)
1. `scripts/new_project.py <code>es --from <code>`; copy the original EDL, sources and gen/ (same shots, same in-points, same supers/cards translated).
2. `vo_script.json` = the provided Spanish, split into the SAME sections (H1–H3, P1…). Keep sentence order, so each English shot anchor maps to its Spanish sentence.
3. Voice: same gender as the original, a native Spanish voice (US-Latino unless the task says otherwise). Use ElevenLabs `eleven_v3` with `language_code: "es"`. Try 2–3 voices on the first 2 sentences, pick the most human one, and note why. Fallbacks: Kie ElevenLabs, Atria speech generate.
4. Anchors: the EDL anchors shots on English words. Re-anchor each shot on the first word of the Spanish phrase that carries the same meaning (StefanBrain can return the English→Spanish phrase map: ask it to align the two scripts line by line). Spanish runs ~15–25% longer: shots simply get longer; never drop a scene. If one section runs > 30% longer, ask StefanBrain for a tighter translation of that line.
5. Captions and supers: Spanish text in the same styles and positions. Watch caption widths (longer words); `text376.caption` wraps automatically.
6. End card in Spanish (offer wording from the task). Same music bed at the same level.
7. QA: StefanBrain checks the Spanish VO script + the shot table for meaning/timing mismatches; you check the 1-frame-per-2 s sheet against the English cut side by side (same scene order).

## Case B: only the finished English MP4 exists (old ad, other editor)
1. Download the original (Drive/Atria). Transcribe it (whisper small.en, word timings) and split it into sentences with their time spans.
2. Remove the English: separate the voice from the music/SFX with Demucs (`demucs --two-stems=vocals`) and keep `no_vocals`. Find the burned-in captions (`textscan.py`-style OCR on all frames) and remove them (inpaint the caption band; if the captions sit on a plain band, cover it with a matching blur strip).
3. Generate the Spanish VO per sentence (same gender, natural, see Case A step 3). Fit each Spanish sentence into its English sentence's slot:
   - shorter → pad with silence;
   - up to 15% longer → atempo ≤ 1.12;
   - longer than that → slow that part of the video (setpts ≤ 1.15) or freeze-extend the last frame of the shot by the remainder (never cut a scene).
4. Re-mix: Spanish VO + original music stem (same level), loudnorm −15 LUFS.
5. Burn Spanish captions in the original caption style (measure font/size/position from frames; match it as closely as possible).
6. Deliver the same way (review copy → In Review).
