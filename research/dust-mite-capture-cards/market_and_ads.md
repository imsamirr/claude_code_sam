# Dust mite capture cards: market research report (9 Dec 2026)

## Read this first: two sections could not be delivered

- **Amazon (section 1) is not done.** `amazon_search` and `amazon_product` failed on every call, including a retry, with "SerpApi account error: Your account has run out of searches". I did not browse amazon.com, so there is no top-15 table, no ratings or review counts, no bought-in-past-month figures and no review verbatims. What follows for Amazon is only what web-search snippets surfaced.
- **Google Trends (section 4) is not done.** `google_trends` failed with the same quota error. I have no seasonality, 5-year direction, region or rising-query data, and I have not substituted guesses.
- Both need a re-run once the SerpApi quota on the StefanBrain account is topped up.

Everything else below comes from the Swipes ad library, Similarweb (via `website_traffic`), Trustpilot and web search.

---

## 1. Market landscape

### Amazon US (unverified snippets only)

| Listing | ASIN | Pack | Price | Claims |
|---|---|---|---|---|
| "Dust Mite Capture Pads Up to 90-Day per Pad, No Spray & No Odor, Plant-Based Herbal Dust Mite Sticky Traps… Monitoring Card" | B0HS357SFN | 5 | $21.19 after a 15% coupon (about $4.24/pad) | 90 days per pad, plant-based herbal, sticky |
| Same listing family | B0HS3QLHPB | 8 | not seen | same |
| "Mite Repellent Pouches" (herbal sachets, not traps) | B0HMCKJFGK, B0H6WC7LVP | 15 | not seen | one sachet listing claims "up to 60 days" |
| Fight Mite "Dust Mite Capture Pads" (Fight Mite Global LLC / dreamtex home) | not found | 3 | not seen | 90 days, cotton pad, proprietary attractant called "Mite Perfume" |

- Brand names, ratings, review counts and country of origin were not visible for any of these.
- The B0HS… listings use "capture" and "monitoring card" wording that copies TrueClean's language, and the ASIN prefix suggests they are recent. Amazon clones have started.
- Amazon UK has herbal "mite exterminating pad" pouches (B0BXCMKML7, B08745L58Z, 10 pouches), which are sachets rather than traps.

### Outside Amazon

| Brand / product | Market | Type | Notes |
|---|---|---|---|
| TrueClean CaptureCards (truecleanhome.com) | US DTC | Lure plus adhesive card | The only brand scaling this format on Meta |
| ダニ捕りロボ (Nichikaku Laboratory) | Japan | Attractant mat in a soft case; dries mites out rather than gluing them | Cheapest regular size ¥1,668; attractant listed as "food flavor, natural desiccant, fragrance"; claims Tokyu Hands annual #1; indoor mites only. [Rakuten](https://item.rakuten.co.jp/danitori/10002/), [Mynavi](https://news.mynavi.jp/tick-removal-sheet/danitorirobo/) |
| Earth ダニがホイホイ, Mushuda ダニさん集まれ, LEC Varsan ダニーノ (12-sheet), Askul いなくなる (3-pack) | Japan | Attractant plus adhesive sheets, no insecticide | 3-month life is the category standard. [Askul](https://www.askul.co.jp/p/ER03645/), [LEC](https://wafuu.com/en-cn/products/v-dust-mite-attractant-sheet-m) |
| Toro Bed Bug & Dust Mite Trap | UK | Plastic adhesive monitor | 12-pack £29.99. [Screwfix](https://www.screwfix.com/p/toro-bed-bug-dust-mite-trap-12-pack/717aw) |
| "Ninja ROBO" | export | Appears to be an export version of ダニ捕りロボ (unverified) | A reseller review complains "$80 3 pack good for one bed and one drawer for 3 months" |

Japan is a mature mass-market category at roughly $3–6 per sheet. The US has no established brand besides TrueClean.

---

## 2. Paid ads (Swipes ad library)

Swipes counts are indexed library records, not spend.

### TrueClean / "The Natural Household"

- **Scale:** 496 live Meta ads, 733 total, 92 new in the last 7 days; 80% video, 20% image. None on TikTok or Google in the index.
- **Timeline:** brand's first ad 1 Apr 2026 (toilet product); CaptureCards landing pages start 19 Jul 2026. 470 of the live ads point at CaptureCards.
- **Pages:** main page "The Natural Household" (486 live), plus "Clean Home Review" (6) and "TrueClean" (4). There is a mirror domain, thenaturalhousehold.co.
- **Stack:** Shopify, Klaviyo, Judge.me, AppLovin Axon pixel, Google Ads.
- **Angles:** Hidden Root Cause 221 of 326 labelled ads, New Mechanism 76, Convenience 15. CTA is Learn More on 408 and Shop Now on 88, so most traffic goes to a presell page.

**Landing pages by live ads**

| Page | Type | Live ads |
|---|---|---|
| [/pages/mites-capturecards](https://truecleanhome.com/pages/mites-capturecards) "10 Reasons Why Allergy Sufferers Are Ditching Sprays…" | listicle | 177 |
| /pages/capturecards-not-a-cold "If You Wake Up Like This, It Is Not a Cold" | problem-solution | 68 |
| /pages/capturecards-tried-everything (and -v2) "I Tried Covers, Sprays, a $200 Purifier and Hot Washes" | personal-story advertorial | 36 + 34 |
| /pages/capturecards-proof "You Washed These Sheets This Morning. Explain This." | problem-solution | 32 |
| /pages/capturecards-cant-stop-itching | educational advertorial | 22 |
| /pages/capturecards-derp1 "It's Not the Dust Mites… It's What They Leave Behind" | educational advertorial | 17 |
| /pages/capturecards-menovsmite (perimenopause) | advertorial | 16 |
| Long-form PDPs (/capturecards-dust-mite-traps, -wake-rested, -pdp) | PDP | 12 + 10 + 2 |

**Strongest ads (transcripts pulled)**

| Ad | Hook | Length / run | Public post | Notes |
|---|---|---|---|---|
| [3 signs](https://www.facebook.com/ads/library/?id=1642904567611526) | "3 signs of dust mites you've been blaming on stress." | 77s, 54 days | 1.27M views, 4.3K likes, 640 shares | Tired / puffy / foggy, "I'm just getting older"; "microscopic terrorists"; "about 20 droppings each, every single day" |
| [Perimenopause](https://www.facebook.com/ads/library/?id=1565356225132394) | "I thought washing my sheets was cleaning my bed until I learned what was living underneath it." | 114s, 116 days | 1.05M views, 526 shares | "You didn't develop a new allergy. You got more sensitive to something that was already in there." "Up to 65% off" |
| [Lower nostril](https://www.facebook.com/ads/library/?id=1038400608786397) | "If it's always the lower nostril, the side you're lying on, that's not pollen." | 75s, 116 days | 946K views, 5.3K likes | Self-diagnosis test: clears when you stand up, gone when you sleep elsewhere |
| [Stop buying](https://www.facebook.com/ads/library/?id=1327838587068440) | "Don't buy another dust mite product until you hear this." | 124s, 107 days | 150K views | Spokesperson; snake-in-the-house analogy; names the pheromone (transcribed "narrow propionate", i.e. neryl propionate) |
| [Regret](https://www.facebook.com/ads/library/?id=27954970947501854) | "3 reasons I regret buying Capture Cards." | 54s, 119 days | n/a | Fake-negative listicle; ranked #1 in brand on 13 Nov |
| [Mites' POV](https://www.facebook.com/ads/library/?id=1789830095674695) | "She thinks changing the sheets gets rid of us." | 182s, 51 days | n/a | Mite-narrated comedy; "patented, and only available from TrueClean" |
| Static native | "The Mattress Trick For Dust Mites? (MUST READ)" | 116 days, 10 copies | n/a | Native-article image ad |

**Claims they repeat:** "plant-derived pheromone lure"; "captured up to 99% of dust mites in a lab study"; drawn "from over 50 [cm] away"; "30,000 homes"; 90-day money-back guarantee; one card lasts about 3 months; cut it open at week 12 and hold it to your phone light; no sprays, insecticide or plug; "up to 65% off".

**What is scaling**
- **Awareness level:** mostly problem-aware people who do not know dust mites are their problem (blaming pollen, a cold, stress, age, hormones). A second cluster is solution-aware ("tried covers, sprays, a $200 purifier").
- **Emotions:** frustration and disgust, validation ("it's never just you being lazy"), and visible proof on the card.
- **Symptom-first hooks** carry the highest public engagement. Segment-specific angles (perimenopause) work.

**Objections in ad comments (verbatim, from the lower-nostril ad)**
- "I've got a brand new mattress and my nose still does this." (60 likes)
- "I don't want to 'attract' them towards my pillow, that's for sure!" (30 likes)
- "where else could you put it besides near the pillow? I'm not going to sleep next to a trap."
- "How do I see the card after using for a couple months… as they seem sealed?"
- "This would freak me out! I'd never be able to sleep again!"
- Several commenters debunk the hook itself: lower-nostril congestion is gravity and turbinate blood flow.
- Positive: "I used to wake up with a puffy face and sneezing almost 5 days a week"; "I need a bunch for anytime I go away."

### Other dust-mite advertisers (no one else advertises a trap)

| Brand | Product | Live ads | Approach |
|---|---|---|---|
| [iDustMite](https://idustmite.com) (UK/IE) | Zip encasement sets, from £149 / €209 | 20 live, 456 total | Founder-led ("ex NHS, 1,000+ consultations"); 2-minute quiz funnel; "Your antihistamine did not get weaker. Your bed got worse."; 30-day returns |
| Clarifion ("Homeowners vs. Dust Mites" page) | Plug-in ionizer | 17 on one dust-mite page | "Save 46% with bundle" |
| AeroPure (AU, "Dust Mite Solutions" page) | Air purifier | 11–12 | Copies TrueClean's native headline format: "2 Years of Dust Mites… GONE IN DAYS??" |
| Pacagen | Allergen-neutralising spray | few | "deactivates on contact"; gut-health angle |
| The Ultimate Snooze | Kapok/latex pillow | 281 brand-wide | "Are You Allergic to Your Pillow?"; listicle |
| getuvlizer.co.uk ("Families vs. Dust Mites") | Bedside ionic purifier | stopped after 200+ days | "I reached for my inhaler at 2:34 AM" |
| Euclove (AU), loungon / britneed / Saker | Linen spray, UV mattress vacuums | small | "60% off" PDP-direct |

---

## 3. Traffic (Similarweb modelled estimates, directional only)

| Domain | Monthly visits | Rank | Notes |
|---|---|---|---|
| truecleanhome.com | not reported | global 374,219; US 85,728 | 89.6% US, 8.1% Canada; bounce 73%; 1.52 pages/visit; 1m31s. Swipes shows +8.43% month on month |
| thenaturalhousehold.co | no profile | n/a | |
| idustmite.com | 28.2K | global 880K | 44% US, 15% AU, 15% UK |
| missionallergy.com | 16.1K | global 1.09M | legacy allergy retailer |
| theultimatesnooze.com | 10K | global 1.89M | |
| aeropure.com.au | not reported | AU 26,186 | 98% Australia |
| clarifion.com | not reported | global 75,860 | multi-product |

- Swipes models TrueClean's revenue at $72K–$164K per month. That looks low against 496 live ads and several ads with over 1M views; treat it as a floor, not a measurement.
- Trustpilot for truecleanhome.com: 4.6 from 196 reviews (76% five-star, 3% one-star), profile claimed September 2026. Most reviews are written at order time, before use.
- Trustpilot verbatims: "My cough stopped the first night"; "Is it a coincidence or is it really working?"; "strong chemical odor that gave me a terrible headache… not sure if this may be a scam"; "I would wait until they receive the first order… before pushing bulk quantity purchasing."

---

## 4. Demand

Not available (see top). No data.

---

## 5. Supply side (thin; cost figures are estimates)

- **The science TrueClean leans on is real.** A 2014 paper in *Insects* ([PMC4592581](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4592581/)) reports neryl propionate as a male-released aggregation pheromone of *D. pteronyssinus*, attractive in olfactometer tests over at least 50 cm. That matches their "50 cm" line.
- **The "patented" claim is unverified.** I found no patent naming neryl propionate. Related patents exist: US 8,715,704 (Rothamsted/LSHTM, neryl formate powder lure), US 11,324,209 ("Composition to promote migration of acarids") and CA 3012537 ("Method and device to trap acarids"). Whether TrueClean licenses any of them is unknown. Get a freedom-to-operate check before using a pheromone lure claim.
- **What the card likely is (my inference):** a sealed paper or non-woven sleeve of roughly 10×15 cm holding an adhesive sheet and a small dose of attractant. A Japanese listing gives the bill of materials as rayon, polyester, fruit fragrance and adhesive sheet, made in China. Japanese sheets commonly use food-flavour attractants rather than a synthesised pheromone. The dimensions and ingredients of TrueClean's card are not confirmed.
- **No direct OEM listing found.** Searches on Alibaba, Made-in-China and 1688 did not surface a mite-specific lure-and-adhesive card.

| Reference point | Price | MOQ |
|---|---|---|
| Generic sticky insect traps (Made-in-China category pages) | $0.07–$0.20 per piece FOB | 2,000–20,000 |
| Rodent glue boards with OEM logo (Alibaba) | $0.65–$0.70 | 2,000+ |
| "Anti-mite pad" from a trading company ([Alibaba](https://www.alibaba.com/product-detail/Dust-Mite-Killing-Pad-Anti-mite_1600930641046.html)) | $3.97–$7.55 | 2 (not a real factory price) |

- **My COGS estimate:** $0.15–$0.50 per card landed with printed sleeve and box, at MOQ 3,000–10,000. Against roughly $4–$7.50 retail that is a gross margin above 90%. This needs real quotes.
- **Japanese leads:** Kuraray Trading sells a trap-sheet material, ["danitori ze"](https://trading.kuraray.com/en/products/danitori-ze/) (no insecticide). Aglaia Clinical Aromatic Lab does small-lot printed anti-mite stickers, but those are repellent, not traps.
- **Regulatory flag (not researched in depth):** a lure-plus-trap sold with pest or allergy claims may fall under EPA FIFRA device or pesticide rules, and symptom-relief claims carry FTC risk. Take legal advice before launch.

---

## 6. Pricing and offer patterns

| Seller | Ladder | Per card | Guarantee | Recurring |
|---|---|---|---|---|
| TrueClean (Swipes product data plus your brief) | 4 cards $29.99 (compare-at $51.96) up to 40 cards $164.99; "up to 65% off" | $7.50 down to $4.12 | 90-day money-back | Auto-refill product at $37.49; "2-Year Refill Supply" upsell at $14.98; post-purchase cheaper-bulk offer |
| Amazon clone (unverified) | 5 for about $21, 8-pack | about $4.24 | n/a | n/a |
| Japan mass market | 3–12 sheet packs | about $3–6 | none | none |
| iDustMite | £149–€209 sets | n/a | 30-day returns | none |
| Clarifion / vacuums | "46% off bundle", "60% off" | n/a | n/a | n/a |

- AOV comes from cards-per-bed arithmetic (2 per bed, times beds, times 3-month replacement), not from accessories.
- No free gifts were seen in the category.
- TrueClean's emails show a BFCM cadence with small stacked codes (5% off).

---

## Gaps and positioning opportunities

1. **Proof you can see earlier.** TrueClean's card is sealed, and proof arrives at week 12 by cutting it open. Buyers ask how to see it. A clear inspection window (as Toro has), a bundled pocket magnifier or UV light, or a mail-in or photo "mite count" would beat it.
2. **The "attracting them to my pillow" fear** is the top-liked objection and nobody answers it. Options: frame placement as under the mattress or at the foot of the bed, or explain that the card draws mites away from the sleeper.
3. **Honest mechanism.** Their strongest hook (lower nostril) is debunked in their own comments, and the "99%" and "patented" claims are not sourced publicly. A brand with a named third-party lab test and a published protocol could own credibility.
4. **Allergen, not just mites.** TrueClean's own page says the problem is "what they leave behind", yet traps do not remove existing droppings. Nobody sells a trap plus allergen-removal system (card with a wash additive, spray or encasement). That also answers "brand new mattress and my nose still does this".
5. **Untargeted segments.** Children's beds and parents (iDustMite does this in the UK; no US trap brand does), eczema and night itch, asthma, pet beds, sofas, travel and hotels ("I need a bunch for anytime I go away"), dorms.
6. **A quiz or diagnostic funnel.** iDustMite uses one; TrueClean does not.
7. **True subscription.** A per-bed, 90-day auto-ship with a replacement reminder is under-built; TrueClean has only 14 ads on its auto-refill product.
8. **Odour and packaging.** A reviewer reported a "strong chemical odor" from the shipping wrap. "Unscented, tested" is an easy counter-claim.
9. **Channel white space.** No trap brand is indexed on TikTok or YouTube, and Amazon has no branded leader yet, only generic clones.

## Not verified
- All Amazon data (brands, prices, ratings, reviews, volumes, origin).
- All Google Trends data.
- TrueClean's actual card dimensions, ingredients, supplier and patent status.
- Mite-specific OEM unit cost and MOQ (estimates only).
- Who is behind the Fight Mite and "Ninja ROBO" products.
- ExAller and Acar'Up (European textile traps I looked for; nothing surfaced).
- Revenue and traffic figures are modelled.

Swipes links: [TrueClean brand page](https://stefanbrain.com/swipes/brands/ec57310d-fe0b-4252-beae-1a17de1cc7c9), ["dust mite" search](https://stefanbrain.com/swipes/discover?q=dust+mite&floor=off). No files were written to any repo.
