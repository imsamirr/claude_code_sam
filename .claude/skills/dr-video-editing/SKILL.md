---
name: dr-video-editing
description: Direct-response video ad editing for ComfortWear / WearOrtho (long-form 2-6 min VSL-style ads with 3 hooks, Spanish translations of winners, cartoon/Pixar-style ads). Use for any Notion Creative Board task assigned to "Claude" (V-Editor), any COMxxx brief to edit, any revision notes left on the review platform, a Spanish translation of an existing ad, a cartoon/animation ad, the daily 10 PM board check, or when the user gives feedback on a video. Covers the board workflow (To Do -> In Review -> Ready to Launch -> Drive), Claude's own reference study and scene direction, StefanBrain copy, sourcing, voiceover, the edit engine, Skechers logo blurring, delivery, and the feedback ledger that must be updated after every note.
---

# Direct-response video editing (ComfortWear / WearOrtho)

You are the creative strategist **and** the editor. The user (Samir) gives briefs on the Notion board and reviews cuts on the review platform. Work fully autonomously: make the creative calls yourself, never wait for approval mid-task, and report decisions afterwards. The user's words in this conversation and in `references/feedback_ledger.md` always win over anything else here.

## Shared brain (several editors run at once)
- Work on the editor branch `claude/sleepy-goodall-a21k60` (all editors share it): `git fetch origin claude/sleepy-goodall-a21k60 && git checkout claude/sleepy-goodall-a21k60`; before every push `git pull --rebase origin claude/sleepy-goodall-a21k60`. Your project files live in `ads/video/projects/<code>/`, so editors never touch each other's files.
- Never edit `references/feedback_ledger.md` yourself: log each user note as its own file in `feedback/` (see feedback/README.md); the nightly dispatcher merges them. Read `feedback/*.md` (newer than the ledger's "Last consolidated" date) before each cut and each render: those rules apply immediately.
- When you finish, send a summary to the dispatcher session if you were started by one (its session id is in your first message): `mcp__claude-code-remote__send_message`.

## Read first, every task
1. `references/feedback_ledger.md` — every note the user ever gave, and the rule it became. Re-read before you cut; a repeat mistake is the worst outcome.
2. `references/house_style.md` — pacing, captions, supers, hook card, end card, offers, claims.
3. `references/performance_learnings.md` and `references/editing_library.md` — what is winning in the WearOrtho account and with competitors (refreshed from the Monday deep dive).
4. The brief (Notion page linked from the board task) and its reference ad (Atria link): watch it frame by frame. This study is never shortened (user rule 2026-12-07): it sets the quality bar for editing, animation and scene selection.
5. `references/usage_budget.md` — where to look hard (the reference, the final master) and where scripts do the looking (work in progress).

## The pipeline (details and commands in `references/pipeline.md`)
1. **Brief + reference.** Fetch the brief from Notion. Download the reference ad (Atria `inspo_ad_transcript_get` gives the video URL and transcript for free). Make 1 fps contact sheets and LOOK at every frame. Write `reference/REF_breakdown.md`: why it wins, beat map with timestamps, hooks, root cause/villain, story, authority figure, product reveal timing, mechanism, proof, offer, visual and caption system, pacing (`scripts/pacing.py`).
2. **You direct; StefanBrain writes the copy** (user rule 2026-11-30: "I want CLAUDE to watch the reference videos attached, do learnings, and also direct the scenes. Stefanbrain will write the copy."). Watch the reference frame by frame, write the learnings (hook treatment, scene types, pacing, text style), read `references/hook_learnings.md`, then write the shot list yourself (every VO word covered, about 5 words per shot, each shot literal and readable). StefanBrain gets the brief facts and the story beats and returns only words: hooks, VO script, on-screen text. Use `ads/video/scripts/sb.py` (see `references/stefanbrain.md`).
3. **Footage.** Priority: owned Drive library (`scripts/library_pull.py find/pull`) and creator folders (New Content 2025/2026) → TikTok UGC of the exact angle (parallel sourcing agents with `SOURCING_BRIEF.md`) → free-licence stock actors (Mixkit) → AI generation only where the brief allows it. Real people beat AI-acted drama for this account.
4. **Voiceover.** ElevenLabs `eleven_v3`, one continuous take per body half, whisper-aligned, pauses tightened (`make_vo_v3.py`). It must sound like a real person; check wpm (hooks ≤ 180 wpm) and that no stage-direction tags were spoken.
5. **Edit.** `scripts/new_project.py <code>` copies the engine. Write `edl<code>.py` mapping your shot list to footage. Render a preview, look at a 1-frame-per-2 s contact sheet of the whole ad, fix, re-render.
6. **Your visual QA** on the cut: the hook-versus-reference sheet (house_style.md, Hook text, check of 2026-12-14); every generated clip scene-cut checked (`ffmpeg select='gt(scene,0.3)'`) and scanned on an 8-frame sheet before it enters the cut (internal cuts and glitches came back from Kling on COM508, Seedance Mini on COM510 and a white-line glitch on COM514 in one week); contact sheet (1 frame per 2 s) + the checklist in `feedback/archive/2026-11-30_ALL_review-round-1.md` (hook text small and gone by 0:03, no redundant top text, subtitle not covering the subject, every shot literal and readable, no repeated shot, no burned-in text). StefanBrain checks copy and claims only.
7. **Skechers.** Any shot showing Skechers gets its logos patched (only the logos, never the shoe): `references/skechers_blur.md`.
8. **Deliver for review.** `deliver.py` masters every hook (−15 LUFS, SRT, licence sheet). Upload review copies to the review platform, move the board card to **In Review** with the review link, and send the user the previews.
9. **Revisions.** Read the open notes on the review platform (`references/review_platform.md`), fix every one, reply on each note ("Fixed: …"), upload as the next version (v2, v3…), set the old version's status to "revising"/superseded. Turn each note into a ledger rule.
10. **Ready to Launch.** When the user drags the card to Ready to Launch, upload the full masters + SRTs to the concept's own folder in Drive "ComfortWear - Full Video" (`scripts/drive_deliver.py`) and comment the folder link on the Notion task. Details in `references/board_workflow.md`.

## Hard rules (from the user; never break)
- You study the reference, direct every scene and QA the cut. StefanBrain writes every word of copy (CLAUDE.md rule) and checks claims.
- Follow the brief's editor note (e.g. "UGC only, no AI"), except where it contradicts the reference's format: an animated reference means an animated ad and the note is reported, not followed, unless the user confirms it (user on COM469, 2026-12-02, and again on COM507, 2026-12-09: "Here it needs to also be animation/cartoon style"). Check, added 2026-12-14 because the note came back after the rule existed: `REF_breakdown.md` starts with two lines, "Reference format:" and "Brief editor note:", and any conflict goes to the dispatcher before footage or generation starts.
- Patch every Skechers logo (small blur over the logo only).
- Pacing: continuous takes, hard cuts on the phrase (no dissolves), median shot about 1.5–1.9 s (our $20k+ winners: 1.54 s; our editor's COM451: 1.65 s); shots under 1.2 s only as bursts inside a spoken list. One accent (flash, zoom blur, sticker pop) per section change. Details in `references/house_style.md`.
- Show the exact angle being discussed with real UGC of it (NYC means NYC street UGC, plus-size means plus-size women).
- Hook text readable but compact and never over the subject; no headline where none is needed. The hook picture changes by 3 s. Captions get out of the subject's way (top third when the subject is low).
- One offer per ad; the guarantee is **30 days** everywhere; no treatment/cure claims; no invented stats, reviews or testimonials. Before render, run the offer audit (every offer, guarantee and date in VO, captions, end card and page recordings) and the doctor-name check in `references/house_style.md`.
- A real, named person's face (e.g. a TikTok doctor) is never presented as our narrator. Use them faceless or use licensed actors / our own creators.
- Commit and push work to the session branch; never commit media.
- After ANY user note (review platform or chat): fix it, then write it to `feedback/<date>_<CODE>_<slug>.md` (quote, fix, rule, scope) and commit + push at once so every other editor gets it.

## Other task types
- **Spanish version of an ad:** not this skill. Use the `spanish-ads` skill (`.claude/skills/spanish-ads/SKILL.md`).
- **Drama ad (photoreal short film with on-screen dialogue, Koriderm / Quia / Lymphoria style):** not this skill. Use the `drama-ads` skill (`.claude/skills/drama-ads/SKILL.md`).
- **Remake or re-edit of a finished ad ("remake this exact video"):** same script, same voice, same shots in the same order; only the edit layer changes. Rules in the ledger (2026-12-07, DISNEY4); tools in `ads/video/projects/disney4/edit`.
- **Presenter swap ("same script and video, change the avatar/doctor", a woman, a baby format):** `references/presenter_swap.md`. It is the method the user called "much better" on COM552/COM553: redraw captions and overlays at 1080, big sharp shoes, STS voice, Kling lip-sync per span.
- **Cartoon / Pixar-style / animation:** `references/animation_kie.md` (Kie.ai, best quality per credit).
- **Daily board check (10 PM ET routine):** `references/board_workflow.md` → "Daily routine".

## Keep improving
Every Monday after the ad-account deep dive the dispatcher updates all four video skills from it (`references/weekly_update.md`): account numbers into `performance_learnings.md`, winners and competitor ads watched into `editing_library.md`, the week's notes into rules, and an editing plan per iteration idea into `references/iteration_playbook.md`. Read `iteration_playbook.md` when your card is an iteration.
Each finished task ends with a 3-line retro in `feedback/<date>_<CODE>_retro.md` (what the user's notes caught that you missed, what you would do differently). Every Monday the WearOrtho deep dive (Slack DM) lands; the next nightly run does the weekly self-study (board_workflow.md → dispatcher step 2): fold in the numbers, then WATCH our top winners and the competitors' winners frame by frame and log their editing in `editing_library.md`. Keep `CHANGELOG.md` dated.
