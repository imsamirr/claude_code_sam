---
name: drama-ads
description: Make and revise drama ads for ComfortWear (WearOrtho): photoreal, AI-generated short films (2.5 to 6 minutes) where characters speak to each other on screen and the shoe is handed over inside the story. Use for any Notion Creative Board task whose reference or brief is a drama, skit, mini-movie or "story with dialogue" ad (Koriderm, Quia, Lymphoria style), for revisions of one, and whenever the user gives feedback on a drama ad. Not for cartoon or narrated story ads (cartoon-ads) or expert/UGC long-form (dr-video-editing).
---

# Drama ads (ComfortWear)

Started 2026-12-07 at the user's request ("I want you to also study how to make drama ads"). Source: a study of ten ads, `ads/video/research/drama/DRAMA_ADS_STUDY_2026-12-07.md`, with contact sheets. The first build (COM510, 2026-12-13) proved the Production section below; no user review of a drama ad yet. User notes go in `feedback/` and outrank everything in this file.

**What a drama ad is.** A film, not an ad with a story on top. Named characters speak to each other, lip-synced, in one consistent photoreal world; there is no narrator and no headline; the viewer learns about the shoe when a character does. If the script can be read aloud by one voice over pictures, it is not this format: send it to `cartoon-ads` or `dr-video-editing`.

**Who does what.** You study the reference, plan the story beats, cast, sets and shots, build, and check. Every spoken word, caption, time card and offer line is written by StefanBrain (repo `CLAUDE.md`): give it the persona, the beat map below as facts about the format, the reference transcript, the offer, the approved claims and the length; do not hand it sample lines. Read the Notion task, the Brief page and its comments first.

**Usage budget (all video skills):** read `.claude/skills/dr-video-editing/references/usage_budget.md`. The reference study is never shortened (user rule 2026-12-07: it shows the quality we are aiming for in editing, animation and scene selection); in-progress checks of our own cut use scripts and small contact sheets; the final master pass stays complete.

## The shape (read `references/beat_map.md` before planning)

1. Cold open on a public wound: dialogue inside 2 seconds, a named character, witnesses in frame.
2. Someone close makes it worse.
3. The usual fixes fail; one price or one dismissive line is said out loud.
4. A peer who was in the same place gives ONE reason in everyday words, shows it with her hands, and hands over the product.
5. Use over time, with time cards.
6. The same people from the opening react; someone asks what she is wearing.
7. The lead turns to camera: the insult, the reason, the offer, the guarantee.
8. A callback tag.

The product first appears between 45 % and 65 % of the runtime. Before that, nothing sounds like an ad. Where the task's reference differs from this map, the reference wins.

## Rules

- **The opening is a scene.** No hook headline, no top text, no logo, no voiceover. This holds even when the brief or StefanBrain asks for a hook headline (user removed it on COM510, 2026-12-15: "Can you remove 3RD 12 IN A ROW from the top here"). Three hooks = three different opening scenes (or three first lines over re-cut coverage of the same scene), each leading into the same body.
- **One world.** One look, one grade, one period for the whole film. Four to eight recurring characters; each keeps the same face, hair, build, outfit per scene, and voice from first shot to last. A character the viewer met in the opening is the one who reacts in beat 6.
- **Shoot it like television.** Each scene: an establishing wide, then singles or over-the-shoulders, a witness reaction, an insert of the object. Every cut changes shot size or angle; the same person is never shown twice running from the same distance. Median shot 2–3 s (1.5–2.5 s inside an exchange); a new place every 30–50 s. The 180-degree line holds: a character who faces right in her single faces right for the whole scene.
- **No flash cuts:** no shot shorter than 0.35 s (COM510 2026-12-15, "the transition to this scene is a bit glitchy": a 4-frame cut to the speaker before a cutaway). Check the EDL's shortest shot before every render.
- **Hard cuts only, inside the sentence** (`references/frames_and_cuts.md`: 443 cuts in four reference ads, no dissolve, fade, wipe or flash). The voice runs on and the picture changes mid-phrase, to the listener's face or to the thing being talked about. An insert goes between two faces. A new scene starts on the cut with the lead carried over and a wide or exterior that shows the place; a time card sits on that live first shot for 1.5–2 s, never on black; the last word of the old scene may run over it. The user called bare cuts between places "too sudden" on a cartoon ad (COM485, 2026-12-06): in a drama the carry-over, the establishing shot and the sound bridge are what stop a hard scene change from reading that way, so none of the three is optional; if the user still finds a join abrupt, their note wins over the references.
- **Every frame holds up.** Real skin texture at the character's age, one motivated light per scene, shallow focus, the same stock and grade throughout, correct hands. Shots start already in motion and the listener reacts in frame. No readable text on props, signs or screens unless checked letter by letter (garbled prop text is the references' one visible fault).
- **The reason is one idea, said by a friend, with hands.** For a shoe: the peer takes the lead's old shoe and ours and shows one thing (the bend, the arch, the toe room, the flattened foam), then the lead puts ours on in that scene. Two or three shots of a mechanism animation may be cut in; then back to faces. Feature lists belong to other formats.
- **The payoff is social and modest.** The same people see her doing the thing she sat out. What the script claims about the shoe stays inside the approved claims in `CLAUDE.md`: no cure or treatment, no instant relief, no "pain gone" after-state, no invented numbers, no real named doctors. The guarantee is 30 days.
- **It is a dramatisation.** Never present a character as a real customer or her lines as a review. No real person's likeness, no existing film or studio's characters. The story is about the character; no line tells the viewer what is wrong with her own body (Meta personal attributes).
- **Clean by default.** The references use affairs, nudity, swearing and body-shaming. Ours do not unless the user asks for it on that task. The wound comes from the persona research (being left behind on the trip, sitting out the dance, the grandchild asking why she can't come), not from sex or cruelty about looks.
- **Captions:** one style for the whole film, small, in the lower third inside the 4:5 safe area (y 285–1635 on 1080x1920), 2–6 words, cut with the speech. Time cards are the only other added text. Take the caption style from the task's reference; with no reference, white bold with a dark outline.
- **Product:** our real shoe from the product photos, same colour on the same character throughout, first seen in a character's hands, label or silhouette readable in at least one close insert, on the lead's feet in every shot after she puts them on. A clean pack shot only in the closing seconds. A rival shoe is the real recognisable model only if the script names the brand; otherwise a type with no logo.
- **Sound:** a distinct voice per character that fits the face and age; room tone under every scene; music low under dialogue and up at beats 1, 6 and 7.

## The build, gate by gate

Commit the file for each gate before starting the next (project folder `ads/video/projects/<code>/`).

1. **Reference breakdown** → `reference/REF_breakdown.md`: shot list of the task's reference (time, speaker, line, shot size, place), the beat percentages, caption style, shot-length numbers. No reference: say which study ad you follow (default quia_nanny for a clean ensemble story, quia_airport for a two-character build).
2. **Story and script** → `edit/script.md`: persona named; the beats as facts sent to StefanBrain; StefanBrain's script as returned (scene headings, speaker, line, action). Check claims and send breaches back in the same chat.
3. **Cast and world bible** → `edit/bible.md`: each character (age, build, hair, outfit per scene, voice description, which shoe and colour), each set as a floor plan in words, the look (lens, light, grade). Character sheets and one master frame per set in `gen/sheets/`.
4. **Shot list** → `edit/shots.md`: one row per shot: scene, speaker, line, shot size, who else is in frame, screen direction, what moves, length. Check every consecutive pair against the bible.
5. **Storyboard preview** → one keyframe per shot, laid out in order with the line under each; deliver as `<CODE>-H1-v<N>-storyboard` and comment on the Notion task. Fix keyframes before paying for motion.
6. **Scenes** → clips with speech (see Production), one per shot or per two-line exchange. Look at every clip and listen to every line.
7. **Edit** → dialogue cut first to the audio, then inserts, time cards, captions, music, the closing pack shot. Three hook versions.
8. **Checks** → `references/checks.md`, all of it, on the rendered files. Then deliver to Drive and the Notion task as the board workflow says, and report what was spent.

## Production (proven on COM510, 2026-12-13; retro in `feedback/2026-12-13_COM510_first-build-retro.md`)

Generators follow the repo `CLAUDE.md` order (Revana first). Everything below ran on Revana; `../dr-video-editing/references/animation_kie.md` is the Kie fallback.

- **Keyframes:** Revana `nano-banana-pro` 2K 9:16, $0.04 each. Make the character sheets and one set master first, then one approved over-the-shoulder frame; every later keyframe takes the character sheet + that OTS frame (or the set master) as references. Ask for one shot size tighter than wanted: "medium" came back knees-up. Keep prop text out of focus in the prompt.
- **Talking shots = Route B, one clip per camera setup.** Both routes said every word right in the test (Veo 3.1 Lite and Seedance 2.0 Mini with the line in the prompt; ElevenLabs + OmniHuman), but only B keeps one voice per character. ElevenLabs v3 one voice per character → ASR every take against the script (`edit/tools/vo_check.py`) → join all lines of one setup into one track (0.4 s lead, 1.6 s gaps, pad to ≥ 4 s) → upload → Revana `omnihuman-2.0` from that setup's keyframe ($0.09/s, 716x1284). Measured lag clip vs track 0.00 s, so a line's offset in the track is its clip timecode; faces held over 76 s. Gaps give free listening footage.
- **Inserts and reactions:** Revana `seedance-2.0-mini` 720p, $0.05/s, 4–8 s, prompt ends "no speech, no text". It can make its own internal cuts: scene-detect every clip (`ffmpeg -vf "select='gt(scene,0.3)',showinfo"`) and never lay a cutaway across one.
- **Edit:** dialogue track from the clean ElevenLabs files; picture cut from the setup clips at each line's offset (cut 0.12 s before the speaker starts); listener reactions and inserts laid over running lines; captions from ASR word times mapped onto the script's own words. Engine: `ads/video/projects/com510/edit/{edl,render}.py`. If loudnorm feeds another amix, pad it first (`apad`) or its last 3 s are dropped.
- **Measured cost (COM510, 3:38, 4 characters, 52 lines, 111 shots):** Revana $33.61 ($27.63 OmniHuman, $3.90 Seedance Mini, $1.08 keyframes, $1.00 route test), ElevenLabs ≈ 4,650 characters, StefanBrain 2 turns. No re-rolls were needed. Budget a revision round at +30–50 %.
- Revana `get_videos` returns finished pictures inline; poll image jobs in small groups.

## Keep improving

- After any user note: fix it, write `feedback/<date>_<CODE>_<slug>.md` (quote, fix, rule, scope), fold the rule into this file, commit and push.
- After each build: a retro in `feedback/` (what the two talking-shot routes actually did, credits, what the checks caught), and correct "Production".
- Weekly update (`../dr-video-editing/references/weekly_update.md`): watch the newest and top-ranked drama ads from the advertisers in `references/examples.md`, add what is new to `references/beat_map.md` and `references/examples.md`, and record how any drama ad of ours performed.

### Week ending 2026-12-13 (deep dive; written 2026-12-14)
- Ours: COM510 (first drama, nurse shift-change, 3 hooks) is in review with no note yet and not live. The only AI drama that ran is LF35VB "Laughed Off the Pitch Stage" (founder drama, not built here): 1.36 on $211, hook 62.3 %, flagged by the deep dive for claim risk (a Shark Tank founder story).
- Competitors: HIKE's first short skit (53 s, no narrator) and two narrated stories with a stranger's reveal (Oobend Kyoto, Orthora Barcelona), watched; see examples.md and beat_map "Variants". The deep dive's concepts 2 (suitcase audit) and 4 (walking-buddy skit, under 60 s) would come to this skill.
- No drama notes from the user this week; the COM510 retro is already in "Production". No rule changes.
