---
name: cartoon-ads
description: Make and revise cartoon / Pixar-style / animation / AI-song video ads for ComfortWear (WearOrtho). Use for any Notion Creative Board task whose reference video or brief is a cartoon, 3D animation, retro cartoon or sung story ad, for revisions of one, and whenever the user gives feedback on a cartoon ad. This skill replaces the cartoon parts of dr-video-editing; do not follow that skill's animation rules, budgets or house style for cartoon work. A drama told in cartoon style (characters, a wound, a friend who hands over the product, the same people react; e.g. Smooche) takes its story, beats and edit from drama-ads; only the render and animation craft come from here.
---

# Cartoon ads (ComfortWear)

Started fresh on 2026-12-03 at the user's request ("I want you to make a whole new skill... I want to avoid repeating mistakes from the previous skill"). Everything here comes from three sources only: the user's own reviews (`references/user_review_*.md`), frame-by-frame studies of winning cartoon ads (`references/winners.md`), and what a finished build measured. If a rule has no such source, it does not belong here.

**Cartoon-style dramas** (user 2026-12-19: Smooche "is also a drama style ad but made with cartoon style"): read `../drama-ads/SKILL.md` first for the story, beats, transitions, voice, captions and the no-end-card close; use this skill for the look, the animation, the shot checks and generation.

**The standard.** The user's verdict on the last build made the old way: "a lot of images, not actual animation scenes. The scenes don't really correspond to the text... fillers and a lot of mistakes in terms of glitches." A cartoon ad is done when every shot is moving animation of exactly what its line says, the story holds together from shot to shot, the shoes look like the real shoes, and nothing glitches. Speed and credits do not count against that: there is no credit cap ("You can remove the limit on the credit... I do not want you to feel limited and make mistakes due to that"). Report what you spent.

**Who does what.** You watch the reference, plan and direct every scene, build, and check. Every word the audience hears or reads (lyrics, voiceover, captions, end card) comes from the brief's script or from StefanBrain (repo `CLAUDE.md`); when the user says the script stands, sing or speak it as written and report claims flags instead of applying them. Work autonomously; the user reviews. Read the Notion task, the Brief page and the Brief page's comments (`notion-get-comments`) before anything else: instructions are left there.

**Usage budget (all video skills):** read `.claude/skills/dr-video-editing/references/usage_budget.md`. The reference study is never shortened (user rule 2026-12-07: it shows the quality we are aiming for in editing, animation and scene selection); in-progress checks of our own cut use scripts and small contact sheets; the final master pass stays complete.

## The build, gate by gate

Do not start a gate until the one before it passes. Each gate has a file you commit, so the next person can see it was done.

### Gate 1: the reference, frame by frame → `reference/REF_breakdown.md`
`REF_breakdown.md` starts with two lines, "Reference format:" and "Brief editor note:". A note that asks for another format (real actors, UGC, split screen) against an animated reference is reported to the dispatcher before any generation, not followed (user on COM469, 2026-12-02, and on COM507, 2026-12-09; check added 2026-12-14 because the note came back after the rule existed; COM508 applied it).
If the reference is a mechanism explainer or an offer-led ad and not a story drama, it still decides the structure; take from `references/scene_recipes.md` only the product and proof shots.
If the task has no reference video, commit `reference/REF_breakdown.md` saying so and naming the ad in `references/winners.md` whose look, caption style and pacing you take instead (COM471 v3).
Find the task's reference video (brief, Atria). It decides the look, the caption style, the song or voice, and the pacing; where it differs from `references/winners.md`, the reference wins. Make a shot list of it: one row per shot with time, the words over it, what is on screen, shot size, what moves. Measure the music (tempo, key, seconds per line). Look at every contact sheet yourself.

### Gate 2: the script table → `edit/script_table.md`
If the brief page's comments describe something the script does not contain (a prop, a line of dialogue), list each difference in the Notion summary for the user; follow the script unless the comment is newer and clearly an instruction.
One row per line of the script:

| Line | What the viewer must SEE | Who is in it, doing what | Where | Shoes on whose feet (which, what colour) | What this proves about the line |

Before filling it in, read `references/scene_recipes.md`: fifteen scene patterns from winning footwear cartoons (how the shoe is first revealed, the flat-foam proof, the toe box from above, the first try-on, the pain beat, the offer) with the shots in order. Plan the story as two or three scenes, each on one set and covered by many shots, not as one location per line.

Rules for filling it in, each from the user's review:
- The picture shows the line, literally. If you cannot fill the last column, the shot is filler: change it.
- One pain per shot, on the body part the line names. Foot pain is acted at the foot; hip pain is a hand on the hip and a struggle to stand. Never a general "in pain" pose that wanders between body parts.
- Scene changes flow (user on COM485, 2026-12-06, five of ten notes: "Transition to this scene was really abrupt. Doesn't flow from previous scene", "the jumping scene previously disapears here so suddenly", "The way she transitions to the front was too sudden. Why not her walking and talking in the warehouse"). Each new shot keeps something from the one before it: the same place, the same person, or the same object carried across. A new place opens on a shot that shows where we are. A character gets from A to B by moving there on screen (walking and talking), never by a cut that puts her somewhere else. A close-up of feet or a prop follows a wider shot in which those feet or that prop were visible. A scene that cannot be joined this way is dropped; time passing is shown inside one shot (people walking by while day turns to night).
- Background figures have a purpose the viewer can read; an unexplained hand, person or object in the background is removed (same round: "What is this scene with the hand in the background").
- When the script blames or embarrasses someone, the people it concerns are in the shot with the expression the line implies (same round: the manager frustrated, the worker smiling nervously, the overstock behind them).
- Ordinary logic holds. At home with sore feet the shoes are off. A cousin who has just flown in comes through the door with luggage. People sit beside a path, not on it. Someone who feels good walks straight and confident.
- The person who brings the shoes is sure of them. The person in pain is the one who struggles up and tries them.
- A feature line shows that feature and nothing else: toe box = a top view of the toe box (and bunions pushing against the narrow rival); grip = the real tread and someone walking through water on the floor; "as your feet swell" = the knit visibly giving, never stretching or rippling (user on COM478, 2026-12-02: "stretch… like the shoe is ripping. Remove this scene… close-up from top view to emphasize the wide toe-box"); show room as a top view of the toe box instead.
- The product appears as early as the script allows and gets close-ups. When the script stands and reaches the product late, the script wins: put the shoe on a character's feet in the background from the first scene and take the first close insert where the script gets there (COM471 v3: insert at 41 %).
- Three hooks on one body: each hook gets its own shots; the hooks share the body's clips and nothing else. A clip is never used twice inside one hook (check 6 is per hook).
- A face shows what the line feels at that moment: discouraged or in pain on problem lines, relief only once the product has done something. (COM469: she smiled under "shoes that give up on you by lunch".)
- The arch-insole line is an animation of the insole itself, large in frame, with the shoe secondary. Toe room is shown by toes moving freely inside the shoe, never by a finger pressing the knit.
- A hook about a trip to a place opens on that place's landmark with the persona struggling there (France: the Eiffel Tower, limping).

### Gate 3: the scene bible → `edit/scene_bible.md`
For an explainer ad with no continuing set (one scene per line), the bible still exists: one entry per recurring character (outfit, shoe and colour, props) and one per recurring place, plus the rule for the crowd (see gate 4).
Write in a location's entry only what is true for the whole scene: a sentence about a later shot (a shoe in her hand, shoes already in the suitcase) leaks into every keyframe of that set.
For each location: a floor plan in words (every seat, table, door, fence, path and where they are), who is present for the whole scene, who sits and who stands, what each holds, what each wears. Nobody and nothing appears, vanishes, changes seat or changes hands between shots unless a shot shows it happen. Two characters in our shoe wear two different colours.

### Gate 4: characters and products → `gen/sheets/`
- Competitors: when the script names a brand, draw that brand's real model with its logo. When the script names no brand ("cloud foam sneakers"), draw the type recognisably with no logo and no invented brand. In a crowd wearing our shoe, the two people nearest the camera wear two different colours; the rest may repeat.
- Character sheets that make the persona obvious (a plus-size persona is clearly plus-size), original designs only: no existing studio's characters, logos or likenesses.
- Our shoe from the product photos (`ads/brands/comfortwear/` product references; "white-blue" is `navy_blue` in brand.json): same knit, panel, sole, laces and real tread in every shot, at true scale.
- Competitor shoes as the real, recognisable design with the logo, drawn in the cartoon's style (the actual Hoka Bondi, not a generic foam shoe). A flattened sole is that shoe's own foam gone flat.

### Gate 5: storyboard → preview A to the user
One outfit per reference image: a sheet showing a character in two outfits makes the model mix them (31 keyframes re-rolled on COM480 v2).
One keyframe per row of the script table, generated with the character and product sheets and the scene's master keyframe as references. Then lay consecutive keyframes side by side in story order and check every pair against the scene bible (people present, positions, seated or standing, props in hands, shoes on or off, shoe colour, light). Count the shoes in every keyframe: a pair is on her feet or off, never both (COM478: "Why are the 2 shoes on the side and she's wearing a shoe"). Put all product keyframes on one sheet beside the product photos. Fix keyframes now; motion is paid for only on keyframes that pass. Upload the storyboard (each keyframe with its line under it) to the review platform as `<CODE>-H1-v<N>-storyboard` and comment on the Notion task. Keep working; apply any note that arrives.

- Framing and mechanisms (user on COM508 round 1, 2026-12-15): a person's moment shows the person (head to feet or waist up), never only her feet; a cutaway opens the SOLE, not the upper; our shoe's mechanism is the ComfortWear insole holding the foot (contour, heel cup, arch), never foam pillows; a rival's failure shows its insole and foam going flat. An interviewer is a person on screen (a host or a park guide in a generic uniform holding the mic), and a hook's shots are different framings, never two windows of one clip.

### Gate 6: animation → preview B to the user
Plan shot length before generating: to match a reference that cuts every 1.5 s, take two or three shots (different sizes or angles) from the lines that run long instead of one 8 s clip per shot; slowing a clip below about 0.75x to fill a line shows, so generate more motion instead.
Every shot is an animated clip of the action in its row. The motion prompt describes what the people and objects do, not a camera move. No still images and no slow zoom on a still; the only static frames allowed are an insert of a flat object (calendar, card) under 1.5 s and the end card. A shot never outlasts the usable motion in its clip: if the line is longer, generate a longer clip or a second angle, never hold a frame. Watch every clip; re-roll anything off-model, warped or physically wrong before it reaches the timeline. Upload the animated hook plus the first full scene as `<CODE>-H1-v<N>-preview1` and comment on the task.

An action that carries across a cut (she stops, then sits) starts the next clip on the previous clip's exact last frame with a locked-off camera, so the set never slides (COM508 bench note). Walking shots show real steps with the feet on the ground. A clip whose fault is in the keyframe itself (cut-off limbs, a pasted look) is re-rolled from a new keyframe, never rescued by trimming or slowing; a legs-only or feet-only shot shows the legs running out of the frame edge and its prompt says so (user on COM507-H2, 2026-12-15: "Theres a glitch in this scene"; the trimmed clip still had cut-off legs). Phones and props are held by a hand with the forearm in frame, objects never pass through bodies, and no tear, flame, x-ray or confetti effects (COM471, 2026-12-03: "Why is the phone floating in the air here", "Why is there a tear that dropped on the phone", "Why does the bag travel through her body here"). Dance and turn clips get a head-and-neck warp scan (COM478: "The way her head rolls here is a glitch"). When the image model will not draw an after-state (crushed foam: COM507, COM508 twice), make the end frame from the start frame in the edit (squash the sole band, drop the shoe onto it) and run a first/last-frame clip between them.

Scan every accepted clip before it goes into the cut (weekly update 2026-12-07): a 3 fps sheet of the clip, looked at for the checks.md 3 glitch list, and its last frame beside the next row's first keyframe for checks.md 16. Log accept or re-roll per clip in `edit/takes.md`. Reason: glitch notes came back on COM469 v1 and v2, COM471, COM478 and COM485 (2026-12-03 to 12-06) and scene-join notes six times on COM485 round 1, all after the Gate 8 scan existed; the end-of-cut scan finds them too late to re-roll cheaply.

### Gate 7: cut, sound, text
- Lettering that is part of the picture (a banner in the warehouse, a tag on a box, a seal) is scenery, not a top label, and is allowed when the brief's headline needs it; it must be spelled right and readable.
- Song ads: lyric timing comes from a transcription of the chosen take, aligned to the script. If a word is respelled so the song tool sings it right, the respelling lives only in the song prompt; captions always use the script's spelling.
- Cuts follow the reference; absent a reference, `references/winners.md` (clean cuts, no dissolves; the picture changes inside the line; each scene covered by a wide shot, the faces and inserts).
- A change of world is never a bare hard cut (user on COM485 round 1, six notes on sudden scenes; fixed in v2, 2026-12-06). When the place changes, or the story moves into a mechanism picture, either the camera carries the viewer across (a first-frame/last-frame clip from the last picture of one scene to the first of the next) or the cut is a short soft dissolve; no such shot runs under about 1.5 s. Hard cuts are for a change of angle inside one place. This outranks the "no dissolves" finding from the winners.
- A feature run inside one object (arch, heel, toes of one foot) is one continuous camera move, about one 3–4 s shot per feature, not one picture per phrase. An action never vanishes mid-motion at a cut: let it settle or move the camera off it. No insert under a second that introduces a new place.
- Whole bodies and whole props: in a wide or medium shot a person has her legs and nothing stands in front of them; boxes are closed and whole; movement runs the way the meaning runs (stock leaving a warehouse goes up and out).
- End card: the product alone with one short offer line; no list of claims and no button unless the user asks.
- Captions only, in ONE style from the first frame to the last: no boxed or differently styled hook caption, even when the reference has one (user, 2026-12-03), and no white box or card behind any caption (user on COM471, 2026-12-03: "the text should not have white background"): white bold text with a dark outline. No top labels of any kind, numbered features included. A caption is never on a face.
- 4:5 safe area: Meta crops a 9:16 video to 4:5 in feed, so on 1080x1920 the subject, the product, every caption and the end-card text sit between y = 285 and y = 1635. Frame product close-ups mid-frame, not low. A caption never covers the shoe or the thing the line names: move the caption or reframe. Drop a caption that cannot be read against its background.
- Offer props look real: HSA/FSA as a benefits-card design without numbers, square in frame; the guarantee as a certificate-style "30-day money-back guarantee" badge. Offer wording exactly as the brief gives it; no invented discount, date, price or stock figure.
- Brand and medical words are pronounced right ("podiatrist" was sung wrong once). Run two different transcription passes; where a word is in doubt, respell it phonetically and regenerate. You cannot hear: say in the delivery which words nobody has confirmed by ear.

### Gate 8: checks on the finished cut → `edit/checks.md`
Run all of `references/checks.md` and record each result: the 3 fps glitch scan, the freeze check, the still-image count (must be zero outside the two exceptions), the continuity read-through, the caption-over-subject scan, the product sheet, and the brief re-read (the whole cut against the script table, line by line). Anything that fails goes back to its gate.

### Gate 9: delivery → preview C
Full cut to the review platform, masters and subtitle files to the "(in review)" Drive folder, card to In Review, a Notion comment with: the review link, what the reference dictated, the check results, credits spent, and the words not confirmed by ear. The mechanics (review platform rows, Drive scripts, board stages, the Approve flow) are in `references/production.md`.

## Revisions
Previews on a revision: the full cut is always uploaded. Upload a storyboard as well when a remark changes what a scene shows for more than a few shots, or when the user asks for previews; say in the summary which previews you sent.
Start from the user's notes, not from the old cut. Make a remark table (`edit/remarks_v<N>.md`): each remark in their words, the ad timestamp, what was wrong, what the new version shows. A remark about one shot usually names a rule: check the whole ad for the same fault. Then re-enter the gates at the earliest one a remark touches (a scene that does not match its line re-enters at gate 2, a continuity break at gate 3, a still at gate 6) and run gate 8 again in full.

## When the user gives feedback
Write it to `feedback/<date>_<CODE>_<slug>.md` in their words first, then the rule you take from it, then where in this skill the rule now lives. Change this skill so the mistake cannot recur: a new row in a gate or a new check, not a note at the bottom. Their newest instruction wins over anything written here.

## Weekly update
Every Monday after the ad-account deep dive the dispatcher updates this skill too (`.claude/skills/dr-video-editing/references/weekly_update.md`): cartoon and song ads competitors are scaling, how ours performed, and the week's notes. Account numbers live in `.claude/skills/dr-video-editing/references/performance_learnings.md`; iteration plans in `iteration_playbook.md` beside it.

### Week ending 2026-12-13 (deep dive; written 2026-12-14)
- Ours live: COM473 1960s nurse song 0.72 on $129 (hook 60.4 %, hold 22 %), COM475 retro cartoon stairs 1.04 on $230 (hook 56.1 %, hold 27.9 %). Both stop and hold 45+ women better than the account (38 % / 17 %) and have not sold yet; the deep dive calls them too small to kill. Its bet 10 is one song for 60+ whose verse 2 is the foam failure (iteration_playbook).
- Approved this week: COM471 v3, all three hooks (review platform, 2026-12-10). In review, no notes yet: COM507 (claymation), COM508 (3D, first build).
- Notes: COM507 "Here it needs to also be animation/cartoon style" (the reference decides the format; it repeated COM469's 2026-12-02 rule, so dr-video-editing now has a format check at the top of REF_breakdown.md). COM508 retro (Kling jump at ~2.8 s, skin-colour words, shared Revana balance) is already in production.md.
- Competitor songs watched (winners.md, 2026-12-14): HIKE's Christmas gift song (shoe handed over at 24 %) and the Pain Relief Journal nurse song (foam failure drawn as a metaphor shot). No rule changes.
