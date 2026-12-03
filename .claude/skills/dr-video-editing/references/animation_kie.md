# Cartoon / Pixar-style / animation tasks (Kie.ai)

User rule (2026-11-29): "use Kie.Ai to generate these scenes. Use the best quality but most cost efficient model."
Prices from kie.ai on 2026-11-29 (1 credit ≈ $0.005; Kie marks them beta, so re-check kie.ai/pricing before a big batch).

## Rules from the first review (user, 2026-11-30) — these override anything below
- **100 % cartoon.** A Pixar ad has no live footage at all: product, claims, offer and walking shots are generated in the same style (the Hybrid Bridge is retired). Our shoe still matches the real product: pass the product photo as a reference in every keyframe that shows it.
- **Emotional story first**: one character, stakes, a turn, a payoff. Mechanism scenes sit inside the story.
- **Nothing shared between concepts**: every ad gets its own scenes in its own world, including mechanism, product and close.
- **1080p** for every clip.
- **Literal, readable shots**: cartoon versions of the named competitor shoes (thick-foam runners: Hoka / On Cloud silhouettes without logos), the named place, "heels on fire", a single foot in side view for anatomy, side-by-side comparisons.
- **Hook text small, gone by 0:03; no top supers** except numbered features / competitor names (house_style.md).
- Budget follows from these: ~25–30 unique clips per ad. Quote the cost in the report; don't save by reusing scenes.

## v2 method (2026-11-30, after the first review) — this is how a cartoon ad is made now
Files: `projects/com471|472|473/edit/scenes47x.py` (my scene direction), `edl47x.py`, shared builder `projects/pixar3/pixar_edl2.py`, copy in `projects/pixar3/v2/PIXAR_V2_COPY.md`.
1. **Model the story on our own drama winner** (COM296 "Nurse wants to quit", hook_learnings.md): first person, one voice, 10 beats: sting line → why it hurt → what she'd been using/hiding → what failed → low point → mentor shows our shoe → order (claims) → trial in time steps → payoff (someone notices) → lesson + offer.
2. **I write the beats and the scene list; StefanBrain writes only the words** (3 hooks = 3 ways into beat 1, a ≤ 7-word call-out label per hook, body in numbered beats, end card). Check claims, ask for contractions (TTS), send back any absolute ("never", "zero").
3. **Scene list = one 8 s clip per entry, staged as two beats** (A 0–3.8 s, B 4–7.8 s) so each clip gives two ~3–4 s shots. ~28–31 clips per ad for ~115–130 s. Every clip is unique to the ad and literal to its line:
   - hook: wide shot of persona + place (Colosseum, ICU corridor, ride queue), then the two-shot of the sting line; H2 opens on an audience call-out scene, H3 on the low point.
   - named competitor types as cartoon designs without logos (thick-foam "Hoka-style", pod-sole "On Cloud-style", clogs); side-by-side press/weight tests for "soft vs support".
   - anatomy = "ONE single foot, seen from the side" cutaway (write that in the prompt, or you get two feet); "heels on fire" = literal little flames.
   - our shoe: pass the product photo as a reference in every keyframe that shows it, and say its colour in words; old shoe vs our shoe must be explicit in "she holds X / she wears Y" shots (the model swaps them).
   - claims: doctor + podiatrist thumbs-up, a crowd wearing the shoe (500,000+), HSA card at checkout; offer: festive street walk + gift-box hero shot for the end card.
4. **Keyframes**: Nano Banana 2 at 2K (12 cr) with the character sheet(s) + product photo as refs; new characters get a second sheet (Nano Banana Pro, 18 cr). Say "one continuous full-frame picture… key action in the upper two-thirds; the ground continues to the bottom edge" (asking for a "calm bottom quarter" produces a blurred band). Contact-sheet all of them, re-roll misses, THEN animate.
5. **Clips**: Veo 3.1 Lite at **1080p** (35 cr; result JSON is nested, kie.py handles it). End every motion prompt with "quiet ambient sound only, no speech, no voices"; "Audio generation failed" and "Internal Error" are retried with a shorter, calmer prompt (failed tasks cost nothing). Contact-sheet every clip at 3 points; Veo drifts off-model late in a clip when the camera pushes in, so use the early part.
6. **Edit** (`pixar_edl2.py`): anchors ≥ 1.6 s apart, shots clamped inside their 8 s clip, zoom ≤ 1.035 (keeps 1080p sharp), **no supers**, small top label 0–3 s (`label`), subtitles at y ≈ 1370, end card in the top third with the product visible below, a different emotional music bed per ad (Suno via Kie), a different voice per character.
7. **Cost target (user, 2026-11-30: "Is there a way to do it for less than $5 per task?"): under 1,000 credits per ad.** **Raised 2026-12-02 (user: "Can you exceed the credit limit by an extra 1,000 credit if it will improve the quality significantly (for all CARTOON ads)"): cartoon ads may go up to 2,000 credits, but only where the extra spend buys a clear quality gain (Veo instead of the cheaper model on a shot that drifts, 2K keyframes, a re-roll of a weak scene). 1,000 stays the target; say in the delivery what the credits above 1,000 bought.** v2 cost ~1,500 (~$7.50). The recipe that gets under 1,000 (~950, ~$4.75) for ~28 unique scenes:
   - Keyframes on Nano Banana 2 at **1K** (8 cr), not 2K (12). 2K only for a frame used as a still.
   - **Face / acting shots (~12): Veo 3.1 Lite at 720p (30 cr)**, upscaled to 1080p in the render. Kie's "1080p" (35 cr) is the same 720p render upsampled.
   - **Shots with no face (~12: feet, shoes, product, backs, wides): `wan/2-6-flash-image-to-video` 720p 5 s, `audio: false`, `multi_shots: false` (20 cr).**
   - **~4 inanimate shots (product on a table, gift box, packshot) as stills** with an engine push-in: no video credits.
   - Re-roll allowance 10%. Check every keyframe before paying for its clip; assert prompt edits landed before a re-roll.
   - A second full pass doubles the cost, so get the story, scene list and keyframes right first.
   Model test on COM471 keyframes (2026-11-30, 240 cr): Veo Lite holds the Pixar face best. Wan 2.6 Flash (20 cr) is sharp and keeps outfits and shoes, but the face drifts toward a more realistic look within a second and it adds a hard cut unless `multi_shots` is false: no-face shots only. Grok Imagine (27 cr, 6 s) is softer and drifts too. Seedance 2 Mini (41 cr) costs more than Veo and loses the face and the shoe. Seedance V1 Pro Fast (16 cr) returns landscape only: unusable for 9:16. `kie.py` jobs take any market model via `"model": "<vendor/model>", "input": {... "@first" ...}`.
8. **kie.py rules**: never run two `kie.py jobs` on the same outdir at once unless they touch different ids (the log is merge-saved now); `@K_x` first frames are taken from the file on disk, so re-rolled keyframes are always the ones animated. Verify a prompt edit landed (assert) BEFORE paying for a re-roll.

## Production rules after the Loom review (user, 2026-12-03): these come FIRST on every cartoon ad
Source: feedback/2026-12-03_CARTOON_loom-review-COM480-COM473V2.md (read it; frames in ads/video/review/loom_2026-12-03/). The user's verdict on COM480 v1: "a lot of images, not actual animation scenes. The scenes don't really correspond to the text... fillers and a lot of mistakes in terms of glitches."

**Credits: there is no cap on cartoon ads** (user: "You can remove the limit on the credit... I do not want you to feel limited and make mistakes due to that"). Items 7 and the 1,000 / 2,000 figures above are history. Report the spend; never choose a still, a punch-in or a cheaper model that drifts in order to save credits.

Work in this order, and do not skip a gate:
1. **Understand the script.** For every line write a row: the line, what the viewer must SEE (who, doing what, with which object, which body part), where, and which shoe is on whose feet. One pain per shot, on the named body part (foot = wincing at the foot, hip = hand on the hip and struggling to stand). At home in pain the shoes are off. The person who owns the good shoes is confident in them; the person in pain is the one who struggles up and tries them. A feature line shows that feature and nothing else (toe box = top view of the toe box, with bunions pushing out of the narrow rival; grip = the real tread and someone walking through water on the floor). If you cannot say what a shot proves about its line, it is filler: replace it.
2. **Scene bible.** For every location: a floor plan in words (where each chair, table, door, fence and path is; seats go beside the path, not on it), who is present for the whole scene, who is seated and who stands, what each person holds, what each wears including which shoe and colour. Nobody and nothing appears, vanishes, changes seat or changes hands between shots unless a shot shows it happening. Two characters in our shoe wear two different colours (e.g. purple and white-blue, which is navy_blue in brand.json).
3. **Products.** Competitor shoes are the real design, recognisable, with the logo, drawn in the cartoon's style (the actual Hoka Bondi, not a generic foam shoe); a flattened sole is that shoe's real foam gone flat. Our shoe is the Ortho Stretch from the product photos in every shot: same knit, panel, sole, laces and tread, at true scale (a close-up fills the frame; it is never larger than the room behind it). Put every product shot on one sheet beside the photos before animating.
4. **Characters.** The sheet matches the persona plainly (a plus-size persona is clearly plus-size) and is used as a reference in every keyframe.
5. **Keyframes, then a continuity pass.** Lay consecutive keyframes side by side in story order and check each pair against the bible (people present, positions, seated/standing, props in hands, shoes on/off, shoe colour, time of day). Fix keyframes before paying for motion.
6. **Every shot is an animated clip of the action in its row.** No stills and no slow push-in on a still, except an insert of a flat object (calendar, card) under 1.5 s and the end card. Motion prompts describe the action the line names (she hands the shoe over; she walks straight and confident; the cousin comes through the door with luggage), not a camera move.
7. **No freezes.** A shot never outlasts the usable motion in its clip. If the line is longer than the clip, generate a longer clip or a second angle; never hold the last frame.
8. **Glitch scan** of the finished cut at 3 fps: limbs through furniture, floating figures, objects vanishing from hands, props appearing, warped faces, a scene that looks pasted in. Regenerate every one.
9. **Text.** Captions only. No top labels of any kind on cartoon ads, numbered features included (this tightens the older rule). A caption never covers the shoe or the thing the line names: move the caption or frame the subject higher. Drop any caption that cannot be read against its background.
10. **Offer props** look like the real thing: HSA/FSA as a benefits-card design without numbers, set squarely in frame; the guarantee as a certificate-style "30-day money-back guarantee" badge.
11. **Sound.** Brand and medical words must be sung or spoken correctly ("podiatrist" was wrong in COM473V2). Check with two different transcription passes and, where a word is in doubt, respell it phonetically in the lyric and regenerate; say in the delivery which words you could not confirm by ear so the user knows where to listen.
12. **Read the brief again against the finished cut**, line by line, before delivery.

**Previews to the user (they asked for them: "You can send me multiple previews if needed"):** upload to the review platform and say so on the Notion task at three points: (a) the storyboard, one keyframe per line with its line under it, as a single contact-sheet video or image set; (b) the animated hook plus the first full scene; (c) the full cut. Keep working after (a) and (b); do not wait for an answer, but apply any note that arrives.

## Hook scene and transitions (study 2026-12-02)
Source: `ads/video/research/animation/CARTOON_EDITING_STUDY_2026-12-02.md` (9 Atria ads: 5 HIKE Footwear, Harvest Fusion, Thesis, Rife, Traya; against COM471–473; sheets in `study_2026-12-02/`). Every rule below has at least two ads behind it. [M] = measured, [J] = judged from the sheets. ⚠ = differs from a rule above or in house_style.md; both are kept until the user decides (list at the end).

**Precedence (dispatcher, 2026-12-02, after the user said the cartoon ads were "not focusing on the hook scenes properly, and not transitioning scenes properly"): on cartoon / Pixar / animation ads the rules in this section WIN wherever they are marked ⚠ against an older rule: hard cuts (engine dissolve 0), cuts inside the phrase, inserts of 0.7 to 1.5 s, a returning master shot, coverage sets per beat, frame 1 = the conflict, no hook label on a story cartoon. Live-action ads keep the older rules. If the task's own reference video does something different, the reference wins for that task. Coverage costs more: the per-ad ceiling is 2,000 Kie credits (item 7 above).**

Hook (0–5 s)
1. Make frame 1 the problem happening: an act between two people, or between her and a thing, with her "before" posture (HIKE: he walks ahead and she trails with her head down; he leaves with the suitcase). Mute it and look for one second: if all you can name is the place, re-do the keyframe. [J] ⚠
2. First cut by 3.3 s; 2 or 3 set-ups in the first 5 s (HIKE 2.57 / 4.53 s and 1.73 / 4.60 s; Thesis 1.67 / 4.83 s). COM473 held one shot 4.33 s. [M]
3. Each hook set-up is another place or a clear step closer; same people, same outfits, same sides of the frame. Write the sides into the scene list. [J]
4. Voice from 0.0–0.3 s. Tell StefanBrain the fact, not the wording: the line that hurts is complete by 2.5 s and the place is shown, not said. [M first sound, J line]
5. One text element in the hook: the caption. No hook label on a story cartoon (none in the four story winners here, nor in Orthora or Healthy Feet NYE). [J] ⚠
6. Show the after-state or the deadline by 0:25 (HIKE 0:14 and 0:23; reunion ad calendar 0:09). Ours showed it at 1:15–1:27. [J]
7. Her old shoes are on her feet in frame 1; our shoe is on feet, unnamed, in the first 15 % of the ad (HIKE 0:45 of 9:02, 1:05 of 7:43). [J]

Scene changes
8. Hard cuts only: set the engine dissolve to 0 for cartoon EDLs. Winners: 85–97 % of cuts with no mixed frame; COM471–473: 6–23 % (`engine4.py` `DISSOLVE = 4` ghosts two characters into each other). [M] ⚠
9. One stylised transition per ad, used only on a jump in time: a white flash, a black-and-white or grey flashback grade, a rewind effect, or a chapter card. [J]
10. Cut inside the phrase: anchor each shot on the noun or verb it shows, two or three anchors per sentence, so the caption runs across the cut (same caption on both sides in 6/9, 8/9, 9/9, 7/8 sampled winner cuts; ours 4/10). [M, sampled] ⚠
11. Every cut changes size (wide ↔ close-up ↔ insert) or subject. Never cut between two parts of one clip at the same framing (COM473 0:20.0, 0:24.1). [J]
12. Give every story beat coverage from one set: a master (wide or two-shot), each face, 2–3 inserts; the master may come back. Generate the close-ups and inserts with the master keyframe as a reference ("same room, same light, same outfits; camera now close on …"). A beat told in one shot over 4 s fails (HIKE 2–3 % of shots over 4 s; ours 23–34 %). [M/J] ⚠
13. When the line names an object or body part, cut to a 0.7–1.5 s insert of it in the scene's light; a list gets one insert per item (HIKE 0:08–0:10; Harvest Fusion 0:37–0:53). [J] ⚠
14. No character jumps position without a camera change. Inside a scene everyone keeps their side; across locations the heroine keeps her third of the frame and her direction of travel. [J]
15. Colour carries state and is held: one "before" outfit, one "after" outfit, the mentor in the ad's one saturated colour, one grade for flashbacks. [J]
16. Mechanism and metaphor shots share one separate look, entered once and held for at least 4 shots. No single dark x-ray frame between two daylight shots (COM473 0:26, COM471 0:29). [J]
17. The product is the same object in every shot: put all product shots on one contact sheet beside the reference photo; draw feature overlays on that shoe (COM471 0:54–0:57 and COM473 1:05–1:08 showed a different shoe). [J]
18. Lock the camera off on at least 4 shots in 10 ("locked-off camera, no camera movement" in the motion prompt); push in on no more than 3 in 10, on faces at the lines that hurt and on reveals. HIKE dramas 44–57 % static, 15–26 % push-in; ours 53–63 % push-in. [M]
19. Pace: voiced story median 1.4–1.9 s with 15–30 % of shots under 1 s and under 5 % over 4 s; song median 2.4–3.5 s. [M] ⚠
20. No whoosh or hit on ordinary cuts. Ride the music with the story (down at the low point and the product explanation, up at the payoff and close): the quietest 10 s no more than half the loudest. Ours was flat. [M level, J cause]
21. Captions: one line of 1–4 words (two short lines for a song), box about 4–5 % of the frame height, at 62–70 %; change on the word, not on the cut. [J]
22. Bring the offer in over the last story shot (logo or badge fades in and holds across the cut to the pack shot). [J]
23. No headless character shots; feet and hands only as inserts of 1.5 s or less. [J]

Checks before delivery: dissolve test (clean cuts ≥ 85 %), caption-across-cut count on 10 strips (≥ 6), product contact sheet, camera split, shot-length percentiles.

Conflicts flagged, not resolved: rule 8 against the 4-frame dissolve (house_style.md, SKILL.md; that note was on live-action COM458); rules 13 and 19 against "anchors ≥ 1.6 s apart" (step 6 above) and "drop any shot that can't hold ~1.5 s"; rule 10 against "cut in the breath before the word"; rule 12 against "no recognisable shot twice in one ad" and against "one 8 s clip per entry, two 3–4 s shots" (step 3 above); rule 1 against "hook: wide shot of persona + place" (step 3 above); rule 5 is stricter than "hook text small, gone by 0:03" (it removes the label). Coverage needs more keyframes and short clips than v2's 28–31: expect above 1,000 credits, inside the 2,000 ceiling (not tested).

## Defaults
**Budget rule (user, 2026-11-30: "We need to be more efficient with the credits" + "Make sure it is still high quality… similar to the reference"): ≈450 credits (~$2.25) per ad, at reference quality.** Everything moves like the reference (no slideshow of stills): stage each 8 s Veo 3.1 Lite clip (30 cr) with 2–3 actions/angles and cut it into 2–3 shots (median ~1.6 s), ~10 clips per ad; real library footage carries the second half (Hybrid Bridge). One Nano Banana Pro character sheet per ad; keyframes on Nano Banana 2 (8 cr) if a side-by-side test on one scene matches Pro, else Pro. Contact-sheet every keyframe before animating. Upgrade a single shot to Veo Fast/Kling only after it failed on Lite. Quote the cost before going over ~$2.50 per ad. The table below is the price list, not the default mix.

| Job | Default | Cost | Fallback (cheaper) | Upgrade (hero shots) |
|---|---|---|---|---|
| Character sheet / keyframes | **Nano Banana Pro** `nano-banana-pro` (up to 8 reference images) | $0.09 per image (1K/2K) | Nano Banana 2 `nano-banana-2` $0.04, Seedream 5.5 $0.018 | — |
| Scene clips | **Veo 3.1 Fast** (`model: "veo-3-1"`, `input.model: "veo3_fast"`), first frame = the Nano Banana keyframe, 9:16, 720p or 1080p, 4/6/8 s, audio included | ~$0.30 per clip (720p), $0.325 (1080p) | Veo 3.1 Lite `veo3_lite` $0.15, Hailuo 2.3 std $0.15 / 6 s | **Kling 3.0 Pro** (`kling-3.0/video`, mode pro) $0.10/s silent at 1080p, 3–15 s, `kling_elements` keep up to 3 characters consistent |

Not worth it on Kie: Seedance 2.x (3–10× the price per second), Kling 4.0 (pricier than 3.0). Sora and Runway are not offered.

## API
- Create: `POST https://api.kie.ai/api/v1/jobs/createTask`, header `Authorization: Bearer $KIE_AI`, body `{"model": ..., "input": {...}}`.
  - Veo 3.1: `input = {model: "veo3_fast", prompt, image_urls: [first_frame_url], generation_type: "FIRST_AND_LAST_FRAMES_2_VIDEO" | "REFERENCE_2_VIDEO", duration: 8, resolution: "1080p", aspect_ratio: "9:16"}`.
  - Kling 3.0: `input = {prompt, image_urls: [first, last?], mode: "pro", sound: false, duration: "5", kling_elements: [...]}`; name characters `@name` in the prompt.
  - Nano Banana Pro: `input = {prompt, image_input: [refs], aspect_ratio: "9:16", resolution: "2K", output_format: "png"}`.
- Poll: `GET https://api.kie.ai/api/v1/jobs/recordInfo?taskId=...` every 3 s; `data.state` = success/fail; `json.loads(data.resultJson)["resultUrls"]`. Errors come back as HTTP 200, so check `code`. Files expire after 14 days, so download at once.
- Image inputs must be public URLs: upload local files to a temp host first (e.g. redpanda tempfile, used before), or use Atria media URLs.
- **Balance first:** `curl -s -H "Authorization: Bearer $KIE_AI" https://api.kie.ai/api/v1/chat/credit`. The key is shared with other routines that drain it (it fell from 1,560 to 102 in Nov 2026). If it's too low, say so at the top of the report and fall back to Atria (Kling 4.0 Flash ~52 credits per 5 s clip; Nano Banana image 3–6 credits) rather than stopping.

## Two proven formats (studied 2026-11-30, ads/video/research/animation/)
- **A. Pixar mechanism explainer** (BREAKDOWN_elias_pimple_cartoon.md; "$47K in 6 days"):
  - ~80 s, female VO at ~190 wpm over a quiet bed; small white uppercase captions mid-frame; hard cuts, median 1.6 s.
  - Beats: callout + failure hook → reframe ("isn't X, it's Y") → why every fix fails (one cross-section set, swap the treatment) → the cycle → the mistake → new mechanism + product → how it works → proof → identity close.
  - The enemy is a cute character with emotions inside a cross-section. Literal visual metaphors for every line (a carousel for "keeps it going"). One consistent hero character in 3 outfits.
- **B. Pixar emotional drama / "singing ad"** (BREAKDOWN_elias_youtube_ai_drama_tutorial.md; creator claims €200k+/month):
  - 2–3 min story with twists; the product is the resolution; music-led (Suno song), sometimes no VO.
  - The creator's own fixes: add subtitles, faster pacing, more B-roll.
- Both: build a style bible first, "tweak with your eyes" until the frames look right (prompts are only guidance), and show our real shoe (it must look exactly like the product). Go aggressive on story, stakes and villains (see house_style.md "Aggressive DR"); fictional characters are fine because they are clearly a story; never present invented stats, studies or reviews as real.

## Playbook
`pixar_playbook.md` (StefanBrain): the 9-beat blueprint with % timings for 60/75/90 s, character archetypes (sufferer / villain / hero), the visual-metaphor law, the Hybrid Bridge Rule (morph the 3D shoe into real product footage at ~50% and cut in real women walking), the audio and caption specs, 3 ComfortWear concepts, a 75 s shot-by-shot master script ("The Theme Park Collapse") and its style bible with generation prompts.

## Workflow
1. StefanBrain: script + scene list from the brief/reference (as for live action), plus a **style bible**: character descriptions, palette, lens, lighting, 3D/2D look.
2. Character sheets with Nano Banana Pro (front/side/expressions) → approve them yourself against the style bible (consistency first).
3. One keyframe per scene (Nano Banana Pro with the character sheets as references) → look at all of them on a contact sheet and re-roll misses before spending on video.
4. Animate each keyframe (Veo 3.1 Fast; Kling 3.0 Pro for the 3–5 hero shots with the main character in motion). Generate 1 take per scene, re-roll only the ones that fail.
5. Edit in the engine like any project (gen/ clips are exempt from the continuous-take check); the VO, captions, supers, end card and QA are the same.
6. Log credits per scene in the project README; report the total.
- Note from the account: AI-illustrated explainers (COM405/COM406) revealed the product late and underperformed. Show our real shoe (library product shots) early, even inside a cartoon.

## Pilot results: COM471-473 (2026-11-30): what worked, and how to repeat it
- **Cost:** 3 ads × 3 hooks for ~1,200 Kie credits (~$6). Breakdown: 3 character sheets on Nano Banana Pro (18 cr each); 31 keyframes on Nano Banana 2 1K (8 each) plus 3 re-rolls; 28 Veo 3.1 Lite 8 s clips (30 each); Suno V4_5 music bed (`POST /api/v1/generate`, `instrumental: true`, 2 tracks).
  - Log cost per task from `recordInfo.creditsConsumed`. `scripts/kie.py` records it; the account balance is shared and drops with other routines.
- **Share across ads:** the cross-section clips (foam pancaking, heel bone, tendon, weight test, arch + rocker) and the claim stills (doctor, podiatrist, HSA card, guarantee seal) served all three ads. Only persona/world shots are per ad, about 8 clips each.
- **One 8 s clip feeds 2–3 cuts:** stage each prompt with 2–3 actions or camera moves in the same set. Veo cannot cut to another location inside one clip.
- **Quality checks:**
  - Contact-sheet every keyframe, and every clip at 0.5/2.5/4.5/7 s, before editing.
  - Veo can morph late in a clip (V_heel turned into a skeleton after 4 s): use only the clean window; `pixar3/lint.py` checks it.
  - Veo refused one clip for "third-party content" (a too-branded theme park). Rewrite the motion prompt neutrally and retry; failed tasks cost nothing.
- **IP:** no Disney ears, characters or castle in generated frames. One keyframe produced a Cinderella-like castle and was re-rolled.
- **VO:** eleven_v3 Sarah reads long bodies at ~145 wpm even at speed 1.12. Apply pitch-preserving `atempo` to reach ~185 wpm and divide the word times by the same factor (pixar3 notes; slow copies kept as *_final_slow).
- **Edit:** `projects/pixar3/pixar_edl.py` is the shared builder.
  - Anchors must be ≥ 1.3 s apart (about 5 VO words at 185 wpm), or the engine drops them and stretches the previous shot. The builder prunes them itself, favouring earlier anchors.
  - It pulls a gen shot's in-point back so the shot ends inside its 8 s clip.
- **StefanBrain QA rules (from its review of the cuts):**
  - Hooks run in strict story order: happy, stumble, collapse, tears. Never open on tears, cut back to happy, then return to tears.
  - Keep the metaphor character on screen for its own words (heel bone during the heel line, tendon during the tendon line).
  - The Hybrid Bridge is one-way: once real product footage starts, don't cut back to animation until the festive close.
  - Never show OUR shoe while the VO condemns "standard footwear".
  - Real footage in the back half matches the ad's persona (no young mom in the 61-year-old traveller's ad).
- **Library gotchas:** `misc/orthostretch.2.mp4` is a green-screen clip (don't use it raw). `misc/Ortho shoe 3D VFX full animation revised final.mp4`: 0–12 s is a competitor slipper x-ray, 14–18 s a woman walking in our purple shoe, 20–26 s an x-ray of our shoe's arch.
