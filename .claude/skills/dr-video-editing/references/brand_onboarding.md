# Onboarding a brand or product for video

User, 2026-12-22: "Can you update your new skills of video editing so that you can apply this skill for future brands and products we work on".

Run this when a task names a brand that has no `ads/brands/<brand>/video/brand.md`, when its profile says "not
onboarded", or when an existing brand adds a product. The result is a filled profile; the four video skills then
work for that brand without change. No edit, generation or copy request starts before steps 1 to 3 are done.

Two rules for the whole file:
- Never invent a claim, an offer, a price, a guarantee or a product fact, and never carry one over from another brand. An unknown is written `ASK USER`.
- Write no ad copy. StefanBrain writes every word (repo `CLAUDE.md`), in the brand's own project.

## 1. Scaffold
- `ls ads/brands` and follow the naming there: a lowercase slug with no spaces. If statics already onboarded the brand (`ads/brands/<brand>/brand.json`, see `.claude/skills/static-ads/SKILL.md` → "Onboarding a new brand"), read `brand.json` and `research/analysis.md` first: product, claims, personas, competitors and offers are often already there. If the brand has no folder at all, run the statics scaffold step too (`cp -r ads/brands/_template ads/brands/<brand>`), so both programs share one folder.
- `mkdir -p ads/brands/<brand>/video && cp ads/brands/_template/video/brand.md ads/brands/<brand>/video/brand.md`.
- A new product of an existing brand: add it to that brand's profile (section 1, and any claim, offer or presenter that differs for it), not a new folder.

## 2. Pull without asking (then write it into the profile with the date)
- **StefanBrain project context:** `query_projects` for the brand's project, `get_project_context` and `list_files` for what it already knows (product, research, personas, scripts library). Write the `proj_...` id in section 5. No project: ask the user (step 3).
- **Atria ad account:** `analytics_ad_account_list` for the account id; `analytics_ad_list` by spend, last 30 and last 90 days, video only: the top spenders, with hook rate (`thumbstop_ratio`), hold rate, ROAS and CPA. This is the brand's bar.
- **Competitors in Atria:** `inspo_advertiser_search` for each competitor the statics config or the user names; write the advertiser ids in section 6.
- **What the repo already says:** `brand.json` (claims, offers, personas, competitors, Drive and Slack ids), `ads/brands/<brand>/research/`, repo `CLAUDE.md` (StefanBrain project, claims section if one exists).
- **The store:** the live product and offer pages, for the current price and the offer wording as shown. A page is evidence of what the site says today, not an approved claim: list what you saw for the user to confirm.
Report the Atria credits spent.

## 3. Ask the user (one message or AskUserQuestion; skip what step 2 already answered, and show what you found so they confirm rather than retype)
1. **Product:** which products are in scope; clean multi-angle photos and any product video; who may be shown using it; the facts ads must get right; variants.
2. **Claims list:** approved claims, forbidden claims, what is unconfirmed; the substantiation that may be shown.
3. **Offer:** the current offer in their words, its end date, the guarantee, the price and compare-at price.
4. **Personas:** who the ads are for; which research supports each (survey, reviews, comments).
5. **Competitors:** who they are; which may be named or shown, and how.
6. **Board:** the Notion board and briefs collection for this brand's video tasks, the task code prefix, the strategist; or "no board, I'll send tasks here".
7. **Drive:** the parent folder for finished videos; the footage library (owned footage, creators, UGC) and who to ask for licences.
8. **End card:** the end card file, or "build one from the reference" until one exists; a Spanish one if Spanish is wanted.
9. **Presenter:** approved on-camera characters or creators, whether a real named expert may appear, approved voices, how the brand name is said.
10. **Logo rules:** what must be blurred or kept sharp when rivals appear.
11. **Landing page:** where the video ads send traffic.
12. **Review and reporting:** the shared review platform or a separate page; whether a weekly account deep dive runs for this brand and where it lands.
Save every answer in the profile with the user's words and the date. What stays unanswered stays `ASK USER`.

## 4. The first-week study (as done for ComfortWear on 2026-12-21: `ads/video/research/winners/`)
Reference study is never shortened (user rule 2026-12-07); budget about 25 Atria calls and report them.
1. **Winners study** → `ads/video/research/winners/<brand>/WINNERS_STUDY_<date>.md`: the account's top video spenders by style (cartoon, drama, yapper, mini-VSL, UGC testimonial, scorecard, mash-up). For each: 1 fps body sheets, a 2 fps hook sheet, `scripts/pacing.py`, the transcript. Record median shot length, b-roll share, caption size and position, hook layout, when the product is first shown and named, the offer and end card. Method and layout: `ads/video/research/winners/WINNERS_STUDY_2026-12-21.md`.
2. **High-soft-metrics study** → `.../HIGH_SOFT_METRICS_<date>.md`: the ads with the best hook rate and hold rate (ComfortWear's bar was 45 %+ hooks and 30 %+ hold; take this account's own top band): what frame 1 shows, the first cut, hook text, wpm, how the expert or product returns. Method: `ads/video/research/winners/HIGH_SOFT_METRICS_2026-12-21.md`.
3. **Competitor winners:** 3 to 5 long-running or rising video ads from the competitors in section 6, same sheets; note the editing, not only the angle.
4. **No video winners yet** (a new account, or statics only): say so in the profile's section 13, study the competitors and the references the user sends instead, and start from the craft numbers in the skills. They were measured on ComfortWear: say in each delivery that the brand has no numbers of its own yet.
5. Write the paths and the brand's numbers into the profile's section 13. Do not write another brand's numbers into `house_style.md` or `performance_learnings.md`: those hold ComfortWear's evidence. A craft rule changes only on a user note or on evidence from two brands; a number that is one brand's goes in that brand's profile.

## 5. Wire it up
- **StefanBrain:** every request carries the brand's project (`SB_PROJECT=<proj id>` for `scripts/sb.py`; `project` on `ask_stefanbrain`), the persona, the approved claims and the offer from the profile.
- **Drive:** `BRAND_FULL_VIDEO_FOLDER=<parent folder id>` for `scripts/drive_deliver.py` and `scripts/drive_folder.py` (unset, they deliver into ComfortWear's folder).
- **Kie uploads:** `VIDEO_BRAND=<slug>` for `scripts/kie.py` (names the temp upload path).
- **Projects:** `python ads/video/scripts/new_project.py <code>` as for any task; the code starts with the brand's prefix. The copied engine carries ComfortWear defaults: before the first render check the list in "Hard-coded spots" below.
- **Board and routines:** add the board to the profile; the nightly and weekly dispatcher steps loop over every profile that has one (board_workflow.md, weekly_update.md). A new scheduled task or a new dispatcher thread is the user's call: propose it, do not create it unasked.
- **Feedback:** a note on this brand's ad is logged like any other (`feedback/<date>_<CODE>_<slug>.md`) with a first line `Brand: <name>`. A rule that is true only for the brand (a claim, an offer, a logo, a presenter, a pronunciation) is written into the brand's profile; a craft rule goes into the skill.

## Hard-coded spots (ComfortWear values in project code; check them on a new brand's first task)
- `scripts/library_pull.py` → `ROOTS`: ComfortWear's Drive footage folders. Another brand passes a folder id as the root (`pull <folder id> "<sub>"`) until it has its own roots.
- `scripts/pull_video_winners.py`, `fetch_videos.py`, `stats.py`: read Atria accounts named "WearOrtho" and write `wearortho_*` files. Use the Atria connector for another brand.
- The engine copied by `new_project.py` (from `projects/com369/edit/`): `engine4.py` blurs any shot whose source path contains `skech`/`skx` and any OCR match of the Skechers name; `make_vo_v3.py` defaults to ComfortWear's approved voices and `say()` pronunciations; the EDL's `END_CARD`, `LOGO` and offer sticker follow ComfortWear's offer. Set them from the new brand's profile.
- `ads/video/review/review.html`: the page title "WearOrtho Edit Review" and its decision task.
- Example projects named in the skills (`com369`, `com391`, `com510`, `com553`, `spanish3` ...) are ComfortWear ads: copy their method, not their words, offers or assets.
