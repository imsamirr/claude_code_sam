# Bamboo Sheets Co. PDP: handoff

## 2026-12-21: gallery images, comparison photos, Fabric & feel

**Store:** NaturalAway. **Theme:** "Bamboo Sheets Co. (draft)" `gid://shopify/OnlineStoreTheme/189924475098`
(unpublished; theme commit `eeb69ca`). Live theme 189564485850 was not touched. Nothing is published.

### Product media (Solid: `the-bamboo-sheet-set`, `gid://shopify/Product/15482247217370`)
- 125 new images, 5 per colour × 25 colours, all 2048×2048, in `images/solid/`:
  `bsc-solid-<colour>-1-main` (same bedroom base photo recoloured), `-2-closeup` (sateen macro),
  `-3-folded` (folded set + 4 callouts), `-4-fitted` (fitted corner), `-5-pillowcase`.
- Alt text starts "<Colour> — The Bamboo Sheet Set, …" so the gallery groups them by colour.
- Per colour, the order is the 5 new images, then that colour's older photos. Every variant's image is the new main.
- Older photos stay on the product as extra images.
- The two "All colours — …" images are at the end. **The gallery hides them for every colour** (old behaviour: in
  `bamboo-buybox.liquid` and `bamboo.js`, a thumbnail shows only when its alt prefix equals the selected colour). They
  can be shown by allowing the "All colours" prefix too. Before doing that, note the anatomy image says "Breathable
  Drape", which StefanBrain dropped from the chart because we have no airflow test.

### How the images were made (`tools/`)
- `recolor.py`: masks the teal fabric in one base photo and recolours it to each colour's Lab target
  (`colors_final.json`, sampled from each colour's own photo by `colors.py`, with manual tweaks).
- `overlay.py KIND IN OUT`: adds StefanBrain's callouts (`copy/callouts.json`) in Fraunces/Outfit.
- Bases:
  - main: real Reef Teal studio photo (`images/bases/base-room-reef-teal.jpg`);
  - close-up: real Merlot macro (rounds 1-2), generated matte teal macro (round 3);
  - folded, fitted and pillowcase: generated teal bases.

### Theme changes (draft theme)
- `sections/bamboo-compare.liquid`:
  - an image picker per column (`col_N_img`), shown above the column name;
  - a `footnote` setting.
- CSS is at the end of `assets/bamboo.css`.
- Comparison images are shop files: `bsc-cmp-bamboo|cotton|microfiber|linen.jpg` (`images/compare/`).
  The cotton, microfiber and linen ones are generated illustrations, hence the footnote.
- Template `product.bamboo.json`:
  - StefanBrain's chart rows ("Breathability" became "Fabric drape"), "Microfiber" spelling;
  - new "Fabric & feel" accordion (`acc-fabric`, first accordion);
  - badge "100% Viscose";
  - materials eyebrow "VISCOSE MADE FROM BAMBOO";
  - acc-2 first sentence fixed.
- All copy is StefanBrain's: `copy/01-stefanbrain-pdp-images-fabric.md`.

### Round 3 of the Solid images (2026-12-21, owner feedback)
Feedback: closer, slightly brighter, more comfortable and "cooling", then "look at Ecoy's and Cozy Earth's product
images; I don't want the material to just look like satin".
- `tools/rebuild.py` renders all 125 (`rebuild.py SCRATCH OUTDIR`). Round 2 had added a glossy sheen; round 3 removes it:
  - fold highlights are flattened so the fabric has a soft, low lustre (`--matte`, default 0.7);
  - a very fine grain gives a brushed, peach-skin surface (`--grain`, default 0.35);
  - the room is a touch brighter and cooler (`--airy`);
  - closer crops and the brighter colours from round 2 are kept;
  - on pale colours the dark headboard slot between the back pillows is lifted a little.
- New close-up base: a generated matte teal macro (StefanBrain image session `pdp-image-bases`,
  `images/bases/base-closeup-matte-teal.jpg`). It replaces the satin-drape Merlot macro, which looked like liquid satin.
- Product media was replaced in place with `fileUpdate` (same ids, names, order and variant links), from commit
  `ddbdf8b`. CDN files were checked against the renders.
- Before/after: `images/preview-before-after-r2-r3.jpg`.
- References: Ecoy's PDP gallery, and Cozy Earth's Bamboo Sheet Set gallery (viewed after cozyearth.com and
  cdn.tryatria.com were allowed on the environment). What Cozy Earth does:
  - grey-background stack and folded-piece silos;
  - warm, muted, tonal bedrooms shot low and side-on, with the flat sheet hanging over the bed edge;
  - macro "detail" crops with a soft but clear sheen, glossier than Ecoy's.
  Round 3 sits nearer Ecoy (soft, low lustre), as the owner asked. We don't have a side-on bed-edge drape shot yet.
- Copy note: the pillowcase callout still says "Silky, pre-washed sateen" (StefanBrain's). If the owner wants the
  wording to move away from "silky" too, send it back to StefanBrain.

### Not verified
- The storefront page couldn't be screenshotted: the product is a draft, so it returns a 404.
- The comparison header was checked in a local mock (`images/preview-compare-mock.png`).
- Check the page in the theme editor preview once the product is active.

### Next
- After the owner reviews the Solid set, make the same image set for Stripes.

## Round 4 of the Solid main images (2026-12-21): one real photo for every colour

The owner found round 3 "dull, colorless, and low quality" and picked the Burnt Orange photo **Image_1097**
(bouclé headboard, four pillows, rumpled flat sheet) as the main image for every colour.
- `tools/main1097.py` builds all 25 mains from `base/Image_1097.jpg` (no matte, no grain, no blur):
  - fabric mask from chroma and hue, minus the lit bouclé (light, low chroma) and the shadowed bouclé between the back
    pillows (found by its knobbly texture);
  - lightness mapped quantile-to-quantile onto each colour's own product photo (`tools/colors.py` SRC), colour from
    that photo's lightness bands, lit shade pinned to `colors_final.json`;
  - `MAIN_FIX` re-measures Caramel (tan, from Caramel2) and Eggplant (wine-plum) for the main only;
  - the orange light on the bouclé is neutralised; shadows next to the fabric follow the new colour's depth.
- Same media ids as before (`fileUpdate`), so gallery order and variant links are unchanged.
- The other four image types (close-up, folded, fitted, pillowcase) are still round 3.

## Round 5 (2026-12-21): all five photos of a colour show one colour; cleaner pillows; bigger text

Owner feedback on round 4: the mains are "way better", but the pale pillows looked AI or fake, the text has to be
readable for everyone, and the colours must be consistent across all Solid images.
- **One shade per colour:** `tools/colors_main.json` (lit sheet L, a, b measured from the approved round-4 mains).
  `main1097.py` and the new `tools/gallery4.py` (close-up, folded, fitted, pillowcase) both pin the lit fabric
  to it, so the five photos of a colour match (measured within 0.5 ΔE on the mains).
- **Pillows:** the base is a compressed JPEG, and stretching its orange shading into pale colours showed the blocks as
  a crinkly foil. The fabric lightness is now smoothed edge-preserving first, and the curve's gain is capped at 1.25.
- **Other four photos:** same recolour as the main (own-photo quantiles and colour bands); round 3's matte and grain
  are gone. Same teal studio bases (`gen/*.jpg`).
- **Text:** `overlay.py` type is bigger (chips 92px, labels 128px on 2048 = ~16px and ~22px on a phone). The folded
  photo is now heading, stack, then the four callouts in one column.
- **Theme (draft 189924475098):** the two gallery badges (`.pills`) now show on a colour's first photo only
  (`.stage.is-alt` in bamboo.js/css), because they covered the callouts at the top-left of the other photos.

### Desktop gallery crop fix (2026-12-21, theme commit e54441d)
On desktop (≥990px) the gallery was a flex row with `.stage { flex: 1 }`. A colour with 7+ photos made the thumb
column 640px tall, the stage stretched to that height (510×640), and `object-fit: cover` cut the left and right of
every photo, including the callout text. Now `.gallery` is a grid (76px thumbs + photo), the photo sets the row
height (square), the thumb column matches it and scrolls (`height: 0; min-height: 100%`), and `.stage img` uses
`object-fit: contain` so a gallery photo is never cropped. Checked in Chromium at 1024, 1280, 1440 and 1920 with 9
thumbs (stage stays square) and on the theme preview at desktop and mobile.

## Round 6 (2026-12-22): plainer fabric words, pet image, What's Included, fitted, guarantee stat, new sections

Copy: StefanBrain, `copy/02-stefanbrain-round6.md` (verbatim; persona The Overheated Waker, pet image The
Pet-Sharing Overheated Waker). Draft theme 189924475098 commit 096ce58 (not published).

- **"Viscose"** out of the marketing slots: badge "400TC Sateen", close-up callout "Silky plant-based fibers",
  materials eyebrow/body, How col 2, Fabric & feel first paragraph, FAQ qa-4/qa-6, footer tagline. The legal name
  "viscose/rayon made from bamboo" stays in the "What Bamboo Sateen Is" accordion (FTC bamboo rule).
- **Gallery, per colour (25):** 1 main, 2 close-up (new callout), 3 What's Included (new layout, replaces "Built for
  hot sleepers"), 4 fitted underside with icon callouts (new StefanBrain base), 5 pillowcase, **6 pet-friendly (new)**,
  then supplier photos. Images replaced in place with `fileUpdate`; pet images added and reordered after the
  pillowcase. The old all-colours supplier "What's Included?" image (MediaImage 47629375602906) was unlinked from the
  product, file kept in Files.
  - New bases: `images/bases/base-fitted-underside-reef-teal.jpg`, `base-pet-reef-teal.jpg` (StefanBrain
    create_images runs f9c4600e…, 7f5d99be…). Scenes `fitted2`, `pet` in `tools/rebuild.py`; the pet scene uses
    `pet_mask` + `unmix_edges` in `tools/gallery4.py` so fur edges don't halo on light colours.
  - Layouts `fitted2`, `pet`, `included` in `tools/overlay.py`; text in `copy/callouts.json`.
- **Buy box:** claim box under Add to Cart: seal (100 / NIGHT / MONEY BACK GUARANTEE) + "Less than 1% of customers
  claim our Money Back Guarantee" (settings claim_text, seal_*). The 1% figure is the owner's: confirm it is real
  before publishing.
- **Sections:** "Sleep on Them for 100 Nights" replaced by **Naturally Soft & Smooth** (bamboo-split, now has an
  optional button; photo Image_1272 supplier Dusk). Woven section photo is supplier Image332 (model on navy sheets).
  Comparison column 1 photo = Burgundy close-up `bsc-cmp-bamboo-burgundy.jpg`.
- **"01/02/03"** in How: not in the draft theme (no counters or numbers in markup, CSS or images); likely an old
  cached view.
- Preview: `images/preview-round6.jpg`.

## Round 7 (2026-12-23): Fleece-style Materials section, cooling cards, bamboo-sateen skill

Copy: StefanBrain, `copy/03-stefanbrain-round7.md` (verbatim; persona The Overheated Waker).

- **Materials section** (template key `soft`, replaces "Naturally Soft & Smooth"): modelled on The Fleece Company's
  MATERIALS block. Full-width split, photo to the left screen edge (square, no rounded corners), white background,
  eyebrow "MATERIALS", heading "400TC Bamboo Sateen, Cool From Night One", one paragraph that names the fiber as
  "100% viscose made from bamboo" (FTC) with a plain translation. Button removed, as StefanBrain recommended (the
  sticky bar handles add to cart).
  - `bamboo-split` gained a `bleed` checkbox ("Full-width (image to the screen edge)"); CSS `.split--bleed` at the
    end of `assets/bamboo.css`.
  - Photo: StefanBrain create_images run 27ccc837… (session `pdp-image-bases`): sage sateen sheet beside fresh
    bamboo stalks. Shop file `bsc-materials-bamboo.jpg` (MediaImage 47732303364314), repo
    `images/bases/bsc-materials-bamboo.jpg`. The second candidate (MediaImage 47732303397082, `content_*.jpg`) is
    unused: a clean-up candidate.
  - The Woven section (`materials`) now has its image on the right so the two splits alternate.
- **How section** kept (3 cards, same photos), rewritten around how the sheets cool, using Ecoy's "How bamboo keeps
  you cool" as the structure: eyebrow "WHY IT SLEEPS COOL", heading "How Our Sheets Keep You Cool", cards "Cools
  Warm Skin Right Away" / "Keeps Dampness Off Your Skin" / "Light Feel Without the Bulk". No numbers or lab claims.
- **Skill:** `.claude/skills/bamboo-sateen/SKILL.md` points future threads at the research, claims rules,
  StefanBrain ids, Shopify ids and the image pipeline. New threads only load it once this branch is merged to the
  default branch (or a session starts from this branch).

## Round 8 (2026-12-23): Miracle-style feature list replaces the Materials section

Copy: StefanBrain, `copy/04-stefanbrain-round8.md` (verbatim; persona The Overheated Waker).

- Owner: "Can you add this section instead? Remove Materials section", with a screenshot of Miracle's "Your Best
  Night's Sleep, By Design" block (https://www.miraclebrand.co/products/miracle-sheet-set).
- The round-7 Materials split (template key `soft`) is removed from the template. Its photo file
  `bsc-materials-bamboo.jpg` stays in Files; the `bleed` option stays in `bamboo-split` for later use.
- New section `sections/bamboo-features.liquid` (template key `features`, right after the buy box): serif heading,
  rows as blocks (icon select: snowflake, weave, mattress, shield, drop, moon, leaf; title; text), photo picker,
  "Photo on the left" checkbox. CSS `.feat` at the end of `assets/bamboo.css`. Light warm background (#FBFAF7).
- Heading "Cooler, Softer Sleep From Night One"; rows: Cool Comfort for Hot Sleepers / Silky From Your Very First
  Night (carries "100% viscose made from bamboo") / Deep Pockets That Stay Tucked / 100-Night Full-Refund Trial.
  Miracle's silver, 99.7% and OEKO-TEX claims were not used.
- Photo: supplier `Image333.jpg` (model on Oatmeal sheets).
- The Woven section (`materials`) has its photo on the left again so it alternates with the new section.
- Mobile: the photo sits directly under the heading, rows below it (owner request); desktop keeps the photo
  beside the text (CSS grid areas, `.feat__txt` is `display: contents`).
- Draft theme commit after this round; not published.

## Round 9 (2026-12-23): looping cooling videos, cooling-in-bed section, dermatologist card

Copy: StefanBrain, `copy/05-stefanbrain-round9.md` (verbatim; persona The Overheated Waker).

- Owner's asks: (1) the cooling 3-grid like Ecoy's animated cards; (2) a section that shows the cooling while
  someone sleeps on the sheets (reference: woman on navy sheets with a blue light wave); (3) a dermatologist
  section for Dr. Sarah Adams, MD (reference: Miracle's "Why Dermatologists Love These Sheets" card).
- (1) The existing "How Our Sheets Keep You Cool" cards were upgraded rather than duplicated: each card now has a
  square looping video and a small pill tag (no numbers, per round 6). `sections/bamboo-how.liquid` gained the
  block settings `video` (Files name or https link), `poster`, `tag`; the image is the fallback.
- (2) New `sections/bamboo-video-split.liquid` (template key `sleep`, right after `features`): looping video,
  eyebrow, heading, richtext, check-line blocks, a small note under the video, "Video on the right" option.
  The note reads "Blue glow is illustrative only, not a measured temperature drop." (StefanBrain).
- (3) New `sections/bamboo-expert.liquid` (template key `expert`, after `compare`): photo, eyebrow, heading,
  quote, name, credential, disclosure. **Hidden on the storefront until the quote is filled in** (shows a
  reminder only in the theme editor). Heading "What Dr. Sarah Adams, MD Had to Say". Waiting on the owner for her
  exact quote, photo, credential line, written consent, and whether she was paid or given product.
- Shared snippet `snippets/bamboo-loop-video.liquid` (muted, loop, playsinline, poster); `assets/bamboo.js` plays a
  video only while it is on screen and keeps them still for reduced-motion users.
- Videos: AI-generated with StefanBrain's video tool (Seedance 2.5, 720p, 5 s each, 0.084 video minutes each;
  5 used = 0.42). They are illustrations, not footage of a test. Compressed to ~0.15-0.27 MB each and kept in
  `videos/` with posters; Shopify Files: `bsc-cool-card1-web.mp4`, `-card2-`, `-card3-`, `bsc-cool-sleep-web.mp4`
  and the `-poster.jpg` images. The full-size originals (`bsc-cool-card1.mp4` etc., 6-10 MB) are in Files too and
  can be deleted.
- Card 1: cool shimmer over teal sateen; card 2: water droplet soaking into teal sateen; card 3: sage sheet floating
  down onto a bed; sleep: woman on navy sateen with a pale blue glow (text-to-video; not a real person).
- The Woven section (`materials`) moved to photo-right so the page keeps alternating.
- Order: buybox, features, sleep, materials, how, compare, expert, reviews, faq, sizes.
- Video tool notes: `first_frame` from a raw GitHub or Shopify CDN image is rejected; `image_mode: reference` and
  pure text work. The video host (cloudfront) is blocked here: pull outputs into Shopify with `fileCreate`
  `contentType: FILE` (VIDEO type rejects the signed URL), then download from cdn.shopify.com.
- Draft theme commit after this round; not published.

## Listicle page (2026-12-23): "7 Reasons Hot Sleepers Are Switching to Bamboo Sateen"

Copy: StefanBrain, `copy/06-stefanbrain-listicle.md` (verbatim; persona The Overheated Waker).

- Owner: "create a new page now that's the exact same format and listicle as this muslin blanket brand?
  https://thefleececompany.com/pages/ltc-muslin-7r But for our Bamboo sheet". Same format (bars, bold headline +
  TL;DR, check-mark comparison table, 7 numbered reasons with photo left, review + offer card after reasons 3 and 7,
  black footer with disclaimer); our own wording.
- Draft theme: `layout/bamboo-lp.liquid` (no header, cart drawer or site footer), template
  `templates/page.bamboo-listicle.json`, sections `bamboo-lp-bars` (top line, optional real countdown, red link bar),
  `bamboo-lp-hero` (headline, TL;DR, table: 3 columns + row blocks with checkboxes), `bamboo-lp-list` (blocks:
  reason with photo or looping video, review card, offer card; any order), `bamboo-lp-footer` (brand, menu,
  disclaimer). CSS `.lp-*` at the end of `assets/bamboo.css`; countdown JS in `assets/bamboo.js`.
- Shopify page `gid://shopify/Page/169510928602`, handle `bamboo-sheets-7-reasons`, **unpublished**, template
  suffix `bamboo-listicle`, meta description set. Preview before the theme is live:
  `/pages/track-order?view=bamboo-listicle` on the draft theme.
- CTAs link to `/products/the-bamboo-sheet-set` (the product is still a draft, so the link 404s until it's active).
- Left out on purpose, until real: review cards (hidden until a real quote is entered), review count, units sold,
  "Sell Out Risk"/stock lines, % off. The countdown shows only if a real sale end time is entered in the editor.
- Photos: Image332 (r1), card-2 droplet video (r2), Image333 (r3), Image334 (offer 1), sage fitted (r4), burgundy
  main (r5), sleeping video (r6), matcha What's Included (r7), Image_732 (offer 2). Supplier Image338/339/756/771
  are not used: they have "Breathable" printed on them.
- Prices checked Dec 23: Cozy Earth bamboo sheet set page shows $270 (reason 5 says "on its site today"; recheck
  before ads run); Quince showed $100, so it's not named.
- Draft theme commit; not published.
