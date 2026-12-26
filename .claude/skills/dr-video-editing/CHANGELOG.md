# dr-video-editing changelog

## 2026-12-26 — nightly consolidation
- Ledger: three self-review lines (COM486 v1, COM616 v1, COM613 V1; editor retros, no user or strategist notes). Last consolidated 2026-12-26.
- house_style.md: Voice (measured wpm of the chosen voice goes to StefanBrain before the first ask; large-v3 on every candidate take; cut on the level trace), Lip-sync on Kie (fake subtitles on Kling avatar clips, third time: lower-third sheet of every clip, moving patch; ai-avatar-standard for keyed corner and mascot shots), Shots (clips read first to last second; re-cut of a parent with burned captions), Hook text (face landmarks, not the detector box).
- skechers_blur.md: reused tracked boxes re-checked at the new shot length. stefanbrain.md: REST wallet hold, connector as the way round.
- Archived: COM616 and COM613 retros. Nothing merged that touches the 2026-12-24 rule (StefanBrain writes every script).

## 2026-12-25 — nightly consolidation
- Ledger: COM538 v1 Frame.io notes (9, closed in v2), COM467 v1 Frame.io notes (6, closed in v2), Mica's 18 notes on COM562 v3 (fixed in v4); three self-review lines (COM538/COM467 v2, COM562 v4, COM579/COM581). Their rules were already in the skills from the editors' commits; nothing duplicated. Open items: the Frame.io item closed; three decisions for the user added (COM562 length, COM579 caption size, COM579/COM581 recorded from the brief's Spanish before the StefanBrain-only script rule). Last consolidated 2026-12-25.
- house_style.md: shared body rendered once and joined to each opener without re-encoding (Format); a voice speed change is trimmed in source seconds (Voice). Both from the COM562 v4 retro.
- Archived: COM538 frame notes, COM562 v3 review, COM562 v4 retro (here); COM467 frame notes (cartoon-ads); COM579 and COM581 retros (spanish-ads).

## 2026-12-24 — nightly consolidation
- Archived: COM538 retro (here), COM467 retro (cartoon-ads), COM578 r2 note (spanish-ads; its rules were already in spanish-ads SKILL.md and the ledger).
- house_style.md: one caption/shot lead; list bursts cut on their words; a silent end card starts under the last exchange; one-person avatar clips prompted "alone in the frame" with an edge-strip scan.
- Ledger: two self-review lines, two open items (Frame.io notes on COM538 and COM467 waiting for their editors; Mica's logo-blur request on COM562 against the user's Skechers-only rule); Last consolidated 2026-12-24.
- New inbox files, not archived: `feedback/2026-12-24_COM538_frame-notes.md`, `cartoon-ads/feedback/2026-12-24_COM467_frame-notes.md` (first Frame.io comments).

## 2026-12-23 — nightly consolidation
- Ledger: COM562 v2 note (shaky, blurred body). house_style.md: new "Mixing lip-sync clips with original footage" rule; the volcengine line now says interpolate, not `fps=30` (it repeated frames). presenter_swap.md step 4 points to it. Last consolidated 2026-12-23. One feedback file archived.

## 2026-12-22 — the skills work for any brand (user: "apply this skill for future brands and products we work on")
- Brand layer: `ads/brands/<brand>/video/brand.md` (ComfortWear, DentalPULSE, `_template`). Craft stays here.
- SKILL.md: new "Brand" section before Shared brain; frontmatter triggers for any brand (ComfortWear, WearOrtho, COMxxx kept); ComfortWear facts tagged in place (Skechers, CW_Endcard_2, 30 days, Drive folder, account numbers). No rule removed.
- New `references/brand_onboarding.md` (questions, pulls, first-week study, hard-coded spots).
- house_style.md: "Brand scope" paragraph and "(ComfortWear)" tags. board_workflow.md: per-brand line, brand in the child editor template, nightly step 3 loops over profiles with a board. weekly_update.md: "Brands" paragraph. Brand notes on top of the evidence files, skechers_blur.md, review_platform.md, stefanbrain_director.md, pipeline.md; `SB_PROJECT` in stefanbrain.md.
- Scripts: `BRAND_FULL_VIDEO_FOLDER` (drive_deliver.py, drive_folder.py), `VIDEO_BRAND` (kie.py); defaults unchanged.
- Map of every brand-specific line: `ads/video/research/skills/MULTIBRAND_MAP_2026-12-22.md`.

## 2026-12-21 — high soft metrics study (COM483_H2, COM494_H3, COM472_h1)
- `ads/video/research/winners/HIGH_SOFT_METRICS_2026-12-21.md`: hook 45-59 %, hold 31-38 %; what the first 3 s do and what holds.
- SKILL.md step 6: soft-metrics gate (persona in motion in frame 1, expert keyed from frame 1, first cut 2.0-2.8 s on the failure, hook text off by 3 s, hook ≤ 175 wpm and body ≤ 190, presenter back at each turn, brand after the teardown); step 4 wpm aligned.
- house_style.md: Hook text rule with the evidence; "Persona STOP mini-VSL" recipe (COM483). hook_learnings.md and performance_learnings.md: 2026-12-21 sections.

## 2026-12-21 — weekly update (deep dive week ending 2026-12-20)
- house_style.md → End card: every ComfortWear long-form ad ends on CW_Endcard_2, whole and untouched (user on COM572, 2026-12-21; widens the COM514 note, which the old line said not to do). The "last shot: offer card" line now covers short-form only. Clash with drama-ads' no-end-card ruling (2026-12-19) flagged for the user.
- house_style.md → Shots: every product cut-out is the whole shoe at the reference's size, with a cut-out sheet before render listed in the delivery (COM552, COM562, COM572: four ads in a week after a narrower rule). SKILL.md pointer for both.
- performance_learnings.md: Latest week replaced; "keep the expert on screen" evidence (DECWK2 VID1 vs VID2); new durable pattern 11 (the teardown / foam-fails block is where viewers stay, three weeks).
- editing_library.md: 2026-12-21 weekly study (LF35VC, DECWK2 VID1/VID2, COM225, Aubrey timecodes; HIKE ×2, Oobend, OrthoFit, Cuurt), seven techniques.
- iteration_playbook.md: rewritten for the 2026-12-21 deep dive (8 ideas, bets 8–10, section 7 concepts in priority order); COM472, COM423, JULYWK3 and COM320 Spanish dropped.
- hook_learnings.md: week ending 2026-12-20 (21 ads at 45 %+, five at 0; LF35VC and DECWK2 hooks watched).
- Sheets list and Atria spend: `ads/video/research/weekly/2026-12-20/README.md`.

## 2026-12-21 — winners study + StefanBrain Video Director
- Study of our six running winners (active, >14 days, launched since 2026-10-21: COM284, COM320, COM336, COM423, COM376, COM454_HO3) and four new brief references (Nurse Babes, Oobend, ComfoFeet, Koprez): `ads/video/research/winners/WINNERS_STUDY_2026-12-21.md`.
- house_style.md → Precedence and format recipes: numbers per style with ad ids and metrics; new recipes (expert keyed all ad, voice-over b-roll, survey hook, illustrated explainer).
- editing_library.md and performance_learnings.md: 2026-12-21 entries.
- New references/stefanbrain_director.md (workflow, steering and review loop, limits, Video Minutes costs, proposed test); pointer in SKILL.md.

## 2026-11-29 — skill created
- Process from the user's 13-point setup message: board workflow (To Do → In Review → Ready to Launch → Drive), review platform, daily 10 PM ET routine, Skechers logo rule, Spanish translations, Kie animation defaults, StefanBrain at every step, feedback ledger.
- Seeded the feedback ledger with every note since 2026-11-14 (sciatica v1/v2, COM458, COM459, COM429, COM369).
- performance_learnings.md from the Monday deep dive of week ending 2026-11-22.
- Engine: Skechers logo blur (dense OCR + optical-flow-tracked seeds), project-agnostic CODE/BODY_SECS, new_project.py, library_pull.py, review_copy.py, drive_deliver.py, sb.py paging fix.
- Kie defaults researched on kie.ai (Veo 3.1 Fast, Kling 3.0 Pro, Nano Banana Pro).
- 2026-11-30: Pixar pilot pipeline (COM471-473): shared EDL builder with gap pruning and clip-end clamp, lint, per-task Kie credit log, Suno beds via Kie, VO atempo to ~185 wpm, StefanBrain QA from public video links, `/files` staging for messages over 32k characters. Budget rule ~$2 per ad at reference quality (user, credits note).
- 2026-11-30 (review round 1): house style rewritten from 72 notes (hook text small + 0:03, top text only for competitor names / numbered features, subtitles never over the subject, caption auto-shrink, Holiday Sale offer). New references/hook_learnings.md (our 45 %+ hooks, COM296 drama format). Role split: Claude studies references and directs scenes, StefanBrain writes copy only. Cartoon ads: v2 method (100 % Pixar, story format, unique scenes, 1080p).

## 2026-11-30 — animation cost target
- User asked for animation under $5 per task. Tested four cheaper video models on COM471 keyframes; recipe (under 1,000 credits per ad) and test results are in `references/animation_kie.md`, item 7 of the v2 method. `kie.py` now runs any Kie market video model.
- COM429 v2 rebuilt on the current engine (ported from COM369): real senior footage, one use per clip, no AI presenter, no text cards, top text only for the four competitor names and five numbered features. Ledger entry added with the lessons (library first, `textscan.py` before render, disk check).

## 2026-12-06 — study of our human editor's COM451 HO1
- The user asked for a frame-by-frame study of their editor's cut and for the skills to learn from it. Study: `ads/video/research/editors/COM451_HO1_study_2026-12-06.md`.
- house_style.md: hard cuts replace the 4-frame dissolve; list bursts under 1.2 s allowed; new "Section accents"; outlined moving captions are the default for new live-action ads; presenter-over-b-roll hook with a held headline box; marks on footage; reveal by unboxing; longer end card.
- hook_learnings.md: "Presenter over b-roll". editing_library.md: seven techniques with build notes. SKILL.md hard rules updated to match.
- Same day, second pass (user: "I want you to update your skills"): merged the COM483 round-1 notes (voice by measurement, 4:5 safe area for all text, hook text size, rival shoe cut-outs) and the COM451 study into the ledger and house style; cartoon-ads gained the scene-joins rules and check 16 from the ten COM485 notes; new `references/weekly_update.md` and `references/iteration_playbook.md` for the Monday update after the deep dive.

## 2026-12-07 — drama ads
- The user sent five drama ads to study (Koriderm, Quia, Lymphoria) and asked for more examples. Ten ads studied: `ads/video/research/drama/DRAMA_ADS_STUDY_2026-12-07.md`. New skill `.claude/skills/drama-ads/` (beat map, rules, gates, checks, examples); routed from SKILL.md, board_workflow.md and weekly_update.md. Production route is a plan until the first build.

## 2026-12-07 — usage budget, remake rules, dispatcher handover
- The user's model limit nearly ran out and they asked how to use less while keeping quality. New `references/usage_budget.md`, linked from all four video skills: the reference study is never shortened (user: "always analyze the reference video to see what type of quality we are aiming for in terms of editing and animation/scene selections"); work-in-progress checks use scripts and small contact sheets; revisions re-check what changed; the final master pass stays complete; shorter briefs and reports.
- Ledger: four notes merged (reference study never trimmed; "remake this exact video" = same script, voice and shots; stale offer lines on old cards; Drive as the review link while the platform is full) plus the DISNEY4 retro. SKILL.md gained a "Remake or re-edit of a finished ad" task type.
- board_workflow.md: the dispatcher session id is no longer hard-coded; the child brief now carries the user's exact words. New `ads/video/DISPATCHER_HANDOVER.md` for a fresh dispatcher thread (state of every card, scheduled tasks to rebind, open decisions).


## 2026-12-07, weekly update
- performance_learnings.md: latest week = week ending 2026-12-06. Patterns 1, 5, 6, 9, 10 extended with this week's evidence; pattern 7 changed ("one held shot of ~3 s" fitted the COM454_HO3 / COM408 static-stack failures; now the hook picture changes within 3 s, the headline may stay).
- hook_learnings.md: Kyro390v1_H5 row filled from watching; COM454_HO3, COM55 and JULYWK3 rows added; the week's 45 %+ hooks listed with the finding that the four cheapest new-customer ads hooked 34–42 %.
- editing_library.md: 2026-12-07 weekly study (6 of ours, 5 competitors watched; 6 techniques).
- iteration_playbook.md: first entries (11 ideas and 4 bets from the 2026-12-07 deep dive).
- house_style.md: hook picture changes by 3 s; offer audit before render on every iteration, remake and re-edit; no doctor names unless the brief or the user names them; iterations of parents without an end card get one. SKILL.md points to these.

## 2026-12-08 — nightly merge
- Ledger: seven notes merged (review copies always on the artifact; hook scenes from the 90-day hook ranking; no glow behind highlighted words; home page for a sale line; three swing hooks on a remake; Spanish translated through StefanBrain when no words are provided; COM389 retro). house_style.md: three lines (captions, hook text, offer). spanish-ads/SKILL.md "Words" now covers tasks with no Spanish provided.

## 2026-12-09 — nightly merge
- Ledger: three notes merged (review platform has room again; SPANISH3 approved with the visible-blur note; editors on Fable 5.2 medium).

## 2026-12-10 — nightly merge
- Ledger: COM509 hook-not-extreme-enough, COM507 animation-like-the-reference, pointer to the two Spanish rules of 2026-12-09, COM509 retro. House style (hook text section): match the reference hook's intensity and camera type; the reference decides the format.

## 2026-12-11 — nightly merge
- Ledger: generator order Revana → Kie.ai → VidLab (user, 2026-12-10), replacing the same day's VidLab-by-default; rule text is in the repo CLAUDE.md.

## 2026-12-13 — nightly merge
- Ledger: video editing moves to Opus 5.5 (user, 2026-12-12).

## 2026-12-14 — nightly merge
- Ledger: COM511 retro; shared lessons from COM508 and COM510 (Revana balance is shared, Kling framing jump, skin-colour wording). The cartoon and drama retros archived in their own skills (their rules already landed in cartoon-ads production.md and drama-ads Production).

## 2026-12-14 — weekly update (deep dive, week ending 2026-12-13)
- performance_learnings.md: "Latest week" replaced (account $38.7k at 1.53; COM423_HO1 2.56, COM320_HO1 2.10, new launches COM483 2.89 / COM472 2.15 / COM494 2.03 under $300; faders COM336, COM55, Kyro390v1_H5; leaks; competitors). Durable patterns 1, 2, 5, 9 and 10 got this week's evidence (COM423 vs COM336, plus-size call-outs, five weeks of 45 days / Black Friday, budget down → recovery, big hooks losing again). The named-rival foam-fails block is the best-held section for a second week; it becomes durable if a third week shows it. Nothing deleted: no durable pattern was contradicted (COM483's late name is a small-sample exception, noted under pattern 1).
- editing_library.md: 2026-12-14 weekly study, 9 ads (COM483, COM423_HO1, COM472, COM336; Oobend Kyoto and founder "spot a fake", HIKE podiatrist copycat and "Shoe Guy" skit, Orthora Barcelona) and nine techniques with build notes. List: `ads/video/research/weekly/2026-12-13/README.md`.
- hook_learnings.md: week ending 2026-12-13 (every 45 %+ ad with its ROAS; the ones that lost it; COM483, COM423, COM336, COM472 first 3 s).
- iteration_playbook.md: rewritten for the 2026-12-14 deep dive (Kyro369v2, COM225 ES, COM55, COM472, COM483, COM423 recuts, JULYWK3 end card, COM284 60+ retell, COM320 ES, bets 8–10, the eight section-7 concepts by skill); dropped the 2026-12-07 entries the deep dive no longer lists.
- house_style.md: hook check, a 2 fps sheet of our first 3 s beside the reference's before the first render (hook scene choice drew user notes on COM389 and COM509 in one week); expert rule gets the COM423-vs-COM336 evidence and "propose the keyed expert as its own test" for parents with no expert.
- SKILL.md: the "follow the brief's editor note" hard rule now carries the user's COM469/COM507 exception (reference format wins; the note is reported) with a check at the top of REF_breakdown.md, because the note came back after the rule existed; QA step 6 adds the hook-versus-reference sheet and a scene-cut check on every generated clip (internal cuts or glitches on COM508, COM510 and COM511 in one week).
- No user rule removed.

## 2026-12-15 — presenter-swap playbook (user: "The quality is much better")
- New references/presenter_swap.md from COM552 (baby), COM553 (woman) and DOCSWAP1 (Spanish woman): what stays and what changes, quality bar (1080 overlays, big sharp shoes), pipeline (Demucs, STS voice, keyframe in the wide framing, Kling lip-sync per span, PiP window, end-card patches), traps, cost.
- SKILL.md links it under Other task types; house_style.md gains the 1080 overlay rule and the rated-shoe size; spanish-ads links it for Spanish swaps.

## 2026-12-15 — nightly merge
- Ledger: only Skechers is blurred (COM511, user 2026-12-14; rule in skechers_blur.md, the 2026-11-29 Skechers entry now points to it); COM552/COM553 caption and shoe-size note (house_style.md, presenter_swap.md); presenter-swap playbook note (2026-12-15); COM511, COM552, COM553 retros in the self-review log. Last consolidated 2026-12-15. Seven feedback files archived.

## 2026-12-16 — nightly merge
- Seven feedback files archived (COM511 v2 and v3 notes, COM514 logos, text size, avatar glitches, end card, retro).
- house_style.md: caption floor 83 px / hook 78 px over any reference (default caption line updated from 74 px); names spelled right and numbers as digits on screen; rating-ad hook is its own text-only shot before the first score; recuts redraw the whole caption track; rival logos sharp on generated shoes; a user-supplied end card is played whole (COM514 only, not a new default).
- skechers_blur.md: generated rivals carry real logos; reused Skechers cut-outs in remakes, swaps and Spanish versions get the blur. presenter_swap.md: frame-difference jump scan, OmniHuman segments under 8 s, STS per-phrase pitch check.
- Ledger: six entries, COM514 retro; Last consolidated 2026-12-16.

## 2026-12-19, nightly merge
- Four files archived: Mica's v1 reviews of COM500, COM562 and COM569 (2026-12-17) and the COM572 retro.
- house_style.md: new "Shots, repeats and reveal" (brief visuals as a shot list, each clip once per ad, openers varied per hook, one ComfortWear colourway, reveal measured on the plan, no small keyed presenter, clean-plate cut-out swaps, rebuild our own ads on their engine); hook supers in 2-3 balanced lines and VO captions from 0 s when the super is not the spoken words; caption chunks never mid-phrase or splitting a name; clean Skechers patch (also skechers_blur.md step 6, Skechers only); rocker-sole flag; Lip-sync on Kie: retry loop, Whisper medium on numbers, pgrep waiter trap; new "Delivery (review page)": drive_file rows while the page's 1 GB storage is full (dispatcher, 2026-12-19).
- Ledger: three edit notes, one standing rule, four open items (rocker sole, plus-size mall footage vs no AI people, COM498 length, unreadable Notion reference attachment), COM572 + Spanish self-review lines; Last consolidated 2026-12-19.
