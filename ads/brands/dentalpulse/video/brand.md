# DentalPULSE: video brand profile

Written 2026-12-22 from what the repo and `CLAUDE.md` say and nothing else. Most of it comes from the statics
config `ads/brands/dentalpulse/brand.json`, whose claims and offer the user approved for static ads (dated
"Oct 11" there). Nobody has yet confirmed them for video, and no video has been made for this brand. Every
unknown is marked **ASK USER**: an editor who needs one stops and asks the dispatcher, and never uses a
ComfortWear value in its place. Field explanations: `ads/brands/_template/video/brand.md`.

**Status: not onboarded for video.** Run `.claude/skills/dr-video-editing/references/brand_onboarding.md` before
the first task. The open list is at the bottom of this file.

## 1. Brand and product
- **Brand name, as written and as said:** "DentalPULSE" ("Dental" regular + "PULSE" bold on the device; `brand.json` → `prompt_rules`); site dentalpulsepro.com; Atria account name "Dentalpulse". How it is said aloud: ASK USER.
- **Task code prefix:** ASK USER.
- **Slug:** `dentalpulse`.
- **Products in scope:** the DentalPULSE Pod (ultrasonic cleaner for aligners, retainers, dentures, night guards) and the DentalPULSE Travel Pod. Never Pod Max or cleaning tablets as DentalPULSE products; tablets appear only inside the Ultimate Cleaning Bundle (`brand.json` → `product`).
- **Who uses it on screen:** adults who wear a removable oral appliance, parents of teens with retainers, adult children buying for a parent with dentures; men and women (`brand.json` → `audience`).
- **Product facts the ads must get right:** the device description in `brand.json` → `prompt_rules[0]` (matte-white ribbed dome, hinged lid, stainless basin; the Travel Pod is a small round white clamshell; no invented buttons, screens or colours). Appliances look anatomically correct (`prompt_rules[1]`). The cleaning cycle is always 5 minutes (05:00), never 3 (`prompt_rules[4]`).
- **Variants:** `brand.json` → `colorways`: `pod`, `pod_open`, `travel_pod`, `denture_gift_bundle`, `ultimate_bundle`, files in `ads/brands/dentalpulse/reference/`.
- **Product reference photos:** `ads/brands/dentalpulse/reference/` (five stills). Multi-angle photos and product video for motion work: ASK USER.
- **Unconfirmed product facts (do not state):** anything not in `brand.json`.

## 2. Claims (from `brand.json`, approved by the user for statics; confirm for video: ASK USER)
- **Source of truth:** `ads/brands/dentalpulse/brand.json` → `approved_claims`, `claims_to_avoid`, `claims_note`. Repo `CLAUDE.md` has no DentalPULSE claims section.
- **Approved there:** eliminates 99.9% of bacteria in one 5-minute cycle; clinical-grade cleaning at home; 42,000 Hz ultrasonic cleaning; "6 of 7 pods leave live bacteria" (90-day side-by-side lab test of 7 leading ultrasonic cleaners; DentalPULSE was #1); five stars and "Rated 4.8/5" with no review counts; tap water only, no tablets, chemicals or subscriptions; one 5-minute cycle; dentist-recommended without names or counts, and a dentist character framed as a recommendation; the "Clinicians' Choice" badge; the 120-day money-back guarantee; the 40% OFF sale at $99.95; the two bundle prices in section 3.
- **Never (there):** shipping speed or free shipping/returns beyond the 120-day guarantee; invented counts (customers, units, reviews, dentists), press logos, other awards; a strike-through price other than the store's compare-at prices; naming or showing logos of competitor ultrasonic pods; medical treatment claims (cures infections, prevents disease).
- **Unconfirmed (do not state):** shipping speed, free shipping, customer or units-sold counts, dentist counts, review counts, press logos (`claims_note`).
- **Substantiation a video may show** (the lab test document, the Clinicians' Choice source): ASK USER.

## 3. Offer and guarantee (from `brand.json`; is it still current: ASK USER)
- **Offer recorded there:** 40% OFF sale, current price $99.95, no invented strike-through price (`brand.json` → `program.offer`, `approved_claims`). End date and seasonal wording: ASK USER.
- **Guarantee:** 120-day money-back guarantee ("120-Day Money-Back Guarantee", "Try it risk-free for 120 days").
- **Bundles (`brand.json` → `offers`):** Pod Denture Bundle $99.95 (compare-at $180, save $80; Pod, free travel bag, free portable case, free 1-year warranty); Ultimate Cleaning Bundle $169.95 (compare-at $300, save $130; Pod, Travel Pod, 30 retainer-cleaner tablets). Their pages are in section 12.

## 4. Personas and research
- **Personas:** `brand.json` → `personas`: denture wearer 60+ (about 55 % of the survey; every current static winner targets dentures), denture caregiver, night-guard grinder, retainer wearer or parent of a teen, clear-aligner wearer, switcher who tried a cheap pod (read the file for the full entries and any others). Statics treat denture wearer and switcher as the winning personas (`program.winning_personas`).
- **Research files:** on this branch `ads/brands/dentalpulse/research/analysis.md`, `research/data/` (Atria CSVs of static winners, losers, competitors) and `research/sheets/`. On the routine branches, per `CLAUDE.md`: feedback deep dive, customer voice, Notion brief, scripts library, competitors. StefanBrain's DentalPULSE product holds the same files. All of it is static-ad research: there is no video research yet (section 13).
- **The enemy (`brand.json` → `old_methods`, user rule):** the old routine, named directly: toothbrush and toothpaste, Polident or Efferdent tablets, vinegar, bleach, soap, peroxide, a water rinse, the denture cup.
- **Wounds and angles in bounds for story formats:** ASK USER (after the first-week study).

## 5. Copy: StefanBrain
- **Project:** `proj_9ba354c8bfc94079b53e4c1347b0bd1e` ("Dentalpulsepro Launch") (repo `CLAUDE.md`). Scripts: `SB_PROJECT=proj_9ba354c8bfc94079b53e4c1347b0bd1e python ads/video/scripts/sb.py ...`.
- **Director product id:** not recorded. Pull without asking: `director_assets_read` / `manage_products` in that project.

## 6. Ad account and competitors
- **Atria ad account:** name "Dentalpulse" (`brand.json` → `atria_account`). Id: pull without asking (`analytics_ad_account_list`) and write it here.
- **Competitor advertisers (`brand.json` → `competitor_brands`):** Zima Dental, Sonic Dental, oPro, GuruNanda, Novapod, MyNovaPod, Retainer Brite, Polident, Efferdent, Hismile, Snow, Boka, Smile Brilliant, Byte, Invisalign, Smyle, LIVFRESH, usmile, Cocofloss, Fixodent. Atria advertiser ids: pull without asking (`inspo_advertiser_search`).
- **Rivals the ads may name or show:** Polident and Efferdent may be named and shown as real-looking boxes and tablets, as the old method, never implying they endorse us. Competitor ultrasonic pods (Zima, Sonic Dental, GuruNanda, oPro, Novapod) are shown unbranded and not named (`old_methods`, `claims_to_avoid`). Whether the same holds for video: ASK USER.
- **Weekly deep dive:** none on record for this account. ASK USER whether one should run.

## 7. Board, strategist, review
- **Notion board:** ASK USER (no DentalPULSE video board is recorded; until there is one, tasks come from the user or the dispatcher and the nightly board check skips this brand).
- **Briefs collection:** ASK USER.
- **Strategist:** ASK USER.
- **Review artifact:** ASK USER: reuse the shared review platform (https://claude.ai/artifact/SDqfxCRYqNgyitms2iK6ss, titled "WearOrtho Edit Review") or a separate page.
- **Dispatcher thread and editor tag:** ASK USER for the thread; the tag would be `dentalpulse-editor`.

## 8. Drive
- **Final delivery parent folder (video):** ASK USER. The only folder on record is the statics folder, id `1czcREwJ7CCml8-ZrrezzypAD9GLnwcxV` (`brand.json` → `drive_folder_id`); it is not a video delivery folder.
- **Footage library:** ASK USER (owned product footage, creator content, UGC).

## 9. End card
- **End card asset:** ASK USER.
- **Spanish end card:** none on record (`brand.json` → `language_rules` is empty and the statics program makes 0 Spanish ads). ASK USER whether Spanish video is wanted.

## 10. Presenters and voices
- **Presenter characters:** ASK USER. On record for statics only: a dentist character or quote framed as a recommendation, with no invented names or counts.
- **Rules for experts:** no invented dentist names or counts (`approved_claims`). Whether a real, named dentist may appear: ASK USER.
- **Approved voices:** ASK USER (none on record).
- **Pronunciations:** ASK USER ("DentalPULSE" aloud; rival names). On record: always "5 minutes".
- **Spanish audience:** none on record.

## 11. Competitor-logo rule
- From statics (`claims_to_avoid`, `old_methods`): competitor ultrasonic pods are shown unbranded, with no name and no logo; Polident and Efferdent may appear as real-looking products. Whether rival pods in real footage are blurred, cropped or avoided in video: ASK USER. No ComfortWear logo rule applies here.

## 12. Landing pages
- dentalpulsepro.com. Bundle pages (`brand.json` → `offers`): https://dentalpulsepro.com/products/dentalpulse-pod-denture-bundle-gifts and https://dentalpulsepro.com/products/ultimate-cleaning-bundle. Static comparison and listicle ads send traffic to an advertorial (`program.roas_note`, "LP_LISTICLE"). Which page video ads land on: ASK USER.

## 13. Brand evidence (DentalPULSE's numbers)
- **Winners study / high-soft-metrics study:** none yet. Run the first-week study in brand_onboarding.md and write the paths here.
- **Hook-rate table, pacing numbers, top spenders by style:** none yet. Until this account has video winners, editors start from the craft numbers in the skills (measured on ComfortWear) and say so in the delivery.

## 14. Index: DentalPULSE-only rules in the skill files
- None yet.

## Open list for the user (every ASK USER above)
1. Task code prefix for DentalPULSE video tasks.
2. How "DentalPULSE" is said aloud, and any other pronunciations.
3. Multi-angle product photos and product video of the Pod and Travel Pod.
4. Claims: are the statics claims in `brand.json` approved for video as they stand? What substantiation may be shown (lab test, Clinicians' Choice)?
5. Offer: is "40% OFF, $99.95, 120-day guarantee" still current? End date and seasonal wording?
6. Story wounds and angles that are in bounds.
7. Do the statics rules for rivals hold in video (Polident/Efferdent named and shown; rival pods unbranded)? What to do with a rival pod's logo in real footage?
8. Is there a weekly account deep dive for DentalPULSE, or should one run?
9. Notion board and briefs collection for video tasks; the strategist.
10. Review platform: the shared page or its own; the dispatcher thread.
11. Drive: the video delivery parent folder; the footage library (owned footage, creators, UGC).
12. End card asset; whether Spanish video is wanted.
13. Presenter: an approved dentist character or creator; may a real, named dentist appear?
14. Approved voices.
15. The landing page video ads send traffic to.
