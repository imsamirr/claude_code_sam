# Multi-brand map of the video skills (2026-12-22)

User, 2026-12-22: "Can you update your new skills of video editing so that you can apply this skill for future brands and products we work on".

What was done: the four video skills (`dr-video-editing`, `spanish-ads`, `cartoon-ads`, `drama-ads`) are now the craft layer for any brand. Everything true only for one brand lives in `ads/brands/<brand>/video/brand.md` (ComfortWear and DentalPULSE written; `_template` for the next). The edits were additive: no rule was moved out of a skill file. A ComfortWear-only rule stays where it was, tagged "(ComfortWear)" or covered by a brand note at the top of its file, and is listed in the ComfortWear profile's section 14.

Old line numbers are from commit `03d8ac2` (the branch head before this work); the last column is the line after it. Paths are under `.claude/skills/`. "profile §N" is the section of `ads/brands/comfortwear/video/brand.md`.

## Brand-specific rules and constants in the skill files

| Was at (file:line) | What it is | Where it lives now | Now at |
|---|---|---|---|
| `dr-video-editing/SKILL.md:3` | Frontmatter named ComfortWear / WearOrtho only | Now any brand; ComfortWear, WearOrtho, COMxxx kept as triggers | `:3` |
| `dr-video-editing/SKILL.md:6` | Title | Any brand; new Brand section follows | `:6` |
| `dr-video-editing/SKILL.md:19` | Read-first 3: ComfortWear account evidence | Stays; tagged; profile §13 points to both files | `:29` |
| `dr-video-editing/SKILL.md:26` | Atria bar: 'OUR account' | Stays (craft); account id in profile §6 | `:36` |
| `dr-video-editing/SKILL.md:31` | Soft-metrics gate: seven checks with COM483/494/472 numbers | Rule and quote stay; numbers tagged ComfortWear; profile §13 | `:41` |
| `dr-video-editing/SKILL.md:28` | Footage priority: ComfortWear Drive library, New Content folders | Stays; tagged; profile §8 | `:38` |
| `dr-video-editing/SKILL.md:32` | Pipeline step 7: Skechers logo patch | Stays; tagged; profile §11 | `:42` |
| `dr-video-editing/SKILL.md:35` | Step 10: Drive folder name | Stays as ComfortWear default; profile §8; BRAND_FULL_VIDEO_FOLDER for others | `:45` |
| `dr-video-editing/SKILL.md:41` | Hard rule: Skechers | Stays; tagged; profile §11 | `:51` |
| `dr-video-editing/SKILL.md:42` | Hard rule: CW_Endcard_2 | Stays; pointer for other brands; profile §9 | `:52` |
| `dr-video-editing/SKILL.md:43` | Hard rule: pacing with $20k+ winners 1.54 s, COM451 1.65 s | Rule stays; numbers tagged ComfortWear; profile §13 | `:53` |
| `dr-video-editing/SKILL.md:46` | Hard rule: 30-day guarantee | Stays; tagged; profile §3 | `:56` |
| `dr-video-editing/SKILL.md:62` | Keep improving: WearOrtho deep dive | Stays; note added; profile §6 | `:73` |
| `dr-video-editing/references/house_style.md:1` | Title + sources (WearOrtho) | Retitled; Brand scope paragraph added under Sources | `:1` |
| `dr-video-editing/references/house_style.md:8` | Precedence 2: 'only Skechers blurred' | Stays; reworded to the brand's logo rule (ComfortWear: Skechers); profile §11 | `:10` |
| `dr-video-editing/references/house_style.md:42` | Section accents: "60% OFF" sticker, FREE SHIPPING ribbon | Stays; tagged; profile §3 | `:44` |
| `dr-video-editing/references/house_style.md:95` | Rival model gate: Nike Air Max, Hoka Bondi/Clifton, Skechers Memory Foam | Gate stays (craft); models tagged ComfortWear's rivals; profile §6 | `:97` |
| `dr-video-editing/references/house_style.md:104` | Teardown example (Skechers / New Balance) | Stays, untagged: craft with a ComfortWear example | `:106` |
| `dr-video-editing/references/house_style.md:105` | Rival logos sharp, only Skechers blurred | Stays; tagged; profile §11 | `:107` |
| `dr-video-editing/references/house_style.md:106` | Rival cut-out under presenter: Skechers without logo | Stays; tagged; profile §11 | `:108` |
| `dr-video-editing/references/house_style.md:110` | Aggressive DR: doctor-recommended, podiatrist-recommended, 30-day, 500,000+ | Stays; tagged; profile §2 | `:112` |
| `dr-video-editing/references/house_style.md:117` | One colourway after the reveal (Dr. Rodriguez example) | Stays, untagged: craft with a ComfortWear example; presenter in profile §10 | `:119` |
| `dr-video-editing/references/house_style.md:125` | Site captures: Holiday Sale hero, HSA/FSA image, product page | Stays (craft); landing pages in profile §12 | `:127` |
| `dr-video-editing/references/house_style.md:126` | Guarantee 30 days, never 45 | Stays; tagged; profile §3 | `:128` |
| `dr-video-editing/references/house_style.md:127` | HOLIDAY SALE 60% OFF + FREE SHIPPING; write 500,000+ | Stays; tagged; profile §3 | `:129` |
| `dr-video-editing/references/house_style.md:130` | Doctor names (CLAUDE.md claims) | Stays; tagged; profile §10 | `:132` |
| `dr-video-editing/references/house_style.md:132` | Skechers patch must not show | Stays; tagged; profile §11 | `:134` |
| `dr-video-editing/references/house_style.md:136` | End card section: CW_Endcard_2, Drive id, COM514 | Stays; brand bullet added on top; profile §9 | `:138` |
| `dr-video-editing/references/house_style.md:143` | Voice section (COM483/COM527 evidence) | Stays, untagged: craft; approved voices in profile §10 | `:146` |
| `dr-video-editing/references/board_workflow.md:4` | Board name, data source, view | Stays as ComfortWear default; per-brand line added above; profile §7 | `:5` |
| `dr-video-editing/references/board_workflow.md:7` | Briefs collection | Same; profile §7 | `:8` |
| `dr-video-editing/references/board_workflow.md:8` | Review artifact URL | Same; profile §7 | `:9` |
| `dr-video-editing/references/board_workflow.md:9` | Drive parent folder id | Same; profile §8 | `:10` |
| `dr-video-editing/references/board_workflow.md:14` | SQL data source | Stays; note for other brands; profile §7 | `:15` |
| `dr-video-editing/references/board_workflow.md:45` | Dispatcher thread name 'ComfortWear - Full Video Editor' | Stays; profile §7 | `:46` |
| `dr-video-editing/references/board_workflow.md:48` | Nightly step 2: WearOrtho deep dive Slack DM | Stays; profile §6 | `:49` |
| `dr-video-editing/references/board_workflow.md:54` | Nightly step 3: one board | Now loops over profiles that name a board (ComfortWear only today) | `:55` |
| `dr-video-editing/references/board_workflow.md:57` | Child editor tag | Per brand; ComfortWear value kept; profile §7 | `:58` |
| `dr-video-editing/references/board_workflow.md:64` | Child template: Skechers-only logo line | Stays; tagged ComfortWear; other brands copy their profile's rule | `:65` |
| `dr-video-editing/references/board_workflow.md:65` | Child template opening | Brand line and profile path added; ComfortWear wording shown above it | `:67` |
| `dr-video-editing/references/weekly_update.md:5` | Deep dive name, times, Slack DM with Samir | Stays; Brands paragraph added; profile §6 | `:5` |
| `dr-video-editing/references/pipeline.md:18` | ElevenLabs voice ids Sarah, Matilda | Stays; tagged; profile §10 | `:20` |
| `dr-video-editing/references/pipeline.md:8` | Library roots and sciatica_v1 asset keys | Stays; header note; profile §8 | `:10` |
| `dr-video-editing/references/pipeline.md:26` | Atria music project id | Stays; tagged; profile §5 | `:28` |
| `dr-video-editing/references/pipeline.md:29` | EDL LOGO seeds | Stays; tagged | `:31` |
| `dr-video-editing/references/pipeline.md:37` | QA step: Skechers | Stays; tagged | `:39` |
| `dr-video-editing/references/skechers_blur.md:1` | Whole file: Skechers rule and method | Stays; brand note on top; profile §11 | `:1` |
| `dr-video-editing/references/presenter_swap.md:8` | Offer lines: 45 → 30 days | Stays; tagged; profile §3 | `:8` |
| `dr-video-editing/references/presenter_swap.md:9` | Logos: Skechers only | Stays; tagged; profile §11 | `:9` |
| `dr-video-editing/references/stefanbrain.md:6` | No project named for sb.py | SB_PROJECT line added; ids in profiles §5 and CLAUDE.md | `:6` |
| `dr-video-editing/references/stefanbrain_director.md:4` | Project 'Comfortorthowear Launch', chat ids, COM604-608 state | Stays; brand note on top; profile §5 | `:6` |
| `dr-video-editing/references/stefanbrain_director.md:20` | Director product id; claims line (30-day, HSA/FSA); pronunciations | Stays; tagged; profile §5, §2, §10 | `:22` |
| `dr-video-editing/references/review_platform.md:1` | Review artifact 'WearOrtho Edit Review' | Stays; brand note on top; profile §7 | `:1` |
| `dr-video-editing/references/performance_learnings.md:1` | Whole file: WearOrtho numbers; focus competitor ids (line 39-40) | Stays; brand note on top; profile §6, §13 | `:1` |
| `dr-video-editing/references/hook_learnings.md:4` | Atria account id; 45 %+ hook table | Stays; brand note on top; profile §6, §13 | `:6` |
| `dr-video-editing/references/editing_library.md:1` | Whole file: ComfortWear winners and competitors watched | Stays; brand note on top; profile §13 | `:1` |
| `dr-video-editing/references/iteration_playbook.md:1` | Whole file: ComfortWear iteration plans (30-day, CW_Endcard_2) | Stays; brand note on top; profile §13 | `:1` |
| `dr-video-editing/references/pixar_playbook.md:1` | Whole file: ComfortWear cartoon playbook (30-day lines) | Stays; brand note on top | `:1` |
| `dr-video-editing/references/animation_kie.md:1` | ComfortWear examples (500,000+ at line 24) | Stays; brand note on top | `:1` |
| `dr-video-editing/references/feedback_ledger.md:116` | Presenters: Dr. Sarah Adams, DPM; Dr. Steven Gilbert | Not edited (ledger); profile §10 points to it | `:116` |
| `dr-video-editing/references/feedback_ledger.md:82` | Dec 31 end date on COM527; actor may play the podiatrist | Not edited (ledger); profile §3, §10 | `:82` |
| `dr-video-editing/references/feedback_ledger.md:104` | Approved voice (COM458) | Not edited (ledger); profile §10 | `:104` |
| `spanish-ads/SKILL.md:3` | Frontmatter named ComfortWear only | Now any brand; ComfortWear, WearOrtho, COMxxx kept | `:3` |
| `spanish-ads/SKILL.md:6` | Title | Any brand; Brand section follows | `:6` |
| `spanish-ads/SKILL.md:19` | Claims via CLAUDE.md; Latin American audience; COM391 60% off holiday sale | Stays; claims line points to the profile; audience is the default, a profile may override; profile §2, §3, §10 | `:28` |
| `spanish-ads/SKILL.md:21` | Only Skechers blurred; H0ka / Skech*rs spellings | Stays; logo line tagged; profile §11 | `:30` |
| `spanish-ads/SKILL.md:47` | Pronunciations: Comfortwear one word, HOH-kah, Hóhkas, prices in words | Stays; tagged; profile §10 | `:56` |
| `spanish-ads/SKILL.md:62` | Skechers blur on reused shots | Stays; tagged; profile §11 | `:71` |
| `spanish-ads/SKILL.md:111` | Weekly notes (COM225 45 días, teachers page, CW_Endcard_2) | Stays; tagged ComfortWear's account | `:120` |
| `cartoon-ads/SKILL.md:3` | Frontmatter named ComfortWear only | Now any brand; ComfortWear, WearOrtho kept | `:3` |
| `cartoon-ads/SKILL.md:6` | Title | Any brand; Brand section follows | `:6` |
| `cartoon-ads/SKILL.md:34` | Footwear scene patterns | Stays; tagged; scene_recipes.md has a brand note | `:43` |
| `cartoon-ads/SKILL.md:44` | Shoe features: toe box, grip, knit | Rule stays; examples tagged ComfortWear; profile §1 | `:53` |
| `cartoon-ads/SKILL.md:48` | Arch insole, toe room | Stays; tagged; profile §1 | `:57` |
| `cartoon-ads/SKILL.md:57` | Rivals drawn as the real model with logo | Stays; profile caveat added; profile §6, §11 | `:66` |
| `cartoon-ads/SKILL.md:59` | Product photo path, white-blue = navy_blue | Stays as the ComfortWear case; generic lead-in added; profile §1 | `:68` |
| `cartoon-ads/SKILL.md:60` | Hoka Bondi example | Stays; tagged | `:69` |
| `cartoon-ads/SKILL.md:66` | Mechanism | Stays (already names ComfortWear); profile §1 | `:75` |
| `cartoon-ads/SKILL.md:86` | HSA/FSA card, 30-day badge | Stays; tagged; profile §3 | `:95` |
| `cartoon-ads/SKILL.md:87` | 'podiatrist' sung wrong | Stays; pointer; profile §10 | `:96` |
| `cartoon-ads/SKILL.md:102` | Weekly notes (COM463, COM465, COM473 ...) | Stays; tagged ComfortWear's account | `:111` |
| `cartoon-ads/references/checks.md:16` | HSA/FSA card, guarantee badge | Stays; tagged | `:16` |
| `cartoon-ads/references/scene_recipes.md:1` | Whole file: footwear recipes, HSA/FSA, 30-day | Stays; brand note on top | `:1` |
| `cartoon-ads/references/winners.md:1` | Footwear cartoon evidence | Stays; brand note on top | `:1` |
| `cartoon-ads/references/user_review_2026-12-03_loom.md:8` | The user's review of a ComfortWear cartoon | Not edited (user's words); covered by the Brand section | `:8` |
| `drama-ads/SKILL.md:3` | Frontmatter named ComfortWear and 'the shoe' | Now any brand; ComfortWear, WearOrtho kept | `:3` |
| `drama-ads/SKILL.md:6` | Title | Any brand; Brand section follows | `:6` |
| `drama-ads/SKILL.md:12` | StefanBrain brief: offer, approved claims | Stays; points to the profile | `:21` |
| `drama-ads/SKILL.md:37` | 'For a shoe' demonstration | Stays, untagged: already conditional on the product | `:46` |
| `drama-ads/SKILL.md:38` | Claims in CLAUDE.md; guarantee 30 days | Stays; tagged; profile §2, §3 | `:47` |
| `drama-ads/SKILL.md:40` | Persona wounds (trip, dance, grandchild) | Rule stays; wounds tagged ComfortWear; profile §4 | `:49` |
| `drama-ads/SKILL.md:43` | Our real shoe; rival shoe rule | Stays; generic lead-in and profile caveat; profile §1, §6 | `:52` |
| `drama-ads/SKILL.md:44` | 30-day guarantee in the close | Rule stays; guarantee tagged; profile §3, §9 | `:53` |
| `drama-ads/SKILL.md:74` | Model test on the navy shoe | Stays, untagged: test evidence | `:83` |
| `drama-ads/SKILL.md:86` | Weekly notes (LF35VC, CW_Endcard_2 question) | Stays; tagged ComfortWear's account | `:95` |
| `drama-ads/references/checks.md:16` | Guarantee is 30 days | Stays; reworded to the profile's guarantee (ComfortWear: 30 days) | `:16` |
| `drama-ads/references/beat_map.md:29` | A competitor's 30-day product card (HIKE) | Not edited: describes a competitor's ad, not a rule | `:29` |

## New files
- `ads/brands/_template/video/brand.md`: every profile field with a one-line explanation.
- `ads/brands/comfortwear/video/brand.md`: ComfortWear's profile, written by pointing to the lines above; section 14 indexes the tagged rules.
- `ads/brands/dentalpulse/video/brand.md`: DentalPULSE's profile from `brand.json` and `CLAUDE.md` only; 15 fields are ASK USER (listed at its end).
- `.claude/skills/dr-video-editing/references/brand_onboarding.md`: questions for the user, what to pull without asking, the first-week study, wiring, hard-coded spots.

## Scripts
| File:line (before) | Constant | Change |
|---|---|---|
| `ads/video/scripts/drive_deliver.py:6` | ComfortWear Drive parent folder id (`CW_FULL_VIDEO_FOLDER` default) | Reads `BRAND_FULL_VIDEO_FOLDER` first; `CW_FULL_VIDEO_FOLDER` and the default are unchanged |
| `ads/video/scripts/drive_folder.py:7` | Same | Same |
| `ads/video/scripts/kie.py:19, 77, 131` | Upload path prefix `comfortwear/` | `VIDEO_BRAND` env, default `comfortwear` |
| `ads/video/scripts/sb.py:19` | StefanBrain project | Already took `SB_PROJECT`; now documented in stefanbrain.md and the profiles |

Left hard-coded (listed in brand_onboarding.md → "Hard-coded spots"):
- `ads/video/scripts/library_pull.py:19-20`: `ROOTS` (ComfortWear's five Drive footage folders) and `BASE` (`projects/sciatica_v1/assets`). A folder id can be passed as the root, so another brand works without a code change.
- `ads/video/scripts/pull_video_winners.py:32, 49, 60`, `fetch_videos.py:6, 16, 47`, `stats.py:20-25`: Atria accounts named "WearOrtho", `wearortho_*` output files.
- `ads/video/scripts/new_project.py`: copies the engine from `projects/com369/edit/`; the copied `engine4.py` (blurs sources named `skech`/`skx` and OCR matches of the Skechers name), `make_vo_v3.py` (ComfortWear voices and `say()` pronunciations), `logo_sheet.py` / `logo_check.py`, and each EDL's `END_CARD`, `LOGO` and offer sticker.
- `ads/video/review/review.html:1, 86, 160`: page title "WearOrtho Edit Review" and the decision task id.
- Per-project tools the skills cite as examples (`com391`, `com498`, `com510`, `com552`, `com553`, `com563`, `com578`, `decwk2_es`, `docswap1`, `spanish3`): ComfortWear projects, not touched.
- `ads/video/DISPATCHER_HANDOVER.md`, `ads/video/WEARORTHO_VIDEO_PLAYBOOK.md`: ComfortWear documents, not touched.

## Removed lines: all accounted for
`git diff -U0` of `.claude/skills` against `03d8ac2` was read hunk by hunk with a word-level comparison of each removed line against the line that replaced it. Every removed line was replaced by a longer line that contains all of its words in the same order; the only tokens that differ are ones whose punctuation or bracket changed because text was inserted beside them (for example `"30 days." → "30 days (ComfortWear; ...)."`), and five rewordings that keep the fact:
- dr-video-editing `SKILL.md` step 7 heading "**Skechers.**" → "**Competitor logos (ComfortWear: Skechers).**"; the Skechers sentence follows unchanged.
- `house_style.md` Precedence 2 "only Skechers blurred" → "the brand's competitor-logo rule (ComfortWear: only Skechers blurred)".
- `board_workflow.md` child editor tag `["comfortwear-editor"]` → `["<brand slug>-editor"] (ComfortWear: ["comfortwear-editor"])`; template opening "You are a ComfortWear video editor." → "You are a <Brand> video editor. Brand: <Brand>, profile: ..." with the ComfortWear wording written out on the line above.
- `pipeline.md` "LOGO (Skechers seeds)" → "LOGO (logo seeds; ComfortWear: Skechers)"; "- Skechers: skechers_blur.md." → "- Competitor logos (ComfortWear: Skechers): skechers_blur.md."
- drama-ads `checks.md` 12 "the guarantee is 30 days" → "the guarantee is the one in its profile (ComfortWear: 30 days)".
No line was deleted without a replacement. `feedback/` folders, archives and `feedback_ledger.md` were not edited.

## The test
An editor for a new brand reading a skill meets, before any rule, the Brand section: brand facts come from that brand's profile, `ASK USER` means ask, and a ComfortWear fact is never the fallback. Spot check of the facts named in the task:
- Claims, offer, 30-day guarantee: tagged in dr-video-editing Hard rules, house_style (Aggressive DR; Offer, claims, compliance), presenter_swap, cartoon Gate 7, drama Rules and checks 12, stefanbrain_director.
- Skechers blur: tagged in dr-video-editing step 7 and Hard rules, house_style (four places), skechers_blur.md (top note), pipeline, presenter_swap, spanish-ads (two places), the child editor template.
- CW_Endcard_2: house_style End card (brand bullet on top), dr-video-editing Hard rules.
- Dr. Sarah Adams, voices, Hoka pronunciation: profile §10; pipeline step 2 and spanish-ads step 3 tagged.
- Board, Drive and account ids: board_workflow "Where things live" (per-brand line on top), profile §6 to §8.

## Unsure how to classify (decisions made, for the user to confirm)
1. **Spanish audience = Latin America** (user, 2026-12-09, "Our viewers are from latin america"). Said about ComfortWear's viewers. Kept as the default for every brand; a profile may name another audience.
2. **Rival products shown as the real, branded model** (rival model gate, cartoon Gate 4, drama Product). ComfortWear names and shows rivals; DentalPULSE's statics rule keeps rival pods unbranded. Kept as craft "where the profile lets rivals be shown as themselves"; the profile's rule wins.
3. **Size floors (captions ≥ 83 px, hook ≥ 78 px), 4:5 safe area, 1080p, wpm limits, shot-length medians.** Treated as craft. The floors and the safe area come from user notes and apply to every brand; the medians and wpm limits are ComfortWear evidence and are the fallback numbers.
4. **"Real people beat AI-acted drama for this account"** and **"three songs held and did not sell"**: ComfortWear evidence, tagged; not a rule for another brand.
5. **Doctor-name rule and "a real, named person's face is never our narrator".** The first rests on ComfortWear's claims list (tagged; other brands use their profile's rules for experts). The second is kept as craft for every brand.
6. **Drama "Clean by default" and "It is a dramatisation"** (Meta personal attributes, no real customer framing): craft for every brand; only the example wounds are ComfortWear's.
7. **Shoe-specific craft in cartoon-ads Gate 2 and scene_recipes.md** (toe box from above, grip on a wet floor, foam going flat): left in place as ComfortWear examples of "a feature line shows that feature"; a second product category will need its own recipes after its first study.
8. **`brand.json` → `claims_to_avoid` for ComfortWear** still forbids the money-back guarantee and "doctor recommended", which `CLAUDE.md` now approves. The profile says `CLAUDE.md` wins. The statics config was not edited.
9. **The review platform** is titled "WearOrtho Edit Review" and holds ComfortWear rows. Whether another brand shares it is ASK USER in that brand's profile.
10. **StefanBrain project for `sb.py`.** The helper sends no project unless `SB_PROJECT` is set; the docs now ask for it on every brand and require it for any brand other than ComfortWear. ComfortWear editors that do not set it behave as before.

## Proposed CLAUDE.md change (not made here)
Add under "How to reach StefanBrain" or as a short new section:
"**Video brand profiles.** Each brand's video facts (claims, offer, guarantee, personas, StefanBrain project, Atria account, board, Drive, end card, presenters, voices, logo rules) are in `ads/brands/<brand>/video/brand.md`; the video skills read it first. A new brand or product starts with `.claude/skills/dr-video-editing/references/brand_onboarding.md`. The 'Claims (Comfort Wear, current)' section stays the source of truth for ComfortWear; add a 'Claims (DentalPULSE, current)' section once the user confirms them for video."
