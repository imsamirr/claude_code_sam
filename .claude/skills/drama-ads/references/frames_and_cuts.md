# Frames and cuts: what the reference ads look like up close

Second pass on 2026-12-07 after the user asked "have you studied it frame by frame to see the quality of each frame, and the transition between the scenes". Four ads (quia_nanny, lymph_glow, quia_airport, koriderm_cream): every detected cut as a before/after pair of frames (443 cuts), nine frames at full resolution, six cuts frame by frame, two speaking shots frame by frame. Sheets: `ads/video/research/drama/frames/` (`<ad>_pairs_NN.jpg`, `grid_a/b/c.jpg`, `strips.jpg`, `lips.jpg`); tool: `ads/video/research/drama/cut_pairs.py`.

## Frame quality

What every frame has:
- **Real skin.** Pores, neck lines, freckles, under-eye texture, wet skin with droplets. Nobody is smoothed. The older lead looks her age in close-up; that is the point of the story.
- **One light per scene, motivated.** Window light in the classroom, low sun in the yard, a practical lamp in the kitchen at night, stage light. Faces are lit from one side; backgrounds fall off.
- **Shallow focus.** The speaker is sharp, the listener's shoulder in the foreground and everything behind are soft. This also hides background faults.
- **A consistent stock.** quia_nanny: soft 1980s film, pastel, slight halation. lymph_glow: warm, contrasty, golden hour. quia_airport: clean, bright, modern. The look never changes inside an ad except on purpose (koriderm_cream: the stage is warm and saturated, the memories are cold blue).
- **Stable people.** Across 60–170 shots the lead keeps the same face, hair, earrings, rings and outfit for the scene. Wardrobe changes only at a scene change.
- **Correct hands.** Hands are on screen constantly (holding a cup, twisting a ring, pulling a rope, holding the tube) and are right in every frame looked at.
- **Framing variety:** wide master, two-shot, over-the-shoulder, single, extreme close-up (eyes, a hand on a steering wheel), insert of the object. Vertical 9:16, faces in the upper two thirds, captions under the chin.

Where they are weak (do better or hide the same way):
- **Text inside the picture is the tell.** Jars read "LEARDIAN", a passport is gibberish, a sign reads "Red Ray MOOTEL". Only the real product label is clean. Rule: no readable text on props, signs or screens unless it is checked letter by letter; keep the rest out of focus or out of frame.
- **Caption typos** ("was a women I didn't know"). Captions come from the script, spell-checked.
- **Background extras** are soft and sometimes identical; fine when out of focus, not when a shot rests on them.
- Delivery files are 720x1280 at about 0.6–1.0 Mbps, so fine detail is already lost on the platform. We deliver 1080x1920.

## Acting inside a shot

- Shots start already moving: a head turning in, a hand mid-reach, a mower mid-push. No shot opens on a still pose waiting to start.
- The mouth changes shape frame to frame with small head and brow movement; the gesture belongs to the line (he points under his own eyes on "Linda has more lines here and here").
- The listener reacts in frame (a blink, a look down, a swallow) while the other speaks.

## Cuts

Counts (hard / total detected): quia_nanny 74/77, lymph_glow 167/168, quia_airport 60/60, koriderm_cream 119/138. The "soft" ones were looked at frame by frame: all are hard cuts on fast movement or a camera move inside a shot. **There is not one dissolve, fade, wipe or flash in the four ads.** (2026-12-19: five of six newer top spenders do use 0.4–0.5 s dips or dissolves at changes of place or time; see the last section.)

How the cuts join:
1. **The cut lands inside the sentence.** In most pairs the same caption is on the last frame of one shot and the first frame of the next: the voice runs on and the picture changes mid-phrase, usually from the speaker to the listener's face or to what is being talked about. Cutting between sentences is the exception.
2. **Every cut changes size or angle.** Wide → single → over-the-shoulder → insert. Two consecutive shots of the same person from the same distance do not occur.
3. **The insert sits between two faces.** Daughter → the mother's hand tightening on the wheel → the mother's face. Husband → the ring that will not come off → his face.
4. **A new scene opens on the hard cut with something carried over.** The lead is in the last shot of the old scene and in the first or second shot of the new one (classroom close-up → the same two in the car). A new place starts on a wide or exterior that shows where we are, then goes in.
5. **Time cards sit on the picture, at the cut.** "THREE WEEKS LATER", "WEEK 1"… appear on the first frame of the new scene, over the live shot (upper third or centre), for about 1.5–2 s. Never a black card in these four (ads 1 and 2 of the 2026-12-19 set use 1 s chapter cards on black inside a dip; live-picture cards there hold 2–3.5 s).
6. **Sound bridges the scene change.** The last word of a scene is often still captioned on the first frame of the next place.
7. **The weeks montage:** one shot per week, about 2 s each, each in a different room, each with its card, hard cuts.
8. **Two timelines are separated by colour, not by transitions** (koriderm_cream: blue memory, warm stage), cut on the lyric line.

Shot length from this detector (which misses some cuts between similar close-ups): median 2.0 s (lymph_glow), 2.6 s (koriderm_cream), 3.3 s (quia_nanny, quia_airport); under 7 % of shots shorter than 1 s; quia_nanny and quia_airport hold a fifth of their shots past 5 s. The first-pass tool gave 1.3–1.8 s medians. Plan for a median of 2–3 s, with dialogue exchanges at 1.5–2.5 s.

## 2026-12-19: seven more ads, frame by frame (study `DRAMA_ADS_STUDY_2026-12-19.md`)

Every scene change, card and soft-looking join in the seven ads was checked with 14-frame strips. The detectors missed every dip to black in ad 2 and the dissolves in ad 4, and counted camera moves as cuts in ads 1, 3 and 7: always look at the strips.

**Joins.** Inside a scene every cut is hard (about 600 cuts in the six photoreal ads). At changes of place or time:
- ad 2: 13 dips to black and 4 black chapter cards;
- ad 5: 7 dips to black;
- ad 1: 6 fades or dips to black, plus 2 white flashes;
- ad 4: 3 dissolves and 1 light leak;
- ad 3: 1 dissolve, hiding a prop jump between two clips;
- ad 7: all hard cuts.

The dip measured in ads 2 and 5 is about 0.4–0.5 s: fade out 6–8 frames, 1–3 black frames, fade in 5–6 frames. The dissolves run 0.4–0.5 s. Ad 5 runs the caption and the voice straight across the black; ad 2 lets the voice stop first. Black chapter cards (ad 2) are about 1 s, white bold caps centred, fading in and out on black; ad 1 types them letter by letter. Cards on live picture (ads 4, 5, 7, ad 2's weeks) hold 2–3.5 s, often across two shots, in the upper fifth or the centre.

**Cuts and speech** (words mapped onto shots):
- Cuts while a line is running: ad 4 67 %, ad 2 56 %, ad 5 54 %.
- Cuts in pauses, onto a reaction: ad 1 78 %, ad 7 82 %.
- Scene changes fall in pauses or exactly on a first word.

**Shot length.** Medians run from 2.0 to 3.75 s, 7–25 % of shots run over 5 s, and the long holds are 13–19 s: a mirror, a confession, a back-story. The long holds in ads 7 and 3 are voice-over over a face that is not speaking. That is the cheap way to hold a face with AI, because nothing has to lip-sync; OmniHuman segments stay under 8 s (checks.md 5).

**Captions** (measured on 1280-high frames):
- Line pitch is 1.8–2.8 % of frame height.
- The top of the block sits 58–75 % from the top, under the chin and above the hands.
- Styles: white sentence case with a soft shadow and no box (ads 1, 4, 5); white bold lowercase on a translucent box (ad 2); yellow bold italic (ad 3); white condensed serif (ad 7).
- Ad 4 adds an ALL-CAPS speaker-name line, which also names off-screen speakers over reaction shots.
- No outlines.

**AI craft.**
- Faces hold across 100–150 shots, and wardrobe changes only at scene changes.
- The real pack is clean in every insert (composited or reference-locked); ad 7's end card is filmed product footage.
- Garbled text survives only on background props held under a second (ad 2's logo, ad 4's snack bag).
- Phone, email and laptop screens are clean UI, used as plot (ads 1, 2, 4, 7).
- Hands stay simple: resting, holding one object.
- Ads 1 and 2 carry the "after" with a different, younger or leaner face. That is a visual result claim, never for us.
- Ad 3 shows the floor: every shot a whole 8–26 s generated clip, coverage from in-clip camera moves, and a dissolve wherever two clips of one scene don't match.

**Sound** (levels only; nobody listened):
- Every master is about −17 LUFS.
- No ad has a true silence, apart from the black cards.
- The music bed sits 6–21 dB under speech. It sinks to near silence under the long explanation (ads 2, 5) or at the low point (ad 4), and comes up for wordless montages and payoffs.
