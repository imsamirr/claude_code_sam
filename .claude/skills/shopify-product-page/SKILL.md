---
name: shopify-product-page
description: Build a high-converting Shopify product page (the home page and product page are the same page) on the connected store, starting from the Retra-Shots or SolaSculpt reference theme. Covers intake, competitor and design references, StefanBrain copy, product and gift products, a custom theme (buy box, swipeable mobile gallery, bundle picker with per-item colours, savings and gift rows, sticky Add to Cart bar, reviews, FAQ, announcement bar, dark panels, video sections), Kie.ai images and videos (product shots, competitor-style main image, AI presenter video with captions), a Retro-pia-style cart drawer (compare-at prices, rewards bar with free gifts, upsell carousel), tiered Buy X Get Y automatic discounts, safe publishing to the live theme, and testing (every colour combination priced, live picker click-through, mobile). Use for "build a product page", "new landing page on Shopify", "make a page like Retra for <product>", "copy <competitor>'s structure", "make their video with a different presenter", "add a bundle picker", "set up the cart drawer with free gifts", or changes to a page built this way.
---

# Shopify product page

The reference build is **Retra-Shots** on reclaimnutra.com. Everything it does is in `landing-pages/retra/`:
the theme in `shopify-theme/`, the history and decisions in `HANDOFF.md`, and the copy in `copy/`.
Copy that build for a new product and change what the brief changes. Don't rebuild from scratch.

Second reference: **SolaSculpt** (`landing-pages/solasculpt/`, unpublished theme built on a Dawn duplicate).
It adds:
- a single-variant product;
- per-tier gift lists with several items per tier (`handle|text` lines) and multi-item cart rewards;
- video in the gallery, feature panels and how-to steps;
- a presenter video with sound;
- a before/after drag slider;
- dark panels.

Start from SolaSculpt when the product has no colour variants or the page leans on video. Its `HANDOFF.md`
records 6 rounds of owner feedback.

Read before starting:
- `references/theme-anatomy.md`: what each theme file does and how the cart, rewards, bundles and discounts connect.
- `references/shopify-gotchas.md`: publishing rules, discount stacking, API limits, bot protection, silent upload
  failures. Every item cost time once.
- `references/media-and-video.md`: Kie.ai images and Veo videos, the competitor-style main image, the presenter video
  pipeline, video uploads.
- `CLAUDE.md`: **StefanBrain writes every word of copy**; claims rules per brand.

Work folder for the new page: `landing-pages/<slug>/` with `HANDOFF.md`, `copy/`, `images/`, `shopify-theme/`,
`screenshots/`. Commit and push as you go; the container is temporary.

## 1. Intake

Ask in one go (AskUserQuestion, or one message), only for what isn't already known:
1. **Store:** confirm with `get-shop-info`. If the store is wrong, the user reconnects; never guess.
2. **Product:** name, variants (e.g. colours) and their photos, facts and specs, what's in the box.
3. **Price:** price and compare-at price.
4. **Proof:** real rating and review count (with source), and real reviews if any. **Never invent reviews or numbers.**
   If the user wants the review area to look full, use empty placeholder cards they fill in later. Don't label them
   "Sample", and don't present invented text as real.
5. **Offer:**
   - Bundle tiers (e.g. Buy 1 / Buy 2 Get 1 / Buy 3 Get 2) and which one is selected by default.
   - Badges (MOST POPULAR, BEST VALUE).
   - Free gifts per tier with their prices, and cart reward thresholds (spend $X → gift).
   - Announcement bar text.
6. **References:** sites to copy for content and structure, and for design (e.g. "Klik's content on Retro-pia's design").
7. **Brand:** name, logo and favicon, colours and fonts (or "match <site>").
8. **Copy source:** StefanBrain project. Comfort Wear and DentalPULSE have their own (see CLAUDE.md). For a new brand, ask
   which project to use, or run it without a project and record the chat id in HANDOFF.md.
9. **Theme:** new unpublished theme, or straight onto the live one. Should home and product page both be this page?
   Can you publish without asking each time?

If the user is going offline ("approve everything"), proceed on sensible defaults and list every assumption in the report.

**Decline, and offer an honest version instead.** Requests seen so far:
- invented lab or study results (an SGS-style table);
- a "doctor" or "specialist" presenter or invented credentials;
- press logos or customer counts we can't back up;
- "The Original" when we are not;
- more drastic fake before/afters.

The honest versions: a hidden, empty lab section to fill with real documents; an AI presenter labelled as the brand team
with an AI disclosure; placeholders marked for replacement. Also flag:
- trademark-close names (StefanBrain gives a risk view);
- high-risk wording such as "clinical-grade";
- warranties and compare-at prices that must be real.

## 2. Research the references

Use the `web-fetch` agent on each reference URL. Capture:
- the section order;
- the content slots (gallery image types, badges, accordions, comparison rows, FAQ list);
- design tokens (colours, fonts, button style, section spacing);
- the offer mechanics (bundle cards, gift rows, drawer layout).

Screenshot both sites with Playwright, mobile and desktop. Write the brief into `HANDOFF.md`. Never copy competitors'
wording: the structure can match, the words can't.

**"Follow <site>'s structure" means all of these.** Owners judge the result side by side, so match each one; a 50/50
blend of brands reads as "not organized":
- **Section order:** list it from the full-page screenshot, one line per section, on desktop and mobile.
- **Emphasis:** which text is bold. The reference here used bold uppercase headings with the second line in the
  accent colour, a bold title and bold price, bold row titles, and regular-weight bullets.
- **Panel colours:** which sections are dark, and how dark.
- **Media type per section:** photo, looping video, or a video with sound.
- **Static or sticky:** whether the gallery stays put or sticks.

To view a tall full-page capture, resize it to about 300 px wide and tile it into columns.

When a reference changes mid-project, turn our extra sections off (`"disabled": true` in the template) instead of
deleting them; owners often want one back.

When the owner names a design reference for colours, fonts and CTAs (e.g. Solawave), take the tokens from its
computed styles. Respect explicit "no" colours ("no dark red backgrounds" → dark charcoal panels with a coral accent).

## 3. Copy (StefanBrain)

Send `ask_stefanbrain`:
- the facts (product, specs, offer, prices, persona);
- the reference structure as a list of slots with character limits, per section;
- where the copy runs (Shopify product page, mobile first).

Don't dictate tone or sample lines. Save each answer to `copy/NN-stefanbrain-<what>.md`. Send failing lines back in the same
chat with the reason (a near-copy of a competitor, a claim the brand can't make, too long for the slot).
Small UI labels also go through StefanBrain: badges, "Save", gift lines, cart texts.
If StefanBrain is unreachable, follow CLAUDE.md's stopgap rule and say which lines are yours.

- **Polling:** long turns return a `run_id`. Poll `get_job_status`/`get_job_result` with family `mcp_ask` and the
  **same `session` label**. Download artifacts from their grant URL straight into `copy/`.
- **One chat:** keep the whole page in one chat (one `session` label) so each round builds on the last. Put several
  asks in one message: a video script, image copy and new sections together.
- **Owner wording:** when the owner dictates a heading (e.g. "Four Clinical-Grade Technologies in One Device"), use it,
  and pass on StefanBrain's risk note and safer alternative.

## 4. Images

- **Product and variant photos:** the user's first. Generate only what's missing.
- **Lifestyle, gallery and FAQ photos:** `landing-pages/retra/tools/kie.py jobs.json OUTDIR` (Kie.ai, key in env `KIE_AI`).
  Aim for candid, disposable-film looking shots of ordinary people, not glossy posed "AI" images.
  - No real brands, landmarks' trademarks, or theme-park look-alikes.
  - Use a different photo for every slot.
  - On "Internal Error", rerun; it skips finished images.
- **Upload:** `fileCreate` from raw.githubusercontent URLs pinned to the commit SHA, named `<slug>-*.jpg`.
  Sections use `shopify://shop_images/<slug>-*.jpg`.
- **Favicon:** render the brand mark to a PNG, upload it, and set it in the layout.
- **Main image, videos, presenter video, video uploads, "sensitive" refusals:** follow `references/media-and-video.md`.
  The main gallery image is an AI product shot on a flat background with HTML text over it. No blur, rays or haze.

## 5. Products

- **Main product:** `productSet` with options, variants (SKUs `<SLUG>-<VARIANT>`), media (variant photo first), price and
  compare-at, and `templateSuffix` = slug. Publish it to the Online Store channel only.
- **Gift products for rewards:**
  - Hidden "Free Gift: <name>" products at $0 with a compare-at price, handle `<slug>-gift-<thing>`, published.
  - They stay out of search and collections.
  - Also create the real paid versions if they're sold or shown as upsells.
- Real variant ids go into the theme settings and test configs.
- **Gifts with no shipping** (e.g. an extended warranty): set `requiresShipping: false` on the variant.
- **Single-variant products:** the bundle add needs a fallback that adds N of the one variant. SolaSculpt's
  `solasculpt.js` has it.

## 6. Theme

1. **Copy the reference.** Copy `landing-pages/retra/shopify-theme/` to `landing-pages/<slug>/shopify-theme/`, then rename the
   `retra` prefix everywhere (`references/theme-anatomy.md` → Renaming). Change design tokens at the top of the CSS.
   Add or drop sections the brief changes.
2. **Fill the copy.** Put StefanBrain's copy in as setting defaults. Generate the templates with a `tools/build_templates.py`
   adapted from the reference. Run it only before the owner starts editing in the theme editor.
3. **Create the theme.** Make a new **unpublished** theme: `themeDuplicate` the store's current theme, or a Dawn copy.
   Add the files with `themeFilesUpsert` (URLs pinned to the pushed commit SHA). Delete the template's default
   `templates/index.liquid` if it shadows `index.json`.
   - **Uploads fail silently.** After every upsert, check each file's `updatedAt`/`size` (see the gotchas).
4. **Preview.** Check `https://<store>/?preview_theme_id=<id>` with Playwright, desktop and iPhone 13, before anything
   goes live.
5. **Go live.** Publish only with the user's yes. After that, every change goes `theme_bash` → `theme_commit` →
   `theme_publish`, applied by the same patch script to the repo copy and the live sandbox. Never overwrite templates or
   `settings_data.json` the owner edits.

Requirements the reference already meets; keep them:
- **Mobile first:**
  - Gallery thumbnails in one swipeable row, and swiping the main photo changes it.
  - Swatches in one row.
  - No sideways page scroll; check that `scrollWidth - innerWidth` is 0.
- **Sticky Add to Cart bar** appears once the main button scrolls away; its button scrolls back to the bundle picker (`#<slug>-cta`).
- **CTAs** are solid and dark enough to look clickable (no washed-out gradients).
- **Announcement bar:** the offer, centred; no countdown unless asked.
- **Reviews:** real only (see Intake).
- **Videos:**
  - Looping silent clips: `autoplay muted loop playsinline`.
  - Videos with sound: controls, a play overlay, no autoplay.
  - Captions under CGI or simulated visuals ("CGI illustration: simulated …").

## 7. Offer: bundle picker, discounts, cart drawer

- **Discounts (Admin GraphQL):**
  - One automatic BXGY per tier (`discountAutomaticBxgyCreate`): customer buys N, gets M at 100%, items = the product.
  - Tiers: `combinesWith {productDiscounts: false, orderDiscounts: true, shippingDiscounts: true}` on every tier, so
    Shopify picks the best one per cart.
  - Check with `draftOrderCalculate` for each tier and for the in-between quantities.
- **Bundle picker** (buy box section settings):
  - Option titles and badges; the default option.
  - The savings label: savings = compare-at × cameras − total.
  - Gift rows: product handles and lines.
  - Per-camera colour selects (they follow the main swatch).
  - Tier quantities live in the `case` loop in the section.
- **Cart drawer** (drawer section settings):
  - Reward thresholds and gift handles; one-line message with `[amount]` and `<strong>` for bold.
  - FREE GIFT tag; upsell products and the default upsell colour; SAVE pill.
  - Multi-item rewards: one reward can add several gift variants with quantities (`items: [{variant, qty}]`), e.g. tier 2
    → 2 gels + warranty, tier 3 → 3 gels + travel bag + warranty.
  - Tier totals and thresholds must agree with what the user wants each tier to unlock. Say when a tier lands just under
    a threshold (Retra: $198 vs a $200 bag threshold).
- **Upsells:** use the same real product the page sells (not a copy made for the drawer), default colour as asked.

## 8. Test before reporting

1. **Every colour combination priced:**
   - Write a config with all variant gids and each tier's camera count and expected subtotal.
   - Run `python3 .claude/skills/shopify-product-page/scripts/combo_batches.py config.json OUTDIR`.
   - Send each `OUTDIR/b<k>.graphql` with `graphql_mutation` (variables from `b<k>.vars.json`).
   - Every `subtotalPriceSet` amount must match `expected.json`.
   - Retra had 553 combinations in 6–8 calls.
2. **Live picker:**
   - Start with `node .claude/skills/shopify-product-page/scripts/store_ok.js https://<store>` (must exit 0).
   - Then run `node .claude/skills/shopify-product-page/scripts/picker_test.js test.json smoke`, then `full`.
   - `full` puts every colour in every slot for every tier, checking colours, totals and gifts.
   - Run it in the background; it's paced for the store's bot protection.
   - On a 429, wait; don't speed up, and never change the user agent.
   - Rerun any failure alone on a fresh page before calling it a bug.
3. **Screenshots** (`deviceScaleFactor: 2`):
   - The picker on mobile and desktop, and the drawer after each tier.
   - The sticky bar, and the first screen on mobile.
   - Look at every screenshot. Delete failed-run screenshots instead of committing them.
   - Remove the Shopify preview bar iframe before clicking anything near the bottom of the screen.
4. **Media:**
   - Every video in the gallery, panels and steps plays.
   - A video with sound: after clicking play, `currentTime` > 0 and `muted` is false.
   - Sliders drag.
   - No sideways overflow on desktop or iPhone 13.

## 9. Hand off

- Add a dated section to `HANDOFF.md` per feedback round (what the owner asked, what changed, what was declined and why):
  - theme id and name, product and gift handles, discount ids;
  - what's live, what the owner can edit where (theme editor paths), known gaps, test results.
- Commit and push to the session's branch.
- Send the user the key screenshots (SendUserFile). Report:
  - what's live (with the URL);
  - what was tested and how;
  - the assumptions made;
  - any copy that isn't StefanBrain's;
  - anything the user must still do (e.g. publish a duplicated theme in admin, swap in real reviews, replace placeholder
    before/afters, listen to the AI voice);
  - small AI flaws you noticed (garbled print on packaging).
- Leave large raw generations (Veo clips, raw PNGs) out of git via `.gitignore`. Commit the final assets the theme uses,
  and say that the raw files only live in the session.
