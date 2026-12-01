# DentalPULSE: creative research (Oct 2026)

Sources: Atria (account "Dentalpulse": current winners, rising, inspo, seasonal, lifetime winners/losers in `data/`),
the post-purchase survey (about 165 responses, May 4 to Oct 11 2026; only aggregates and short anonymous quotes kept
here), the product pages, and competitor positioning (Zima Dental, Sonic Dental, oPro, GuruNanda, Novapod).

## 1. What's winning now (last 30 days, ≥$300 spend, ROAS ≥1.8): 15 ads

| Theme | Example (headline) | Spend | ROAS |
|---|---|---|---|
| Lab/comparison video ("we tested 7 pods") | "6 of 7 pods can't remove bacteria" / "6 of 7 pods leave live bacteria" | ~$17.5k across 7 ads | 1.8–3.7 |
| "You've been lied to" (brush + tablet is outdated) | VID_DEN24 | $4.5k | 1.97 |
| Native advertorial static (Ray, 71, retired machinist; "$2,400 dentures quote vs a drawer of receipts") | "read this before you consider ultrasonic cleaners" | $3.4k (2 ads) | 2.9–3.0 |
| Rankings bar chart static | "Top 7 Ultrasonic Cleaners for Dentures" | $0.7k | **3.28** |
| Anti-tablet ("evil Polident", nostalgia) | DEN226 | $1.0k | 1.91 |
| Offer static | "40% Off + Free Gifts" / "Half price today only" | $1.6k | 1.9–2.1 |

Takeaways:
- **Dentures carry the account.** Almost all spend sends traffic to the denture listicle. Night guards, retainers and aligners are under-tested, which is the room for big swings.
- **Comparison framing wins**: "we tested them so you don't have to", ranking charts, kept-vs-returned receipts, us-vs-them. Survey switchers (about 15% already owned another pod) confirm the pain.
- **Lo-fi native beats polished.** The advertorial static and the receipts photo outperform the designed offer tiles.
- Anti-tablet works as a second pillar: most buyers come from Polident or other tablets plus a brush.

## 2. Survey: who buys and why

- **Appliance**: dentures and partials about 55%, night guards about 22%, retainers about 13%, aligners/Invisalign about 6%, plus sleep-apnea, snore and tongue devices.
- **Age**: mostly 60+. Night guard owners skew 50–60. A few retainer and aligner owners are 20–30.
- **Before**: tablets (Polident, Efferdent, Steradent) plus a brush dominate. Others: hand soap, toothpaste, vinegar, peroxide, and another ultrasonic pod (Amazon, Zima, Novapod, "a cheaper version").
- **Reasons to buy**: bacteria (by far the top), yellow stains, food debris, smell, plaque/tartar, adhesive residue.
- **Frustrations, in their words**: "You could still see food on the denture"; "Half the time when I took them out in the morning they still hadn't cleaned them properly"; "Time consuming getting old adhesive off"; "My old night guard looked gross yellow and cloudy"; "Tablets made the retainer fragile"; "Always seeing something, like a film, left on my appliance even after brushing."
- **Objections**: price (most common, especially on a fixed income), skepticism ("too good to be true", "fake reviews", "every brand is the same"), "where is it made", and doubt after other pods failed.
- **Wins, in their words**: "Now it is as white as when I first got it! My husband noticed they were white again"; "My retainer is clear again!"; "Retainer clear not milky"; "No white film!"; "Much cleaner without scrubbing"; "Certainly cleans all the residue from denture paste"; "My night guard is noticeably cleaner and brighter"; "No more smell."
- **Who noticed**: mostly "no one" (it's private). When someone did, it's a husband, wife or grandchildren, so spouse proof is believable and rare.

### Negatives to design around (1–3 ratings)
- **Old yellow night-guard stains not removed** (several mentions). Don't promise to reverse set-in yellowing. Frame as preventing buildup and getting clearer over time.
- **"No difference from my $30 Amazon pod" / "every brand is the same."** The comparison angle has to show why this one is different (power, build, daily use), not just say it.
- **Noise** ("loud screeching"), **doesn't heat the water**, **upper denture or apnea device doesn't fit** (push Pod Max for big appliances), and units dead on arrival or not received.
- **Feeling misled by ads** ("does not come out as clean as in the advertisements"). Keep visuals believable: realistic appliances, no miracle before/afters.

## 3. Competitors (positioning only; never named or shown in ads)
- **Zima Dental (Dental Pod / Pod Pro)**: the category leader. "UK's first", 42–47 kHz plus UV, award badges, about $140–170. Weak spot per reviews: stains on older appliances.
- **GuruNanda**: cheap ($9–30) 45 kHz plus UV, three cycles, sold with foam. It appears in DentalPULSE's own competitor video.
- **oPro / Sonic Dental / Novapod**: sports-guard and aligner-focused pods. Novapod ("Ultra Duo") appears in the survey as a previous cleaner.
- **Gap DentalPULSE can own**: dentures plus every other appliance in one device; tap water only (no tablet subscription); "built to run every day" (durability is the category's top complaint).

### Ad library (Atria inspo, rising image ads in the last 30 days; `data/inspiration_raw.csv`, 288 ads)
- **Zima Dental** is running "The $30 version breaks in a month. The Dental Pod doesn't." (durability) and "Trusted by 20,000+ Dentists." Our durability and switcher angle has to be sharper and more visual: receipts, kept-vs-returned, real fails from the survey.
- Implant clinics ("Done with dentures?", "No more dentures") target the same 60+ feed. Counter with "keep the dentures you paid for looking new."
- Oral-care DTC brands (Hismile, Boka, LIVFRESH, The New Find) win with bundle offers ("Buy 3, get 5 free"), "the last breakthrough was in 1914" history hooks, and dentist-formulated framing. The history hook matches our own DEN226 nostalgia winner.

## 4. Personas (brand.json → personas)
- **Winning:** denture_wearer, switcher.
- **Grow (big swings):** night_guard, retainer, aligner, denture_caregiver.
- Every batch covers all four appliance types.

## 5. Claims and mix (user, Oct 11)
- **Approved; use aggressively:** "Eliminates 99.9% of bacteria", "clinical-grade", "42,000 Hz", "6 of 7 pods leave live bacteria (90-day lab test of 7 leading cleaners)", star ratings ("Rated 4.8/5", no counts), "tap water only, no tablets".
- **Approved later on Oct 11:** dentist endorsements (no counts), the Clinicians' Choice badge, the 120-day money-back guarantee, and the 40% OFF sale at $99.95 (current price).
- **Still unconfirmed, keep out:** shipping promises, customer/unit/dentist/review counts, a strike-through "was" price, other awards and press logos. The source list is brand.json → `approved_claims` and `claims_to_avoid`.
- **Appliance mix for every batch:** 50% dentures, 25% night guards, 25% aligners/retainers.
- **The enemy is the old routine, named directly:** toothbrush, Polident and Efferdent tablets, vinegar, bleach, soap, peroxide, denture cup. Competitor pods stay unbranded.

## 6. Competitor and dental-brand ads (Atria ad library, `data/competitor_ads.csv`, 870 ads)
Pulled with `atria_pull.py competitors` (brand.json → `competitor_brands`). Longest-running (= still paying) formats worth borrowing:

**Ultrasonic pods**
- **Zima Dental:**
  - "$60 value, on us" bundle tile (71 days).
  - "Ultimate Retainer Care" product-pattern bundle (48 days).
  - "Star of the clean girl starter pack": a numbered flat-lay of lifestyle items with the pod in the middle (18 days).
  - A woman holding up a yellow retainer vs a clear one, labeled "Before / After Zima" (11 days).
  - "Never Brush Your Retainer Again" with a feature icon list.
  - An incoming-call screen, "An exclusive offer is calling…", with decline "Stained retainers?" and accept "Clean + protected?".
  - "3x sold out / back in stock" scarcity.
  - Copy hooks: "Soaking your aligners in a cup isn't cutting it", "Does this look silly? So is brushing your retainers with a toothbrush", "This is why cleaning tablets won't finish the job".
- **Sonic Dental:**
  - Dark purple premium sale tiles with the device held on a palm under a glow ring, "Limited Time Sale" (115+ days).
  - "Der Unterschied?": hands bursting through paper holding a yellow vs a clear aligner, with a 03:00 timer.
  - "Brushing misses. Ultrasonic doesn't. Dentist-approved. Clinical-grade."
  - An "as seen in" press bar and big social-proof numbers.
  - Their best video has run 541 days: "New Year. Clean Start." (bundle).

**Other dental DTC brands**
- **Hismile:** "DO NOT F*CKING DO THIS" shock headline over a gross mouth close-up, a fake cart screenshot ("10 lip balms for $18??"), "Buy 3 get 2 free" bundles, and a price-challenge headline ("try find a better toothbrush for only $24.99").
- **LIVFRESH:** "Bad breath problem? Dentists say it's hiding below the gumline", a "LIVFRESH HELPS" icon diagram around the product, a review quote card over the product family, and "Buy 2 get 1 free".
- **Boka:**
  - A timely callout: "Using GLP-1s? Bad breath? We got you."
  - A stat claim: "Removes 7x more surface stains than an ordinary toothpaste."
  - Clean, minimal bathroom product photography.
- **Invisalign:** big split before/after faces with blue "before / after" bars, and an "FSA/HSA balance?" money angle.
- **GuruNanda:** "BETTER THAN A WISP." naming the incumbent, a giant number ("70"), and "Trusted by dentists. Loved by TikTok."
- **Cocofloss:** a wall of real Instagram comments begging for a restock (demand proof).
- **Smyle / usmile:** cart and checkout screenshots with the deal applied, seasonal scenes ("Pocket Clean for Fall"), and "Buy 1 get 1 free".

**What to take:**
1. Name the incumbent and beat it. "Better than Polident." "Brushing misses. Ultrasonic doesn't."
2. Before/after held up in hand: yellow vs clear, cloudy vs clear, stained denture vs white.
3. A shock or gross-out headline over a macro close-up ("Do NOT soak your dentures in this").
4. Native UI frames: incoming call, cart screenshot, comment wall, order confirmation.
5. A premium dark "hand + glow" product tile for offers.
6. A starter-pack flat-lay ("the denture wearer's starter pack").
7. Big-number typography (99.9%, 42,000, 6 of 7).
8. A timely callout (GLP-1 bad breath, holiday visits, New Year clean start).

## 7. Top-impression statics in the category (Atria, sorted by most impressions, Oct 13)
Pulled with `atria_pull.py competitors` (now `order=most_impressions`), filtered to oral-care/dental ads (`data/competitor_top_dental.csv`, sheets in `sheets/competitor_top_dental_*.jpg`). The formats that get the most delivery right now:
1. **Insult/shock product shot with sticky notes**: Asuno "DON'T BE SUCH AN IDIOT" with yellow post-its reading "70% OFF / TODAY ONLY" (top 0.1%).
2. **Lo-fi real photo, no designed text**: Denture Care Tips' grimy denture on a lace doily (top 0.4%, 129 days) and a retainer with red bumps. The copy lives in the primary text: "Read This If You Wear Dentures 👆", a first-person near-death story.
3. **Medical imaging / scan before-after**: "MRI Confirms…", a CBCT jaw scan with an arrow, X-ray grids with red highlighted areas, petri dish "99.9% mold-spore reduction" before/after (barnakl).
4. **Price-anchor replacement**: Remi "Lost your $600 night guard? Replace it for $99." with 4 icon benefits; Remi "$627 of dental care. Yours for $250." bundle flat-lay.
5. **Big quote + product with press styling**: Sonic Dental "I put my retainers in Sonic Pro, wait 3 mins & they're brand new." with a save badge; Holymouthwash "8 years. 4 dentists. Nobody mentioned estrogen once."
6. **Real-world sign / object with text**: a yard sign reading "THE SMELL IS MADE IN THE GUT, NOT THE MOUTH."
7. **Advertorial card with data**: "Her Periodontist Quoted £4,000… 8 Weeks Later, Her Numbers Looked Like This" (tooth-chart numbers, "Read Article").
8. **Native UI**: an iOS reminder pop-up ("Change your brush head every 3 months"), a dating-app profile, Hismile cart screenshots.
9. **Founder letter**: Remi "WE'RE SAYING GOODBYE" letter with founder signature (tariff angle).
10. **Stat pictogram**: "1 in 3 women snore every single night" with a row of people icons.
11. **News split-face**: "NEWS — DOCTORS STUNNED: the 'jawbone restore' dentists don't talk about".
12. **Offer tiles**: "53% OFF ENDS SOON" with a hand holding the product and arrows to benefits; Hismile "BUY 3 GET 2 FREE" / "BUY 4 GET 6 FREE"; dark Sonic Dental "Limited Time Sale" with award seals and "4.8/5".
13. **Objection headline**: "Yes, it's really ODORLESS".

**What to take:** rotate across these formats so no two concepts in a batch look alike. Keep ~65% top-of-funnel (problem, enemy, controversy, imaging/proof) and ~35% offer tiles.

## 8. Oct 13 user feedback (rules now in brand.json → copy_rules, naming_rule, program.appliance_mix)
- **Formats looked too similar.** Use the §7 top-impression formats plus the Notion brief formats (`notion_brief.md` §6).
- **Say "ultrasonic cleaner"**, not just "Pod", for unaware audiences.
- **Make bacteria and yellow stains explicit.** These are the #1 and #2 purchase reasons; see `feedback_deep_dive.md`.
- **Copy:** direct response, aggressive and controversial (see `notion_brief.md` §2 and §8).
- **Products:** no Travel Pod concepts. The Ultimate Cleaning Bundle appears only in offer creatives. The denture case is drawn much smaller than the cleaner, and the warranty is not shown as a physical item.
- **Appliance mix:** 50% dentures; the other 50% is night guards ~50%, retainers ~30%, aligners ~15%, apnea ~5%.
- **9:16 versions:** extended seamlessly. The generator now outpaints across the seam, and layouts keep backgrounds running to the edges.

## 9. New formats from the Oct 16 competitor pull (Atria `most_impressions`, `data/competitor_ads.csv`, 1,010 ads; sheets `competitor_ads_1/2.jpg`)
Mostly oral-care DTC (quip, usmile, LIVFRESH, hismile, GuruNanda, Smile/Snoopy). New or newly useful formats:
14. **Couple/humor hook over a real bathroom photo**: LIVFRESH "HE SAID IT WAS TOO EXPENSIVE. Now he keeps using mine." (bold yellow type, small BUY 2 GET 1 tag). Used in W43 as a denture spouse offer.
15. **Notebook-paper confession**: "I DIDN'T REALIZE HOW BAD I FELT" handwritten on lined paper with the product beside it (also the §6 cheat sheet / post-it family). Used as the denture cheat sheet.
16. **Split "healthy vs inflamed" close-up with a "you can see the difference" headline** (GuruNanda); **Reactive vs Proactive** split (LIVFRESH): good template for us-vs-them tables.
17. **Surreal mouth-head character / big-energy headline** (quip, 57-91d): pattern interrupt, not used (off-brand for 60+ denture audience).
18. **Bundle line-drawing how-to and "BUY 4 GET 6 FREE" yellow burst** (hismile, 16-17d): offer tiles; we use the gift stack instead (no invented multi-buy).
Takeaway: the longest-running tiles are still bold-type-over-real-photo and native UI (reminder pop-up, cart); keep ~65% top-of-funnel.

## 10. New formats from the Oct 23 competitor pull (Atria `most_impressions`, 1,001 ads; sheets `competitor_ads_1/2.jpg`)
Quip, usmile, hismile, LIVFRESH, GuruNanda dominate. New or newly useful formats (used in W44-fri):
19. **Breakup letter to the old product** (GuruNanda "Dear Cluttered Toiletry Bag, Goodbye."): teal letter card, sign-off line. Used as "Dear Polident, goodbye."
20. **3D cartoon workplace panic with a speech bubble** (hismile "SOMEONE CHECK THIS ORDER", Pixar-style, offer burst at the bottom): cartoon_3d scene + bold speech bubble. Used for bacteria "SOMEONE CHECK THIS BATHROOM".
21. **Comment-keyword CTA** ("COMMENT 'GUMS' BELOW TO LEARN MORE", LIVFRESH): minimal, text over product. Not used (needs a comment bot).
22. **Back-to-school / campus code tiles** (GuruNanda "SEMESTER GLOW-UP", "Good habits go where they go"): seasonal parent/teen tile; relevant to retainers.
23. **Instructional line-drawing how-to with 1-2-3 steps** (hismile SWÖSH): used as an Ikea-style how-to.
Takeaway unchanged: bold type over real photo, native UI, big offer burst. Pop-art/mouth-head characters stay off-brand for 60+ wearers.

## 11. Own top spenders + other ultrasonic cleaner brands (Atria, pulled Oct 24; user feedback: "analyze other ultrasonic brands, other dental brands and our top-spending ads")
Pulled with `atria_pull.py winners`, `current` and the new `atria_pull.py ultrasonic` (brand.json -> `ultrasonic_queries`; 2,693 ads, 1,135 relevant: Zima Dental 236, Denture Care Tips 202, Anna Janeston 176, Ploise 84, SmileTherapy 21, Sonic Dental 17, Pop On 16, Remi 20). Sheets: `winning_statics_raw_1.jpg`, `ultrasonic_top_images_1-4.jpg`.

### Our top-spend statics (lifetime, all LP_LISTICLE / ADVERTORIAL / PDP)
| Spend | ROAS | Creative | Format to iterate |
|---|---|---|---|
| $14.7K (+ 6 more variants, $5-14K each) | 1.9-2.4 | "Top 7 Ultrasonic Cleaners For Dentures" / "DentalPULSE Pod vs OTHER PODS" | blue/white split spec table, green checks vs red X; "Top 7" ranking |
| $12.0K, $11.9K, $11.6K, $7.2K | 1.75-2.3 | "Read This If You Wear Dentures" story (image: hand lowering a denture into the open Pod on a wood counter, "Never brush your dentures again") | warm lifestyle hero, 4-word headline at the bottom |
| $11.9K | **3.3** | "Denture - 40% OFF" PDP: giant repeated "40% OFF" type on sky blue + Pod | big-type offer tile (best ROAS) |
| $10.3K | 1.8-3.2 | "read this before you consider ultrasonic cleaners" kitchen-table story (dentist $2,400 quote vs drawer of products); "Dental Ultrasonic Cleaner Rankings 2026" bar chart | price-anchor paper photo; ranking bar chart |
Current 30-day winners are mostly video: "6 of 7 pods leave live bacteria" (DEN81/DEN32, $7-7.5K, ROAS 2.3-2.6), "You've Been Lied To" (DEN24), "Evil Polident" (DEN226), and static IMG_DEN64 iterations (ROAS 2.6-3.2) and IMG_DEN62 (ROAS 3.9).
**Lesson: the money is in product-forward, comparison/ranking, big-type offer and warm lifestyle statics with a plain headline. Novelty formats (gimmick UI, retro, props) are the minority and must not outnumber these.**

### Other ultrasonic brands (what they run)
- **Zima Dental (236 ads):** "NEVER BRUSH YOUR RETAINER AGAIN" with the pod colour stack + award badge or Trustpilot stars; "Which oral appliance do you wear? Take our quiz" 6-icon grid; "SAVE $60 / FREE GIFT when you buy" black tile; "This is how to do Invisalign right" GQ-style editorial card; POV / GRWM creator stills; "Yes, the Dental Pod is back" colour pattern; "Star of the clean girl starter pack" flat-lay.
- **Sonic Dental (17):** quote + "Save £20" badge + press logos; before/after split "From cloudy to crystal clear" (03:00 timer - we must show 5:00); "Limited Time Sale" purple tiles with product in a palm; "Wireless. 3 mins. No brushing!".
- **Ploise (84) / Denture Care Tips (202) / Anna Janeston (176):** same media-buyer network: advertorial masthead cards ("The Denture Brief"), lo-fi grimy denture photos (top 0.0-0.4%), "NOTHING/DOCTORS STUNNED" news split-face, tier list "Best Ultrasonic Denture Cleaners of 2025-2026" (S to F grid), "Over 40,000 Denture Wearers Switched From Tablets To This" over a pod, FB-comment wall "Real People. Real Results.", "THE CLEAN LIE" (denture in blue tablet water with a magnified circle), "Old me / New me" split, "I Stopped Using Efferdent!" with FB comment. (Counts/"dentists" claims are theirs; ours stay in approved_claims.)
- **SmileTherapy (21):** "50% OFF" in giant type (blue/orange/teal variants) with the pod, "Buy 2 for 1", incoming-call "Visible Buildup Is Calling", a cartoon-avatar quote tile.
- **Pop On (16):** dark-to-white split with callout lines to features (Removes odor-causing bacteria / Lifts deep stains / Targets plaque buildup), "VIP SALE $139 -> $89 + free gift" with a 5:00 countdown.

### What to take (numbered for routines)
1. **Us-vs-others split table** (blue vs white, checks vs X) with only approved claims. 2. **Ranking bar chart / tier list**, ours #1. 3. **Warm lifestyle hero** (hand + open Pod + wood counter), headline <= 6 words. 4. **Giant repeated offer type** on blue with the Pod (+ small gifts). 5. **Product with feature callout lines** (Pop On). 6. **Quote + "Save 40%" badge** over the product (Sonic). 7. **Quiz/appliance grid** (Zima). 8. **Lo-fi grimy denture / calculus macro** with minimal text. 9. **Kitchen-table two-papers price-anchor photo**. 10. **FB comment wall / Real People Real Results**. 11. **Before/after split cloudy to crystal clear** (5:00, not 3:00). 12. **Editorial card** (GQ/news style) for aligners. 13. **Colour-stack / pattern product shot** with a badge (use only our one white Pod).

## 12. Oct 27 Tuesday iteration pull (W44-tue)
Atria `current` (13 ads, ≥$300, ROAS ≥1.8): top spenders are still "6 of 7 pods leave live bacteria" (VID_DEN32 $7.9K / 2.22, DEN81 H3 $6.1K / 2.28), "#1 Dentures Cleaner" (I13 $5.9K / 1.80), "You've Been Lied To" (DEN24 $3.2K / 2.34), the native IMG_DEN64 "read this before you consider ultrasonic cleaners" (51_12 $2.7K / 2.58, 51_3 $1.4K / 3.33), "Top 7 Ultrasonic Cleaners" (IMG_DEN62 $0.9K / **3.44**) and "40% Off + Free Gifts" ($0.4K / 3.04). `seasonal --week 2026-W44` (Oct 20-Nov 9 2025) is tiny spend: retainer listicles "No Scrubbing Retainers" ($34 / **4.39**) and "Never brush retainer again" ($55 / 2.60); their copy said "under 3 minutes" (we always say 5).
New formats used in W44-tue (not used before): S-to-F tier list, lab-report page (FAIL x6 / PASS), police-lineup 3D cartoon, hazard-yellow text-only warning, pore cutaway flat illustration, soap-bottle hazard-label photo, night-guard diary comic, price-tag bundle, pharmacy bottle label, napkin lo-fi, magazine editorial card, anime aligner scene.

## 13. Curated inspiration (user rule Oct 28): `atria_pull.py inspiration`
**Criteria (all enforced in code):** static images only; status active; launched 7-45 days ago (anything launched in the last 7 days is excluded, `days_running` ≥ 7); impressions growing week over week (Atria `impression_trend` = rising AND reach or impression rank improved over 7 days); English. **Queries:** oral care (teeth whitening, mouthwash, bad breath, gum health, dental probiotic, electric toothbrush, water flosser, denture/retainer/night guard/aligner cleaners, grinding, Invisalign) AND health & wellness (supplements for seniors, joint/back pain, sleep apnea/snoring, hearing, vision, gut, skin, blood sugar, brain health). Oct 28 run: 2,205 ads fetched, 719 launched <7 days ago removed, 18 not growing, 47 non-English; 457 kept after the days_running check (`data/inspiration_curated.csv`, sheets `sheets/inspiration_curated_1-4.jpg`). Search is keyword-fuzzy, so ignore off-topic hits (pets, diapers, agencies).
**What the growing statics look like (formats to borrow, all real/photographic or clean type):**
1. **Real photo + plain caption, insider authority** ("I operate on senior women's bunions every day. 90% of them wear the exact same sneaker." / "I've studied foot biomechanics for 19 years. The plantar fasciitis industry doesn't want you to see this data."). Candid medical-setting photo, 2-4 lines of white caption at the bottom. Use for dentures/night guards with a real clinical or bathroom scene (no invented named dentists, no counts).
2. **Gross/macro real photo, almost no text** (extreme close-ups, tongue and nose macro with a one-line promise: "Say goodbye to bad breath in 7 days." over a real tongue + bottle). For us: macro biofilm/yellow film on a denture, night guard or aligner + one direct line.
3. **Medical imaging with a red arrow** (X-ray, scan). For us: macro/UV/microscope photo with a single arrow to the film.
4. **Big-type offer on a clean product shot** ("40% OFF" repeated giant type behind a single product; "Fall Sale - Get $408 off" over a clean white product; "SALE ENDS TONIGHT"). Matches our best-ROAS static (Denture - 40% OFF).
5. **Before/after face or product splits with bold sans headline** ("NO RELINES, JUST VITAMINS"; Invisalign "THINK INVISALIGN CAN'T FIX COMPLEX SMILES?" with a big smile photo). For us: real yellow vs white denture, cloudy vs clear aligner (labelled BEFORE/AFTER, small).
6. **Native screenshots** (a long customer text-message review, an X post with a metrics row, a Facebook-style review). Plain, real-looking, no designs around them.
7. **Spec-callout product shot** (supplement bottle with 5 ingredient callouts, "Up to 64% OFF" badge, money-back seal). For us: Pod + 4 benefit callouts (99.9% bacteria, tap water only, 5 minutes, no tablets).
8. **Deadline/urgency angle** (Invisalign "use your FSA funds before they expire Dec 31", "Fall Sale", "ends tonight"): use real urgency only (current 40% sitewide offer; no fake countdowns).
**Not used any more:** cartoon / animation / comic / mascot / meme / joke formats (several appear in the pull, e.g. a cartoon bad-breath tile, but the user ruled them out) and anything launched in the last 7 days.

## 13b. Oct 30 inspiration run (Friday W45 net-new): `atria_pull.py inspiration`
2,223 ads fetched; 1,131 launched <7 days ago removed, 35 not growing, 51 non-English; **474 kept** (`data/inspiration_curated.csv`, sheets `sheets/inspiration_curated_1-4.jpg`, all four pages read). Search is fuzzy: most hits are off-niche (pets, SaaS, apparel); formats below are the ones that transfer.
**Formats growing now (used in W45-fri):**
1. **Day 1 vs Day 30 split with bullets** (Ploise denture ad, top 46.9%, 7d) -> W45_01 cups.
2. **Real macro of upper + lower denture stack** (denture cleaner, top 43.1%, 8d) and clinical lab-bench photo (top 28.8%, 12d) -> W45_04, W45_06.
3. **Plain apology text card** ("We're sorry", 8d) -> W45_02.
4. **Clipboard grading ("I graded 5 ... only 1 passed")** (blood sugar, 9d) -> W45_03.
5. **Yellow sticky-note offer on a product shot** (back pain/skin care, 8d) -> W45_28.
6. **Big-number price tiles / "Buy 5 Get 8"** -> W45_34, W45_40.
7. **Black tile with three stacked products + "3 for $20"** (gut health, 21.4%) -> W45_16.
8. **Spec callout lines around a hand-held product** (usmile, 8d) -> W45_19.
9. **Real photo with one-line promise over a mouth/tongue macro** (bad breath, 18d) and store-window deal sign (denture cleaner, 7d) -> W45_07, W45_20.
10. **Invisalign big-smile split photo, festive gift tiles, quadrant chart** -> W45_39, W45_30, W45_13.
Skipped: cartoons/anime/memes, sexual or pet imagery, anything launched in the last 7 days.
**Own winners re-read** (`current`, Oct 30 window): VID_DEN32 $8.8K/2.16, DEN81 H3 $5.9K/2.31, TOFv1_I13 $6.4K/1.88, DEN24 $3.1K/2.34, IMG_DEN64 51_3 $1.4K/3.19, IMG_DEN62 $0.9K/3.53, Denture 40% OFF $0.3K/2.05 (lifetime $11.9K/3.3). W45-fri keeps 7 proven formats: warm hero, quote+badge, native story photo, ranking quadrant, giant 40% type, FB comment wall, us-vs-other-pods table.
**Render lesson (W45):** the image model renders "yellow" as pink-white unless the prompt says mustard/brown and "different from clean at first glance"; native UI prompts need `no_product` + "screen fills the canvas" or they come back as Pod ads.

## 13c. Oct 30 one-off rivals batch (`weeks/2026-W44-rivals`): `atria_pull.py inspiration` + `rivals`
Inspiration: 2,228 ads fetched; 1,102 launched <7 days ago removed, 22 not growing, 40 non-English; **487 kept** (sheets 1–4 read). Rivals: Zima Dental 85 ads, Sonic Dental 41 (`research/core_competitors.md`).
**New formats used (not in earlier DentalPULSE batches):**
- mass-quantity kitchen table (bad-breath brand, top 0.1%, 7d) → R44_01
- "WE'RE NOT LIKE THE OTHERS." statement (top 2.9%, 8d) → R44_02
- vertical price cascade with arrows (top 3.2%, 16d) → R44_03
- "Not Another Cream…Dermatologists Recommend" editorial + seal (top 1.3%, 15d) → R44_04
- MARCH/AUGUST photo split (top 1.3%, 7d) → R44_05
- BREAKING NEWS lower third (top 2.4%, 8d) → R44_06
- hand over sink lo-fi (top 0.6%, 7d) → R44_08
- quote + savings pill + free-gift value (top 2.4%, 8d) → R44_09
- mirror inspection (top 1.0%, 31d) → R44_11
- TAKE THE QUIZ button (top 2.4%, 8d) → R44_12
- X-ray red circles (top 1.3%, 7d) → R44_14 (UV)
- clean blue "buy one get one" layout (top 1.3%, 8d) → R44_15
- hand-written callouts (top 5.2%, 13d) → R44_16
- dark tile + round seal (top 1.1%, 9d) → R44_20

**Rival upgrades:**
- Sonic's pod-on-palm sale tile, with proof added → R44_10
- Zima "Dad's dentures" → R44_07
- Zima "Never brush again" → R44_13, R44_16
- Zima "Clean Girl Starter Pack" → R44_17
- Zima Pod Go / Sonic Pro+Go → R44_19

**Render lessons:**
- The `pod_open` reference carries an aligner, so denture ads use `pod` (closed) or say "no aligner anywhere; lid empty".
- Night guards need "THICK rigid ~3 mm tray, bulkier than an aligner".
- Every ad, offers included, needs a visibly yellow or cloudy appliance in the picture.
- Split/cascade layouts must keep the top 34–40% empty for the overlay headline.

## 13d. Oct 30 redo: real-world size + one reference ad per concept (`weeks/2026-W44-rivals-v2`)
User feedback on the rivals batch: (1) the Pod looked like a giant machine (it's a mug-sized counter gadget), (2) the ads looked the same (every one was a counter photo + fixed top headline). Fix: each of the 20 concepts recreates ONE different reference ad (8 Zima/Sonic statics + 12 growing statics from the curated Atria inspiration pull, saved as `reference/benchmarks/rv_ref_*.jpg`) via `benchmark` + `format_ref`, with the copy pattern adapted to our angle (10 dentures / 5 night guards / 5 retainers+aligners; 14 TOF / 6 offer). Text is rendered in the image, following each reference's treatment, instead of the fixed overlay.
- Lessons: floating appliances above the Pod render too big unless the prompt gives the width relative to the Pod ("about 60% of the Pod's width"); "cloudy" alone renders a clean tray, so spell out "amber tint, milky film, chalky spots"; "star tiles" renders Trustpilot-green, so ask for plain gold stars. Hand-held shots (RV_11/12/07) show the true size best; use at least 3 per batch.
- 5 of 20 re-rendered; cost $1.25 (25 Kie calls).

## 13e. Oct 30, second redo: bathroom only, never handheld (`weeks/2026-W44-bath`)
User rejected RV_18 (red studio tile), RV_19 (flower frame), RV_20 (coffee/croissant table) and the palm shots: the Pod is a bathroom-counter device (store spec 132.5 x 110 x 85 mm, 200 ml basin), it always rests on a surface, nobody holds it, and every photo is set in a real bathroom. Rebuilt 20 concepts on 20 NEW reference ads from the curated pull (`rv_b2_*`): microscope + red arrow, unboxing with a sticky-note offer, "We're sorry" letter, raw vanity/sink phone photos, "We're not like the other 6", price cascade to "$0 tablets", dark spec diagram, mirror moment, caption + handwritten notes, quote-bracket save pill, "buy the Pod, gifts on us", editorial "Not another tablet", two-photo split, "I tested 5 ways… only 1 passed" clipboard, BUY 1 / GET 3, UV-light reveal, stacked before/after, diagonal VS split, pointing presenter.
- Lessons: appliances in the foreground render bigger than the Pod; say "beside it, same distance from the camera, half its width". Night guards held up to the light render thin and pale; ask for "deep mustard-yellow, almost brown at the edges". Hands may hold other things (clipboard, UV torch, the appliance), never the Pod.
- 6 of 20 re-rendered (2 twice).

## 13f. Nov 3 inspiration run (Tuesday W45 iterations): `atria_pull.py inspiration`
2,260 ads fetched; 1,171 launched <7 days ago removed, 46 not growing, 23 non-English; **440 kept** (`data/inspiration_curated.csv`, sheets `sheets/inspiration_curated_1-4.jpg`, all four read). Mostly off-niche; formats that transfer (all used in `weeks/2026-W45-tue`, each as a different layout reference, `rv_t2_*`):
1. **Three-circle timeline with red arrows** (artery supplement, 26d, top 0.8%) -> T45_01 lab-proof macro circles.
2. **Dark-mode X post** (grounding shoes, 7d, top 2.4%) -> T45_02 (Ray story).
3. **"What happens when you ditch X" + huge headline + pill callouts** (denture-cleaner-search ear cleaner, 23d, top 2.4%) -> T45_03.
4. **Risk-reversal serif headline "or we'll buy it back"** (fascia supplement, 15d, top 2.4%) -> T45_04.
5. **Clean price tile "Fall price $195 $165, $30 Off Your Order, Shop Now"** (7d, top 2.9%) -> T45_05.
6. **Struck prices turned FREE row** (New Chapter, 20d, top 3.4%) -> T45_06.
7. **Lo-fi tablet-box photo** (Denture Care Tips, 16d) -> T45_09.
8. **Solid navy product tile** (collagen, 14d, top 6.7%) -> T45_10.
9. **What's Out / What's In columns** (mineral toothpaste, 11d, top 2.2%) -> T45_12.
10. **Product + before/after polaroids** (hair, 14d, top 8.7%) -> T45_13.
11. **Felt letter board photo** (sleep patches, 12d, top 8.5%) -> T45_14.
12. **Deadline highlighter tile** and **"Think X can't...? Think again."** two-photo (Invisalign, 7d / 11d) -> T45_15, T45_18.
13. **Product + highlighted bullets** (probiotic, 11d, top 6.1%) -> T45_19; **vertical callouts + round discount badge** (toothbrush, 19d, top 3.9%) -> T45_20.
Skipped: cartoons, a news-chyron deepfake, sexual imagery, anything launched in the last 7 days.
**Own winners re-read (current, Oct 4-Nov 2, 12 ads):** VID_DEN32 $9.7K/2.30, TOFv1_I13 $7.3K/1.82, DEN81 H3 $5.9K/2.16, IMG_DEN64 51_12 $3.0K/2.32 and 51_3 $1.4K/3.08, VID_DEN24 $2.6K/2.60, DEN81 H1 $1.5K/3.27, IMG_DEN62 $0.95K/3.36, TOFv1_A30 $0.8K/2.07. Seasonal W45 (2025) is tiny (<$300 each): "Read This If You Wear Dentures" $162/2.62, "I tell everyone, invisalign dirtier" $56/2.52.

## 13g. Nov 6 inspiration run (Friday W46 net-new, `weeks/2026-W46-fri`): `atria_pull.py inspiration` + `rivals`
2,270 ads fetched; 1,023 launched <7 days ago removed, 44 not growing, 21 non-English; **492 kept** (`data/inspiration_curated.csv`, sheets `sheets/inspiration_curated_1-4.jpg`, all four read plus a 64-ad montage of the remaining oral-care rows). Rivals: Zima 97, Sonic 51 (`core_competitors.md`, sheets `core_competitors_2026-11-06_1-2.jpg`, 91 unique active statics montaged).
**Formats growing now (each used once, each saved as `rv_ref_w46_*` and registered in `benchmarks`):**
1. **Dated plan poster** (WalkFit, 10d) -> W46_08. 2. **Two round scans "these people love / these people buy"** (Dan Henry, 8d) -> W46_09. 3. **Diagram + two photos "hack" headline** (Amish Ways, 8d) -> W46_10. 4. **Condensed all-caps headline + product + small icon** (Relesium, 24d) -> W46_11. 5. **Dark notes card on pastel gradient** (Salesape, 21d) -> W46_12. 6. **iOS Notes + product + round % badge** (Pawira, 25d) -> W46_13. 7. **Ranked article card with price** (Health & Tech, 29d) -> W46_14. 8. **Fall-sale callout tile** (Ledisa, 8d) -> W46_15. 9. **Strike-price tile** (Kinusaiga, 10d) -> W46_16. 10. **Grey tile with tiny callouts + bottom Save bar** (Kineon, 7d) -> W46_17. 11. **Black "package includes" list with hands** (The Dentalist, 23d) -> W46_18. 12. **Black "+ free gifts" with quote** (ClearDose, 11d) -> W46_19. 13. **Perfect-gift box** (Vitruvi, 7d) -> W46_20. 14. **Real People comment stack** (Ploise, 41d) -> W46_01. 15. **FB-post + big headline with highlights** (Denture Care Tips, 33d) -> W46_02. 16. **Raw paper-towel macro** (7d) -> W46_06. 17. **Raw fingertip macro** (7d) -> W46_07. 18. **Week 1/2/3 thumbnails with red arrows** (Primal Edge, 10d) -> W46_25. 19. **Sink photo + plus bullets** (Seed, 8d) -> W46_26. 20. **Face photo + root-cause card** (SinclairKennally, 19d) -> W46_27. 21. **Before/After photos + offer panel** (smileactives, 8d) -> W46_28. 22. **Dark macro + quote at bottom** (KIN, 8d) -> W46_29. 23. **Yellow quote card + button** (SeroVital, 7d) -> W46_30. 24. **Dark gradient "stop masking"** (Kineon, 7d) -> W46_38. 25. **VS two products with label boxes** (Oakcha, 23d) -> W46_39.
Rival layouts used: Sonic marble box, purple pill, five-icon spec tile, white reviews tile, tablet-box tile; Zima before/after hands, FR denture arrow, three personas, grey never-brush, Boots podium, FR scatter, Save-10% black, 1,000-left, testimonial card, ring diagram.
Skipped: cartoons/anime (itch comic, Lymphoria panels), sexual imagery, pet imagery, anything launched in the last 7 days, fake-scarcity stock bars and "ending early" urgency (no true deadline), counts ("150,000 women", "30,000+ reviews").
**Own winners re-read:** DEN81 H3 6-of-7 ($5.9K, 2.31), VID_DEN32 ($8.8K, 2.16), TOFv1_I13 ($6.4K, 1.88), DEN24 ($3.1K, 2.34), IMG_DEN64 51_3 ($1.4K, 3.19), IMG_DEN62 ($0.9K, 3.53). Their patterns (lab-test proof, comment proof, tablet enemy) carry through W46_01, 09, 14, 19, 22.

## 13h. Nov 10 inspiration run (Tuesday W46 iterations, `weeks/2026-W46-tue`): `atria_pull.py inspiration` + `rivals`
2,286 ads fetched; 1,062 launched <7 days ago removed, 15 not growing, 23 non-English; **521 kept** (`data/inspiration_curated.csv`, sheets `sheets/inspiration_curated_1-4.jpg`, all four read). Rivals: Zima 96, Sonic 53 (`core_competitors.md`, sheets `core_competitors_2026-11-10_1-2.jpg`). Each format below is used once as a layout reference (`rv_w46t_*` in `benchmarks`):
1. **"X smell? GET Y" cyan two-line hook + ribbon** (Clarifion ODRx, 24d, top 4.4%) -> T46_01. 2. **Bathroom-shelf product photo + two-line caption** (California Naturals, 13d) -> T46_02. 3. **"People with X love this" + arrow** (Nova, 17d, top 2.7%) -> T46_03. 4. **Native headline with blue underlined teaser** (WolfRoots, 8d, top 1.2%) -> T46_04. 5. **Lo-fi object + sticky note + reasons line + button** (Get.jcked, 8d) -> T46_05. 6. **Handwritten questions on kraft paper** (Wonderly, 7d, top 8.5%) -> T46_06. 7. **Highlighted quote card with two photos + stars** (Dr Dent, 24d) -> T46_07. 8. **Giant numeral + trial line + pill row** (Pillow Haven, 13d, top 1.9%) -> T46_08. 9. **Macro photo with three stacked lines** (Simple & Dainty, 32d) -> T46_11. 10. **Loud yellow field + rounded photo** (Sakoon, 9d, top 1.5%) -> T46_12. 11. **Photo left, huge first-person text right** (Clarifion, 11d) -> T46_13. 12. **Venn circles with a photo in the overlap** (We Feed Raw, 7d) -> T46_14. 13. **Giant BLACK / FRIDAY type with ghost product outlines** (SmileSet, 10d, top 3.6%) -> T46_16. 14. **Raw cluttered-sink phone photo** (Primals, 11d) -> T46_17. 15. **Quote headline + two scans labelled Before/After** (DogSuppy, 32d, top 4.3%) -> T46_18. 16. **Overhead open box of free items + round badge** (Babylist, 15d) -> T46_20.
Rival layouts used: Zima starter-pack flat-lay, pink Starter Bundle sticker tile, incoming-call UI; Sonic "Complete duo" white tile.
Skipped: cartoons/illustration (dog itch panel), sexual or medical-shame ads, pet/jewelry-only product tiles, fake-urgency "final hours" tiles, anything launched in the last 7 days, counts ("1,000,000 devices sold").
**Own winners re-read (current, Oct 11-Nov 9, 10 ads):** VID_DEN32 $11.5K/2.10, DEN81 H3 $5.8K/1.96 (+$1.9K/1.89), IMG_DEN64 51_12 $3.4K/2.42 and 51_3 $1.7K/2.36, VID_DEN24 $2.6K/2.87, DEN81 H4 $3.2K/2.28, H1 $1.6K/2.94, IMG_DEN62 $1.1K/3.35, TOFv1_A30 $0.9K/2.28. Seasonal W46 (2025) is tiny (<$520 each): "11/5 Denture Native Story" $514/1.65, "11/6 Never brush retainer again" $321/0.89, "11/6 No Scrubbing Retainers" $90/1.64, "11/5 Denture Native 4" $75/5.72. Lifetime: "Denture - 40% OFF" PDP $12.1K/3.27.

## 13i. Nov 13 inspiration run (Friday W47 net-new, `weeks/2026-W47-fri`): `atria_pull.py inspiration` + `rivals`
2,297 ads fetched; 1,153 launched <7 days ago removed, 18 not growing, 28 non-English; **462 kept** (338 new since Nov 10; `data/inspiration_curated.csv`, sheets `sheets/inspiration_curated_1-4.jpg`, all four read). Rivals: Zima 95, Sonic 49 (`core_competitors.md`). Each reference below is used once (`rv_w47_*` in `benchmarks`); 32 inspiration + 8 rival layouts, none used before.
**Formats growing now:** 1. old me new me (Ventamin, teeth whitening, 16d) -> W47_01; 2. arrow labels grid (Morning Would, brain health memory, 25d) -> W47_02; 3. two hands columns (Ryoko, back pain relief, 7d) -> W47_03; 4. reddit post (Topinjuryclaims TX, back pain relief, 10d) -> W47_04; 5. editorial more headline (Wellness & Medical Journal, joint pain, 8d) -> W47_05; 6. whiteboard handwriting (Janine Porter, electric toothbrush, 7d) -> W47_06; 7. candid portrait (Vascular Health Report, oral care, 8d) -> W47_07; 8. icons day photos (Malvay, joint pain, 15d) -> W47_08; 9. three scans price (The Cancer Survivor Journal, bad breath, 11d) -> W47_09; 10. yellow x check table (Noobru, gum health, 14d) -> W47_10; 11. raw flatlay papers (True Money Saver - Kati Kiefer, oral care, 10d) -> W47_11; 12. no x just y split (Denture Care Tips, dentures, 19d) -> W47_12; 13. bogo arrows (Primal-Storm, night guard, 36d) -> W47_15; 14. gift tag price (TryMone, dental probiotic, 7d) -> W47_16; 15. strike price hand note (The Smile Authority, dental probiotic, 21d) -> W47_17; 16. kit free badges (The Boot Buddy, denture cleaner, 8d) -> W47_18; 17. bill list split (SISTERLY, water flosser, 10d) -> W47_20; 18. one switch stages (Everlasting Comfort, night guard, 8d) -> W47_21; 19. ama bubbles (WonderBiotics, blood sugar, 8d) -> W47_23; 20. notes checklist (Trainual, hearing health, 16d) -> W47_24; 21. face quote (Bescher Beauty, skin care wrinkles, 8d) -> W47_25; 22. counter icons button (usmile, teeth whitening, 10d) -> W47_26; 23. label strips (Veria Travel, denture cleaner, 9d) -> W47_27; 24. coupon barcode (Once Upon a Farm, blood sugar, 7d) -> W47_28; 25. repeat type flash (Trybello, skin care wrinkles, 7d) -> W47_29; 26. quote labels cluster (Morning Would, water flosser, 25d) -> W47_31; 27. raw shelf photo (sarahhhhhhhbk with Protein.com UK, electric toothbrush, 7d) -> W47_34; 28. flatlay condensed (Wink Scrubs, supplement for seniors, 7d) -> W47_35; 29. handwritten badge (Jevi, supplement for seniors, 7d) -> W47_36; 30. dark round badge (AquaTru, retainer cleaner, 9d) -> W47_37; 31. starred items list (Neck Pain Relief with the Groove Pillow, joint pain, 22d) -> W47_38; 32. bf hand tag (Shiny Smile Veneers, teeth whitening, 9d) -> W47_39.
Patterns that repeat across the growing statics: (a) loud single-colour fields (yellow, coral, bright blue, sage) with one product photo; (b) first-person or handwritten headlines (marker on a wall/whiteboard, "Honestly? THIS saved me"); (c) native UI (forum post, Notes checklist, AMA bubbles); (d) "old me / new me" and X-vs-check tables; (e) big type offers ("BOGO", repeated "BUY 2 GET 2", coupon tickets) with arrows to free items; (f) raw unstyled phone photos (shelf, desk flat-lay).
Skipped: cartoons/illustration (coaches sketch, horse sketch as a joke, gummies cartoon), sexual imagery (Freebird, Supreme Male), pet ads, casino/real estate/loans, magazine-cover and news-style parodies (gimmick rule), "LAST DAY"/"ends tomorrow" urgency (no true deadline), counts ("1,200+ reviews", "2.5 million viewers"), a Relesium tile already used in W46 (W46_11), and anything launched in the last 7 days.

## 13j. Nov 17 inspiration run (Tuesday W47 iterations, `weeks/2026-W47-tue`): `atria_pull.py inspiration` + `rivals`
2,322 ads fetched; 1,166 launched <7 days ago removed, 35 not growing, 21 non-English; **494 kept** (404 new since Nov 13; `data/inspiration_curated.csv`, sheets `sheets/inspiration_curated_1-4.jpg`, all four read). Rivals: Zima 100, Sonic 58 (`core_competitors.md`, sheets `core_competitors_2026-11-17_1-2.jpg`). Each reference used once (`rv_w47t_*` in `benchmarks`); 17 inspiration + 3 rival layouts, none used before.
**Formats growing now (and where we used them):** 1. "EYE TEST" title + three highlighter lines (Try Primals, electric toothbrush, 9d, top 3.6%) -> T47_01; 2. first-person "I quit X at 62" + four benefit chips on a dark field (Natural Wellness Magazine, 17d, top 2.8%) -> T47_02; 3. old candybar-phone SMS close-up (Hydro Car Care, 20d, top 0.3%) -> T47_03; 4. dark text post with arrow list (The Job Search School, 12d, top 5.1%) -> T47_04; 5. raw close-up + white caption boxes "This fixed it" (myota, 11d, top 1.8%) -> T47_05; 6. documentary candid of an older man at a glowing device (Spy & Survival Briefing, 14d, top 2.3%) -> T47_06; 7. native post with two photos + one reply (TheraBox, 9d, top 0.9%) -> T47_07; 8. giant BLACK FRIDAY + "Still thinking about it?" + red pill (Obvi, 7d, top 3.1%) -> T47_08; 9. "DENTURE WEARERS ..." stacked call-out + price block + highlighted banner (Zyara, 7d, top 3.6%) -> T47_09; 10. 2x2 NIGHT/WEEK photo grid (Sedgeia, night guard, 12d, top 0.8%) -> T47_11; 11. blunt "No, it won't work in a week." + timeline + 40% OFF + seal (Petscy, 7d, top 0.5%) -> T47_12; 12. two stacked photos "X isn't the hard part. / Y is." (Beeya, 20d) -> T47_13; 13. "MAKE THE SWITCH" + mint offer pill + products on towels with label lines (Dropps, 7d, top 1.7%) -> T47_15; 14. two giant OFF/ON toggles (Dr.Dent, 7d, top 9.1%) -> T47_16; 15. "THINK ... ? THINK AGAIN." blue tile with two photos (Invisalign, 12d) -> T47_17; 16. time promise + product on a mirror tray + button (Dr.Dent, 7d, top 8.5%) -> T47_18; 17. four white number tiles + kit offer (Maeva, 7d, top 7%; countdown replaced by product facts) -> T47_20. Rival layouts: Zima FR hand-above + seal (T47_10), Sonic "Der Unterschied?" timer (T47_14), Zima POV story (T47_19).
Patterns: honest/blunt expectation headlines (Petscy), toggles and highlighter lines as instant "tests", raw native proof (old phone SMS, caption boxes, documentary candid), and big BLACK FRIDAY type with one objection line.
Skipped: cartoons/illustration (Smyle face, FEM+ doodle, Lego UTI), sexual imagery (Supreme Male, Dr. Richard Thompson), profanity (Hismile), fake-urgency countdowns/"LAST DAY" (no true deadline), "man bursting through paper" gimmick, insurance/sportsbook/software, layouts already in the ledger (strike price + hand note, no X just Y split, x-ray arrow, UV light reveal), counts ("90,000+ customers", "2.3 Million viewers").
**Own winners re-read (current, Oct 18-Nov 16, 11 ads):** VID_DEN32 $11.8K/2.07, DEN81 H3 $5.7K/1.98, H4 $3.8K/2.21, H1 $1.6K/2.23, IMG_DEN64 51_12 $3.7K/2.29 and 51_3 $1.7K/2.78, VID_DEN24 $2.5K/2.82, IMG_DEN62 $1.2K/3.22, TOFv1_A30 $1.0K/1.84; NEW: "Denture - HALF PRICE TODAY ONLY - Gift PDP" $316/4.41 and VID_DEN105 $445/2.65. Seasonal W47 (2025-11-10 to 11-30): "11/5 Denture Native Story" $1.0K/1.94, "11/5 Denture Native 4" $695/4.39, "11/6 Never brush retainer again" $266/0.53, "11/15 45% off Black Friday PDP" $161, "11/5 Last cleaner I'll ever buy" $128/1.12, "11/11 invisalign dirtier" $148/0.95. Lifetime: "Denture - 40% OFF" PDP $12.1K/3.27, "11/15 Never brush your dentures again" $12.0K/1.75.

## 13k. Nov 20 inspiration run (Friday W48 net-new, `weeks/2026-W48-fri`): `atria_pull.py inspiration` + `rivals`
2,344 ads fetched; 1,149 launched <7 days ago removed, 87 not growing, 21 non-English; **509 kept** (370 new since Nov 17; `data/inspiration_curated.csv`, sheets `sheets/inspiration_curated_1-4.jpg`, all four read). Rivals: Zima 99, Sonic 55 (`core_competitors.md`, sheets `core_competitors_2026-11-20_1-2.jpg` + numbered grids of every active static). Each reference used once (`rv_w48_*` in `benchmarks`); 33 inspiration + 7 rival layouts, none used before. No new verdicts in the Drive sheets since Nov 13 (none edited).
**Formats growing now (and where we used them):** before/after macro with arrow labels + rating + CTA (COSRX, oral care, 7d, top 0.1%) -> W48_03; question headline + split close-ups with product in the middle (Deconstruct, 13d, top 0.7%) -> W48_12; diagonal BLACK FRIDAY "PAYING $x / PAYING $y" price swap (Folqs, gum health, 7d, top 0.5%) -> W48_09; backlit framed "Reminder:" poster (StrideOne, 8d, top 1.1%) -> W48_16; documentary photo + yellow inset circle + caption block with highlighted words (Women into Wellness, denture cleaner, 17d, top 0.6%) -> W48_01; big BOGO type over a basket (Proper Wild, 8d) -> W48_30; giant condensed headline + stacked problem list (MaynoxOff, sleep apnea, 7d) -> W48_29; two "word - definition" lines + bullet bars (The Oak Age, 14d) -> W48_35; moody dusk photo + left headline (Mendable, 14d) -> W48_28; portrait + "READ OUR REVIEW" pill + quote box (Splendid Shopper, 27d) -> W48_02; black headline band over a warm product photo (MOTH, 41d) -> W48_10; two products + one-line promise + pill button (Shark Beauty, 17d) -> W48_31; "Not all X are made for Y" + VS badges (Johnson's, 9d) -> W48_22; product + two callouts + "100 days to try it" bar (Rockwell Razors, 9d) -> W48_17; three-photo labelled strip + seal (Bounce Hair, 23d) -> W48_15; thin giant title + black % seal (Kion, 23d) -> W48_26; handwritten notebook list (Anna Janeston, denture reliner, 10d) -> W48_40; phone thread + tent card (MyOva, 9d) -> W48_08; "WE'RE SORRY" apology letter + offer (Llama Naturals, 9d) -> W48_33; woman + red BF headline + % circle (Mendable, 8d) -> W48_19; raw unboxing + handwritten note (Sculptique, 9d) -> W48_37; "LETTER FROM THE FOUNDER" on black (ClearDose, 24d) -> W48_07; question headline + 3-icon footer (Pupbiotics, 8d) -> W48_25; raw lab macro under a lamp (Denture Care Tips, 13d) -> W48_05; white panel + side photo strip (D'Addario, 41d) -> W48_24; "IT'S NOT A ..." red-black statement (Mendable, teeth grinding, 8d) -> W48_14; person holding a handwritten card (Carol Bennett, 7d) -> W48_18; purple quote + two captioned photos (Drdent, 9d) -> W48_21; handwritten sign taped to a bathroom mirror (Drdent, 10d) -> W48_06; 3x3 MILD->SEVERE stage grid (Gary Whitman, 23d) -> W48_04; repeated outline type + BF headline (Anna Janeston/Zyara, 7d) -> W48_13; dark moody night product shot (ZBiotics, 13d) -> W48_23; dark tile with highlighted phrases (Hismile layout only, 7d) -> W48_11. Rival layouts: Zima dark "SAVE OVER" + tablets (W48_27), Zima next-level arrows (W48_32), Zima DE curved arrows (W48_39), Zima holding before/after retainers (W48_36), Sonic BF underwater splash (W48_20), Sonic dark tape ribbons (W48_38), Sonic SAVE split + hands (W48_34).
Patterns: proof devices are getting more literal (before/after arrows, 9-stage grids, lab macros), price swaps are diagonal and loud for Black Friday, and native/handwritten objects (mirror sign, held card, notebook, sticky note on a box) keep growing.
Skipped: cartoons/Lego/illustration (Grüns Grinch, Holistic Health Labs UTI, KeraLush comic, Headspace smiley), profanity or joke tiles (Hismile "WE F*CKED UP", Boredwalk), sexual or occult imagery, fake-urgency restocks ("Apologies to everyone who missed out"), retail/press claims, layouts already in `benchmarks` (Kinusaiga price tile, Dentalist package list, Job Search School post, Invisalign Think Again, BootBuddy kit), the doorbell-camera ambulance (fear without a verified stat) and non-bathroom documentary scenes (CT scanner).

## 13l. Nov 24 inspiration run (Tuesday W48 iterations, `weeks/2026-W48-tue`): `atria_pull.py inspiration` + `rivals`
2,262 ads fetched; 1,307 launched <7 days ago removed, 48 not growing, 11 non-English; **433 kept** (330 new since Nov 20; `data/inspiration_curated.csv`, sheets `sheets/inspiration_curated_1-4.jpg`, all four read). Rivals: Zima 98, Sonic 56 (`core_competitors.md`, sheets `core_competitors_2026-11-24_1-2.jpg`, both read). No verdicts filled in the W48-fri Drive sheet. Each reference used once (`rv_ref_t48_*` in `benchmarks`); 18 inspiration + 2 rival layouts, none used before.
**Own winners re-read (current, Oct 25-Nov 23, 9 ads):** VID_DEN32 '6 of 7 pods leave live bacteria' $12.1K/2.15, DEN81 H3 $5.7K/1.88, H1 $2.1K/2.79, VID_DEN105 $476/3.08, IMG_DEN64 51_12 $3.8K/2.05 + 51_3 $1.7K/2.43 (Ray native), VID_DEN24 'You've Been Lied To' $2.4K/2.80, IMG_DEN62 'Top 7 Ultrasonic Cleaners' $1.5K/**4.04**, 'HALF PRICE TODAY ONLY - Gift PDP' $352/3.96. No new winners since Nov 17. Seasonal W48 (2025-11-17 to 12-07): '11/5 Denture Native 4 - Story' $1.9K/**3.67** (+ Native 10 $444/2.49, Native 2 $198/3.60), 'Clean & clear dentures' PDP $141/**7.41**, Jesse retainer 'brushing creates tiny scratches' D4 $129/2.17.
**Formats growing now (and where we used them):** 'Read your X box. Then look at this.' box + circled warning + gunk macro on black (Earclear, denture cleaner query, 9d, top 4.6%) -> T48_03; 'NEW STUDY' stat headline + dental model photo (Nontoxic Product Reviews, 11d, top 0.8%) -> T48_01; handwritten questions on floor paper, POV feet (Wonderly, 21d) -> T48_02; black 'NEW REPORT / BUYERS GUIDE' rankings teaser (Honest Buyers Guide, 8d) -> T48_04; brown text panel + interior photo split (WoodUpp, 11d, top 0.2%) -> T48_05; '4 STEPS. THAT'S IT.' numbered routine (Caldera + Lab, 17d, top 1.4%) -> T48_06; 'FROM X TO Y' + hand-held subject (SkinnyFit, 34d, top 2.7%) -> T48_07; moody marble Black Friday product shot (Burst, 10d, top 1.6%) -> T48_08; product on a ribbon-tied block + % circle (RiseWell, 7d) -> T48_09; 'OUR DEEPEST CONDOLENCES TO YOUR EXCUSES' block headline (Novex, 40d, top 2.7%) -> T48_10; three stacked photo strips + big stat (Bescher, 19d, top 3.8%) -> T48_11; raw two-photo split routine vs product (Dr. M. Rosenberg, 27d, top 1.5%) -> T48_12; 'WAKE UP CLEAR' stack + repeated ticker (Natural Rems, 9d, top 0.3%) -> T48_13; spec lines + action photo + % badge (iToolMax, 11d) -> T48_14; Week 1/2/4/8 rows + product (Voraya, 16d) -> T48_15; calm minimal product + check pill + button (Breescape, night guard, 10d) -> T48_16; big number + grouped checklist split (StrideOne, 8d) -> T48_17; black/blue BEFORE/AFTER label lists (Invisalign, 13d) -> T48_19. Rival layouts: Sonic dark 'UP TO 40% OFF' box tile (T48_18, Pod resting not held), Zima framed pod + 'Don't miss out' sticker (T48_20).
Patterns: the 'read the label' and 'new study' devices put a document next to the proof; numbered routines and week rows sell simplicity over time; Black Friday tiles are calmer and darker (marble, black box, ribbon) than last week's splash type.
Skipped: cartoons/mascots (Fascial '2 for $29', Kelpie dog, Shinsen kids, Family Guy gummies, Lego), sexual/profanity (Lubracil, Hismile), outdoor/office/bedroom/hospital scenes we can't move without losing the idea (snow path kept as a layout only), held cardboard signs and whiteboards (already in `benchmarks`), the purple sceptical card and mirror selfie (already used), fake-urgency 'ends tonight' bars, dental x-ray and lab-bench photos (already in the ledger).
Video transcripts: not re-transcribed this run (DEN32/DEN81/DEN24 primary text is in `ad_account_digest.md`; time-boxed to the 9am deadline).

## 13m. Nov 27 inspiration run (Friday W49 net-new, `weeks/2026-W49-fri`): `atria_pull.py inspiration` + `rivals`
2,237 ads fetched; 1,335 launched <7 days ago removed, 28 not growing, 15 non-English; **413 kept** (308 new since Nov 24; `data/inspiration_curated.csv`, sheets `sheets/inspiration_curated_1-4.jpg` all read, plus a numbered grid of the 100 highest-impression NEW ads, all read). Rivals: Zima 100, Sonic 53 (`core_competitors.md` 2026-11-27). No verdicts filled in the W48-fri Drive sheet. Each reference used once (`rv_w49_*` in `benchmarks`): 33 inspiration + 7 rival layouts, none used before.
**Formats growing now (and where we used them):** first-person "X didn't reach Y" + two label pills + split macro (Her Confidence, 9d, top 1.0%) -> W49_01; huge lowercase tagline over a one-stripe-clean surface (BISSELL, 26d) -> W49_02; condensed "BEFORE THE ..." morning-ritual headline over a moody counter (The FaceTub, 7d) -> W49_03; printed poster taped up in the real world (Walk Fulton, 8d) -> W49_04; raw trash-bin photo of the old product (Dr. Michelle, 10d) -> W49_05; story card "NEVER ASK HIM ... Do this instead" over a B/W photo (Laura McGreen, 7d) -> W49_06; raw towel photo + casual caption bubbles (douxds, 21d) -> W49_07; dark authority portrait + yellow headline + paragraphs (Self Growth, 33d) -> W49_08; orange-bordered imaging feature card (Ritualise, 7d) -> W49_09; "THE SECRET BEHIND ..." four check callouts (jcked, 7d) -> W49_10; red checklist + side profiles + bottom bar (HealRay, 7d) -> W49_11; strike-through swap rows (Armadilo, 20d) -> W49_12; frosty "Before you book ..." + red circle badge (Her Confidence, 9d, top 0.4%) -> W49_13; "One tin in." review card + red bar (Get 1906, 7d) -> W49_14; giant "PICK THE RIGHT ONE." stack (INGENIOUS, 8d) -> W49_15; red tear-off calendar "Christmas is coming" (PureHealth, 7d) -> W49_19; chalkboard sign on a bench (Grünanda, 9d) -> W49_20; neon-green doctor quote + photo cards (Invisalign UK, 22d) -> W49_21; lilac "For the 2am overthinkers." band (MoonBrew, 7d) -> W49_22; sticky notes on product, raw overhead (Native Pet, 34d, top 3.8%) -> W49_23; "Silky, Not Slimy" grey band + raw close-up (Lifelong Health, 16d) -> W49_24; handwriting on glass + "(or you don't pay)" (Leadgentic, 9d) -> W49_25; sleep photo + notification stack (HoneyBook, 14d) -> W49_26; "Both of these are him at sixteen." two futures (MedPulse, 8d; rebuilt with photos, not drawings) -> W49_27; brown complimentary-kit card (L'Occitane, 10d) -> W49_30; checklist pills over a luxury bathroom (Wonderly, 24d) -> W49_31; spec numbers around a can (Faction Labs, 42d) -> W49_32; "THIS or THIS" pair (Nuamore, 42d) -> W49_33; black deal + icon circles (SmileSet, 8d) -> W49_34; rounded BEFORE/AFTER + big stat (MomDaughts, 7d) -> W49_36; "Recommended for:" dash list (EMSense, 8d) -> W49_37; "THIS IS NOT ..." X/check grid (Reliefsweb, 44d; rebuilt with photo tiles, not icons) -> W49_38; glass pills "made simple" (MedExpress, 12d) -> W49_39.
Patterns: first-person admissions and "before you ..." warnings keep growing; raw, unstyled phone photos (bin, towel, sticky notes) sit beside very designed tiles; Christmas/gifting has replaced Black Friday framing in the newest ads (calendar pages, complimentary kits).
Skipped: cartoons/illustration (Skinny Coffee, Deos microbiome, SmartKidz, Self Growth map), memes/profanity (Llama "My kid can't poop", Jesus meme, Hismile), body-writing (sleep apnea neck, back pain, Hashimoto's), fake scarcity ("23 units left", "fuel costs rising"), fake news chyron (SmartKidz BREAKING NEWS), non-bathroom scenes we can't move without losing the idea (chili pot, gym, wedding, concert, car), pattern grids of many products (would show two Pods), layouts already in `benchmarks` (Bennett held sign, Johnson's VS, Mendable, Burst marble, Iron Paws repeat type).

## 13n. Dec 1 inspiration run (Tuesday W49 iterations, `weeks/2026-W49-tue`): `atria_pull.py inspiration` + `rivals`
2,243 ads fetched; 1,336 launched <7 days ago removed, 51 not growing, 24 non-English; **376 kept** (293 new since Nov 27; `data/inspiration_curated.csv`, sheets `sheets/inspiration_curated_1-4.jpg` all read, plus numbered grids of the 160 highest-impression NEW ads, all read). Rivals: Zima 100, Sonic 56 (`core_competitors.md` 2026-12-01). No verdicts filled in the W48-tue or W49-fri Drive sheets. Each reference used once (`rv_ref_t49_*` in `benchmarks`): 19 inspiration + 1 rival layout, none used before.
**Own winners re-read (current, Nov 1-30, 11 ads):** VID_DEN32 '6 of 7 pods leave live bacteria' $12.6K/2.03, DEN81 H3 $5.2K/1.91, H1 $3.6K/2.70 (up from $2.1K), VID_DEN105 $689/3.17, IMG_DEN64 51_12 $3.7K/2.04 + 51_3 $1.6K/2.43 (Ray native), VID_DEN24 'You've Been Lied To' $2.4K/2.54, IMG_DEN62 'Top 7 Ultrasonic Cleaners' $2.2K/**4.49** (spend +48%, ROAS up from 4.04), Gift PDP '40% Off + Free Gifts' $317/4.40. **One new winner:** TOFv1_ER2 DEN332 Hook 2 '#1 Dentures Cleaner (Clinical Grade At-Home)' $514/1.92 ('We tested every popular ultrasonic denture cleaner so you don't have to'): the comparison pillar again. Seasonal W49 (2025-11-24 to 12-14): 'Denture Native 4 - Story' $3.5K/**3.40** (+ Native 2 $852/3.35, Native 10 $738/2.73, Native 18 $275/2.74), 'Clean & clear dentures' PDP $470/**3.78**, 'Never brush your dentures again' story $460/3.00; retainer videos (Jesse D4 $184/1.52) are weak in this window.
**Formats growing now (and where we used them):** 'I'VE TESTED 5 ... 4 WERE SCAMS' caps bars over a product line-up (Honest Prepper Reviews, 28d) -> T49_01; two-column 'theirs lasts hours / ours fixes why' check vs X (Voraya, 9d, top 8.3%) -> T49_02; objects with handwritten price tags, raw top-down (Dr. Sarah Clarke, 8d, top 5.6%) -> T49_03; break-up sticky note on the old product at the sink (Peachy Men, 8d) -> T49_04; open book with one highlighted paragraph + label (Balmbare, 31d, top 2.4%) -> T49_05; half-stained/half-clean macro + button (Icy Bear Dental, 20d) -> T49_06; 'Is it collagen?' self-diagnosis checklist card (Ventamin, 42d, top 1.0%) -> T49_07; 'Was $30 / $9.99' giant price (PureFlow, 8d, top 0.4%) -> T49_08; black 'gift idea' note from the brand (Oralux, 7d) -> T49_09; vet bill 'Or you could just fix the water' (Pawira, 14d) -> T49_10; 'You've been blaming salt. It's crystal buildup.' callouts (Herbal Roots Journal, 12d; rebuilt with a photo, not a drawing) -> T49_11; 'Bought it for my belly. Kept it for my hips.' red circle (Menopause And Me, 10d) -> T49_12; BEFORE/AFTER circles + stacked question bars (Absolut Pet, 12d) -> T49_13; story question sticker + typed answers (The Stack, 9d, top 4.2%) -> T49_14; 'NO SUBSCRIPTION REQUIRED' was/now + fact list (PRFCT Hydration, 18d) -> T49_15; 'Your 70-year-old self will thank you' lilac curves (New Chapter, 12d) -> T49_16; 'APPROVED BY ...' box + dark feature panel (Saatva, 14d) -> T49_17; 'Our Only Sale' black offer circle (Versed, 12d) -> T49_19; Notes-app sale note with pasted photos (Petunia Pickle Bottom, 20d, top 1.5%) -> T49_20. Rival layout: Zima black/white split (T49_18).
Patterns: first-person admissions keep growing ('bought it for / kept it for', 'I've tested'); documents as proof (bill, book page, notes app, story Q&A) outnumber designed tiles in the newest ads; Black Friday tiles are still everywhere but the growing ones lead with a reason (no subscription, was/now, gift note) instead of the date.
Skipped: cartoons/drawings/memes (Bury Chiropractic, Jesus meme, menopause whiteboard sketch), profanity (Magna, Boot Buddy), fake scarcity ('ALMOST GONE', 'expires in 1 hour', 'sale on fire'), sepia/vintage story photos with no text, outdoor/kitchen/bedroom scenes we can't move (truck bed, freezer, pool, Christmas tree), survey-stat tiles (Deen 87%, BKM 83%: we have no approved outcome stats), designed testimonial cards (reviews stay fb_comment/trustpilot), layouts already in `benchmarks` (sticky-note offers, 'WE'RE SO SORRY' letters, bin photo, taped poster, Dawn split, week rows, venn).
Video transcripts: not re-transcribed this run (DEN32/DEN81/DEN24/DEN332 primary text read from `current_winners.csv`; time-boxed to the 9am deadline).
