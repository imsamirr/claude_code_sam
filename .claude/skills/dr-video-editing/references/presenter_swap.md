# Presenter swap: same ad, new person on camera

Use this when a card says "same script, same video, change the presenter/avatar/doctor" (a woman instead of a man, a baby format, another age or look) or "make it into <format> rating shoes" on a finished winner.
User, 2026-12-15, after COM552 v3 and COM553 v2: "The quality is much better". This is the method that got there. Projects to copy from: `ads/video/projects/com553` (woman, English), `com552` (baby, English), `docswap1` (woman, Spanish).

## What stays and what changes
- Same words, order, scores, cuts and punch-ins (measure zoom per frame), b-roll, shoe pop-in timing, PiP positions, music stem, length. Do not "improve" the edit.
- Changed: the presenter, her/his voice, and only the offer lines the claims rules force: 45 days becomes 30 days, the line after it if it no longer makes sense (StefanBrain writes it), and the end card's current sale. Send both changed lines in one StefanBrain chat and keep the same wording across sibling iterations of one source.
- Logos: only Skechers stays blurred (user, 2026-12-14). Look at every competitor cut-out at full size on day one: winners often carry a burned-in blur on Hoka, Crocs, Nike or Brooks. Restore the real logo with an image edit of the same cut-out (nano-banana or nano-banana-pro: "put the logo back, change nothing else") and register it onto the original outline.

## Quality bar (the user's note on COM552/COM553 v1: "around the text there is some blur from the previous video ... the shoe style look too small ... quality needs to match the original video")
- Master at 1080x1920 even when the source is 720p, and redraw everything that sits on top of the picture at 1080: every caption (same font, box, position and timing, taken from an OCR track of the original: `com552/edit/cap_track.py`), the ORDER NOW pill and arrow, and the end card. Never copy burned-in caption pixels from a lower-resolution source: they come out soft and drag slivers of the old presenter along the box edges. Inpaint any old box edge that still shows past a new box.
- Rated shoes the presenter "holds" are big and sharp: about 60-65 % of the frame width (1.4-1.7x a typical 720p source), built from 1K/2K cut-outs (`com552/edit/shoes_hd.py`), never upscaled from the source. Keep the original's pop-in scale curve and timing. Put them in the chest band under the chin; captions go just below the shoe during the rating section.
- Cut-outs: nano-banana isolation on green gives clean edges at the original's framing; a shoe with green parts goes through isnet instead.

## Pipeline (details and commands in the com553 README)
1. Source from Drive; Demucs `htdemucs --two-stems=vocals` gives a voice stem and a music stem. Transcribe; list every shot type from frames (full frame, PiP, b-roll), by frame number, not rounded seconds. A 1.2 s full-frame shot can hide among PiP shots.
2. New presenter keyframe: image edit of a clean office frame of the original (nano-banana-pro on Revana or Kie). The model keeps the reference framing and will not widen it, so when the source zooms out past it, paste the generated person's matte into the original wide frame. Mask set props, and check old mattes for leftovers of the old presenter (a tie turned white once the shoe was replaced).
3. Voice: ElevenLabs speech-to-speech on the voice stem keeps every word and its timing, so the picture is never stretched. Test 4-5 voices and pick by pitch and word accuracy. Measure the reference narrator's pitch first: the baby-format reference uses an adult man's voice, and so does COM552. A new line is TTS, then STS into the same voice, spliced at the original sentence times. Words STS mangles (brand names such as "GoWalk") are fixed the same way, one word at a time. eleven_v3 TTS ignores `speed`. STS carries the source's prosody: measure the source's per-phrase pitch first (brand names, scores, offer lines); if a phrase sits far from the body (DOCSWAP1: call-outs ~190 Hz against ~130 Hz), use one consistent TTS read of the whole script instead, then lip-sync to it (spanish-ads step 3; user, 2026-12-15: "Her tone of voice changes").
4. Lip-sync: Kie `kling/ai-avatar-pro`, one job per span, from 1080x1920 keyframes. Submit jobs one at a time and never while a poller is writing the task file (a poller once overwrote a job id). Before paying for a PiP span, check that the source really has a PiP there (COM553 paid for 4.6 s that had none). Before cutting, run a frame-difference jump scan on every clip (any frame diff > 4x the clip median and > 8); a 3 fps sheet hides these jumps. OmniHuman on Revana jumps every 1-2 s past about 8 s: keep its segments under 8 s; Kling ai-avatar-pro held 16 s clean (user on COM514, 2026-12-15: "Make sure there are no glitches when AI avatar is speaking").
5. PiP: the PiP is a fixed window (head top to hands), not a scaled copy of the full frame. Fit the new person to that window, and draw a woman or child 10-20 % larger than a male PiP so the old outline is covered. A per-shot union mask (3 isnet samples, grown) is as good as per-frame masks and about 20x faster. Run one isnet process per core.
6. A baby's head sits lower and is wider: move overlays into the chest band so they never cover the mouth.
7. End card: track each animated element and paint per-element patches from their own start frame, so the old offer never flashes in. If the build-in still shows it, start from the settled frame (COM552 lost 2 s that way and that is fine). Run the offer audit on the intro frames too.
8. Render in chunks; mix the voice about +6 dB over the music stem and loudnorm to the original (about -14 to -15 LUFS).

## Cost (2026-12-14, Kie)
- About 2,100-2,200 credits for a 1:44 ad with 11-13 lip-sync spans (Kling avatar is most of it).
- About 18 credits per image edit.
- No credits for the quality pass (captions and shoes are redrawn, not generated).
- Revana's nano-banana-pro edits cost a few cents each.
