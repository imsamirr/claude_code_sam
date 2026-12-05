# Shopify lessons from the Retra-Shots and SolaSculpt builds

Each of these cost time once. Check this list before guessing.

## Themes and publishing

- **Load the Shopify `editing-themes` skill** (`use_skill`) before the first theme change in a conversation.
- **Unpublished theme:** `themeFilesUpsert` works. Body type URL pointing at a raw.githubusercontent link **pinned to the
  commit SHA** (the repo is public), or TEXT for small files.
- **Live (MAIN) theme:** `themeFilesUpsert` is blocked. Use `theme_bash` → `theme_commit` → `theme_publish` with
  `userConfirmed: true`, and only after the user said yes to publishing in this conversation. A blanket
  "approve everything" from the user counts; say so in the report.
- **`theme_bash` sandboxes can be stale.** A sandbox keeps its first snapshot and does not see `themeFilesUpsert` changes.
  `theme_screenshot` then shows the old page. Verify on the real storefront or preview link with Playwright.
- **`changed_on_shopify` conflict on publish** means the owner edited `settings_data.json` or a template in the theme editor
  after the sandbox snapshot. Fix: `themeDuplicate` the live theme, apply the edits in the fresh copy's sandbox, and ask the owner
  to publish it in admin ("Only agent-created themes can be published here" blocks publishing a duplicate from the API).
- **Never overwrite `templates/*.json` or `config/settings_data.json` wholesale on a live theme.** The owner edits them
  (real reviews, offer text). Splice: `sed`/`awk` with `index()` for literal matches (awk regex chokes on `{%`), or `jq`.
  Both files start with a `/* … */` comment block that breaks `jq`; strip it first.
- **Patch the repo copy and the live sandbox with the same script.** Write it once (heredocs for new blocks, sed/awk for
  splices, `grep -c` checks, `jq` schema validation), run it locally, then paste the same text into `theme_bash`. Compare
  line counts of the patched files on both sides.
- **Schema rules:** section `name` ≤ 25 characters; only one `product` setting per section; settings stored in JSON
  override new defaults (rename the setting id to force a new default).
- **Deleting a file:** `themeFilesDelete` is blocked; `rm` it in `theme_bash` and commit.
- **`themeFilesUpsert` is asynchronous and fails silently.** A file with a Liquid or schema error is dropped with no
  userError. After every upsert, check
  `theme(id){files(filenames:[...]){nodes{filename updatedAt size}}}` and confirm that `updatedAt` moved.
  - Causes seen: an empty `"default": ""` in a schema setting; a half-deleted `{% if %}` block left after an edit.
- **Upload order:** upload sections first, and templates once their new settings exist.
- **Video references:** a template that points at `shopify://files/videos/<name>` needs that video to be READY.
- **Liquid `for` variables can't be reassigned** inside the loop. Assign to a new name (`gl_raw` → `gline`) and `strip` it,
  or a leading newline ends up in a handle and throws "invalid url input".
- **Dawn duplicate as the base:** delete `templates/index.liquid` (theme_bash `rm` + `theme_commit`) or it shadows
  `index.json`. Static sections (header, footer, cart drawer) take their copy from schema defaults, so put the
  StefanBrain copy there.
- **CDN lag:** after publishing, `assets/*.js` can keep serving the old `?v=` for a while. Check the theme's file through
  the Admin API (`themes(roles:[MAIN]){files(filenames:[...])}`) before assuming the publish failed.

## Products, files, discounts

- Product: `productSet` (options + variants + media in one call), `publishablePublish` to the Online Store channel,
  `templateSuffix` set to the page's product template.
- Images: `fileCreate` from raw.githubusercontent URLs pinned to the commit SHA; sections reference them as
  `shopify://shop_images/<file>`.
- **Discounts don't stack the way you'd guess.**
  - Two automatic BXGY discounts whose items overlap don't both apply.
  - A discount with all `combinesWith` false drops out when another discount applies.
  - **Gift-with-purchase:** use hidden $0 gift products with a compare-at price, added by the cart drawer at a spend
    threshold. No discount is needed, so nothing clashes.
  - **Tiered buy-X-get-Y** (B2G1 + B3G2): one automatic BXGY each, both with `productDiscounts: false` in `combinesWith`.
    Shopify then applies whichever saves more for the cart. Keep `orderDiscounts`/`shippingDiscounts` true so codes and
    free shipping still work.
- **Verify prices with `draftOrderCalculate`** (`acceptAutomaticDiscounts: true`); it matches the cart. Batch with aliases.
  Admin GraphQL limits: document ≤ 16,384 characters, query cost ≤ 1,000 (each `draftOrderCalculate` ≈ 10, so ≤ 95 per
  call). `scripts/combo_batches.py` builds batches within both limits.
- Deprecated fields seen: `totalVariants` → `variantsCount`; `Publication.name` → `catalog.title`.

## Testing the storefront

- **Shopify preview bar:** on `?preview_theme_id=` pages, the `#PBarNextFrameWrapper` iframe covers the bottom of the
  screen and swallows clicks on sticky bars. Remove it in test scripts (`document.querySelector('#PBarNextFrameWrapper')?.remove()`).
- **Sticky elements in full-page screenshots** (a sticky gallery, say) show up wherever the last scroll left them and
  look broken. Either screenshot before scrolling, or make the element static if the reference site doesn't stick it.

- **Bot protection:** fast automated traffic from the container gets HTTP 429, first on page loads, then `/cart.js`.
  Plain `curl` can still get 200 while the headless browser is blocked. Never change the user agent or otherwise dodge
  it: that is evasion. Slow down: a fresh browser context per run, ≥ 8 s between runs, poll `/cart.js` every 2–3 s.
  When blocked, wait with `until node scripts/store_ok.js <url>; do sleep 120; done` in the background
  (it usually clears in 10–30 minutes).
- **A failed test run under throttling is not a theme bug.** Rerun that case alone on a fresh page and log every cart
  request's status before changing code. A 429 on `/?sections=` leaves the drawer stale and gifts unsynced.
- **Don't reuse one page for many adds with `/cart/clear.js` in between.** The drawer's own refresh can race the clear.
- **Name things carefully in test scripts:** `const URL = …` shadows the global `URL` constructor.
- **Screenshots:** `deviceScaleFactor: 2` for ones the user sees; `devices['iPhone 13']` for mobile; check
  `scrollWidth - innerWidth === 0` (no sideways scroll on mobile).
