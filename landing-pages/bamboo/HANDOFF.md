# Bamboo Sheets Co.: bamboo cooling sheets (draft brand)

New brand on the **NaturalAway** Shopify store (naturalaway.com, ff0c5a-21.myshopify.com, USD). Everything stays in
**draft**: products are `DRAFT`, and the theme is unpublished. Brand name and domain from the user: The Bamboo Sheet Company /
thebamboosheetcompany.com. (The domain is not connected to the store; that is the user's step.)
**Renamed 2026-12-19 to "Bamboo Sheets Co."** (user: "Our brand name, just put it Bamboo Sheets Co."). Older sections below keep
the old name where they describe what was done then.

Slug: `bamboo` (template suffix `bamboo`, files `bamboo-*`). Vendor: `The Bamboo Sheet Company`.

## Brief (2026-12-18)

### What the user asked for
- A new brand and product category inside the same store, kept in draft.
- Products, photos and product information from **ecoy.com.au**: only the **Solid** and **Stripes** bamboo sheet sets
  (https://ecoy.com.au/products/sateen-bamboo-sheet-sets and `…-stripes`). Polka is out.
- **Photos:** the user says they have permission to use Ecoy's photos. Photos with the ECOY logo (packaging, storage bag,
  label tags) are left out, so another brand's name never shows on this brand's page.
- **Layout and branding** from thefleececompany.com/products/the-muslin-blanket. Copy the layout and the design system;
  never their name, logo or wording.
- **Offer:** Fleece-style Buy 1 Get 1 Free, 100-night guarantee (user's choice).
- **Copy:** StefanBrain, in a new project "Bamboo Sheet Company Launch" (user's choice).

### Product facts (from Ecoy's page and product JSON, `research/`)
- 100% bamboo viscose, 400 thread count sateen, pre-washed.
- Set: 1 fitted sheet, 1 flat sheet, 2 pillowcases (1 pillowcase for the smallest size).
- Fitted sheet walls 45 cm (17.7 in) deep; 40 cm (15.7 in) on the smallest size.
- Expect about 5% shrinkage in the first wash.
- Care: cold or warm gentle machine wash; line dry in the shade; no tumble dryer.
- Ecoy states: OEKO-TEX STANDARD 100 (class II), and SGS-tested Q-max 0.389 W/cm² (cool to the touch). **These are
  Ecoy's certificates and tests.** This brand may only state them if it sells the same certified fabric and holds the
  certificate number. Status: **unconfirmed, needs the user's yes** (see Open items).
- Colours: 25 solids, 20 stripes (lists in `research/*.json`). At the time of fetching, Ecoy showed several stripes sold out.
- Not ours to use: Ecoy's reviews (4.8 from 5,282), "award-winning / Best Australian Bed Sheet", customer stats (91%, 96%,
  100,000+), and the 90-night trial.

### Sizes: Australian sheets, US names
Ecoy makes Australian sizes, and this store sells in USD to a US audience. Each AU size is sold under the US size it
actually fits (fitted-sheet dimensions vs US mattress sizes):

| Sold as (US) | Ecoy AU size | Fitted sheet | US mattress | Fits? |
|---|---|---|---|---|
| Twin / Twin XL | King Single | 107 × 203 cm (42 × 80 in), 40 cm walls | 38 × 75 / 38 × 80 in | yes |
| Full | Double | 138 × 193 cm (54 × 76 in) | 54 × 75 in | yes |
| Queen | Queen | 153 × 203 cm (60 × 80 in) | 60 × 80 in | yes |
| King | Super King | 203 × 203 cm (80 × 80 in) | 76 × 80 in | yes (4 in spare width) |

AU King (183 × 203 cm, 72 × 80 in) fits no US size (too narrow for a US King, too short for a Cal King), so it's not sold.
There is no Cal King.

### Prices (USD) and offer
| Size | Price | Compare-at |
|---|---|---|
| Twin / Twin XL | $99 | $198 |
| Full | $109 | $218 |
| Queen | $119 | $238 |
| King | $139 | $278 |

Solid and Stripes are priced the same. The compare-at is double the price, matching Fleece's B1G1 framing (pay for one,
get two).

The offer is **Buy 1, Get 1 Free**: one automatic BXGY discount (buy 1 set, get 1 set at 100% off, any colour, any size,
Solid or Stripes). Bundle cards: "Buy 1, get 1 free" (2 sets, default) and "Buy 2, get 2 free" (4 sets, Bestseller badge).

### Product structure
There are two products, because the photos don't fit in one: Solid has 205 Ecoy photos and Stripes 172, and Shopify allows
250 per product.
- `the-bamboo-sheet-set` (Solid, 25 colours × 4 sizes = 100 variants)
- `the-bamboo-sheet-set-stripes` (Stripes, 20 colours × 4 sizes = 80 variants)

A "Solid | Stripes" toggle in the buy box links the two pages. Each image's alt text is its colour, so the gallery shows
only the selected colour's photos.

### Reference layout (Fleece, "Be Yours" theme), section by section
1. Top bar (warm grey `#C5BBAE`, white uppercase text): the guarantee.
2. Header: serif wordmark on the left, nav in the centre, search/account/cart icons on the right.
3. Black promo strip: the offer, with gold accent words (`#D4B26A`-ish).
4. Gallery: vertical thumbnails on the left and a large main image, with two pill badges on the image (certification,
   natural). On mobile, a swipeable main image with a thumbnail row below.
5. Buy box:
   - stars and review count (ours stays hidden until real reviews exist);
   - serif H1, and price with compare-at and a SALE pill;
   - an outlined promo box, and a 2×2 grid of benefit icons;
   - "Color: <name>", swatch rows and size buttons (selected = filled black);
   - a centred divider heading ("CHRISTMAS SALE"), then offer cards with a radio button, per-item colour/size selects,
     and a gift row;
   - a black "Add To Cart – $price" button, a guarantee line, and a shipping box;
   - "Pairs well with" (skipped: no add-on product in scope), videos (skipped), and 3 accordions.
6. Guarantee band (light warm `#EEE9E3`): a pill, a serif H2, a subline, a dark button, and 3 icon labels.
7. Materials: an image and text split (eyebrow, serif H2, paragraph).
8. Process: 3 columns on warm grey, each with an image, title and text.
9. Testimonials carousel (ours: empty placeholder cards until real reviews exist).
10. FAQ accordion (5 questions).
11. Reviews widget (none).
12. Footer on warm grey: newsletter, link columns, and a giant serif wordmark.

Design tokens:
- Fonts: Fleece's are licensed (CooperBT Light for headings, Gilroy for body), so ours are free near-matches from
  Shopify's font library or Google Fonts (see the theme CSS).
- Body text `#3B3B3B`, headings `#121212`.
- Buttons black, 8px radius.
- Badges `#C5BBAE` with a 6px radius.
- Footer `#C5BBAE`.

### Competitors researched (offers and claims only; no wording copied)
- **Overstock Sheet Club**, Bamboo Luxe:
  - 100% bamboo viscose, 300TC sateen, 17" pockets, corner straps, OEKO-TEX.
  - Queen $119.95 (compare-at $185); 3-pack and 6-pack bundles with gifts.
  - 100-night trial, 5-year warranty.
  - Angles: hot sleepers, split/adjustable beds, "same fabric as $300 brands".
- **Cosy House Collection**, 100% bamboo:
  - Queen $88.95 (compare-at $181.85).
  - Free shipping over $100, free pillowcase unlock in the cart.
  - Angles: hot sleepers, night sweats, sensitive skin; HSA/FSA tag.
- **Ecoy**:
  - AUD; Queen A$250; BOGO 50%; 90-night trial.
  - Angles: hot sleepers, pet owners (hair slides off), sensitive skin.
  - Content: a comparison table against cotton, microfibre, linen, nylon and silk.

## Open items
- Copy: StefanBrain (see `copy/`).
- **OEKO-TEX / SGS:** shown only if the user confirms the fabric and certificate.
- **Shipping times:** unknown, so they're not stated anywhere.
- **Reviews:** none yet; the rating line is hidden and the testimonial cards are empty placeholders.
- **Previewing:** Shopify returns 404 for DRAFT products on the storefront, even with `preview_theme_id`.

## Store state (2026-12-18)
All IDs are also in `research/store-ids.json` (variant ids by "Colour / Size", plus the variant photo per colour).
- **Products** (both DRAFT, template suffix `bamboo`, vendor "Bamboo Sheets Co." since 2026-12-19):
  - `gid://shopify/Product/15482247217370` `the-bamboo-sheet-set`: Solid, 25 colours × 4 sizes = 100 variants, 80 photos (155 before the Ecoy-text photos were removed on 2026-12-19).
  - `gid://shopify/Product/15482241253594` `the-bamboo-sheet-set-stripes`: Stripes, 20 × 4 = 80 variants, 72 photos (132 before 2026-12-19).
  - Each variant's image is its colour's first photo. Photo alt = `<Colour> — The Bamboo Sheet Set`; the theme filters the gallery by that prefix.
- **Discount:** `gid://shopify/DiscountAutomaticNode/1558080782554` "Bamboo Sheets Co.: Buy 1, Get 1 Free" (renamed 2026-12-19).
  - Automatic, all customers, from 2026-12-18 15:00 Toronto, no end date.
  - Buy 1 of either product, get 1 of either free, repeating.
  - Combines with order and shipping discounts only.
  - It's active, but it does nothing while both products are DRAFT.
  - Checked with draftOrderCalculate: `tests/discount-check-2026-12-18.md`. Shopify frees the cheapest sets.
- **Copy:** `copy/01-stefanbrain-product-page.md` (page) and `copy/02-stefanbrain-fixes-labels.md` (fixes, nav, labels, cart, footer).
  - StefanBrain project `proj_9356bd72a57446dda09079868c2a3cda`, chat `chat_8bc0177b99de4f5abb06f71a02ba55df`, session `bamboo-pdp`.

## Theme (2026-12-18)
- **Theme:** "Bamboo Sheets Co. (draft)" (renamed 2026-12-19) `gid://shopify/OnlineStoreTheme/189924475098`, **unpublished**. It's a copy of
  the store's Dawn theme with our files added; the live theme ("NaturalAway (draft)") was not touched. Its home page
  (`templates/index.json`) is the Solid product page; the Replo home page in that copy was removed (only in this copy).
- **Files** (`shopify-theme/`): layout `bamboo.liquid`; sections `bamboo-header`, `-buybox`, `-guarantee`, `-split`, `-how`,
  `-compare`, `-reviews`, `-faq`, `-sizes`, `-footer`, `-cart-drawer`; `snippets/bamboo-icon.liquid`; `assets/bamboo.css`,
  `bamboo.js`; templates `product.bamboo.json` and `index.json`, built by `tools/build_templates.py` from the StefanBrain copy.
  Header, footer and cart drawer are static sections; their copy is in their schema defaults.
- **Uploads:** `themeFilesUpsert` from raw.githubusercontent URLs pinned to the pushed commit; section photos in Files as
  `bamboo-material.jpg`, `bamboo-how-1..3.jpg` (Ecoy photos without text, from `images/`).
- **Where the owner edits:** theme editor → product template "bamboo" (buy box labels, offer cards, accordions, sections
  below), Header / Footer / Cart drawer sections (shown on every page).
- **Previewing the draft products:** drafts 404 on the storefront. The admin preview link works with this theme:
  `https://ff0c5a-21.myshopify.com/products_preview?preview_key=<key>&preview_theme_id=189924475098` (key = the product's
  `onlineStorePreviewUrl`). Draft variants can't be added to a cart ("Cannot find variant"), and the Solid page can't see
  the Stripes product while both are drafts (no Style toggle, no Stripes colours in the per-set selects).

### Test results (2026-12-18, Playwright, desktop 1440 and iPhone 13, on the preview link)
- No sideways scroll on either page (`scrollWidth - innerWidth` = 0), desktop and mobile.
- Solid page opens on Sage / Queen: $119 (compare $238); bundle 2 sets $119 (worth $238), 4 sets $238 (worth $476).
- Storm Blue + King: $139; 2 sets $139, 4 sets $278. Set #2 changed to Twin: 2 sets $139 (worth $238). Matches the
  discount check (Shopify frees the cheapest sets).
- Gallery shows only the chosen colour's 6 photos; swatch picks update the hidden variant id and the URL.
- Stripes page: 20 swatches, sizes in one row on mobile, $119.
- Sticky bar appears after scrolling past the button; cart drawer opens empty ("Shop Sheet Sets"), and with an item
  (tested with the active Dust Mite Catcher on `?view=bamboo`): line, compare price, qty +, remove, count badge all work.
  The cart was emptied again after the test.
- Not testable until the products are active: adding sheet sets to the cart, the drawer's B1G1 lines and FREE tag, mixing
  Stripes into the Solid page's bundle (and the other way round).

### Known gaps / for the owner
- ~~Ecoy gallery photos with Ecoy's English text on them~~: removed 2026-12-19 (see below). Ecoy's small sewn label
  may still be visible on some of the remaining photos; none was clear enough to spot on the contact sheets.
- Pillowcase size isn't stated (Ecoy lists Standard 48 × 74 cm and European 65 × 65 cm, not which ships in the set), so
  the size table shows the count only.
- No reviews yet: the reviews band shows StefanBrain's note until real reviews are added as blocks.

## Bamboo benefits and fur-friendly sections (2026-12-19)

**Fleece Company product page, read 2026-12-18 (structure only, no wording copied).** In order:
- announcement bar (100-night guarantee);
- buy box:
  - badges (Oeko-Tex, Natural), review count;
  - 4 benefit icons (natural fibres, soft, softer every wash, breathable);
  - colour and size;
  - bundle cards with a mystery gift, add to cart, 30-day line, countdown, shipping line;
  - "Pairs well with" cross-sell;
  - accordions (Care & Details, What is Muslin Cotton, Shipping & Returns);
- guarantee band;
- materials image + text;
- 3-step "how it's made";
- reviews slider;
- FAQ with image (5 questions: washing, all seasons, why muslin, shrinkage, how long it lasts);
- reviews widget (4.8, 6,660);
- footer with newsletter.

Nothing about pets. Our page already had the same structure, plus a comparison table and a size guide.

**Added** (copy: StefanBrain, `copy/04-stefanbrain-benefits-fur.md`; personas "The Overheated Waker" and "The Pet-Sharing
Sleeper"):
- **Benefits grid** (new section `bamboo-benefits`), 6 icon tiles: cool touch, moisture, less pet fur cling,
  plant-based, 400TC glide, easy washing. A footnote gives the standard ASTM D1909 moisture-regain values (fibre values,
  not our test).
- **Fur-friendly** image + text with 3 check-mark bullets and a button. `bamboo-split` now takes a button and shows
  check marks on lists. Photo: `bamboo-fur-dog.jpg`, generated with Kie.ai. A spare cat photo is uploaded as
  `bamboo-fur-cat.jpg`.
- **Comparison table:** a "Pet hair release" row.
- **FAQ:** pet hair, and bamboo vs cotton (8 questions now).
- **Gallery badges:** "100% Bamboo Sateen" and "Easy Fur Release".
- **Buy-box benefit 4:** "Easy pet hair release" replaces "100-night sleep trial", which still appears under the button, in
  the reassurance box, an accordion and the guarantee band.
- **New icons:** paw, sparkle, wash.
- **New section order:** buy box, guarantee, benefits, materials, fur-friendly, how it works, compare, reviews, FAQ, sizes.

**Evidence for "fur-friendly":** there is no lab test. The supplier sells these sheets with "Pet hair" as one of its two
reasons to buy, and its customer reviews say dog hair wipes or shakes off. The copy therefore stays relative: "less to
catch on", "doesn't cling the same way", "wipes, brushes or shakes off". It avoids "repels", "hair-proof", static,
scratch-proof and allergy claims. StefanBrain's first draft included "zero static cling", "nowhere to weave into", an FAQ
answer starting with "No.", and unhedged cells for the other fabrics. These went back to StefanBrain in the same chat and
were rewritten.

**Uploads and checks:**
- Theme files were upserted from commit `31ac348`.
- The templates were overwritten only after a check showed they still matched the last upload (no theme-editor edits).
- Desktop and iPhone 13 checks: no sideways scroll, no page errors, 6 tiles, 7 comparison rows, 8 FAQs.
- Screenshots: `screenshots/mobile-benefits.png`, `mobile-fur-friendly.png`, `desktop-fur-friendly.png`,
  `desktop-compare.png`.

## Ecoy-text photos removed (2026-12-19)

The owner approved removing the photos that show Ecoy's English text. Each colour had 3 such photos ("Fitted sheet",
"Flat sheet" and "2 matching pillowcases", with the lines "Ultra deep 45cm sides", "Soft, cosy comfort", "Breathable,
prevents overheating", "Secure fit" and "Gentle on skin & hair").
- **Solid:** removed 75 of 155 photos, 80 left. Every one of the 25 colours keeps at least 3.
- **Stripes:** removed 60 of 132 photos, 72 left. Every one of the 20 colours keeps at least 3.
- **Method:** `fileUpdate` with `referencesToRemove`, so the photos left the product galleries but are still in Content →
  Files. They can be re-attached from there, or deleted for good in that view.
- **Checks:**
  - `mediaCount` is 80 and 72;
  - all 180 variants still point at their colour's first photo;
  - the iPhone preview shows 3 clean photos for Sage and for Blooming Pink Stripe, with no sideways scroll and no errors.
- **Screenshots:** `screenshots/mobile-first-screen.png` and `mobile-stripes-first.png` were re-taken.

## Cooling section, results row, Fleece-style FAQ, infographics, rename (2026-12-19)

The user's seven notes, and what was done:
1. **Buy-box feature labels, Fleece-style:** now "Silky Cool to Touch" (snow), "Buttery Soft Texture" (feather),
   "Always Breathable" (wave), "Deep 17.7\" Stay-Put" (ruler). Hush's labels were read for ideas only
   (hushblankets.com/products/hush-sheets: "Advanced Cooling Technology", "Buttery Soft Texture", "Moisture-Wicking
   Properties"…); nothing Hush claims that we can't back (antibacterial, hypoallergenic, temperature regulation) was used.
2. **"How Bamboo Keeps You Cool":** the old "Three Ways Bamboo Sateen Works" section became it, moved right under the
   materials section. Eyebrow "THE COOLING SCIENCE", a subline, three numbered steps (Ecoy's 1-2-3 structure), each with a
   proof line under the text (new `stat` block setting; `bamboo-how` also got `sub` and `numbered` settings).
3. **Ecoy study as copy ideas:** StefanBrain had Ecoy's how-it-works and results text as reference, not to copy.
4. **Results row in "Woven to Keep You Cool All Night":** `bamboo-split` gained Stat and Check blocks plus a heading and a
   source note. Heading "Proven Results for Hot Sleepers", 3 stat cards, 4 check items, footnote.
5. **Arrow infographics:** Ecoy's "arrow images" are the "What's included?" graphics with hand-drawn arrows. Ours are
   new: Kie drew text-free bases (a sage stack, a striped stack, a made bed; Ecoy's graphic only as a composition
   reference, no Ecoy text or labels), and `tools/infographics.py` draws StefanBrain's labels and arrows in the theme's
   fonts (Fraunces, Outfit), US units.
   - Files: `bamboo-info-included-solid.jpg` (MediaImage 47629375602906, on Solid), `bamboo-info-included-stripes.jpg`
     (47629375635674, on Stripes), `bamboo-info-features.jpg` (47629375668442, on both). Solid now has 82 photos, Stripes 74.
   - Their alt text starts with "All colours — ", and the gallery shows those photos for every colour (buy box Liquid and
     `bamboo.js` filter). They sit after each colour's own photos.
   - Text stays out of the top 13% of the image, where the theme's two badge pills sit.
6. **Brand name "Bamboo Sheets Co.":** header logo text, footer wordmark and copyright (schema defaults), `og:site_name`,
   the theme name, and the discount title (customers see it in the cart and at checkout). The discount's rules were
   re-read after the title change: still buy 1 get 1 at 100%, combines with order and shipping discounts, no end date.
   After the user's yes ("Rename both products"), both products' vendor is "Bamboo Sheets Co." and their SEO titles are
   StefanBrain's "Bamboo Sheet Set - Solid | Bamboo Sheets Co." and "Bamboo Sheet Set - Stripes | Bamboo Sheets Co."
   (SEO descriptions unchanged; both still DRAFT). `tools/build_products.py` uses the new vendor too.
7. **FAQ like Fleece:** `bamboo-faq` got an image beside the accordion (sticky on desktop, on top on mobile) and an eyebrow.
   "LEARN MORE" / "Frequently Asked Questions", 8 questions on Fleece's topics (wash, all seasons, why better than regular
   sheets, shrink, how long they last) plus fit, pet hair and the guarantee. Image: `bamboo-fur-cat.jpg`.

**Copy:** StefanBrain, `copy/05-stefanbrain-cooling-results-faq.md`. Five lines went back for unsupported claims
("thermoregulates", "generous sizing accounts for shrinkage", durability claims with no test, an airflow "lab rating" with
no test, "without slipping, bunching, or popping off"); the rewrites are what's on the page.

**Placeholders the owner must fill (theme editor → product template "bamboo"):**
- How Bamboo Keeps You Cool → column 1 → Proof line: "Q-max touch score of [lab figure]". Put in your own lab result.
  Ecoy's 0.389 is Ecoy's SGS test; it can go on our page only if it's the same certified fabric and you hold the report.
- Woven to Keep You Cool All Night → Stat blocks: value "XX%" shows as a dashed placeholder card. Enter your own survey
  percentages (not Ecoy's 96/91/63, which are Ecoy's customers). Results source note: fill [XX] and [Month, Year].
- If you have no survey yet, delete the three Stat blocks (and the source note); the check items can stay.
- Note the template builder overwrites these if it's run again; after you edit in the theme editor, don't rerun it.

**Checks (preview theme, Solid and Stripes, iPhone 13 and 1440 px desktop):** status 200, no page errors, no sideways
scroll; 4 new feature labels; how section heading, 3 steps and 3 proof lines; 3 placeholder stat cards, 4 checks and the
note; FAQ eyebrow, image and 8 questions; logo, footer wordmark and og:site_name "Bamboo Sheets Co."; the gallery shows 2
infographics for the default colour and still after switching colour (Sage → Black, Blooming Pink → Sand Stripe).
Before overwriting the templates, Shopify's copies were read back and matched the previous upload (no owner edits).
Note: `theme_bash`'s copy of this theme is stale (it shows the 12-18 files), so changes go through `themeFilesUpsert`.
Screenshots: `mobile-how-cool.png`, `mobile-results.png`, `mobile-faq.png`, `mobile-gallery-*.png`, `desktop-how-cool.png`,
`desktop-results.png`, `desktop-faq.png`.

## Size guide popup (2026-12-19)

Asked for: "make the size guide a popup … a smooth popup, not the one that jumps in your face … make it easy to close."

- Every "Size Guide" link (buy box, header menu, footer, and anything linking to `#size-guide` or carrying
  `data-open-size-guide`) now opens a popup instead of jumping down the page. No new copy: it reuses the size section's
  existing heading, intro and table. The only new text is the screen-reader label "Close size guide", in the same style
  as "Close cart" and "Close menu".
- **Phone:** a bottom sheet that slides up 28px while fading in (~0.35 s). The table turns into one card per size.
- **Desktop:** a centred card that fades in and rises slightly.
- **Closing:** the round X button, a tap outside the popup, the Esc key, or a swipe down on the sheet's top bar (phone).
  A short drag springs back.
- The page doesn't move: scrolling is locked while the popup is open, and the scrollbar gap is padded so nothing
  shifts. Focus goes to the X and returns to the link afterwards; Tab stays inside the popup.
- Reduced-motion users get no animation.
- The size table section further down the page is still there. To hide it, untick it in the theme editor: Sizes
  section → "Also show the size table as a section on the page". The popup works either way.
- **Bug fixed on the way:** on phones, the dark overlay behind the open menu sat on top of the menu links (the sticky
  header is its own stacking context), so tapping a link only closed the menu. `body.nav-open .hdr { z-index: 55 }`
  fixes it, and menu links now work.
- **Tested on the preview** (iPhone 13 and 1440px desktop): opens from the buy box, the menu, the header and the footer.
  Mid-animation opacity was about 0.5 at 110 ms. All four ways of closing work, and so does the focus trap. No change
  in scroll position, no sideways scroll, no page errors.
  Screenshots: `screenshots/mobile-sg-open.png`, `mobile-sg-opening.png`, `desktop-sg-open.png`.
- Files: `sections/bamboo-sizes.liquid`, `assets/bamboo.css`, `assets/bamboo.js` (uploaded to theme 189924475098;
  the theme is still unpublished).

## Footer logo removed, sheet-set upsells in the cart drawer (2026-12-19)

Asked for: "remove the logo from the footer" and "add other sheet set as upsells in the cart drawer '82% of customers
added another'".

- **Footer:** the giant "Bamboo Sheets Co." wordmark is hidden. New footer setting "Show the giant wordmark" (off by
  default); the tagline and copyright now sit under a thin divider. The header logo is unchanged.
- **Cart drawer upsells** (`sections/bamboo-cart-drawer.liquid` → `snippets/bamboo-upsell-card.liquid`, CSS and JS in
  `assets/bamboo.css` and `assets/bamboo.js`):
  - Shown under the cart lines whenever the cart has something in it. Heading: the owner's line, "82% of customers added
    another" (theme editor: Cart drawer → Upsells → Heading).
  - One swipeable card per sheet set (Solid and Stripes by default; "Products" picks others). Sets not yet in the cart
    come first.
  - Each card: photo, title, price and compare-at price, colour and size dropdowns, and the "+ Add" button. Picking a
    colour or size swaps the photo and price. A sold-out combination disables the button and shows the error line.
    After an add, the button says "Added!" and the drawer refreshes.
  - A card starts on the size of the set already in the cart (or "Size picked first", default Queen) and the first
    colour not already in the cart.
  - While the cart holds exactly 1 set, each card shows the gold tag "Your Free 2nd Set", because adding it triggers
    B1G1.
  - Labels by StefanBrain: `copy/06-stefanbrain-cart-upsell-labels.md`. Settings: "Show upsells in the cart",
    "Products", "Size picked first", and each label.
- **The 82% line is the owner's own number.** It is shown as given; there is no order data behind it yet, since the
  products are drafts with no sales. Keep it only if it can be backed up, or change it in the theme editor.
- **Tested:**
  - Offline (python-liquid render of the real section and snippet, with mock Solid and Stripes products): 1 set in the
    cart; 2 sets; a colour sold out in the cart's size; an empty cart; upsells switched off.
  - Ordering, picked colour and size, the free tag, the offer line, and the empty-cart and switched-off cases all came
    out right.
  - Live on the preview, phone: the sheet sets are drafts and can't go in a cart, so the test used a temporary drawer
    copy that counted the active Dust Mite Catcher as a sheet set. The real drawer was put back afterwards, and the
    test file is deleted. With 1 item in the cart, the offer nudge, the heading and the "Your Free 2nd Set" tag showed.
    Changing the dropdown updated the price. "+ Add" added it: count 2, and the offer line switched to "Buy 1 Get 1
    applied". The cart was emptied afterwards. No page errors, no sideways scroll; the footer has no wordmark.
  - Live on desktop: adding opened the drawer with the upsell card. The full desktop run was then stopped by the
    store's Cloudflare challenge, so the desktop look was checked offline (same 460px drawer).
  - Not yet seen live: the two-dropdown sheet-set card (offline render only, `screenshots/*-upsell-sheet-cards-mock.png`)
    and the brief "Added!" button state (the drawer refreshes about 1 s after an add).
  - Card layout: cards with colour and size put the two dropdowns side by side and give "+ Add" its own full-width row.
  - Screenshots: `mobile-upsell-live-1item.png`, `mobile-upsell-live-after-add.png`,
    `mobile-upsell-sheet-cards-mock.png`, `desktop-upsell-sheet-cards-mock.png`, `mobile-footer-no-wordmark.png`.
- Nothing was published: theme 189924475098 is still UNPUBLISHED, the live theme 189564485850 was not touched, and both
  products are still DRAFT.

## Pillowcase upsells in the cart drawer (2026-12-19)

**Why the cart wouldn't open.** It wasn't stock. Every variant has inventory untracked, the policy set to keep selling,
and shows as available. The cause is that the products are **drafts**: Shopify won't put a draft product in a cart
("Cannot find variant"). The cart will work, and the upsell cards will show, once the products are made active. The
owner chose to keep everything in draft for now.

- **New products (DRAFT, vendor Bamboo Sheets Co.):**

  | Product | Handle | ID | Colours | Photos |
  | --- | --- | --- | --- | --- |
  | The Bamboo Pillowcase Set - Solid | `the-bamboo-pillowcase-set` | `gid://shopify/Product/15485363126490` | 19 | 37 |
  | The Bamboo Pillowcase Set - Stripes | `the-bamboo-pillowcase-set-stripes` | `gid://shopify/Product/15485550624986` | 20 | 30 |

  - Each is a set of 2 at $29, compare-at $58 (the owner's price). Inventory is untracked and the policy keeps selling.
  - SKUs: `TBSC-PCS-*` and `TBSC-PCT-*`. Product type "Pillowcase Set". Tags `bamboo-pillowcases` and
    `style:solid` / `style:stripes`.
  - Pillowcases are **not** part of Buy 1 Get 1 (owner's choice). The discount still covers only the two sheet sets.
  - Photos come from Ecoy's pillowcase listings. Storage-bag packshots and photos with printed text were left out.
  - Build script: `tools/build_pillowcases.py`. Its source is `research/pillowcase-set*.json` and it writes
    `research/productset-*.json`.
  - Copy by StefanBrain (`copy/07-stefanbrain-pillowcases.md`): titles, descriptions, SEO, and the tag
    "Matches Your Sheets".
- **Drawer order:** pillowcase cards come first, then the sheet sets (owner's choice). A sheet set that's already in the
  cart still moves to the end.
  - New setting "Upsell product handles", default
    `the-bamboo-pillowcase-set,the-bamboo-pillowcase-set-stripes,the-bamboo-sheet-set,the-bamboo-sheet-set-stripes`.
  - Products picked in "Products" still replace that list.
- **Colour match:**
  - A pillowcase card starts on the colour of a sheet set in the cart when it stocks that colour. The names are the same
    in both (e.g. "Forest Green", "Sand Stripe"). It then shows the gold tag "Matches Your Sheets" (setting "Tag when a
    pillowcase matches a sheet set in the cart").
  - If the shopper switches to a colour that doesn't match, the tag hides.
  - Without a match, the card starts on the first colour not already in the cart, and no tag shows.
  - "Your Free 2nd Set" still shows only on the sheet-set cards, while the cart has exactly 1 set.
- **Tested offline** (python-liquid render of the real section and snippet, with mock sheet and pillowcase products):
  - 1 Solid set in the cart: Solid pillowcase on Sage with the tag. The Stripes pillowcase has no Sage, so it has no tag.
  - 1 Stripes set: the Stripes pillowcase matches.
  - 2 sets: both pillowcases match, and no free tag.
  - Matching colour sold out: falls back with no tag.
  - Pillowcase already in the cart.
  - Only a pillowcase in the cart: no offer line, and no free tag.
  - Empty cart; upsells switched off.
  - All came out right.
  - Screenshots: `screenshots/mobile-upsell-pillowcases-mock.png` and `desktop-upsell-pillowcases-mock.png`. Photos are
    blank there because the render used mock images.
- **Not tested live:** the store can't put draft products in a cart, and the drawer can't load draft products for the
  cards. After the products go active: add a sheet set, check the pillowcase card picks the same colour, and add one.
- Uploaded to theme 189924475098 only (still UNPUBLISHED): the drawer section, the card snippet, `bamboo.js` and
  `bamboo.css`. The live theme 189564485850 was not touched. All four products are still DRAFT.
