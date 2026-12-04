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

## 2026-12-02 (round 3)

- **Device animation** (`videos/web/solasculpt-v-anim2.mp4`, 15 s): same 3-beat structure as Sculpiflex's.
  - Beat 1: loose belly with stretch marks and the device gliding.
  - Beat 2: skin cross-section with red light reaching the collagen.
  - Beat 3: the belly firms and the marks fade.
  - It plays in the 4-in-1 panel with StefanBrain's caption "CGI illustration: simulated skin smoothing over daily use."
  - Stills: `images/solasculpt-an-*.jpg`.
- **Gallery** (Sculpiflex order): kit, 5 before/afters, belly photo, then 4 videos.
  - Thigh panel video, face video, arm panel video, guarantee panel video.
  - The panel videos are 1080², with StefanBrain's copy in `gallery-src/panels.html`.
- **Bundle gifts:** the "Everything Included" grid is removed. Per-tier gift rows are now theme settings (Buy box → Option 1/2/3 gift rows).
- **Cart rewards** (multi-item):
  - $200+: 2 free gels + 1-year warranty.
  - $300+: +1 free gel + travel bag.
  - Tested live: tier 2 gives 2 gels + warranty; tier 3 gives 3 gels + bag + warranty.
- **New hidden gift products:**
  - `solasculpt-gift-bag` ("Free SolaSculpt Deluxe Travel Bag").
  - `solasculpt-gift-warranty` ("Free 1-Year Full Coverage Warranty"; no shipping).
  - The gift gel is renamed "Free SolaSculpt Pro Conductive Gel".
- **Owner to-do:**
  - The warranty copy promises "Full 12-month replacement coverage against device defects or hardware failure with priority customer support". You must actually honour it, so put it in your policies.
  - The travel bag must exist physically.

## 2026-12-02 (round 4): Redusculpt-inspired sections

- **`solasculpt-plan`:** a drag before/after slider (`slider-before/after.jpg`, the two halves of the lower-belly placeholder) beside the 30-day guarantee.
  - Has 3 stat rows (30 / 15 / 4, facts only), the badge and a results disclaimer.
  - Replaces the old guarantee section in the template.
- **`solasculpt-techmap`:** the device close-up (`m-device-tech.jpg`) with the 4 technologies arranged around it.
  - Replaces "Why It Works" in the template. Both old sections still exist and can be re-added in the theme editor.
- **Copy:** StefanBrain (same chat).
- **Not copied from Redusculpt:** the "95% / consumer study of 34 women" and "4.8★ from 1,000+ customers" stats are theirs. The stat rows hold real facts until we have our own.

## 2026-12-04 (round 5): Solawave look, sticky bar, new gallery images

- **Solawave styling** (block "Solawave restyle" at the end of `solasculpt.css`):
  - white page, rose-tint (#FAF3F4) panels instead of the dark plum ones;
  - deep plum ink #290217, wine #7C1C2F pill CTAs, red #D72C0D offer pills;
  - Inter Tight (a free stand-in for Solawave's Lausanne), regular-weight headings;
  - black announcement bar.
- **Sticky bar** (Solawave style):
  - A full-width rose-tint bar with the product name, offer line, price and button.
  - The button adds the selected bundle to the cart directly; tested on desktop and iPhone.
- **Gallery** (14 items):
  - `g-hero` (Sculpiflex-layout kit image), 5 before/afters;
  - `g-spa` (4 cross-sections), `g-results`, `g-zones`;
  - then 4 videos.
  - Sources: `gallery-src/g2.html`, renders `images/solasculpt-xs-*`, `zone-*`, `hero-kit`, `hand-device`, `why-kit`.
- **"Why It Really Works":** the `why` section (solasculpt-science), with the `why-callouts.jpg` image and StefanBrain's accordion titles.
- **4-in-1 panel headline:** now "Four Clinical-Grade Technologies in One Device", at the owner's request.
  - StefanBrain rates "clinical-grade" high risk (FTC, and Meta/Google ad review).
  - Its alternative is "Four Advanced Technologies in One". Change it in Theme editor → 4-in-1 panel.
- **Results image:** it uses facts (30 DAY / 15 MIN), not Redusculpt's study percentages.

## Round 6 (2026-12-04): Sculpiflex structure
- **Order** (desktop and mobile), the same as Sculpiflex:
  - buy box
  - dark benefits panel with the presenter video
  - dark 4-in-1 panel
  - how to use
  - comparison
  - why it really works
  - 30-day guarantee
  - "so you can" list
  - FAQ
  - reviews
- **Disabled, not deleted:** the technology map, the 30-day plan slider and the results zones. They can be switched back on in the theme editor.
- **Styling:**
  - Bold uppercase headings, with the second line in the accent colour.
  - Bold product title and price.
  - Dark charcoal panels (#211C1E) with a coral highlight. This is not dark red.
  - The four keyword chips are removed.
  - The gallery is static, like Sculpiflex's.
- **Main image** `images/solasculpt-g-hero2.jpg`:
  - Same layout as Sculpiflex's: two badges top left, four pills, headline, tech line and a "Save 70% Today + Free Pro Gel" strip.
  - Source is `gallery-src/hero2.html`.
  - Copy is StefanBrain's. "Non-Invasive Care" replaces Sculpiflex's "lab tested" badge.
- **Presenter video** `videos/web/solasculpt-presenter.mp4`:
  - 2:48 long, 4:5.
  - Built with `video-presenter/build.py`.
  - 24 StefanBrain lines (`video-presenter/script.json`), each a Kie Veo 3.1 clip of the presenter still `images/solasculpt-presenter.jpg`.
  - B-roll comes from `video-presenter/broll/` and 3 graphics from `video-presenter/gfx/`.
  - Captions are burned in from Whisper word timings.
  - The presenter is "Elena, SolaSculpt Team", an AI-generated woman in her 50s. She is not a doctor, and the lower-third says "AI-generated presenter". There is no study segment, because we have no study.
  - Shopify file: `shopify://files/videos/solasculpt-presenter.mp4`. The feature section has new "Video has sound and a play button" and "Dark background" settings.
- **Upload note:** for a staged video upload, `fileSize` must be the exact byte count of the final file. Re-encoding changes the size.
