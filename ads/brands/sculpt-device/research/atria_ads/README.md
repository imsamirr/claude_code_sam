# Competitor ads that ran 15+ days (Atria, pulled 2026-12-02)

- Gallery (previews, filters): https://claude.ai/artifact/8mQcuN2GE5uFVzm9MNEKYa
- `competitor_creatives_15plus_days.xlsx`: one row per creative (copies of the same image/video merged by image hash + video length), with an `=IMAGE()` preview column (works in Google Sheets and Excel 365), Atria ad ID, Meta Ad Library link, preview image, video file, landing page, days running, first/last seen, active flag, and a Summary tab.
- `competitor_creatives_15plus_days.csv`: same rows without the image formula.
- `competitor_ads_15plus_days_all.csv`: every one of the 14,096 ads, with its creative group.
- `scripts/`: the Open API pull (`min_days_running=15`, image + video, 329 calls) and the processing script.

Pages pulled: Sculpiflex (Try Sculpiflex, Dr. Christy Matis x2, Body Stories with Anna), Revomadic, Redu Sculpt, Nordic Sculpt (2 pages), DermaQ (Aubrey Hayes), INIA, Lifepro, Nomend, Capriccio (FIRMLY), SheVitality, Ascily.

Notes:
- Atria has no public per-ad web URL; use the Atria ad ID in Atria search, or the Meta Ad Library link.
- "Days running" is Atria's count for that ad. Static = image ads incl. dynamic-creative (DCO) image ads.
- Product tags for INIA, Lifepro and Revomadic are keyword-based from the landing URL and copy; mixed-product ads can be tagged wrong.

## SolaSculpt picks
The gallery has a "Pick for SolaSculpt" button and a notes box on every ad. Picks are stored in the
artifact's database, collection `picks` (doc id = Atria ad id; fields: competitor, format, title, body,
preview, video, meta, link, days, note, made, pickedAt). Read them with ArtifactData `list` on
https://claude.ai/artifact/8mQcuN2GE5uFVzm9MNEKYa; set `made: true` on a pick once its static is
rendered, and the card shows "STATIC MADE".
