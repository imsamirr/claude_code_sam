# The Bamboo Sheet Company: bamboo cooling sheets (draft brand)

New brand on the **NaturalAway** Shopify store (naturalaway.com, ff0c5a-21.myshopify.com, USD). Everything stays in
**draft**: products are `DRAFT`, and the theme is unpublished. Brand name and domain from the user: The Bamboo Sheet Company /
thebamboosheetcompany.com. (The domain is not connected to the store; that is the user's step.)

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
- **Products** (both DRAFT, template suffix `bamboo`, vendor "The Bamboo Sheet Company"):
  - `gid://shopify/Product/15482247217370` `the-bamboo-sheet-set`: Solid, 25 colours × 4 sizes = 100 variants, 155 photos.
  - `gid://shopify/Product/15482241253594` `the-bamboo-sheet-set-stripes`: Stripes, 20 × 4 = 80 variants, 132 photos.
  - Each variant's image is its colour's first photo. Photo alt = `<Colour> — The Bamboo Sheet Set`; the theme filters the gallery by that prefix.
- **Discount:** `gid://shopify/DiscountAutomaticNode/1558080782554` "The Bamboo Sheet Company: Buy 1, Get 1 Free".
  - Automatic, all customers, from 2026-12-18 15:00 Toronto, no end date.
  - Buy 1 of either product, get 1 of either free, repeating.
  - Combines with order and shipping discounts only.
  - It's active, but it does nothing while both products are DRAFT.
  - Checked with draftOrderCalculate: `tests/discount-check-2026-12-18.md`. Shopify frees the cheapest sets.
- **Copy:** `copy/01-stefanbrain-product-page.md` (page) and `copy/02-stefanbrain-fixes-labels.md` (fixes, nav, labels, cart, footer).
  - StefanBrain project `proj_9356bd72a57446dda09079868c2a3cda`, chat `chat_8bc0177b99de4f5abb06f71a02ba55df`, session `bamboo-pdp`.
