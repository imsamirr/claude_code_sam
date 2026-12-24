# ComfortWear (WearOrtho): video brand profile

Everything here is true for ComfortWear only. The four video skills hold the craft and read this file first.
Written 2026-12-22 by pointing to what the skills held on that day; nothing here is new. Where a rule stays in a
skill file tagged "(ComfortWear)", section 14 lists it. Field explanations: `ads/brands/_template/video/brand.md`.

## 1. Brand and product
- **Brand name, as written and as said:** ComfortWear (also written "Comfort Wear" and "Comfortwear"); the ad account is "WearOrtho"; the site is comfortorthowear.com. Said as one word (section 10).
- **Task code prefix:** `COM` (COM369, COM578 ...). Codes from other makers also run in the account (DECWK, Kyro, LF, JULYWK, 807_).
- **Slug:** `comfortwear`.
- **Products in scope:** Ortho Stretch Cushion Shoe (`ads/brands/comfortwear/brand.json` → `product`).
- **Who uses it on screen:** women only; men appear as gift-givers or in the background (`brand.json` → `audience`).
- **Product facts the ads must get right:** the physical description in `brand.json` → `prompt_rules[0]` (stretch-knit sock upper with pull tab, grid-of-squares side panel, bungee laces with a round toggle, double-chevron logo on the inner collar, rocker midsole with a wavy profile, lug outsole). Mechanism for animations: the ComfortWear insole holding the foot (contour, heel cup, arch), never foam pillows (cartoon-ads Gate 5, user on COM508, 2026-12-15). The knit gives; it is never shown stretching or rippling (cartoon-ads Gate 2, user on COM478).
- **Variants / colourways:** nine, in `brand.json` → `colorways` with files in `ads/brands/comfortwear/reference/`. The team's "white-blue" is `navy_blue`; "BlackWhite" is `black_white`.
- **Product reference photos:** `ads/brands/comfortwear/reference/`; more in the Drive library (section 8).
- **Unconfirmed product facts (do not state):** B-width last, EU tooling, no half sizes (repo `CLAUDE.md`).

## 2. Claims
- **Source of truth:** repo `CLAUDE.md` → "Claims (Comfort Wear, current)". It wins over this file and over `brand.json` → `claims_to_avoid`, which is an older statics list that still forbids the guarantee and the doctor lines.
- **Approved (CLAUDE.md, as of 2026-12-22):** 30-day money-back guarantee, 500,000+ (written "500,000+"), HSA/FSA eligible, doctor-recommended, podiatrist-recommended; doctor and podiatrist characters allowed.
- **Never:** "orthopedic approved", cure or treatment claims, named real doctors or invented doctor counts, extra-wide or fits-everyone promises, instant relief, shipping speed. In dramas also: no "pain gone" after-state (drama-ads Rules, payoff).
- **Unconfirmed (do not state):** see section 1.
- **Claims holds on record:** LF35VB / LF35VC founder story ("Shark Tank"), user decision pending (drama-ads weekly notes, performance_learnings.md).

## 3. Offer and guarantee
- **Current offer (user, 2026-11-30):** "HOLIDAY SALE 60% OFF + FREE SHIPPING" / "Get 60% OFF Sitewide + Free Shipping". No "Black Friday", no end date (house_style.md → Offer, claims, compliance). One task-level answer on record: COM527 and its Christmas-sale iterations keep the brief's December 31 end date (ledger 2026-12-21).
- **Guarantee:** 30 days everywhere, never 45. "45 days" / "45 días" in a parent ad is a stale line and is fixed in any re-edit (house_style.md → Offer; presenter_swap.md; spanish-ads weekly notes).
- **Price:** `brand.json` → `price` holds the statics figure ("$59.95 (was $90)"); a video states a price only when the brief does.
- **Offer props:** HSA/FSA as a benefits-card design without numbers; the guarantee as a certificate-style "30-day money-back guarantee" badge (cartoon-ads Gate 7).
- **Offer sticker and ribbon:** "60% OFF" sticker, "FREE SHIPPING" ribbon, only when the reference shows an offer sticker or card (house_style.md → Section accents).

## 4. Personas and research
- **Personas:** `brand.json` → `personas` (13, with survey sources); the avatar and 10 personas in `avatar_personas.md` (routine branches; repo `CLAUDE.md` lists the files). Nurses and healthcare carry the account (`ads/video/WEARORTHO_VIDEO_PLAYBOOK.md`).
- **Research files:** on this branch `ads/brands/comfortwear/research/analysis.md` and `research/data/`; on the routine branches the files CLAUDE.md names (`customer_survey_digest.md`, `voc_synthesis.md` + `voc/`, ad-account digest, scripts library, competitors). StefanBrain's ComfortWear product holds the same files.
- **Wounds in bounds for dramas:** being left behind on the trip, sitting out the dance, the grandchild asking why she can't come (drama-ads Rules, "Clean by default").

## 5. Copy: StefanBrain
- **Project:** `proj_59a994cdb82b45a4b43afb8ba51c357a` ("Comfortorthowear Launch"). Scripts: `SB_PROJECT=proj_59a994cdb82b45a4b43afb8ba51c357a python ads/video/scripts/sb.py ...`.
- **Director product id:** `e5fa84f6-6ec9-4a2c-b24e-60fe2a0e1f60` (one navy side shot only; upload the other colourways before a start: stefanbrain_director.md).
- **Atria music project (ComfortWear):** `22d464a7-e8cc-4602-8d1e-ded899a1a1f4` (pipeline.md step 3).

## 6. Ad account and competitors
- **Atria ad account:** "WearOrtho", id `a829d015648d481fb70eb471556cdb77` (hook_learnings.md). `scripts/pull_video_winners.py` reads every account whose name starts "WearOrtho".
- **Competitor advertisers to watch (Atria ids):** HIKE Footwear, Orthora, Stepprs, Oobend, Healthy Feet, KURU, Orthofeet, Archies, ComfoFeet: ids in performance_learnings.md → "Focus competitors". Drama advertisers: drama-ads `references/examples.md` → "Advertisers to watch".
- **Rivals the ads name or show:** Hoka (Bondi, Clifton), Brooks, Vionic, Orthofeet, Nike (Air Max), New Balance, On Cloud, Crocs, Clove, Skechers. Each is shown as its real, recognisable model (house_style.md → rival model gate). Logos: section 11.
- **Weekly deep dive:** "WearOrtho weekly creative deep dive", Mondays 7:43 AM Toronto time, Slack DM `D04Q2766RPW` (weekly_update.md).

## 7. Board, strategist, review
- **Notion board:** "👟 ComfortWear Creative Board", data source `collection://fc6096bb-6bca-4768-8e0d-b62435082e48`, view https://app.notion.com/p/5478343f69a4490993d70aa51e3a1389?v=3f223caff44481d2bbec000c9213c2cb. V-Editor value for our tasks: "Claude". Stages and SQL: board_workflow.md.
- **Briefs collection:** "Creative Strategy Tracker", `collection://34b23caf-f444-8135-a7cf-000bf1574806`.
- **Strategist:** Mica (reviews cuts and writes scripts; her notes are in the ledger as "strategist"). The user (Samir) outranks every other note.
- **Review artifact:** "WearOrtho Edit Review", https://claude.ai/artifact/SDqfxCRYqNgyitms2iK6ss (review_platform.md); decision task `trig_01SWo7ox1GRztpyCofVu1uQX`.
- **Dispatcher thread and editor tag:** "ComfortWear - Full Video Editor"; child editors are tagged `comfortwear-editor`; state in `ads/video/DISPATCHER_HANDOVER.md`.

## 8. Drive
- **Final delivery parent folder:** "ComfortWear - Full Video", id `1xLpFrc2HlXBFSF7LQpJmrpio-jtw8eCL`. It is the default of `drive_deliver.py` and `drive_folder.py`, so ComfortWear sets no variable.
- **Footage library:** the five roots in `ads/video/scripts/library_pull.py` → `ROOTS` (`assets`, `video`, `lib`, `misc`, `new`); creator folders "New Content 2025/2026" under `new`. Library keys in EDLs are paths under `ads/video/projects/sciatica_v1/assets/`.

## 9. End card
- **End card asset:** CW_Endcard_2 (the user's Holiday Sale end card): the last 9.93 s of COM514_H1_final.mp4, Drive id `1MBQgF6uCUn-DV2JLFn5eCj2TIz1M5s6E`. Every ComfortWear long-form ad ends on it, whole and untouched, until the user changes the offer (user on COM572, 2026-12-21; house_style.md → End card).
- **Spanish end card:** a Spanish card in the original's design with the current offer (spanish-ads Words, step 6).
- **Dramas:** no end card (user, 2026-12-19). The clash with "all ComfortWear ads" is an open question for the user (house_style.md → End card).

## 10. Presenters and voices
- **Presenter characters:** the account's on-camera podiatrist "Dr. Sarah Adams, DPM" (from COM408) and "Dr. Steven Gilbert" in Drive "New Content" (ledger 2026-11-29, COM369); "Dr. Rodriguez" in COM569. An actor may play ComfortWear's podiatrist when the brief asks (ledger 2026-12-21, COM527).
- **Rules for experts:** no doctor's name in a lower third, caption or VO unless the brief or the user names that person; use the credential ("Podiatrist", "DPM"); no invented credentials or counts (house_style.md → Offer, claims, compliance; CLAUDE.md). A real, named person's face is never our narrator (dr-video-editing Hard rules: that one is craft and holds for every brand).
- **Approved voices (ElevenLabs):** Sarah `EXAVITQu4vr4xnSDxMaL` = the approved "natural woman doctor" (user on COM458, 2026-11-28); Matilda `XrExE9yKIg1WjnnlVkGX` = warm nurse (pipeline.md step 2).
- **On-screen product wording:** "arch support insole", written without a hyphen (user on COM538 v1, Frame.io 2026-12-24: ""arch support insole" not "arch-support insole""); a script that hyphenates it is shown un-hyphenated in captions (`CAPTION_FIX` in the project EDL).
- **Pronunciations:** "Comfortwear" is one word, said the same way every time. Hoka is "HOH-kah" in every version; for eleven_v3 Spanish spell it "Hóhkas". Prices are written out in words for the voice (Mica on COM563, 2026-12-18; spanish-ads step 3). "podiatrist" was sung wrong once: check it (cartoon-ads Gate 7).
- **Spanish audience:** Latin America; the voice is Latin American, never Spain (user, 2026-12-09; spanish-ads step 3).

## 11. Competitor-logo rule
- Only Skechers logos are blurred, the logo only, never the shoe; every other brand stays sharp and readable (user, 2026-11-29, 2026-12-14, 2026-12-15, 2026-12-17). Method and checks: `.claude/skills/dr-video-editing/references/skechers_blur.md`. Spanish versions copy the original's look-alike spellings (H0ka, Skech*rs); English edits spell names correctly (spanish-ads; house_style.md → Captions).

## 12. Landing pages
- comfortorthowear.com. A line that names the sale may show the home page's sale hero, captured live that day with the countdown bar out of frame; the product page is for a line that names the price; and only where the reference shows a site or offer card at that beat (house_style.md → Offer, claims, compliance). Known leak: COM225 Spanish lands on the teachers page (performance_learnings.md).

## 13. Brand evidence (ComfortWear's numbers)
- **Winners study:** `ads/video/research/winners/WINNERS_STUDY_2026-12-21.md`. **High-soft-metrics study:** `ads/video/research/winners/HIGH_SOFT_METRICS_2026-12-21.md` (COM483_H2, COM494_H3, COM472_h1: hooks 45 %+, hold 30 %+).
- **Hook-rate table:** `.claude/skills/dr-video-editing/references/hook_learnings.md`. **Account numbers by week:** `performance_learnings.md`. **Winners and competitors watched:** `editing_library.md`. **Iteration plans:** `iteration_playbook.md`. **Playbook and breakdowns:** `ads/video/WEARORTHO_VIDEO_PLAYBOOK.md`, `ads/video/research/breakdowns/wearortho_W01-W26.md`, `ads/video/research/scene_pacing_top_ads.md`.
- **Numbers the skills quote from this account:** median shot 1.5–1.9 s ($20k+ winners 1.54 s, COM451 1.65 s); mini-VSL 1.4–1.7 s; the seven soft-metrics lines (first cut 2.0–2.8 s, hook ≤ 175 wpm, body ≤ 190 wpm, expert returns, brand after the teardown); real people beat AI-acted drama; three songs held and did not sell.
- **Cartoon and drama evidence:** cartoon-ads `references/winners.md`, `scene_recipes.md`, `user_review_2026-12-03_loom.md`; drama studies in `ads/video/research/drama/`.

## 14. Index: ComfortWear-only rules that stay in the skill files
Each is tagged "(ComfortWear)" where it stands. A new brand's editor reads the rule's craft and takes the fact from that brand's profile.
- dr-video-editing `SKILL.md`: pipeline step 7 (Skechers patch); step 10 (Drive "ComfortWear - Full Video"); Hard rules: Skechers logos, CW_Endcard_2, the 30-day guarantee, the pacing evidence; "Keep improving" (WearOrtho deep dive).
- `references/house_style.md`: Precedence 2 ("only Skechers blurred"); Section accents (60% OFF sticker); Story rules (Skechers lines of the rival gate, rival cut-outs); Aggressive DR (the claims to lead with); Offer, claims, compliance (30 days, current sitewide offer, doctor names, Skechers patch); End card (CW_Endcard_2).
- `references/skechers_blur.md`: the whole file.
- `references/board_workflow.md`: "Where things live" (board, briefs, Drive ids), the SQL's data source, the dispatcher thread name.
- `references/pipeline.md`: step 2 voices (Sarah, Matilda), step 3 Atria music project, step 4 `LOGO` seeds.
- `references/presenter_swap.md`: "45 days becomes 30 days", "only Skechers stays blurred".
- `references/stefanbrain_director.md`: the account state, the product id, the claims line of the start prompt.
- `references/performance_learnings.md`, `hook_learnings.md`, `editing_library.md`, `iteration_playbook.md`, `feedback_ledger.md`, `pixar_playbook.md`, `animation_kie.md`: ComfortWear account evidence and history throughout.
- `references/weekly_update.md`: the deep dive's name, time and Slack DM.
- spanish-ads `SKILL.md`: the Skechers lines; step 3 "Brand words and prices" (Comfortwear, Hoka); the weekly notes.
- cartoon-ads `SKILL.md`: Gate 2 shoe feature lines (toe box, grip, knit, arch insole); Gate 4 product photos path; Gate 5 mechanism; Gate 7 offer props (HSA/FSA, 30-day badge). `references/scene_recipes.md`, `winners.md`, `checks.md` line 16: footwear patterns and the same offer props.
- drama-ads `SKILL.md`: Rules: the 30-day guarantee in "payoff" and "Close", the persona wounds in "Clean by default", "For a shoe" in "The reason"; `references/beat_map.md`, `checks.md`: the 30-day line.


## Frame.io (review, since 2026-12-23)
Account "ComfortWear's Account" `6cd89e4f-45fd-45b8-b3bd-91ba6b4ab626`, workspace "ComfortWear's Workspace" `45e3e9c8-69ca-4436-a52c-3850949ff99e`; one project per card, `<CODE>_Claude_<short concept>`. Steps: .claude/skills/dr-video-editing/references/frameio.md.
