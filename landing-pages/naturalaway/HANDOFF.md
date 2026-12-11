# NaturalAway: Non-Toxic Dust Mite Catcher page (draft)

## 2026-12-09: first build (unpublished draft)

**Store:** reclaimnutra.com (RECLAIM NUTRA). Live theme "Retra-Shots" is untouched.

**Theme:** "NaturalAway (draft)", `gid://shopify/OnlineStoreTheme/189564485850`, UNPUBLISHED (a duplicate of Retra-Shots
with the NaturalAway files added). Preview: https://reclaimnutra.com/?preview_theme_id=189564485850
The same page is the home page (`templates/index.json`) and the product page (`templates/product.na.json`).
Nothing is live. Publishing = Online Store > Themes > NaturalAway (draft) > Publish, only on the owner's say-so.

**Product:** "Non-Toxic Dust Mite Catcher", handle `naturalaway-dust-mite-catcher`, `gid://shopify/Product/15436216860890`,
template suffix `na`, status **UNLISTED** (reachable by link only, not in search or collections), on the Online Store channel.
Set it to Active when going live. Variants (option "Bundle"; inventory not tracked, sell when out of stock):

| Variant | Price | Compare-at | SKU | id |
|---|---|---|---|---|
| 4 Cards | 29.99 | 51.96 | NA-4 | 69306962116826 |
| 8 Cards | 49.99 | 103.92 | NA-8 | 69306962149594 |
| 12 Cards (default, Most Popular) | 59.99 | 155.88 | NA-12 | 69306962182362 |
| 20 Cards (Best Value) | 89.99 | 259.80 | NA-20 | 69306962215130 |

Prices mirror TrueClean's ladder (owner's choice). No discounts needed: each bundle is its own variant. No subscription.

**References used:** branding/colours from Mother's Earth scent beads; type from Tru Earth (their font, Mundial, is not
licensable, so Google **Figtree** bold/uppercase stands in); section order from Mother's Earth dishwasher sheets; offer
and content slots from TrueClean's CaptureCards page. No competitor wording copied; all copy is StefanBrain's.

**Files:**
- `shopify-theme/`: `layout/na.liquid`, `sections/na-*.liquid` (14), `assets/na.css`, `assets/na.js`, two templates.
- `shopify-theme/tools/build_templates.py`: rebuilds both templates and the header/footer/drawer defaults from
  `copy/01-stefanbrain-page-copy.json` + `copy/02-stefanbrain-fixes.json`. **Don't rerun once the owner edits in the
  theme editor** (it overwrites the templates).
- Upload changes with `themeFilesUpsert` (URL body, raw.githubusercontent pinned to the commit SHA) while the theme is
  unpublished.
- `images/na-*.jpg` → Shopify Files (`shopify://shop_images/na-*.jpg`), `video/na-h1..3.mp4` → Files (generic files,
  silent 5 s loops on the CDN, set as `video_url` in the How it works steps), favicon `na-favicon.png`.
- `gen/`: Kie.ai job files (images: nano-banana-pro; clips: Kling image-to-video). `gen/card_spec.txt` holds the card/box
  size spec.

**Copy:** all StefanBrain (project Comfort Wear chat `chat_b3370e908e044258924aa9cdf034f438`, session `naturalaway-pdp`).
Lines sent back once for: crib/baby placement, "completely safe", refund "immediately", guarantee tied to breathing,
"most customers report", tannins described as a product result, rugs, "relief". Small text written by Claude, not
StefanBrain: the email box placeholder "Email" and the default footer links (Shopify policy titles).

**Product images:** card size matched to TrueClean's: a thin padded fabric pad about 7.5 × 11 cm (phone-sized), box
about 10 × 15 cm (card ≈ ¾ of box height). All images are AI-generated (Kie.ai), Mother's Earth palette
(#08673B green, #F9C904 yellow, #EDF9FF/#C9E8FB blues). TrueClean's page uses AI illustrated infographics and AI UGC
photos, no videos; the 3 How-it-works clips follow Mother's Earth's GIF steps.

### Stand-in proof: REPLACE BEFORE PUBLISHING
At the owner's request the draft shows TrueClean's proof so the layout looks filled in. None of it is NaturalAway's:
- Reviews section: 6 review texts and names are TrueClean's published reviews; the 4 customer photos are AI images.
- "Rated 4.7 Excellent | 1M+ Sold", "1M+ Cards & 4.7 Rating", "99% Laboratory Capture (1,206 of 1,210)", the
  92% / 89% / 95% survey stats and their note.
- Ingredient claims (neryl formate lure, food bait with dye, tannin fruit extracts, adhesive pad) describe TrueClean's
  card; confirm with the supplier.
- "90-day money-back guarantee" and "Save up to $169" assume the owner offers the same terms.
Edit in the theme editor: Reviews section blocks; Buy box "Rating label"; Research section cards/stats.

### Regulatory cautions (from research/dust-mite-capture-cards/)
A lure-and-trap device may count as a pesticide device/product with the EPA; allergy, asthma, eczema or sleep claims
carry FTC/FDA risk. Get a lawyer's read before running ads. No independent study shows trap cards reduce allergen
exposure or symptoms; the footnoted papers test compounds, not this product.

### Tests (2026-12-09, preview link, Playwright)
- iPhone 13: no sideways scroll (`scrollWidth` 390 = viewport); desktop 1440: none.
- All 14 sections render; no broken images; no page script errors; 3 clips present.
- Each bundle (4/8/12/20): tile updates per-card price and % pill; Add to Cart puts exactly that variant in the cart;
  totals 29.99 / 49.99 / 59.99 / 89.99; drawer opens with compare-at price and "You Save" (21.97 / 53.93 / 95.89 / 169.81).
- Sticky Add to Cart bar appears after scrolling past the button and jumps back to the picker (`#na-cta`).
  (Shopify's preview bar covers it in preview only; it isn't shown to real visitors.)
- Fixed during testing: mobile overflow (gallery grid column), header button wrapping, comparison table on mobile,
  empty review avatars, desktop gallery height.
- Not tested: real checkout/payment, the newsletter form submit.
Screenshots: `screenshots/`.

## 2026-12-10 — Round 2 (owner review of the draft)

Owner asked for: a gallery carousel on desktop and mobile, TrueClean's gallery images remade in our brand, Klik-style stacked bundle cards, a centred product + logo header in the mobile comparison with simpler rows, a How it works section built like TrueClean's, and stronger benefit lines under the title.

- **Copy:** StefanBrain, same chat. `copy/03-stefanbrain-round2.json`, with fixes in `copy/04-stefanbrain-round2-fixes.json` (merged into `copy/r2.json`). Lines sent back:
  - "Wake up clear without morning stuffiness": symptom claim, and too close to TrueClean.
  - "Food dye": we only know it's a bait dye.
  - The "zero scents" layer contradicted the scent lure.
  - "Tear open the pouch": no pouch is confirmed.
  - Sprays were ticked for "Silent 24/7".
- **Gallery** (`images/na-t1..t7.jpg`, in TrueClean's order): hero room, card trio, 90-day badge, 4-step check, 4-panel mechanism, layer cutaway, install.
  - The visuals are from Kie.ai (`gen/jobs-v4*.json`; the picked takes are in `gen/v4-pick.json`; the 2K PNGs are kept locally and gitignored).
  - All words are StefanBrain's, set in Figtree by `tools/compose_gallery.py`. No text is AI-rendered, apart from the box and card print.
  - One mechanism panel was rejected because the model reproduced TrueClean's whole image.
  - The product's media now = t1..t7; the old g1..g8 files are still in Files.
- **Buy box:**
  - Carousel with arrows and a horizontal thumbnail row on both breakpoints.
  - 3 check benefits and 6 icon chips.
  - Stacked option cards: radio, title, sub-line, per-card price with the struck per-card price, and a tinted band line with the total and struck total. MOST POPULAR / BEST VALUE corner tags.
  - "You save $X today" under the options.
- **Comparison:** the box + cards image and the logo sit centred in our column; the rows are StefanBrain's shorter ones.
- **How it works** (`na-how` rebuilt): mint background, pill, two-tone heading and intro, subhead, 3 bordered step cards (images t7/t5/t4), lower heading and 2 icon cards. The video clips are no longer used; the setting is still there.
- **Tests** (preview, iPhone 13 + 1440 desktop):
  - Page width = viewport; no broken images; no page JS errors.
  - The arrows and thumbnails stay in sync.
  - Each bundle adds its own variant: totals 2999/4999/5999/8999; drawer savings $21.97/$53.93/$95.89/$169.81.
  - Sticky bar shows and scrolls back to the picker.

## 2026-12-10 — Round 3 (header + benefit icons)
- **Header:** announcement bar "Free Shipping for orders $50+" (owner's wording). The store already has free Standard Shipping for orders of $50+ in North America.
  - Under it: burger menu (left), logo (centre), cart (right).
  - The menu slides in from the left with Product Page (/products/naturalaway-dust-mite-catcher), Track Order (/pages/track-order) and Contact Us (/pages/contact). Menu link blocks added in the theme editor replace these defaults.
  - The 3-item top bar, the "Shop Bundles" button and the green strip are removed.
- **Benefits under the title:** each line now has its own icon instead of a check (washing machine, bed + clock, magnifier); the icon is set per Bullet block.
- **Tested:** iPhone 13 + desktop: no sideways scroll, no JS errors; the menu opens, shows the 3 links and closes.

## 2026-12-10 — "The Problem" section (health effects of dust mites)
- **Section and copy:** `sections/na-problem.liquid`, placed between Reasons and How it works. Copy: StefanBrain (`copy/05-stefanbrain-problem.json` + fixes `06`). Four lines were sent back for going beyond the sources.
- **Sources** (footnotes on the page):
  - Mayo Clinic, Dust mite allergy: symptoms, eczema flare-ups, worse while sleeping.
  - NIEHS: among the most important indoor asthma triggers; 46% of US homes have dust mite allergen high enough for allergic reactions.
- **Claims rule:** the section only describes what dust mites do; nothing says the card prevents or relieves symptoms. A "consult a qualified physician" line sits above the footnotes.
- **Visuals:** 5 soft-3D cartoons (Kie.ai, `gen/jobs-problem*.json`): images/na-x0..x4.jpg, used as posters. Animated as 5 s silent loops with Kling (`gen/jobs-video-problem*.json`), compressed to ~50 KB each (`video/na-x0..x4.mp4`).
  - The loops are uploaded to Files as generic files and their URLs are in gen/video-urls.json.
  - The sneezing cartoon also shows an inhaler on the nightstand (carried over from the style reference).
- **Tested:** iPhone 13 + desktop: no sideways scroll, no JS errors, all 5 videos load and play.

## 2026-12-10: offer wording (Buy X, Get X FREE)

- The NaturalAway theme is now the store's **live (MAIN)** theme. Changes go theme_bash → theme_commit → publish (owner's yes).
- Bundle tiles now read: 4 Cards | Buy 4, Get 4 FREE | Buy 6, Get 6 FREE | Buy 10, Get 10 FREE (owner's wording).
  New buy box setting `tile_titles` (theme editor: Buy box > Tile titles); blank falls back to the variant name.
  Variants are unchanged (4/8/12/20 Cards), so the cart and checkout still show the card count, and per-card prices still work.
- The owner had edited `templates/index.json` in the theme editor (title, rating line, 250,000 cards, gallery order,
  research footnotes removed, Reasons section hidden). The repo templates were synced to the live versions; only `tile_titles` was added.
- Committed to the theme as version f4906b7; awaiting the owner's go-ahead to publish.
- Later the same day: the 4-card tile is hidden (`hide_tiles` = "1"; theme editor: Buy box > Hide tiles). The page shows 3 packs;
  Buy 6, Get 6 FREE stays preselected. The 4-card variant still exists on the product (buyable by direct link only).
  Theme version a4ba06e, awaiting publish.

## 2026-12-10: whole store rebranded to NaturalAway

- **Pages:** 8 other-brand pages unpublished (how-it-works, shipping-ordering, track, reviews, refunds-replacements,
  cancellation-policy, sea-buckthorn-oil-pdp, uti-support-hp). The 4 duplicate policy pages (privacy-policy, terms-conditions,
  refund-policy, shipping) unpublished + redirected to /policies/*; /pages/returns now → /policies/refund-policy.
  Track Order and Contact pages got StefanBrain copy (chat 3870be75…, session naturalaway-store-pages).
- **Main menu:** Product Page, Track Order (/pages/track-order), Contact Us.
- **Theme shell (Dawn files used by contact, cart, search, 404, account, password, gift card):** scheme-1 had white text on white
  (everything invisible), now ink #0B4A2C / green buttons; header scheme ink; announcement scheme green; logo
  shopify://shop_images/naturalaway-logo.png, favicon na-favicon.png; announcement "Free Shipping for orders $50+" only
  (the "97,000+ customers" and guarantee slides disabled); `shop.name` replaced by 'NaturalAway' in footer, header, theme/password
  layouts, meta-tags, main-article, gift card. Theme version 77723a0 (awaiting publish with the offer changes).
- **Not possible via API (owner does in admin):** the 5 legal policies (no write_legal_policies scope; paste-ready files in
  `store-policies/`), store name (still RECLAIM NUTRA), checkout logo/colours. See `store-policies/README.md`.
- **Still other-brand:** active products (e.g. Retra-Shots camera) show in search/collections; the NaturalAway product is UNLISTED.
- Product page template synced to the homepage (owner's theme-editor edits had only been made on index.json).
  **Published** with the offer and store-shell changes (theme version 9735079). Checked live: both / and
  /products/naturalaway-dust-mite-catcher show "Dust Mite Catcher - Non-Toxic Cards" and the 3 Buy X, Get X FREE packs.
  Going forward: edit both templates, or keep product.na.json a copy of index.json.

## 2026-12-10: savings %, cart upsells, payment badges
- **Tiles:** a red "Save [pct]%" now shows after the struck-through price in each tile band. Edit it in Buy box > "Savings % on tiles"; leave it blank to turn it off. StefanBrain wrote the label.
- **New variant:** "6 Cards" (gid://shopify/ProductVariant/69315669491930, SKU NA-6), $39.99, compare-at $77.94. These are Claude's placeholder prices, set between the 4-card and 8-card prices; the owner can change them in admin. The variant is hidden from the picker with `hide_tiles: "1,5"` in index.json and product.na.json.
- **Cart drawer upsells:** shown under the cart lines.
  - Heading: "82% of customers added more" (the owner's wording).
  - 4-Pack: variant 69306962116826, line "Up to 1 year of coverage".
  - 6-Pack: variant 69315669491930, line "Up to 18 months of coverage".
  - Button: "+ Add". The pack lines and button label are StefanBrain's.
  - Clicking adds the pack via /cart/add.js and re-renders the drawer (na.js).
  - All settings are under Theme settings > Cart drawer > Upsells.
- **Payment badges** sit under Secure Checkout: `shop.enabled_payment_types` drawn with `payment_type_svg_tag`, with "Safe & Secure Checkout" above them (StefanBrain).
- Live theme commit 37abf15, published 2026-12-10. Tested on the live site (iPhone 13): both cards render, adding the 6-Pack re-rendered the drawer (6 + 12 cards, total $99.98, save $133.84), and 9 payment icons show (2 rows).

## 2026-12-10: two advertorial pages (TrueClean page remakes)

Remakes of TrueClean's two top traffic pages (structure matched, words by StefanBrain, our images and product name):

| Ours | Template | Modelled on |
|---|---|---|
| /pages/mites-catchers (Page 168639824090) | templates/page.na-adv-reasons.json | truecleanhome.com/pages/mites-capturecards |
| /pages/catchers-not-just-tired (Page 168639856858) | templates/page.na-adv-tired.json | truecleanhome.com/pages/capturecards-not-just-tired |

- New sections: `na-adv` (narrow article column, blocks: eyebrow, heading, text, image with Before/After pills, pair, list x/xw/dot/steps/check, reason, tiles, box warning/notice/guarantee/amazon, stats, button) and `na-adv-cards` (swipe row: strip/testi/review). CSS appended to `assets/na.css`.
- Buy box and FAQ reuse `na-buybox` / `na-faq` (buy settings copied from index.json).
- Copy: StefanBrain (chat 3870be75-7324-4b55-b6ee-a04449414585), `advertorials/copy/02-stefanbrain-advertorials-fixed.json` (4 lines sent back and fixed: FAQ shipping timing, notice scarcity, tired-page health mechanism, "no questions asked").
- Templates are generated by `tools/build_advertorials.py`. Rerun only before anyone edits these pages in the theme editor.
- Images: 14 new `na-adv-*.jpg` (Kie.ai), the rest reuse existing `na-*` images.
- Testimonial and review sections are **disabled** until real reviews exist (they hold photos only).
- Status: committed to the live theme as version c016d4d, **awaiting theme publish**. Pages are published but render the default page template until the theme is published.
- Flags: before/after hero photos imply symptom relief; FAQ card counts (2 per twin, 3–4 per queen/king) contradict the buy-box accordion (1 per twin, 2 per queen/king); risk section says "no need to mail used cards back" twice; the tired angle is a claims risk.

### 2026-12-10 (later): advertorial round 2, closer to TrueClean

The user asked for: a more realistic, smaller hero; review/customer photos like TrueClean's; mattress macro and lure images
like theirs; the 6-reasons section like theirs; smaller catchers in photos; a fresh study of the reference pages.

- Study (desktop 1440): TrueClean's page is one 588px column (bands 632px). Hero and cause images are wide 588x340, the
  mechanism and failed images square, install 588x460, guarantee 588x360, founder 588x391. The 6 reasons are a 3-column grid of
  mint cards on desktop and 1 column on mobile. The checklist is a two-column mint callout. The hero has no Before/After pills.
- Done: `.adv-col` 720 → 632px; reasons wrapped in `.adv-reasons` (3 columns ≥700px); two-column checklist ≥700px;
  hero pills removed (build script `labels = ['', '']`).
- 18 new images `images/na-adv2-*.jpg` (Kie, jobs in `advertorials/gen2/jobs.json`, made by `make_jobs.py` plus 4 reruns):
  hero-a/b (16:9, realistic), cause-a/b (16:9 macro cross-sections), mech (glowing card, cyan arrows), r1 r2 r3 r5 r6
  (reasons; r4 keeps na-adv-a-r4), ugc1–6 (customer-style photos for the strip; also used in the disabled testimonial row),
  install (4:3), guar (16:9 with 90 DAY GUARANTEE seal). Prompts pin the card at ~7 x 10 cm, smaller than a hand.
  Uploaded to Shopify Files (MediaImage 47380921123034…47380921680090).
- Still not done (needs real data): TrueClean's quote cards in the strip, their 92/95/89% stats and the review grid. We have no
  real reviews or survey numbers, so those stay out or disabled.
- Status: theme version 5a1c154 committed on the live theme, **awaiting publish**.

## 2026-12-11: advertorial round 4 (images redone to match TrueClean's shots)

- User: "many images still have an issue with quality and size… I need these exact images but for our product".
- Diagnosis of rounds 1-3: loose composition prompts drifted; the "card smaller than a hand" rule made cards/boxes
  wrong (in TrueClean's photos the card is about as wide as the box, ~palm size); one weak product ref garbled boxes;
  "film grain" wording lowered quality; round 3 used TrueClean photos as refs and produced near-copies (discarded).
- Round 4 (`advertorials/gen4/`): each TrueClean shot described in text (people, pose, room, framing), refs = only our
  product photos (na-g1, na-t2), sharp modern-phone look, exact card/box design and real-world size in every prompt.
  29 images (hero-a/b, cause-a/b, failed, mech, ugc1-6, t1-6, r1-6, split1/2, founder, install, guar).
  Reruns: split1 (cutaway with visible mites), install (smaller cards), t1 (box off-design), r1 (missing), and split2 made
  as an edit of split1 so the before/after pair is the same woman and room (jobs_r1.json, jobs_r2.json).
- Files: images/na-adv4-*.jpg (1200px), uploaded with fileCreate (MediaImage 47382443950298…47382444867802).
- Section na-adv image block has a new "Crop to height" setting (crop_h): hero/cause 340, install 460, guar 360,
  like TrueClean's cropped frames.
- Live theme 189564485850: templates patched with a tested sed patch (md5 reasons f7f95a1d…, tired ef68b6da…,
- 2026-12-11: PUBLISHED on the user's yes. Live check (tools/check_advertorials_live.js): both pages, iPhone 13 + 1440 desktop: no sideways scroll, 21 na-adv4 images each, none broken, no old images, hero 346x340 mobile / 588x340 desktop, no JS errors, Add to Cart adds to the cart.
  na-adv.liquid 03da280f…), theme commit 42870c2 (with round 2, 5a1c154).
- Testimonial row (t1-t6) and review row stay disabled until there are real reviews.
- Screenshots: screenshots/adv4-images.jpg, adv4-breathing-pair.jpg, adv4-mites-catchers-mobile.webp.

## 2026-12-11: five product infographics (TrueClean gallery remakes)

- Files: `images/na-info1..5.jpg`, 900x900 like the references: 1 product + 6 benefits, 2 three steps, 3 how it traps
  (2x2 with macro insets), 4 where to place (6 circles), 5 comparison table.
- Words: StefanBrain (chat_b3370e908e044258924aa9cdf034f438), saved as `infographics/sb_raw.json`, mapped to
  `infographics/copy.json`. Brief excluded lab/% claims and medicine comparisons (the reference's "99% capture rate" and
  "Pills & Shots" column were not carried over; the third alternative is air purifiers).
- Visuals: Kie.ai (`infographics/jobs*.json`, outputs gitignored), our product refs only; text set in Figtree by
  `infographics/render.js` (`node render.js [g1..g5]`), brand colours #08673B / #033E22 / #F9C904, cream #FBF6EC.
- Not uploaded to Shopify or placed on any page yet.
