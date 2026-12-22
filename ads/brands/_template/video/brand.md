# <Brand name>: video brand profile

Copy this file to `ads/brands/<brand>/video/brand.md` and fill every field. It holds everything that is true only
for this brand; the four video skills (`.claude/skills/dr-video-editing`, `spanish-ads`, `cartoon-ads`,
`drama-ads`) hold the craft and read this file first on every task.

How to fill it: `.claude/skills/dr-video-editing/references/brand_onboarding.md`.
- A field nobody has answered yet is written `ASK USER`. An editor who needs an `ASK USER` field stops and asks
  the dispatcher; a ComfortWear value (or any other brand's) is never used in its place.
- A field that does not apply is written `none`, with who said so and when.
- Every fact has a source: a user quote with its date, a repo file, or a tool pull with its date. Never invent a
  claim, an offer, a price or a product fact.
- Write no ad copy here. StefanBrain writes every word (repo `CLAUDE.md`).

## 1. Brand and product
- **Brand name, as written and as said:** the spelling on screen, other spellings in use, the ad account's name.
- **Task code prefix:** the letters that start this brand's board task codes (ComfortWear: `COM`); it names the project folder `ads/video/projects/<code>/` and the review rows.
- **Slug:** the folder name under `ads/brands/`.
- **Products in scope:** only the products the user wants advertised; everything else stays out of the ads.
- **Who uses it on screen:** who may be shown using or wearing the product (e.g. women only).
- **Product facts the ads must get right:** the physical description (what every generated or sourced shot must match), the mechanism in one line, sizes, cycle times, materials. Point to `brand.json` → `prompt_rules` if statics already hold it.
- **Variants / colourways:** each with its reference file in `ads/brands/<brand>/reference/` and the team's name for it.
- **Product reference photos:** where the clean multi-angle photos live (repo path, Drive folder).
- **Unconfirmed product facts (do not state):** things people assume that nobody has confirmed.

## 2. Claims
- **Approved:** the exact claims the user has approved, each with the date.
- **Never:** claims that are forbidden for this brand.
- **Unconfirmed (do not state):** asked but not answered.
- **Source of truth:** which file wins when two lists differ (repo `CLAUDE.md` when it has a claims section for the brand).

## 3. Offer and guarantee
- **Current offer:** the wording as the user gave it, with the date; end date or "no end date".
- **Guarantee:** length and exact wording; stale values that must never appear.
- **Price:** current price and the compare-at price, if they may be shown.
- **Offer rules:** one offer per ad (craft rule); seasonal words allowed or banned; anything a brief may override.

## 4. Personas and research
- **Personas:** the list, with the data each comes from. Every piece of copy names its persona.
- **Research files:** paths in the repo and what each holds; which StefanBrain product holds the same files.
- **Wounds and angles that are in bounds:** what the persona research supports for story formats.

## 5. Copy: StefanBrain
- **Project id and name:** the brand's StefanBrain project (`proj_...`). Scripts: `SB_PROJECT=<id>` for `ads/video/scripts/sb.py`.
- **Director product id:** the product record in StefanBrain's Video Director, if one exists.

## 6. Ad account and competitors
- **Atria ad account:** name and id (the account whose top spenders set this brand's bar).
- **Competitor advertisers to watch:** names with Atria advertiser ids.
- **Rivals the ads may name or show:** which rival brands or old methods may be named, and how they are shown.
- **Weekly deep dive:** where the account report lands (Slack channel, title, day), or `none`.

## 7. Board, strategist, review
- **Notion board:** name, data source (`collection://...`), view link, the stage names if they differ, the V-Editor value that marks our tasks. `none` = no board yet: tasks come from the user or the dispatcher.
- **Briefs collection:** where the brief pages live.
- **Strategist:** who writes briefs and reviews cuts besides the user.
- **Review artifact:** the review platform link (shared with the other brands or its own).
- **Dispatcher thread and editor tag:** the thread scheduled tasks fire into; the tag on child editors (`<slug>-editor`).

## 8. Drive
- **Final delivery parent folder:** name and id (`BRAND_FULL_VIDEO_FOLDER=<id>` for `drive_deliver.py` / `drive_folder.py`).
- **Footage library:** the owned footage folders and how to search them; creator folders.

## 9. End card
- **End card asset:** the file, where it lives, its length, which formats end on it, and who handed it over. `none` = build the last shot from the reference's close until the user hands one over.
- **Spanish end card:** same, for Spanish versions.

## 10. Presenters and voices
- **Presenter characters:** named on-camera characters the user has approved (e.g. a doctor character), where their footage or keyframes live.
- **Rules for experts:** real names allowed or not, credentials that may be shown, invented counts.
- **Approved voices:** voice ids and what each is approved for.
- **Pronunciations:** brand, product and rival names as they must be said (English and Spanish), and any word a tool has got wrong.
- **Spanish audience:** where the Spanish-speaking viewers are (sets the accent), or `none` if the brand has no Spanish ads.

## 11. Competitor-logo rule
- What is blurred, what stays sharp, with the user's words. Empty until the user gives one: then no logo is blurred and no rival product is shown branded without asking.

## 12. Landing pages
- The pages ads send traffic to, and which page a site capture may show for which line.

## 13. Brand evidence (this brand's numbers)
- **Winners study:** path and date. **High-soft-metrics study:** path and date.
- **Hook-rate table, pacing numbers, top spenders by style:** where they live.
- Until this brand has winners of its own, the craft numbers in the skills (measured on ComfortWear) are the starting point; say so in each delivery.

## 14. Index: rules in the skill files that belong to this brand only
- One line per rule that stays in a skill file tagged with this brand's name: file, section, what it says.
