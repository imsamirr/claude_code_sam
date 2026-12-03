# Comfort Wear static taste profile (learned from the approval board)

Source: approval board https://claude.ai/artifact/4QCAWfhkzxk499hKT9k8dE (db collection `decisions`),
first round 2026-12-03: 100 inspirations shown, 31 approved, 69 not approved. Update this file after
every board round: add the new approvals/rejections, keep the counts, and refine the rules.

## What the user approves (build more inspiration like this)
- **Designed DR statics from footwear competitors** (Hike, ComfoFeet, Stepprs, Flux, Orthofeet): clear
  headline + big product hero + benefit icons/checks or tags + offer line/badge. Approved: Hike "Lowest price
  of the year" (K01), "Made for slow, cozy days" lineup (K03), serif "Goodbye X. Hello Y." (K06), "Try them
  risk-free" warm brown + checks (K07), "Designed for heavier women" (K08), "She raised you" gift (K10), "Cozy
  from the inside out" (K11), "Never returning at this price" (H01), winter shoe + 4 tags (H13), two-panel
  split statement (HKe); ComfoFeet "Best gift for Dad" (K22), hands holding pair up + sale headline (K23),
  "The shoe for big guys over 200 lbs" (K24), "Steady from step one" outdoor + checks (K26), shoe + 3 detail
  crops (CFc), quote headline + burst + icons (CFd); Hollow question headline + icon cards (W03), crowd scene
  "Never X again" (W09), "The X that do it all" feature list (W12).
- **Direct audience callouts, especially plus-size**: "the shoe for women over 250 lbs" (user: "be
  aggressive in the weight claim"), "Most shoes are made for skinny people, these support your weight"
  (WAMA "Most X is Y. Yours doesn't have to be." format, N30). Nurses and heavier women are the strongest.
- **Comparison / us-vs-them**: split X vs check (N13 fake vs real) — user wants named rivals shown
  (Amazon knockoff, Skechers with logo blurred, Hoka), Hike "Ditch the X" style.
- **HSA/FSA**: Canopy "FSA dollars expire soon" gift scene (F02), Luna benefit kicker over action photo
  (F12), Flux "Your HSA/FSA just found…" (F14), NuFACE minimal FSA question (N25).
- **Product-as-hero visual metaphors**: product floating on clouds (N18), product + 3 feature pills (N22),
  two-word headline + giant % (N28).
- **A few native/bold formats with a clear message**: billboard/OOH "PSA" mockup (K17), stick-figure meme
  (K19), handwritten sign held up by a person (N37).
- User notes pattern: "make it the same as them, same headline too, but with our shoes" → when the user
  says this, copy the reference layout AND headline structure closely; StefanBrain adapts the words only as
  far as our claims rules require (tell the user what had to change).

## What the user does NOT approve (stop adding these to the board)
- **Pure lifestyle / luxury / editorial minimal with no DR structure**: Brooks moody close-up (N03), Status
  luxury scene (N01), Peak Design / WalkingPad / Orthofeet plain product cards (N51, N53, OF2), BloomChic
  model shot (N12), Faherty-style lifestyle, Scholistico serif bundle (N55), FaceTub ritual (N56).
- **Candid UGC photos** (break room, selfie, couch, hospital visit): N21, N46, N49, N52, N10-style.
- **Document/interface gimmicks**: order summary (N08), receipt, logbook/notes (N29), quiz buttons (N07),
  timeline "what happens in 90 days" grids (N27), x-ray clipboard (N36), editorial listicle (N50),
  "X vs Y vs Z which wins" test page (N34).
- **Handmade/paper props on product**: sticky notes (N05, W02, N26), torn paper (W04), handwritten box lid
  (S10), collage + sale burst (W06).
- **Soft gift still-lifes**: product box on a vintage chair (E05, E07), pile + banner (E10).
- **Holiday novelty**: Santa-styled product + price (K15), stocking + chat bubbles (K18).
- **Letters/apologies this round** (S04) and quote-only color-field ads (N33, N38, N42), emotional
  medallion gift line (N60), "Before/after split photo" (N06), giant price stack (N23, N04), "$X per pair"
  lineups were already made earlier.
- **Travel-only stories without a product/offer frame**: cruise "7 days 7 ports" (K25) and editorial
  travel listicles were not picked; travel works when shown as a crowd/park scene with a strong line (W09).

## Board-building rules (from this profile)
1. At least 60% of a board: designed product-hero DR statics from footwear/comfort competitors and
   adjacent health brands (headline + product + icons/checks/tags + offer).
2. Always include: 3+ plus-size callouts, 3+ comparison/us-vs-them, 3+ HSA/FSA, 2-3 bold native (billboard,
   stick-figure meme, handwritten sign).
3. Max 5% of a board from the "does not approve" list, only when a format is clearly new.
4. Never re-show an inspiration id already on a past board (keep `seen_ids` in the board README).

## Watch list: brands the user approved (user rule 2026-12-03)
"For the brands I approved, their newly released static formats I am always open to receiving new ideas."
Every new board FIRST pulls statics these brands launched since the last board (Atria `inspo_ad_search`,
scope advertiser, `launched_after` = last board date, images, collapse_variants), filtered by the claims rules
and this profile, then fills the rest from other sources. List + advertiser ids: brand.json
`program.board_watch_brands` (resolve missing ids with `inspo_advertiser_resolve` and save them). Add a brand
whenever the user approves one of its statics; drop it only if the user says so.
Current: Hike Footwear, ComfoFeet, Stepprs, Hollow Socks, Flux Footwear, Canopy, The Luna Zone, NuFACE,
Boxhero, NanoRevive, Uqora, WAMA, Resilia/Blood Pressure Daily, biocol labs.
