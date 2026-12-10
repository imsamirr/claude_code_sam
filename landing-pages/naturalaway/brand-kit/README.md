# NaturalAway brand kit

Everything used on the NaturalAway product page (draft theme), in one place.
The zip `NaturalAway-brand-kit.zip` holds all files below, sorted into folders.

## Logo (`1-logo/`)
| File | Use on |
|---|---|
| `naturalaway-logo.svg/.png` | White or light backgrounds (main logo: green + sky blue) |
| `naturalaway-logo-green.svg/.png` | Light backgrounds, one colour |
| `naturalaway-logo-reverse.svg/.png` | Green or dark backgrounds (white + sky blue) |
| `naturalaway-logo-white.svg/.png` | Dark backgrounds or photos, all white |
| `naturalaway-mark.svg/.png`, `naturalaway-mark-white.svg/.png` | Icon only: social avatars, stickers, app icons |
| `naturalaway-favicon-180.png` | Browser tab icon (already set on the store) |
| `Figtree-variable.ttf` | Brand font (Google Fonts, free licence). Logo is Figtree ExtraBold (800). |

PNGs are transparent, 3039 px wide (logo) and 1020 px (icon). SVGs scale to any size; the text is outlined, so no font is needed.
Regenerate with `tools/make_logo.py` + `tools/render_logo.js`.

## Colours
| Name | Hex |
|---|---|
| Green (primary) | `#08673B` |
| Dark green | `#033E22` |
| Sky blue (accent, "Away") | `#3BA9E0` |
| Yellow (buttons, badges) | `#F9C904` |
| Light sky (backgrounds) | `#EDF9FF` |
| Mint (section backgrounds) | `#CCE2CD` |
| Ink (body text) | `#0B4A2C` |

## Images (all AI-generated with Kie.ai; no real customers)
- `2-product-packshots/`: box + cards (`na-g1`, used in the buy box), layer cutaway (`na-g3`), card in hand (`na-g8`), studio shots (`na-t1`, `na-t2`).
- `3-product-page-gallery/`: the 7 gallery slides in order (hero, card trio, 90-day badge, check-your-card steps, how it traps, layers, placement).
- `4-lifestyle-in-use/`: cards placed in bed, sofa, pet bed, light check, unboxing; how-it-works steps (`na-h1..h3`).
- `5-where-mites-live/`: sofa, pet bed, kid's bed with plushies, guest room.
- `6-people-with-product-AI/`: people holding the product (`na-u1..u4`, `na-why`) and the review photos (`na-r1..r5`). These are AI images: never present them as real customers.
- `7-cartoons-health-section/`: the 5 soft-3D cartoons and their 5 s silent loop videos.
- `8-other-page-assets/`: comparison images (spray, plastic cover, purifier), guarantee image, how-it-works video clips.

## Notes
- Card and box are sized like TrueClean's (card about 7.5 x 11 cm, box about 10 x 15 cm).
- Same claim rules as the page: no medical or symptom-relief claims, no "bites", no mite counts.
