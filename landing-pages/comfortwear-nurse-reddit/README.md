# ComfortWear: nurse Reddit-thread lander

An advertorial styled as a Reddit thread (modelled on OrthoFit's `wtbcs-reddit` and The Grounding Co's `/pages/reddit`)
for **Persona 1, the hospital nurse on 12-hour shifts ("The Shift Survivor")**.

| File | What it is |
|---|---|
| `index.html` | The page: one self-contained HTML file plus `images/`. Paste it into a Shopify page template or host it anywhere. |
| `copy.json` | Every word on the page, written by StefanBrain ([chat](https://stefanbrain.com/chat/bd86591a-6498-4fa4-814d-0e9abb9b6f5e)). `copy_sb_v1.json` is its first draft, before the rules fixes. |
| `build.py` | Renders `copy.json` + `photos.json` into `index.html`. Run `python3 build.py` after any copy change. |
| `photos.json`, `images/` | Thread photos, plus product photos from the live product page (`images/pdp/`). |
| `photo_prompts.json`, `fetch_sb_photos.py` | Photo briefs. The four thread photos were made with StefanBrain's image tool (`create_images`) and downloaded with `fetch_sb_photos.py`. `gen_photos.py` is an OpenAI alternative, but that key was out of credits on 2026-12-02. |
| `previews/` | Screenshots: desktop top, desktop scrolled (sticky product card) and the full mobile page. |
| `reddit_research_nurses.md` | How nurses talk about work shoes on Reddit: hooks, pain language, rituals, brands and objections. |

**Every CTA** links to `comfortorthowear.com/products/non-slip-ortho-stretch-cushion-shoes` (Non-Slip Healthcare Worker
Ortho Stretch Cushion Shoes, $59.95, compare-at $150) with `utm_source=advertorial&utm_medium=lander&utm_campaign=nurse_reddit`.

## Layout

- **Desktop:** a fake subreddit header, the OP post (marked *Sponsored*), and 13 top-level comments with OP replies. The right sidebar has About Community and a sticky product card.
- **Mobile (≤960px):** the sidebar is hidden, a "Promoted" product card sits after the thread, and a sticky orange buy pill appears after 500px of scroll.
- There is no Reddit logo or wordmark, and the footer has an advertisement disclosure.

## Open items before launch

1. **Guarantee mismatch:** this page says 30-day money-back guarantee (the current approved claim), but the product page itself still says "45-Day Wear Test". Align one or the other.
2. **Free shipping:** it's in the current ads and on this page, but I couldn't confirm it on the product page. Check it's live.
3. **Testimonials:** the thread is a composite, and the footer says so ("an amalgam of real customer experiences"). Before scaling, swap in or match quotes to real reviews (Trustpilot or the survey) so every comment is backed by a real customer experience.
4. Lines to keep an eye on (StefanBrain kept them after review): "zero heel slipping" (sizing is the #1 complaint) and "Got reimbursed in four days" (FSA timing varies by plan).
