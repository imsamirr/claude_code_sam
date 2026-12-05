# Reference build: the Retra-Shots theme

Source: `landing-pages/retra/shopify-theme/` (live on reclaimnutra.com as theme "Retra-Shots",
`gid://shopify/OnlineStoreTheme/189030957274`). Its history and every decision are in
`landing-pages/retra/HANDOFF.md`. Copy it for a new page instead of starting from a blank theme.

## Files

| File | What it does |
|---|---|
| `layout/retra.liquid` | Own layout: meta tags, og:site_name, favicon, fonts, `retra.css`/`retra.js`, `window.RetraCart` (money format). Renders `{% section 'retra-header' %}`, the template, `{% section 'retra-footer' %}`, `{% section 'retra-cart-drawer' %}`. No Dawn chrome. |
| `sections/retra-header.liquid` | Announcement bar (own `{%- style -%}` block, offer tag setting `offer_tag`), nav, cart icon (`data-open-cart`, `data-cart-count`). |
| `sections/retra-buybox.liquid` | Gallery (thumbs + swipe), rating, title, icon badges, price row, stock line, colour swatches, **bundle picker**, Add to Cart form, payment icons, returns note, accordions, sticky offer bar. Optional Kaching `@app` block slot (`show_bundles`). |
| `sections/retra-why / looks / how / compare / reviews / moments / guarantee / faq / footer` | One section per page block; all copy and images are settings or blocks. `retra-compare` has dot ratings (a 2-dot "mid" option); `retra-faq` has 6 corner-photo pickers (desktop). |
| `sections/retra-cart-drawer.liquid` | Slide-out cart: count pill, one-line rewards bar, lines with compare-at strikethrough and FREE GIFT tag, upsell carousel, total with SAVE pill, payment icons. Static section, re-rendered with `/?sections=retra-cart-drawer`. |
| `assets/retra.css` | All styles. Later features are appended as labelled blocks (`/* ===== bundle picker ... ===== */`). |
| `assets/retra.js` | Menu, read-more, review carousel, gallery/swatches, cart drawer (rewards sync, render, fetch hook, ATC handler), sticky bar, mobile swipe, upsell photo swap, bundle picker. |
| `templates/index.json`, `templates/product.<suffix>.json` | Home and product page are the same page. Generated once by `tools/build_templates.py`; after that the owner edits them in the theme editor, so never regenerate over a live theme. |

## How the pieces talk

- **Add to Cart.** `form[data-retra-atc]` posts to `/cart/add.js` (FormData, marked `retraOwn`), then `refresh()` → `openCart()`.
  When a bundle option with more than 1 camera is selected, a capture-phase submit listener sends all cameras in one
  JSON `items` array instead (one line per colour). On failure it shows `form.dataset.error` in `[data-atc-status]`.
- **Fetch hook.** `window.fetch` is wrapped: any `/cart/add` not marked `retraOwn` (bundle add, Kaching, upsell apps)
  triggers `refresh().then(openCart)`.
- **refresh()** = `GET /cart.js` → `syncRewards(cart)` → `GET /?sections=retra-cart-drawer` → swap `[data-cart-inner]`.
- **Rewards.** The drawer's `data-rewards` JSON lists `{key, threshold (cents), variant, alt}`. `syncRewards` adds the gift
  variant with property `_reward: r1|r2` when spend (sum of non-gift `final_line_price`, i.e. after discounts) reaches the
  threshold, and removes it below. Gift products are hidden $0 products with a compare-at price, so no discount is needed and
  they never block other offers. `alt` is the real (paid) gift variant: if a bundle app already added it free, the reward is skipped.
- **Bundle picker.** `.b-opt` cards with `input[name="retra-bundle"]` (value = number of cameras), `.b-sel` colour selects
  per camera, `.b-gifts` rows. Prices are computed in Liquid from the variant price: total = unit × paid cameras,
  each = total ÷ cameras, savings = compare-at × cameras − total. Three options are hard-wired in a `case` loop
  (1 / 3 / 5 cameras); change the `case` to change tiers. `#retra-cta` sits on the picker so the sticky bar scrolls there.
- **Discounts.** The free cameras come from automatic BXGY discounts (`B2G1FREE`, `B3G2FREE`), not from the theme.
  The picker only displays the deal; checkout prices come from Shopify.
- **Sticky bar.** `#sticky-atc` appears once `[data-sticky-anchor]` scrolls away; its button links to `#retra-cta`.

## Settings conventions

- Every visible word is a section setting or block with the StefanBrain copy as its default, so the owner can edit in the
  theme editor. Settings saved in `templates/*.json` or `config/settings_data.json` override defaults: to change a stored
  value, edit the JSON (spliced with sed/jq), or give the setting a new id.
- One `product` picker per section (Shopify rule). Use a text setting holding a handle for any second product
  (`bundle_gift_handle`, `bundle_gift2_handle`).
- Section schema `name` ≤ 25 characters.

## Renaming for a new brand

The prefix `retra` appears in file names (`retra-*.liquid`, `retra.css/js`, `layout/retra.liquid`), section references
(`{% section 'retra-…' %}`, `SECTION = 'retra-cart-drawer'` in JS), `data-retra-atc`, `#retra-cta`, `retra-bundle`,
`window.RetraCart`, image file names (`shopify://shop_images/retra-*`), product handles and template suffix `retra`.
Rename them all to the new slug in one pass (`grep -rl retra | xargs sed -i 's/retra/<slug>/g'` plus `git mv` for file
names), then `grep -rn -i retra` must return nothing except the brand's own copy. Keep the class names (`.b-opt`, `.c-line`,
etc.): the test scripts rely on them.

## Second reference: the SolaSculpt theme

Source: `landing-pages/solasculpt/shopify-theme/` (unpublished theme "SolaSculpt",
`gid://shopify/OnlineStoreTheme/189275668698`, built on a Dawn duplicate). It has the same pattern with the prefix `solasculpt`.

- **Additions:**
  - `solasculpt-feature`: photo, looping video or video with sound; dark option; icon rows; caption.
  - `solasculpt-how`: a video per step.
  - `solasculpt-science`: image plus an accordion ("Why it really works").
  - `solasculpt-guarantee`.
  - `solasculpt-plan`: before/after drag slider (`[data-ba]` range → `--pos`).
  - `solasculpt-techmap`: device with feature callouts.
  - `solasculpt-study`: hidden lab-results slot, empty until real documents exist.
  - `solasculpt-results`.
- **Buy box:**
  - Per-tier gift lists in textarea settings `b1_gifts/b2_gifts/b3_gifts`, one `handle|text` per line.
  - Gallery video thumbnails (`data-video`, `.stage-video`).
  - Solawave-style sticky bar (`data-sticky-buy` submits `form[data-sola-atc]`).
- **Cart drawer:** multi-item rewards. `syncRewards` reads `r.items [{variant, qty}]`. Gel quantity and extra gift per
  threshold are settings.
- **Templates:** `tools/build_templates.py` sets the section order in an explicit `order` list. Sections we no longer
  show stay in the file with `"disabled": true`.
- **Styling:** `assets/solasculpt.css` ends with labelled override blocks, one per feedback round. Read the last one
  (Round 6: bold uppercase headings, dark charcoal panels) before adding styles.
