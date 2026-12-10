# How to write a reference teardown (Dec 10 batch)

## Step 0: get the reference yourself (Samir: "Make sure you understand the reference scripts and see whether it's a song ad, drama ad or regular voiceover with b-roll ad. If needed, watch the reference video.")

1. Load the schema for `mcp__Atria_MCP__inspo_ad_transcript_get` with ToolSearch, then call it with the ad id (e.g. `m1010419265329623`).
   - It returns the transcript and a `video_url`.
   - Each call costs 1 Atria credit, so call it once per ad, one at a time. Note the credits charged.
   - If the status is `not_transcribed`, don't pay for generation. Download the video and run `python3 -I /home/user/claude_code_sam/.claude/skills/video-briefs/scripts/transcribe.py <mp4> <out.txt>`.
2. Save the transcript, with timestamps, to `.../notion_briefs_2026-12-10/refs/<adid>_transcript.txt`, with the Atria link as the first line.
3. **Watch the video.**
   - Download `video_url` with curl into `/tmp/claude-0/-home-user-claude-code-sam/36efec24-4edc-56d3-b649-64b4625952cf/scratchpad/refs_1210/<adid>/`.
   - Extract frames: `ffmpeg -loglevel error -i <mp4> -vf fps=1/5,scale=270:-1 <dir>/f/%03d.jpg`. Use fps=1/3 for ads under 60s.
   - Build a contact sheet with `python3 -I /home/user/claude_code_sam/.claude/skills/video-briefs/scripts/frame_sheet.py <dir>/f <step_s> <dir>/sheet.jpg`, then Read the sheet as an image.
   - **Check the audio for music and singing:** `ffmpeg -i <mp4> -af volumedetect -f null - 2>&1 | grep volume`. Then judge from the transcript too: rhymes and repeated chorus lines mean a song.
4. **Classify the format** precisely, with evidence:
   - SONG (sung lyrics);
   - DRAMA (several acted characters with dialogue; say whether they're real actors, photoreal AI or animated);
   - VOICEOVER + B-ROLL (narrator off camera over footage);
   - TALKING HEAD / UGC (one person to camera, creator, doctor or podiatrist);
   - SKIT / POV;
   - ANIMATION or STORYBOOK;
   - a MIX (say which parts).

   Note the speakers and their genders, the setting, the on-screen text style, the music, the pacing and when the product appears.
5. Write `.../refs/<adid>_visual.md`, about 150 words, covering these format notes.

The teardown's first line must state the **FORMAT** in capitals, e.g. "FORMAT: DRAMA (photoreal AI-acted, 3 characters)".

**Direction for this batch:**
- Samir wants **aggressive, sales-first copy**: strong claims, fear and stakes, blunt competitor takedowns.
- The only limits are what's untrue or unknown:
  - product facts must be true (not zero-drop, not barefoot, "lightweight" and "breathable" unconfirmed);
  - no invented stats, customer counts or reviews;
  - no fake stock scarcity;
  - no claim that it cures or reverses conditions (e.g. "cures neuropathy", "reverses arthritis").
- So in the "can't claim" part of the intro card, list only those. Don't list ordinary compliance caution.


You're analyzing reference ads for ComfortWear video briefs. **You don't write any ad copy.** StefanBrain writes every word later. Your job is to study the reference closely enough that the writer can reproduce what makes it work.

## Read first
- `/home/user/claude_code_sam/ads/brands/comfortwear/research/mechanism_playbook.md`: the intro card, the eight devices, the feature map and the claim limits.
- `/home/user/claude_code_sam/ads/brands/comfortwear/research/ComfortWear_brief_rules.md`: product facts, offer and claim rules.
- `/home/user/claude_code_sam/ads/brands/comfortwear/scripts/stefanbrain/notion_briefs_2026-12-10/tasks.json`: each task's concept (Samir's idea) and comment.
- The reference files in `.../notion_briefs_2026-12-10/refs/`:
  - `<adid>_transcript.txt` (timed);
  - `<adid>_visual.md` (format notes);
  - `<adid>_sheet.jpg` when it's there. Contact sheets for most ads are in `/tmp/claude-0/-home-user-claude-code-sam/36efec24-4edc-56d3-b649-64b4625952cf/scratchpad/refs_1210/`, and you can Read them as images.

## Write one file per task: `.../notion_briefs_2026-12-10/<CODE>_teardown.md`

Quote the reference verbatim wherever the card asks for a quote. Use timestamps.

1. **Reference:** ad id, brand, product sold, length, format (from the visual notes).
2. **Why it works**, 5 to 8 bullets. Be specific:
   - the hook device and its exact words;
   - the open loop;
   - the villain;
   - the emotional arc;
   - the rhythm (sentence length, repetition, callbacks);
   - the proof;
   - how it handles price and the offer;
   - the close.
3. **Structure map:** the reference beat by beat, with timestamp and percentage through. Each beat gets its function (hook, stakes, enemy, discovery, reveal, proof, offer, CTA) and a short verbatim quote. Count the words in the whole transcript.
4. **Reference intro card.** Fill every field of the template in `mechanism_playbook.md`:
   - hook device;
   - enemy or reframe, quoted;
   - product reveal: % through, who delivers it, and which of the 8 devices;
   - bridge line, quoted;
   - analogy or coined name, quoted;
   - the features named, with the count and each in exact words;
   - the proof event;
   - the one-for-one map to true ComfortWear features (use the feature map in the playbook);
   - what we can't claim, and how that sentence should be handled;
   - the hero feature for our script.
5. **Adapting to Samir's concept.** Map the concept onto the reference's structure: which beats carry over unchanged, which get swapped, and where the concept's specific situation goes. Examples of situations: Target store aisle, one nurse finishing her shift vs one calling in sick, plus-size Disney with 3 parks vs 1, European cobblestones, neuropathy, back-to-back 12s, ELI5, heavier women with knee pain, knees/hips/back "jammed".

   Also list:
   - what in the reference is **not transferable** (product type, socks vs shoes, compression, barefoot, nerve claims, stats, prices, guarantees, customer counts);
   - the safe replacement for each.
6. **Account fit.** Which of these apply, and how:
   - audience named in line one;
   - podiatrist or doctor early;
   - reveal timing vs our early-reveal learning (keep the reference's structure, but flag a late reveal);
   - the proof event on camera;
   - a non-discount reason to buy now (Dec 31 FSA deadline, gifting, New Year, a trip);
   - the landing page.
7. **Competitor examples.** Load `mcp__stefanbrain__swipes_search_ads` and `mcp__stefanbrain__swipes_get_ad` with ToolSearch. Find 1 or 2 long-running comfort-footwear, insole or sock ads that **introduce their product with the same device** as this reference. Give their ids and what the stored transcript or read shows, quoting only what's stored. If the search returns nothing useful, say so. Don't spend more than about 4 searches per task.
8. **Length target:** the reference's word count, and the matching target for our script (±15%).

Keep each file under about 1,200 words. Don't open anything outside `/home/user/claude_code_sam` and the scratchpad path above.
