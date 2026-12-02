# SolaSculpt: handoff

Built 2026-12-02 with the `shopify-product-page` skill, starting from the Retra-Shots theme.

## Where things are

- **Store:** reclaimnutra.com (RECLAIM NUTRA).
- **Theme:** "SolaSculpt", `gid://shopify/OnlineStoreTheme/189275668698`, **UNPUBLISHED**.
  - It is a copy of the store's Dawn theme with the SolaSculpt layout, sections and templates added.
  - The home page and the product page are both the SolaSculpt page.
  - Preview: https://reclaimnutra.com/?preview_theme_id=189275668698
- **Products** (published to the Online Store channel only):
  - `solasculpt-4-in-1-body-system`: kit. $109.95, compare-at $369.95, SKU SOLASCULPT-KIT, template suffix `solasculpt`, variant `gid://shopify/ProductVariant/69189735186650`.
  - `solasculpt-pro-conductive-gel`: gel refill. $29.95, compare-at $49.95, SKU SOLASCULPT-GEL, variant `69189735481562`.
  - `solasculpt-gift-gel`: hidden "Free Gift: SolaSculpt Pro Gel". $0, compare-at $29.95, `seo.hidden`, variant `69189735940314`.
- **Discounts** (automatic BXGY on the kit, `productDiscounts: false`, order and shipping discounts true):
  - "SolaSculpt: Buy 2, Get 1 Free": `gid://shopify/DiscountAutomaticNode/1553861574874`.
  - "SolaSculpt: Buy 3, Get 2 Free": `gid://shopify/DiscountAutomaticNode/1553861607642`.
- **Cart rewards:** the cart drawer adds the free gel at $200 of spend and a second free gel at $300.
  - Tier 2 ($219.90) gets 1 gel; tier 3 ($329.85) gets 2.
  - Change the thresholds in the theme editor: Cart drawer → Rewards bar.

## Files

- `research/01-audience-and-market.md`: personas, 51 verbatim quotes, alternatives, Google Trends, market size.
- `research/02-mechanism-claims-angles.md`: evidence per modality, claims ladder (FDA/FTC/Canada), 15 angles.
- `copy/`: StefanBrain's copy and strategy (chat `chat_d8e1e48a0ac241eea071c2044deb3f50`, session label `solasculpt-pdp`, no project).
  - The persona is "The Post-Loss Restorer" (women 35–64 after weight loss or GLP-1; also postpartum mothers and men).
  - Stretch marks were added at the owner's request.
- `refs/`: captures of Sculpiflex (layout), Revomadic and Solawave (branding).
- `images/`: every generated image (Kie.ai Nano Banana Pro, prompts in `images/jobs-*.json`).
- `gallery-src/`: the HTML behind the 4 gallery infographics, the logo, the favicon and the 30-day badge (`node render.js`).
- `shopify-theme/`: the theme files.
  - `tools/build_templates.py` writes both templates. Don't rerun it once the owner edits in the theme editor.

## Design

- **Layout:** Sculpiflex's section order.
- **Branding:** Revomadic + Solawave.
  - Revomadic: cream #FFFAF2, Poppins headings, beige chips, red-orange #D9381E offer accents, offer cards and the "included" grid.
  - Solawave: plum #2B0E18 dark panels, wine #7C1C2F pill buttons, blush band, red-light glow.

## Tested

- `draftOrderCalculate` for 1–6 kits: $109.95 / $219.90 / $219.90 / $329.85 / $329.85 / $439.80. Kit + gel refill: $139.90.
- Live picker on the preview theme:
  - Tier 3 on iPhone 13: 5 kits, $329.85, 2 free gels.
  - Tier 2 on desktop: 3 kits, $219.90, 1 free gel.
  - No JS errors.
- Home and product page on desktop and iPhone 13: all 11 sections render, no Liquid errors, no sideways scroll.

## Known gaps / owner to-do

- **Before/after and results photos are AI placeholders.**
  - FTC rules: replace them with real customer photos (with consent) before running traffic, or remove those images.
  - The page has a "results vary" disclaimer, but that doesn't make placeholder photos acceptable on a live page.
- **Reviews:** 6 empty placeholder cards. Add real reviews in the theme editor (Reviews section). There's no star rating in the buy box until real data exists.
- **Prices are assumptions** ($109.95 / $369.95; gel $29.95 / $49.95). The compare-at price must be a real former or regular price to show "Save $260".
- **Trademark:** "SolaSculpt" shares the SOLA- prefix with Solawave, which holds a US registration in the same class. StefanBrain and the research both rate this medium–high risk. Run a clearance search.
- **Tagline:** "The Original 4-in-1" is Sculpiflex's exact tagline, so the page uses StefanBrain's "The 4-in-1 Daily Body Contouring System". The kit image box print uses it too.
- **Device facts still needed** (nothing on the page states them): wavelengths, temperature, battery, FDA/Health Canada status (EMS and red light are Class II in the US), shipping times, support email.
- **Leftover theme files:** the Dawn copy brought old Replo templates (`*.replo.*`). They're unused.

## 2026-12-02 (round 2)

- **Kit hero:** the gel tube now matches the standalone gel's glowing-sun design (`images/solasculpt-m-kit3.jpg`, gallery `g-kit`, Why It Works image).
- **Videos:** 9 Veo 3.1 clips via Kie.ai (`tools/kie_video.py`, `videos-jobs.json`), silent web encodes in `videos/web/`.
  - Product gallery: belly, thigh, arm and face videos (13 media in all). Tapping a video thumbnail plays it in the main frame.
  - 4-in-1 panel: looping device animation (`shopify://files/videos/solasculpt-v-anim.mp4`).
  - How to use: 4 looping step clips in the circles.
- **Lab results section:** `sections/solasculpt-study.liquid`, laid out like Sculpiflex's "Tested. Measured.".
  - It's in the template but disabled, and empty.
  - It only shows when "Show section" is on and a result is filled in.
  - It's for a real study of this device: results, study description, footnote and report-page images.
- **All assets:** `solasculpt-assets.zip` (gitignored; images, full-res product PNGs, brand files, videos).
