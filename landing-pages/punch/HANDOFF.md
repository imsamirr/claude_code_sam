# Punch Artist Shop: handoff

## 2026-12-26: first build (unpublished)

Store: NaturalAway (`ff0c5a-21.myshopify.com`, naturalaway.com). The live theme was not touched.

### What exists

| Thing | Id / handle |
|---|---|
| Theme, unpublished | "Punch Artist Shop (draft)", `gid://shopify/OnlineStoreTheme/190204051674` |
| Preview | `https://naturalaway.com/?preview_theme_id=190204051674` |
| Collection | `punch-needle-kits`, `gid://shopify/Collection/514950136026` (smart: product type = "Punch Needle Kit") |
| Products | 20, handles `punch-<slug>`, ids in `tools/products-created.json` |
| Product template | `product.punch` (`templateSuffix: punch`) |
| Discounts | **not created yet** (see Open items) |

Products are ACTIVE and published to the Online Store channel, so their URLs resolve on the live store
(with the live theme's default product template, since `product.punch` only exists on the draft theme).
$39.95, compare-at $49.95, SKU `PAS-NN-30X30`, stock not tracked (continue selling).

### Brief

- Product concept and facts: HeyHobby (30×30 cm pre-printed numbered canvas on a wooden frame, 10 yarn
  colours, punch needle, threader, colour guide, QR video tutorial, hanging kit, gift box).
- Offer, as answered at intake: $39.95 / $49.95, buy 2 kits get a 3rd free, free shipping at 2 kits,
  30-day money-back guarantee, ships in 1–2 business days, delivery 8–14 days.
- Design: The Woobles' general look (cream, deep teal, aqua, pill buttons, flat). Only colour and type
  values were taken, from their CSS variables. Their site blocks automated browsers, so the product page
  layout was not seen; the structure here is a best reading and still needs checking against screenshots.
- Designs: 15 original designs (not HeyHobby's artwork), original Venice-at-dusk and coastal-porch scenes
  (the two attached paintings are by living artists), and three public-domain paintings adapted directly
  (Great Wave, Starry Night, Mona Lisa).

### Copy

StefanBrain wrote the page copy and UI labels (chat `chat_6e02371703f545b7be173cd51137b3df`, no project;
persona "Hannah, 33, screen-tired evening unwinder"): `copy/01-stefanbrain-page-copy.md`,
`copy/02-stefanbrain-ui-labels.md`. `tools/fill_copy.py` → `shopify-theme/tools/copy.json` →
`shopify-theme/tools/build_templates.py`.

Not StefanBrain's: product and design names, chip field names ("Skill level", "Time", "Finished size"),
screen-reader labels, image alt texts, the collection title "Punch Needle Kits", the why-section emoji,
the home page tab title (brand name only).

### Theme

Copied from `landing-pages/retra/shopify-theme`, prefix `punch`. Own layout `layout/punch.liquid`.
Templates: `index.json`, `product.punch.json`, `collection.json`. The Dawn copy's Replo `templates/index.liquid`
was deleted on the draft theme so `index.json` loads. Cart, search, policy and 404 pages keep the Dawn layout.
Everything is editable in the theme editor: section settings hold the copy, images and the cart-bar thresholds
(free shipping at 2 kits, free kit at 3).

Changes after the first upload go `theme_bash` → `theme_commit` on the theme and the same edit in this folder.

### Tested (preview, Playwright, iPhone 13 and 1440 px)

- Home, product (`punch-meadow-jug`) and collection return 200 and render in the punch layout; no page errors.
- No sideways scroll on any of the six page/viewport pairs (`scrollWidth - innerWidth` = 0).
- Quantity 3 → Add to Cart opens the drawer with 3 kits, reward bar full, upsell carousel showing.
- Cart total was $119.85 with no discount, because the discounts do not exist yet.
- Not tested: checkout, the other 19 product pages one by one, the newsletter form, sticky bar on a real phone
  (the preview bar covers it in screenshots).

### Open items

1. **Discounts.** The page and drawer promise "Buy 2 kits, get a 3rd free + free shipping", but no discount
   exists. Needed: automatic buy-2-get-1-free on the kits collection and automatic free shipping at 2+ kits,
   set to combine, then `draftOrderCalculate` checks for 1, 2, 3, 4 and 6 kits. Waiting on a start date.
2. **Reviews.** Rating line and review section are empty. The numbers given at intake (50,000+ makers, 4.9,
   10,535 reviews) match the competitor's and have no source for this brand, so they were not used.
3. **Videos.** The competitor page has four short loops (a montage and three steps). The theme has the four
   video slots with image fallbacks; no video was generated (it costs credits).
4. **Layout check** against The Woobles' product page needs full-page screenshots from the owner.
5. **Kit photos.** Some flat-lay images show more or fewer than 10 yarn skeins.
6. The competitor's "free gifts worth $18" banner was left out (not confirmed for this brand).
7. Theme is unpublished. Publishing replaces the NaturalAway live theme for the whole store.
