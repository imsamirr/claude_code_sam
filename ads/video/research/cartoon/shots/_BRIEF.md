# Brief for a per-ad shot reader (cartoon ads study 2026-12-08)

You are reading ONE reference cartoon ad frame by frame for a study whose goal is: learn what makes these animated ads good, so we (ComfortWear, an orthopedic-shoe brand making AI-generated cartoon ads with image-to-video models) can match the quality. You cannot hear audio; use the transcript for the words.

Everything is in `/home/user/claude_code_sam/ads/video/research/cartoon/`:
- `media/<name>.mp4` (720x1280), `media/cuts.jsonl` (detected cut times per file; the detector over-counts on flashes and misses soft transitions, so trust your eyes over it)
- `sources.md` (metadata, Atria auto-transcript per ad; burned-in captions are more accurate than the transcript)
- `sheets/<name>_1fps_NN.jpg` (whole ad, 1 frame per second, 30 frames per sheet, yellow time stamp on each frame) and `sheets/<name>_hook_NN.jpg` (first 10 s at 4 fps)
- `sheet.py`: `python sheet.py <video> <outprefix> [fps] [start] [dur] [cols] [rows] [w]` makes more sheets (put them in `sheets/` with your ad's name as prefix, e.g. `sheets/<name>_x_...`). Use it freely: 2 to 4 fps at w=300 or larger for the hook, fast sections, product shots, transitions, text you cannot read, and anywhere you need to see how something moves. For a single frame: `ffmpeg -v error -ss <t> -i media/<name>.mp4 -frames:v 1 sheets/<name>_f_<t>.jpg`.

Look at every 1 fps sheet and both hook sheets yourself (Read tool on the jpg), then zoom where needed. Do not guess what you did not look at; mark anything uncertain.

Write your result to `shots/<name>.md` with exactly these sections:

1. **Summary** (8 lines max): what the ad is, look, length, shot count you trust, voice (narrator / character speaks on screen / sung, as far as picture and transcript show).
2. **Hook, 0 to 10 s, frame level**: what frame 1 is, each cut time, what is on screen, text on screen (verbatim), what moves, when the first words land.
3. **Shot list**: one row per shot for the whole ad: `# | start-end (s) | words over it (short) | what is on screen | shot size (W/M/MCU/CU/ECU/INS) | what moves (character action / camera move / both / nothing) | join to next (hard cut / dissolve / wipe / match on object / camera carries / flash)`. Where a run of very similar shots repeats one set-up you may group them in one row but say how many shots and their lengths.
4. **Structure**: the sections of the ad with time ranges and % of length (hook, problem, failed fixes, mechanism, product, proof / results, offer, close) and what kind of pictures each uses.
5. **Sets and characters**: every location / world with how many shots and seconds it holds and whether it returns; every recurring character and how consistent face, outfit, proportions and props stay (name any slip with its time).
6. **How finished the animation is**: per typical shot, how much moves (full character acting, lip movement, secondary motion like hair/cloth/background people, camera moves), whether any shot is a still or a still with a zoom (list times), any visible AI glitches (list times), how literal each picture is to its line, and how metaphors are drawn.
7. **Text system**: caption font look, case, size relative to frame width, colour, outline/box, position (y as % of frame height), words per caption, how captions change (word by word / phrase), highlight colours; any headline, chapter card, label, in-scene lettering; end card. Quote examples with times.
8. **Product**: first time shown (s and %), every product appearance with time, how it is drawn (accurate pack / in the story world / in hands / scale), total seconds where the product is the subject, offer and guarantee pictures.
9. **Transitions and pacing**: how scenes change (count hard cuts vs others), how a change of place or a move into a mechanism world is handled (give 3 examples with times and exactly what the last frame before and the first frame after show), the longest and shortest shots and what they are, whether the cut falls inside a phrase.
10. **Ten things this ad does that an AI-generated cartoon ad usually fails at**, each with a timestamp.

Rules: facts with timestamps, no praise words. Do not run git commands, do not call any paid API, do not write outside `shots/` and `sheets/`. Your final message to me: under 150 words, the three most important findings and any part you could not read.
