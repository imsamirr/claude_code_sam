---
name: bamboo-sateen
description: Everything already known about bamboo sateen bed sheets and the Bamboo Sheets Co. product page on the NaturalAway store - market research, competitors (Cozy Earth, Ecoy, Cosy House, Quince, Bedsure, Cariloha), customer sentiment, cooling claims, FTC "viscose made from bamboo" labeling rules, the StefanBrain project and chats, the draft Shopify theme and product, and the gallery image pipeline. Use for any bamboo sheets / bamboo sateen / cooling sheets / Bamboo Sheets Co. / NaturalAway bedding task - ads, copy, product page edits, images, research, competitor checks - before searching or asking the user again.
---

# Bamboo sateen sheets: what we already know

Read this first, then open only the files the task needs. Everything here was built in December 2026 on branch
`claude/upbeat-dirac-2p959l` (merge it to the default branch so new threads see these files).

## 1. Research (start here for any copy, ad or positioning question)

| File | What's in it |
|---|---|
| `reports/Bamboo sateen sheets deep dive.md` | The full report: fiber, weave, sentiment, cooling evidence, legal, competitors, openings. |
| `research_notes/Bamboo sateen sheets deep dive/customer_sentiment.md` | What buyers love (softness, cool feel, drape) and hate (pilling at 6 wks-6 mo, wrinkles, slippery, fitted slips). |
| `.../features_benefits_science.md` | Viscose vs lyocell, sateen vs percale/twill, GSM vs thread count, cooling science (no significant thermal difference vs similar cotton in the best study). |
| `.../competitors.md` | Premium DTC, Amazon best-sellers, price tiers, guarantees, offers. |
| `.../market_regulation_sustainability.md` | FTC bamboo rule, >$8M penalties since 2013, class actions, certifications (OEKO-TEX, FSC, why GOTS can't certify bamboo viscose). |
| `.../atria_live_ads_2026-12-20.md` | Live Meta ads in the category (via Atria; TrendTrack isn't connected). |
| `research_notes/Cooling sheet materials/cooling_materials.md` | Other cooling sheet materials (lyocell/Tencel, linen, percale, eucalyptus) and quality cues. |
| `research_notes/Cosy House Collection/` | `brand_reviews_offer.md` (product, reviews, complaints, lawsuit, funnel), `winning_ads.md`. |

Headline findings: softness sells; pilling breaks trust; cooling is a *feel* (cool to the touch, drier), not a
temperature drop; humid-climate hot sleepers are the most disappointed; nearly all "bamboo" sheets are viscose.

## 2. Claims rules (Bamboo Sheets Co.)

- **FTC:** where copy says what the fabric is made of, it must say "viscose made from bamboo" (or "rayon made from
  bamboo"). Never "100% bamboo", "pure bamboo", "natural fibre", or "made from bamboo" alone. The owner wants
  "viscose" kept out of marketing slots where possible (use "plant-based fibers" / "silky plant-derived fiber"), so
  the legal name lives in the "What Bamboo Sateen Is" accordion and row 2 of the feature-list section.
- **Never:** breathable, antimicrobial, hypoallergenic, eco/sustainable, cure/medical, temperature-regulating
  promises, Q-max or any lab/temperature number (we have no tests). "Test" wording stays general.
- **Facts:** 100% viscose made from bamboo, 400TC sateen, pre-washed. Sizes Twin, Twin XL, Full, Queen, King (no
  Split King). Twin and Twin XL get 1 pillowcase, others 2. Fitted walls 17.7" (15.7" Twin/Twin XL).
  100-night full-refund guarantee.
- **Not confirmed (don't state):** corner straps, extra-thick elastic, GSM, OEKO-TEX.
- **Owner's line, still unconfirmed:** "Less than 1% of customers claim our Money Back Guarantee" (under Add to
  Cart). Confirm it's real before the theme is published.
- Never invent reviews or numbers. Never copy competitor wording: structure can match, words can't.

## 3. Copy: StefanBrain writes every word (CLAUDE.md)

- Project: `proj_9356bd72a57446dda09079868c2a3cda` (Bamboo). Copy chat: `chat_ca7188c8739748ee9588fbafe94bad74`
  (keep follow-ups there). Image session label: `pdp-image-bases`.
- Use the claude.ai connector tools `mcp__StefanBrain__*` (`ask_stefanbrain`, `create_images`, `get_job_result`).
  The repo's lowercase `stefanbrain` MCP fails on the proxy.
- Personas used: **The Overheated Waker** (US 30-55, sleeps hot, wakes clammy); The Pet-Sharing Overheated Waker
  (pet image).
- Brief with facts, slots and character limits, the user's words and claims rules; no tone, framework or sample lines.
- Saved answers (verbatim): `landing-pages/bamboo/copy/01-stefanbrain-pdp-images-fabric.md`,
  `02-stefanbrain-round6.md`, `03-stefanbrain-round7.md`, `04-stefanbrain-round8.md`; on-image text in `copy/callouts.json`.

## 4. Shopify (store NaturalAway)

- Draft theme **"Bamboo Sheets Co. (draft)"** `gid://shopify/OnlineStoreTheme/189924475098`. Never touch the live
  theme 189564485850. Never publish without the user's explicit yes.
- Template `templates/product.bamboo.json`, order: buybox, features (Miracle-style icon rows + photo), sleep (looping
  cooling video + text, `bamboo-video-split`), materials (Woven, navy model),
  how (3 cooling cards with looping videos + tags), compare, expert (dermatologist quote card, `bamboo-expert`, hidden
  until a quote is set), reviews, faq, sizes. Videos via `snippets/bamboo-loop-video.liquid`. Sections `sections/bamboo-*.liquid`, CSS `assets/bamboo.css`.
  `bamboo-features`: heading, image, flip + row blocks (icon, title, text). `bamboo-split` settings: image, flip,
  bleed (full-width Fleece layout), eyebrow, heading, text, button_label/url.
- Product `gid://shopify/Product/15482247217370` (`the-bamboo-sheet-set`, draft). Preview path:
  `/products/naturalaway-dust-mite-catcher?view=bamboo` (gallery shows the placeholder product's photos there).
- Media per colour (25 solids): 1 main, 2 close-up, 3 What's Included, 4 fitted, 5 pillowcase, 6 pet, then supplier
  photos. Alt text starts "<Colour> — ..." and the gallery filters by that prefix. Replace images in place with
  `fileUpdate` (same id) from raw.githubusercontent URLs pinned to a commit.
- `theme_bash` has no python/perl/node (sed, awk, jq only); write jq output to /tmp/t.json then `cat` it back.
  It is rate-limited: batch reads and edits into one script.
- Full history and decisions: `landing-pages/bamboo/HANDOFF.md` (rounds 1-7).

## 5. Images (`landing-pages/bamboo/tools/`)

- `gallery4.py SCRATCH OUTDIR [--only Colour,..] [--kinds ...] [--nooverlay]` renders the per-colour gallery from
  the teal bases in `images/bases/` (scenes in `rebuild.py`, colour targets in `colors_final.json`).
- `overlay.py KIND IN OUT` adds callouts (Fraunces / Outfit fonts in `tools/fonts/`).
- Output: `images/solid/bsc-solid-<colour>-<n>-<kind>.jpg` (2048x2048). Comparison photos `images/compare/`.
- New base photos come from StefanBrain `create_images` (session `pdp-image-bases`). stefanbrain.com is blocked by
  the proxy: pull an artifact with Shopify `fileCreate` (originalSource = artifact URL, **no filename**), then
  download from cdn.shopify.com and rename with `fileUpdate`.

## 6. Reference sites

- Ecoy (structure for gallery callouts and "How bamboo keeps you cool"): https://ecoy.com.au/products/sateen-bamboo-sheet-sets
- Cozy Earth (gallery style, premium tier): https://cozyearth.com/products/bamboo-sheet-set
- Cosy House Collection (copy/sections, lawsuit): https://www.cosyhousecollection.com/products/100-percent-bamboo-bed-sheets
- The Fleece Company (MATERIALS split layout, tried in round 7, replaced): https://thefleececompany.com/products/the-muslin-blanket
- Miracle (feature list with icons + photo, used in round 8): https://www.miraclebrand.co/products/miracle-sheet-set
- Listicle page (Fleece "7 reasons" format): `templates/page.bamboo-listicle.json`, layout `bamboo-lp`, sections
  `bamboo-lp-*`, page handle `bamboo-sheets-7-reasons` (unpublished); copy `landing-pages/bamboo/copy/06-*`.
- Round 9 (videos, derm card): see `landing-pages/bamboo/HANDOFF.md`. Expert quotes come only from the owner, verbatim,
  with consent; never write or paraphrase them. Video tool: `image_mode: reference` works, `first_frame` does not.
- Pages the proxy blocks can be viewed with `mcp__StefanBrain__agentcore_browser` or read with `web_extract`.
