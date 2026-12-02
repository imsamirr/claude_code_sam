# Competitor teardown: Sculpiflex and Revomadic (REVO Smart Cupper)

Research only, no copy. Collected 2026-12-02. Our product is a handheld body device with heat, dynamic cupping, red light and microcurrent.

**Sources:**
- Live sites, by curl and the web_extract tool.
- Shopify `products.json` for Revomadic.
- Similarweb, through StefanBrain `website_traffic`.
- Atria Inspo, used read-only:
  - advertiser resolve and overview
  - ad_search with advertiser scope
  - transcript_get
  - ad_angle tagging aggregates
- StefanBrain Swipes, used read-only: get_brand, search_ads, get_ad.

**Atria IDs** take the form `m<library id>`. The Meta Ad Library URL is `https://www.facebook.com/ads/library/?id=<id without the m>`.

**Day counts** are days running as of early Dec 2026, per Atria.

---

## 1. SCULPIFLEX

### 1.1 Company and store
- **Operator:** MIDAGENCY LTD, Strovolos, Nicosia, Cyprus. It is a WooCommerce/WordPress store.
- **Payments and tracking:** Shop Pay, PayPal, Stripe, Microsoft Clarity, GA and GTM.
- **Footer disclaimer:** "THIS UNIT IS NOT A MEDICAL DEVICE."
- **Footer links:** FAQ, Reviews, How to use, "Is Sculpiflex legit?" and About us. /faq/ returns a 404.

### 1.2 PDP: https://sculpiflex.com/product/sculpiflex-full-kit
- **Title:** "Sculpiflex™ 2.0 Full Kit – The Original 4-in-1 Device"
- **H1:** "SCULPIFLEX™ 2.0 – THE ORIGINAL 4-IN-1"
- **Subhead:** "Tighten the look of loose skin, target stubborn areas & smooth the appearance of cellulite in just 15 minutes a day, without surgery."
- **Announcement bar:** "BLACK FRIDAY: BEST PRICE EVER + FREE SHIPPING!"
- **Ticker:** 30-Day Money-Back Guarantee / 100,000+ Happy Customers / Free Worldwide Shipping / Painless & Lab-Tested by SGS
- **Rating:** 4.6, "1,500+ reviews". The home page widget shows 630.

**Price**
- $109.90, against a compare-at of $369.90 ("Save 70% OFF").
- The subscription toggle is ON by default. It adds Pro-Gel "every 4 weeks, cancel anytime" at $39.90 per refill; one-off gel is $44.90.
- One-time purchase is $147.00 ("Save 60% OFF").
- Several reviews mention ticking the subscription by accident. This is a dark pattern and a customer-service complaint driver.

**Delivery:** 3-8 business days.

**Bullets**
- "Pro-grade 4-in-1 technology: Heat Therapy + Dynamic Cupping + Red Light Therapy + Microcurrent"
- "Reaches all 3 skin layers, where fat, loose skin & cellulite actually live"
- "Inspired by treatments used in professional clinics, painless, no scars, no downtime"

**Callout:** "Watch Out For Cheap Replicas."

**Kit:** device, belly/arm/leg attachments, and Pro-grade conductive gel.

**Settings:** DCP (cupping) levels and EMS levels.
- The PDP gives no heat temperature, wavelength or battery figures.
- Ads and advertorials add the specs: "660nm" or "630-660nm", a "2026 upgraded battery 5x longer life", "dual-frequency microcurrent" and a "registered serial number".

**Mini-FAQ:** how it works, what it feels like ("warm spa massage with a light tingling... no bruising"), and where to use it.

**Page sections, in order:**
1. "As featured in" press logos.
2. "THE BODY YOU STOPPED BELIEVING WAS POSSIBLE". Three benefits:
   - skin bounces back (post-pregnancy / post-weight-loss)
   - stubborn areas and cellulite
   - "Recognize yourself again"
3. "REAL RESULTS, ON CAMERA". Before/after video testimonials:
   - Lauren M., 46, lost 60 lbs
   - Karen D., 52, googled tummy tuck
   - Patricia L., 62, sleeveless at granddaughter's wedding
   - Nicole G., 45, cellulite and shorts
   - Emily R., 34, second baby, booked a tummy-tuck consult
4. "100,000+ PEOPLE HAVE ALREADY CHOSEN", with rating bars.
5. "THE 4-IN-1 SYSTEM", a tech explainer.
6. "HOW TO USE IT, IN 4 STEPS".
7. Comparison table "SCULPIFLEX VS THE REST" against creams, clinic and surgery.
   - Prices shown: $369.90 vs $147 creams vs $100-$1,000/session vs $5,000-$12,000.
   - It also lists a "30%+ complication rate" for surgery.
8. "THE SCIENCE BEHIND SCULPIFLEX".
9. SGS study: 35 women aged 30-45 over 8 weeks.
   - +10.88% elasticity, 13.09% firmer, -38.51% belly wrinkles, p<0.05.
   - Report no. GZCPCH25005896-01.
10. Guarantee block.
11. "It's time to stop hiding" bullets.
12. FAQ, covering:
    - how it works
    - "Will it work for MY problem"
    - pain and safety (pregnant: check with a doctor)
    - how often to use it
    - results timeline: firmer in week 1, visible in weeks 2-3, tone in week 4
    - vs creams, clinic and surgery
    - what if it doesn't work
    - where to buy: official site only, not Amazon
13. Reviews. Many are about customer service.

### 1.3 Other products and upsells
- **Pro-Grade Conductive Gel:** $44.90; 3-pack $89.90-$99.90; 6-pack $129.90-$149.90.
- **Creams, $39.90 each:** Anti-Cellulite, Anti-Loose Skin, Anti-Stretch Marks.
- **Slimmy Gummies:** $39.90.
- **Collagen+ Powder:** $49.90-$209.90.
- **VIP 2-Year Protection Warranty:** $19.90, as an upsell.
- **Email:** 25 emails indexed, mainly "25% off + free shipping". Example: "The Final Hours of 25% OFF Are HERE!"

### 1.4 Pre-landers and funnel
Swipes indexes 26 landing pages.

**quiz.sculpiflex.com** (Heyflow), the biggest landing page: 1,084 ads, 38% of last-90d ads.
- "Find Out How Fast This #1 Body Sculptor Can Work for You. 9 out of 10 people don't expect what they see on the final screen"
- Starts with age brackets.
- A Spanish version runs at quiz-es.sculpiflex.com.

**/sp/scam-01** (286 ads): "'Sculpiflex Is a Scam.' I'm the Founder..."
- Founder story under the byline "Christy Matis". Covers knockoffs and the 3 skin layers.
- Testimonials: Linda H. 52, Martina D. 42, Susan S. 47.
- Cost math: tummy tuck $9-15K, clinic $2,400-4,000, creams $960 a year.
- "Real Sculpiflex Checklist".
- "EARLY BLACK FRIDAY 60% OFF".
- Variants: lbs-scam-02 (68 ads) and the Spanish es/sp/scam-01.

**/sp/flabby-arms-01** (160 ads): "7 Reasons Why Even Celebrities Are Ditching Invasive Surgeries and Choosing This Sculpting Device Instead"
- Byline "Olivia Peterson".
- Claims "boosting collagen production by up to 70%", "dermatologist-approved", results "in as little as 5 days" and "2026 model sculpts 2x faster".

**/sp/loose-skin-adv-mdm-01**: the same listicle template for the belly.
- "boosting collagen production by up to 300%"
- "300% more effective than creams"
- "By 90 days... look like they got a tummy tuck without the surgery"

**Other pages:**
- lbs-newt-01 (news style)
- ce-mdm-01 (personal story, cellulite)
- fa-mdm-02
- clst-01
- lbs-limph-05 and bf-limph-03 (lymphatic)
- belly-fat-adv-mdm-01
- lbs-edt-02

**PDP:** 687 ads point straight to the PDP.

### 1.5 Traffic
- **Similarweb, Oct 2026:** 504.7K visits; 80% US and 10% CA; bounce 55.6%; 3.01 pages per visit; average visit 2:35.
- **Swipes:** Aug 201,562 visits; Sep 278,700. The trend is rising.
- **Similar sites:** thermoslim.co, nordicsculpt.com, redusculpt.com.

### 1.6 Risky and inconsistent claims seen across the site, landing pages and ads
- "clinically proven" (ad transcript)
- "recommended by plastic surgeons"
- "dermatologist-approved"
- "board-certified dermatologist" Dr. Christy Matis presented as the creator. This looks like a constructed doctor persona with several FB pages.
- "Dr. Elena Dinkollari" quote
- "clinical trial with 1,000 women: 93% tighter, 91% stretch mark reduction, 97% decreased cellulite, 300% more effective"
- "Dynamic Cupping breaks down fat cells to drain fatty tissue"
- "melting pulses"
- "unlock alpha 2 receptors"
- "ERCs Elastic Response Cells"
- "Hollywood celebrities rely on"
- "13 times more powerful than creams"
- "sold out three times"
- A "90-day money-back guarantee" in one ad against 30 days on the site.
- Inflated discounts such as "88% OFF" and "triple discount".
- Customer counts that don't agree: 15,600 / 65,000 / 100,000.

### 1.7 Ad accounts (Atria)

| Atria id | Page | All-time ads |
|---|---|---|
| m106421158852533 | Try Sculpiflex | 6,567 |
| m103469342790992 | Christy Matis / Dr. Christy Matis | 1,609 |
| m1139074375959441 | Christy Matis (2nd page) | 635 |
| m125790300614469 | Body Stories with Anna / Anna Whitfield | 1,067 |
| m163832333480772 | Liam Brooks | 2 |
| (Swipes only) | After 40 Beauty | n/a |

**Last 90 days, 4 main pages combined**
- 2,843 active ads: 89% video, 11% image, 2 carousels.
- Countries: CA 63%, GB 62%, US 59%, AU 58%, NZ 40%. Ads target several countries, so the shares add to more than 100%.
- Personas: Results Seeker 44%, Body Confidence Boost Seeker 33%.
- Themes: Problem & solution 84%, Before & after 59%, Features 50%, Promo 32%, Authority 18%.
- CTA: mostly Learn More.

**Top headlines (90d)**

| Headline | Ads |
|---|---|
| "Firm Body or Money Back!" | 1,173 (41.7%) |
| "Take the FREE QUIZ ➡️" | 415 |
| "👉 At-Home Tummy Tuck" | 126 |
| "Sculpt Your Dream Body in Seconds" | 123 |
| "Scam or Not?" | 108 |

**Top spoken hooks (90d), with ad counts**

| Hook | Ads |
|---|---|
| "Tummy tucks exist because no plastic surgeon will tell you that cutting the loose skin off" | 46 |
| "This is the biggest mistake women with loose belly skin can make." | 39 |
| "I took the treatment I was charging $600 a session for and put it in a device in one visit." | 28 |
| "What's the fastest way to tighten your loose belly skin?" | 27 |
| "What's the fastest way to flatten the stubborn couch below your belly button?" | 17 |

The fifth hook reads "couch" as Atria transcribed it, which is probably "pouch".

**Landing pages (90d):** quiz 1,084; PDP 687; scam-01 286; flabby-arms-01 160; lbs-scam-02 68.

**Atria ad_angle aggregate, last 180d, 4 pages (top 20 of 100 groups; ads, longest run in days)**

| Angle | Ads | Longest run |
|---|---|---|
| Achieve body goals | 898 | 359 |
| Non-invasive solution | 694 | 359 |
| Sculpt without spa bills | 637 | 359 |
| Effective home solution | 556 | 99 |
| Visible results in weeks | 549 | 529 |
| Non-invasive alternative to surgery | 541 | 529 |
| Reverses the damage that my pregnancy and weight shifts left behind | 477 | 253 |
| Enhance self-esteem | 462 | 529 |
| Unlock stubborn fat | 456 | 99 |
| Turn back clock on aging skin | 411 | 101 |
| Firm loose belly skin at home, no surgery. | 391 | 287 |
| Unlock sculpted results | 382 | 77 |
| Skip the $10,000 tummy tuck. | 364 | 154 |
| Skip the $300 clinic – firm your belly at home | 364 | 287 |
| Fix root cause | 335 | 54 |
| Tone without invasive treatments | 330 | 281 |
| Tap below and watch that pooch disappear in weeks. | 323 | 248 |
| If your loose belly has you googling tummy tuck prices, stop and do this instead. | 307 | 248 |
| If your stomach is ruining your bedroom, try this before you give up on it. | 306 | 248 |
| Visible results | 300 | 127 |

**Swipes angle labels (79 ads labelled):** Comparison 54, Product features 9, Villain/Exposé 8.

**My problem-area tally, from reading hooks, landing pages and transcripts**
- Loose belly skin / tummy-tuck alternative: dominant, about 60%+ of creative.
- Flabby or loose arms: second.
- Cellulite: third. The Anna page and ce-mdm-01 carry it.
- Scam/knockoff rebuttal: a large funnel of its own.
- Holiday discount ads.
- Post-weight-loss and postpartum skin.
- Lymphatic: minor (limph pages).
- Stretch marks: minor.
- No GLP-1 angle found. The keyword search was noisy, 4,483 semantic "matches" that were all noise.
- No pain, knots or recovery angle.

### 1.8 Sculpiflex ad-by-ad log
Format below: ID | format, length | headline | start date / days running | landing page | hook (verbatim) | notes.

**Long-running evergreen static and promo ads**

- **m552649704446473** | image | "FLASH SALE‼️" | 2025-06-21 / 527d | 7 duplicates
  - Body: "This weird new device is going viral, it's rated the #1 body sculptor for 2025..."
  - Notes: virality and "#1" claim, discount.
- **m4227940277427171** | image | "Firm Body or Money Back!" | 527d | 5 duplicates
  - Body: "🚨 TODAY ONLY: Get an extra 20% OFF with code SUMMER20‼️"
- **m782046850823278** | video 61s | "Today Only: Extra 20% Off" | 2025-07-11 / 506d | best rank 2
  - Hook: "Have you still not bought SculpaFlex because you think it's expensive?"
  - Transcript: "clinically proven three-in-one technology", "13 times more powerful than your expensive creams".
  - Notes: a price-objection ad, still running on the 3-in-1 claim.
- **m1366135065525126** | image | "Holiday Deal Ends Soon…" | 2025-12-23 / 344d | rank 4
  - Body: "Sculpiflex's Christmas Sale Is Insane This Year... 88% OFF + Free Shipping with code XMAS20"
- **m974915952064673** (Swipes 637c726e) | Mother's Day | 193d | 6 duplicates
  - "MOM20", 88% OFF.
- **m1067141495786762** | video 26s | "88% OFF with code SUMMER20" | 109d | best rank 2
  - Hook: "The triple discount is live..."
- **m4053346381641520** | video 190s | Labor Day "up to 75% OFF" LABOR20 | 85d | rank 5
- **m2351284945631300 / m1831189274671073** | Halloween HALLOWEEN25 and Black Friday FRIDAY25
  - Copy: "Sculpiflex 2.0... 4 Technologies. 25% Faster Results."
  - Notes: the 2.0 relaunch from 3-in-1 to 4-in-1.

**Doctor, surgeon and dermatologist authority videos (tummy-tuck alternative)**

- **m1313071357198844** | video 197s | "Lift & Tone Flabby Arms 💪" | 2026-06-30 / 155d | current rank #1 of 658 | 4 duplicates | LP flabby-arms-01
  - Hook: "This is the biggest mistake women with loose arm skin can make."
  - Notes: cosmetic dermatologist persona, "collagen collapse", "660 nanometer", menopause, "60% discount".
- **m999183445913126** | video 279s | "👉 At-Home Tummy Tuck" | 187d | 4 duplicates | LP quiz
  - Hook: "This is the biggest mistake women with loose belly skin can make. I performed over 800 tummy tucks in my career..."
  - Notes: surgeon-daughter/mom story, "adrenergic/alpha 2 receptors".
  - Body: "Forget The Risky Tummy Tuck‼️ Hollywood celebrities rely on a method that stimulates melting pulses"
- **m2214263166080307** | video 132s | 2026-07-17 / 138d | rank 3 | LP lbs-newt-01
  - Hook: "What's the fastest way to tighten your loose belly skin?"
  - Notes: "recommended by plastic surgeons", women aged 35-78, mom pooch.
- **m3511992112314122** | video 175s | 32d | rank 11
  - Hook: "Sagging arms? ... My patients laugh at me when I tell them their arms aren't fat — it's loose skin caused by collagen breakdown"
- **m1308860807645648** | Christy Matis page | "Skin Care Expert: 'Skip the tummy tuck surgery'" | 323d | 5 duplicates
- **m1140313904208299** | Christy Matis page | 359d

**Price-anchored tummy-tuck comparison (UGC)**

- **m3767333920237651** | video 89s | "Take the FREE QUIZ ➡️" | 2026-01-09 / 324d | 7 duplicates | LP quiz
  - Hook: "This is Kim. She paid $10,000 for a tummy tuck... And this is me. I paid $90"
  - Body: "Still considering a tummy tuck for loose belly skin? ... over 65,000 women are switching to the Sculpiflex System"
- **m1769465707762176** | same copy | 170d | 10 duplicates
- **m3325116554332096** | video 121s | LP quiz | 2026-01-04 / 331d | 7 duplicates | best rank 3
- **m1348372423897191** | video 66s | "Today Only: Extra 20% Off" | 2026-06-12 / 173d | rank 1-2
  - Hook: "Make it cheaper and I'll cancel my tummy tuck consultation." / "Okay, okay, here's 68% off, but please don't tell my surgeon."
  - Notes: SUMMER20, "88% off".
- **m2552910875194997** | surging
  - Hook: "Still considering a tummy tuck, an arm lift or a thigh lift? ... over 100,000 women"

**Cellulite**

- **m4269329663328769** | video 235s | "The New Weird Way To Get Rid Of Cellulite" | 194d | 6 duplicates | LP quiz
- **m2199692003935717** | Anna Whitfield page | video 235s | 2026-07-19 / 136d | rank #1 on page | LP ce-mdm-01
  - Body hook: "Not ready to break up with your cellulite? You might just want to keep scrolling!"
  - Spoken hook: "Cellulite is not a fat problem, it's not a genetics problem, and it's definitely not a cream problem."
  - Notes: 42-year-old narrator, med spa $2,400, "90-day money-back guarantee", "up to 68% off".

**Scam rebuttal (founder interview)**

- **m4024043244397840** | Christy Matis page | video 226s | 2026-10-10 / 53d | rank #1 of 425 | LP scam-01
  - Body: "Sculpiflex Is 'Just a Scam'? I'm Dr. Christy Matis. I Created It. Here's the Truth."
  - Spoken hook: "I've got the comments under your own ads here. It's a scam. My friends did nothing. The before and afters are fake."
  - Notes: interview format, "board-certified dermatologist", serial number, the "1,000 women" study at 93%.
  - The same creative is in Swipes as 53c083df (Meta library id 1627773712335918), running 72 days with 8 same-creative ads.
- **m1076720195042038** | Christy Matis page | image
  - Hook: "If you bought Sculpiflex because you saw one of our ads, we actually owe you an apology."
- Headline "Scam or Not?" runs on 108 ads. The Spanish version is "¿Estafa o No?".

**Anna Whitfield / "Body Stories with Anna" (first-person native and advertorial)**

- **m1890167544934448** | image, long-form body | 193d | 5 duplicates
  - Hook: "If you're seriously considering a tummy tuck, I need you to read this before you sign anything... I was $9,400 deep"
- **m994261539816294** | video 51s | "My honest Sculpiflex update after 20 days" | 187d | 4 duplicates
- **m1117569370740662** | image | 73d
  - Hook: "He walked right past me. Twice. My ex-boyfriend... 30-year high school reunion"
  - Headline: "Toned my loose belly skin for our 30-year reunion. My ex didn't recognize me (then asked me out)"
- **Swipes image hooks from this page:**
  - "This Bizarre Trick Fixes Saggy Arms in 9 Days (Beauty Industry Is LIVID)"
  - "I thought my dermatologist was pranking me when she showed me this... At 58"
  - "The Reddit thread that made me cancel my tummy tuck"

**Other**

- **Swipes:** "Fix Flabby Arms Without Surgery - Up to 80% OFF!". BF25 "replacing $3,000 arm lift surgeries", 320 days.
- **Women's Month:** WOMEN20.
- **Spanish:** quiz-es and "¿Estafa o No?".
- **Liam Brooks page:** 2 ads, LP lbs-edt-02.

### 1.9 Comments
- **Not obtained.** Atria has no comment data. Swipes get_ad with include_comments returned nothing; there was no public_post data.
- **Indirect evidence.** The brand quotes its own comment sections in the scam-rebuttal funnel:
  - "It's a scam"
  - "My friends did nothing"
  - "The before and afters are fake"
  - "just another vibrating gadget"
  - an apology ad to people who "bought because you saw one of our ads"
- **Customer-service themes in reviews:** accidental gel subscription, refunds.
- **Inference:** the main objections are distrust, fake before/afters, no results and the knock-off market.

---

## 2. REVOMADIC (REVO Smart Cupper)

### 2.1 Company and store
- **Brand:** REVO by Revomadic, "Revolutionary by Design". The Sculptor is "Designed in Florida".
- **Platform:** Shopify.
- **Apps:** Klaviyo, Okendo reviews, Zipify OneClickUpsell (post-purchase), Appstle subscriptions, Triple Whale, Elevar.
- **Pixels:** AppLovin, Pinterest, Snap, X.
- **Related domain:** modernskincare.co, which carries the Face Genie.

### 2.2 PDP: https://revomadic.com/products/smart-cupping-massager
The en-ca link redirects here.

**Header**
- **Product name:** "REVO Smart Cupper"
- **Subhead:** "At-home cupping therapy for knots, tension & sore muscles – relief within minutes"
- **Sale:** CYBER WEEK SALE, $138 → $88, 36% OFF. "36% OFF AUTO-APPLIED TODAY". "Low Stock 97%".
- **Rating:** 4.80 from 28,379 reviews (25.4k five-star, 179 one-star); 95% recommend.

**Bullets:** 1M+ Happy Customers / 30-Day Returns / Free Shipping; Relieve Knots & Aches; Increase Blood Flow & Joint Mobility; Targets back, shoulders, feet; Easy-to-Use & Adjustable.

**Quantity tiers**

| Tier | Price per cupper | Saving | Label |
|---|---|---|---|
| Buy 1 | $49 | $20 off + free shipping | |
| Buy 2 | $44 | $50 off | "MULTI-AREA RELIEF" |
| Buy 4 | $39 | $120 off | "GIFT BUNDLE" |
| Buy 6 | $35 | $259 off | |

**Order bumps:** Enhancer Kit +$19 (oil + cream); Attachment Kit +$14 (smaller and curved cup heads).

**Free gifts, "+$55":** Mini Scraper (gua sha), Modern Cupping eBook, Full-Year Warranty, Free & Fast Shipping.

**Mini-FAQ:** does it work; ease of use; where to use it; how fast marks fade; guarantee; shipping; HSA/FSA.

**Page sections, in order:**
1. "As seen on" logos.
2. "1M+ people can't be wrong" reviews. One is from "Dr. Erin Cooper · Verified buyer"; erinrcooper is also a whitelisting partner.
3. "Goes wherever pain lives. Back, shoulders, legs, feet".
4. Benefits grid: Direct Pain Relief, Reduce Inflammation, Improve Mobility, Increase Blood Flow, Fight Cellulite, Improve Skin, Increase Recovery, Relieve Knots.
5. "SYNERGIZED MODERN THERAPY Relieve. Recover. Restore". Features: Dynamic Suction; Heat up to 107°F; Red Light 660nm; 12 settings.
6. "Proven by Science, Verified by Users" stats. They render as 0%, a broken counter.
7. "What's Inside the Kit".
8. "The original: patented, tested, proven" vs "Cheap Copies".
9. Okendo reviews. One review says it "helped release toxins and inflammation" for endometriosis.

### 2.3 Main ad landing page: /products/revo-smart-cupper-savings-bundle
About 50% of ads point here.
- **Price:** $215 → $88 (59% OFF). "Low Stock 89%".
- **BOGO tiers:**
  - Buy 1 Get 1 FREE: $44 per cupper ($127 off)
  - Buy 2 Get 2: $39 per cupper, "MOST POPULAR" ($244 off)
  - Buy 3 Get 3: $35 per cupper, "BEST VALUE" ($349 off)
- **Free gifts, with stated values:** Pre-Therapy Oil $20, Post-Therapy Cream $20, Mini Scraper $10, eBook $15, warranty $15, shipping $15.

**Kit**
- **Pre-therapy oil:** vitamin C, argan, jojoba, orange, rose, coconut, "collagen stem cells".
- **Cupper:** "Boost blood flow, release toxins & improve cellular immunity". Features Dynamic Suctioning, Red Light, Infrared Heat, Vibration.
- **Post-therapy cream:** arnica, Vitamin K 5%, menthol 5%, magnesium 2%.

**Specs (FAQ)**
- 12 intensity levels.
- 425 g; 17.8 x 13.3 x 8.6 cm.
- Battery: 3h on max, up to 9 x 20-min sessions. Charging: 3-4h, USB-C.
- Suction: -5 to -60 kPa.
- Red light: 630-670nm.
- Heat: 100-122°F (38-50°C). The PDP says "up to 107°F", so the two pages disagree.

**Other FAQ points**
- It recommends using several cuppers at once, which drives the bundles.
- Bruise marks are "temporary and indicates the effectiveness".
- It claims partnerships with physical therapists, physicians and chiropractors.
- Warranty: 1 year in the FAQ, 2 years on the home page and in one ad.
- Shipping: 3-10 business days in the US, free worldwide.
- HSA/FSA eligible.

### 2.4 Home page, catalogue and adjacent threat
- **Home page:** Cyber Week, up to 65% off.
- **Products:** Smart Cup, Collagen Jelly, Vibration Plate ("smooth cellulite"), Face Genie, REVO Sculptor, Pill massage gun, Enhancer Kit, Walking Pad.
- **B2B claims:** "Over 3,700+ therapy centers... trust REVO", plus a distributor program.
- **Blog:** advertorial-style posts on lower back, athletes, heel pain and plantar fasciitis. Example: "How a 16-Year ER Nurse's 4:52 AM Breaking Point Exposed The 'Compression Lie'...".
- **products.json:** many duplicate cupper PDP/LP handles at $88-$210. Also the Genie Smart Wand $78-199, Collagen Jelly, Walking Pad and Vibration Plate $139.

**REVO Anti-Cellulite Sculptor (/products/revo-sculptor): a direct competitor in our space**
- Positioning: "5-Minute Body Sculpting & Refinement".
- Price: $179 → $89. SOLD OUT at time of check.
- Rating: 4.8 (2,317 reviews).
- 60-Day Money-Back; 2-year warranty on registration.
- **Kit:** Sculptor, Anti-Cellulite Oil, large and small cups, cable. A higher tier adds the Post-Therapy Cream. Tiers run $89-$149.
- **Claims:** "fast, noticeable, clinical results"; vacuum plus heat plus red light "flush lactic acid".
- **Zones:** arms, booty and thighs, stomach, love handles, legs.
- **Proof:** before/afters; press logos from Well+Good, Shape, Runner's World, Us Weekly, Hollywood and Forbes.

### 2.5 Traffic
- **Similarweb, Oct 2026:** 109.2K visits; US 63%, Serbia 20% (likely an ops or dev team); bounce 67%.
- **Similar sites:** achedaway.com, globalcupping.com.

### 2.6 Risky claims
- "Clinically-proven"
- "release toxins"
- "reduce inflammation"
- "medical-grade red light"
- "patented"
- sciatica ("suck out that sciatica")
- plantar fasciitis
- "improve cellular immunity"
- "Remove cellulite"
- endometriosis review shown on the page
- Customer counts that don't agree: 93K / 173K / 500K / 1M+.

### 2.7 Ad account (Atria m102119471878321)
- **All-time:** 10,473 ads.
- **Last 90 days:** 2,707 active ads; 68% video, 31% image; US 84%.
- **CTA:** Shop Now.
- **Whitelisting:** 28 partner pages, including erinrcooper (61 ads), Lauren McDonald, Scary Mommy, The Dodo, Thrillist, Rooted Strength Wellness and Joe Jung. Trybe links are used.
- **Personas:** Recovery Enthusiast 24%, Chronic Pain Sufferer 21%, Self-Care Seeker 18%, Effortless Beauty Seeker 16% (the Face Genie).
- **Themes:** Problem/solution 75%, Features 69%, Promo 47%, Comparison 16%.

**Top headlines (90d)**

| Headline | Ads |
|---|---|
| "Modern Cupping That Actually Works" | 331 |
| "At-Home Relief. 😌" | 288 |
| "Save $106 on the Face Genie" | 249 |
| "Pressing Your Knots? Try Lifting Them." | 166 |
| "A Jelly, Not a Cream." | 116 |

**Top spoken hooks (90d)**

| Hook | Ads |
|---|---|
| "I had this knot in my shoulder for six months." | 50 |
| "Watch what happens when this revolutionary device touches the tense muscle knot for the first time." | 36 |
| "You've been eyeing it." | 24 |
| "Watch what happens when I show you why pressing on your plantar fascia actually makes that..." | 23 |

**Landing pages (90d):** savings-bundle 50%; revo-bundle 8%; Genie wand 6%; Face Genie 3.5%; modernskincare.co 3%.

**Atria ad_angle aggregate, last 180d (top 20 of 100 groups; ads, longest run in days)**

| Angle | Ads | Longest run |
|---|---|---|
| Faster recovery | 366 | 142 |
| Effortless Self-Care Routine | 323 | 140 |
| Deeper relief | 280 | 142 |
| See What 10 Minutes a Day Can Do For Your Skin. (Face Genie) | 250 | 112 |
| At-home relief | 246 | 140 |
| Muscle relief | 244 | 142 |
| Fast pain relief | 224 | 142 |
| See the difference instantly | 205 | 112 |
| Mini spa time at home | 204 | 136 |
| Anytime relief | 185 | 142 |
| Decompress Muscles | 178 | 139 |
| Effortless integration into daily routine | 177 | 138 |
| Freedom from pain | 172 | 139 |
| Rapid relief | 163 | 140 |
| Supports natural recovery | 163 | 138 |
| Speeds up muscle recovery | 161 | 139 |
| Tension relief | 159 | 139 |
| Professional-inspired recovery | 155 | 136 |
| Stress melting away | 154 | 137 |
| Faster relaxation | 150 | 140 |

**Read of the mix:** the cupper is almost entirely pain, knots and recovery. The skin and beauty share comes from the Face Genie and Collagen Jelly. Cellulite and sculpting ads for the cupper are all inactive; the cellulite job has moved to the REVO Sculptor and Vibration Plate.

### 2.8 Revomadic ad-by-ad log

**Current winners**

- **m2622676241586783** | image | "It's not an alternative, it's the solution | REVO™" | current rank #1 of 847 | 45 creative duplicates
  - Body: "Terrible knots, tight backs, and crunchy shoulders are our best friends. Try our bundle for 30 days and see why 93,000+ customers recommend smart cupping with REVO™"
  - Swipes on-image hook: "Wear your bruises proudly."
  - An earlier version, m1009073147062454, ran 276 days (2023-11 to 2024-08). This is the evergreen control.
- **m1819271502607900** | image/DCO | "🎁 Our Best Deal Yet + FREE Gifts!" | rank 1-2
  - Body: "Early Bird Black Friday Starts Now... trusted by over 1,000,000 users"
- **m1504630864818998** | erinrcooper whitelist | video 52s | "Modern Cupping That Actually Works" | rank 3
  - Hook: "if you have pain right here you're just aggravating it and making it worse with all of these massage tools we're gonna suck out that sciatica with this cupper"
- **m2073174930061154** | video 89s | "Pressing Your Knots? Try Lifting Them." | rank 7
  - Hook: "That spot between your shoulder blade and your spine has outlasted everything you've thrown at it."
  - Body points: "That knot isn't stubborn, it's starving", "reverse deep tissue massage", 107°F, 660nm, "Physical therapists use this thing", "$215 worth for $98", HSA/FSA, two-year warranty.
  - Whitelisted variants: m1440810900987210 (Rooted Strength), m1152173737156913 (Joe Jung).
- **m1673573294413829** | video 28s | "After work, this is all he wants." | best rank 1 | 8 duplicates
  - Hook: "Long day. Tense back. Sore feet. This is how he unwinds."
  - Notes: a gifting angle aimed at women buying for partners.

**Enduring evergreen ads**

- **m1880161022559661** | video 159s | "At-Home Relief. 😌" | 2025-08-20 to 2026-02-25, 189d | 6 duplicates
  - Hook: "Watch what happens when this revolutionary device touches the tense muscle knot for the first time."
  - Body points: "your muscles aren't just tight, they're starved", "buying three... one for home, one for the office", "25% off... We're going to sell out today".
- **m1693492904683168** | "Stubborn Knots? Try This" | 180d
  - Hook: "The knot in your back isn't going away, because you're treating it completely wrong."
- **m1306816587326606 / m1890209828765385** | image | "Modern Cupping That Actually Works" | 186d | 10 duplicates
  - Hook: "Still believe you have to push harder for relief? Or spend $150 at a spa? Let's clear up a few myths."
- **m1264374038242186 / m1326897016117795** | image | "Get 51% OFF + FREE Gift Set" | 171d | 5 duplicates
- **m1059598463320049 / m1749615062729851 / m3946281589013614** | "Modern Cupping That Actually Works" | 2026-07-30, 124d and still running
  - Hook: "Constant muscle tension is exhausting. Smart cupping works by creating gentle suction that lifts tissue up instead of pushing down."

**Swipes-only reads (Swipes ID)**

| Swipes ID | Hook |
|---|---|
| a995dac4 | "That's Actually My Skin Inside The Cup" / "Can you see that? That's actually my skin lifting inside the cup." |
| 4a2c04fc | "Watch what happens when I show you why pressing on your plantar fascia actually makes that stabbing heel pain worse." |
| 0ccb0e8a | "MUSCLE PAIN RELIEF HACK" |
| ca40adca | "8 hours at a desk. 20 minutes to undo it." |
| e61dace3 | "Cupping is dangerous and outdated." (myth-buster) |
| de5a34aa | "Knots are just tight muscles." (myth-buster) |

**Older ads**

- **m606643631976313** | 270d (2025) | "173,000+ customers"
- **m1577320689619264 / m503482746105046** | 191d | "Terrible knots? Crunchy shoulders? Tight TIGHT tension?"
- **m1024558142337112** | "Don't let pain control your life."

**Cellulite and sculpt history for the cupper (all inactive)**

- **m2492394601102335** | 175d (2025) | LP revo-smart-anti-cellulite-massagers
  - "Expose the 'silky-firm' look with REVO™ Smart Cupper... goodbye to cellulite. Clinically-proven results in just 10 minutes a day!"
- **m330670472786105** | 121d (2023) | "Does cupping reduce cellulite?"
- **m823398382520758** | "Smooth that cellulite away... Remove cellulite... Smooth out scars"
- **m387071894369702** | 2024 | "This revolutionary 4-in-1 sculptor is going viral! 😱"
- **m256238204096802** | "90% saw the skin on their booty and thighs appear tighter"
- **m640981188238470** | "Loved by 234,456+ women with c[ellulite]"

### 2.9 Comments
- **Not obtained.** Atria provides no comments, and the Swipes ads had no public_post data.
- **Indirect evidence from the ads' own objection handling:**
  - bruising and marks ("Wear your bruises proudly", "marks fade")
  - "Cupping is dangerous and outdated"
  - "Knots are just tight muscles"
  - spa price ($150)
  - "Cheap Copies"
- **Reviews:** 179 one-star out of 28k. No themes were extracted.

---

## 3. Data sources

| Source | Result |
|---|---|
| Atria advertiser resolve and overview | Worked, free |
| Atria ad_search (advertiser scope) | Worked, free |
| Atria transcript_get | Worked. Rate-limited when run 6 at a time; 2-3 at a time was fine. transcript_generate was never called. |
| Atria ad_angle tagging aggregate | Worked. 2 MCP calls from the 600 allowance (493 left before them); no AI credits used. |
| Atria keyword query counts | Unreliable: fuzzy semantic matching. Used for examples only, not counts. |
| StefanBrain Swipes get_brand | Worked. Sculpiflex fe5ab6c6-ccba-4298-9576-e91bd2c652ab (547 ads); Revomadic 85c88abc-83e4-4471-8df8-0bf98a77642b (60 ads). Thinner than Atria. First call returned upstream_unavailable; a retry worked. |
| StefanBrain Swipes search_ads and get_ad | Worked. include_comments returned nothing. |
| StefanBrain website_traffic (Similarweb) | Worked |
| StefanBrain web_extract | Worked, but truncates long pages. curl plus Python parsing filled the gaps. |
| Shopify products.json (Revomadic) | Worked |
| Ad comments | Not available from any source tried |
| Replo Sightglass | Not used. Each brand would have to be researched or added first, which is a write. |
| swipes_brand_pulse, capture_funnel, get_meta_ad | Not used |
| sculpiflex.com/faq/ | 404 |
