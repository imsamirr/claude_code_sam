# Cosy House Collection: product, reviews, complaints, legal, company, funnel

Researched 2026-12-20. Meta ads are covered in `winning_ads.md` (separate pass).

**How it was gathered.** This session could not open cosyhousecollection.com, Trustpilot, BBB, classaction.org or truthinadvertising.org directly (DNS blocked).
- Cosy House's own pages (product page, homepage, policies, advertorial) were read through StefanBrain `web_extract`. That text is first-hand, captured 2026-12-20.
- Amazon came through StefanBrain `amazon_search` / `amazon_product`, which returns live listing data plus Amazon's AI review summary and snippets.
- Reddit came through StefanBrain `reddit_search` / `reddit_thread`. These are verbatim.
- Store tech and size estimates came from Replo Sightglass. Traffic came from Similarweb via StefanBrain.
- **Trustpilot and BBB were not opened.** Everything about them below comes from web-search result snippets. Those snippets don't show star ratings or dates for each review, so the Trustpilot "quotes" are fragments. Don't present them as dated verbatim reviews until someone checks the live pages.

---

## 1. The product: "100% Bamboo Bed Sheets" (DTC)

URL: https://www.cosyhousecollection.com/products/100-percent-bamboo-bed-sheets

| Item | What they say |
|---|---|
| Fiber | Product page FAQ: "crafted with just that—100% viscose from bamboo." The collection page says "100% Bamboo from Viscose." Page headlines still say "100% bamboo fabric," and the hero copy says "pure bamboo viscose." On Amazon the same product is titled **"100% Rayon Derived from Bamboo"** (Material: Rayon). So they do disclose viscose/rayon, but the headline claim is "100% Bamboo." |
| Weave | **Not stated anywhere** on the product page, homepage FAQ or Amazon listing. "Sateen" does not appear. Reviewers call the feel "silky," "slippery like satin," "crisp." |
| Weight / thread count | 135 GSM. The FAQ says "If we were to measure this way, our sheets would be around 300 TC." **Contradiction:** the Amazon spec table for the same product lists "Thread Count: 1800." |
| Other sheet lines (homepage FAQ) | Luxury Bed Sheets: 100 GSM, "~1,000 TC feel," bamboo-viscose/polyester blend (Amazon spec: 60% polyester / 40% rayon from bamboo). Everyday Sheets: 100 GSM, 100% polyester. Flannel: 165 GSM, 100% cotton. The Luxury Bed Sheets product URL now returns 404 on DTC. It still sells on Amazon, Walmart and Target, and a blend "Clearance" set exists (40% bamboo viscose / 60% poly). |
| Set contents | Fitted sheet, flat sheet and 2 standard pillowcases ("4 Piece Set"). Amazon Queen: fitted 80"x60", flat 105"x90", pillowcases 20"x30". |
| Pocket | 16 in. The homepage FAQ says "up to 16–17 inches." Fitted sheet has 360° elastic, extra-wide corner elastic and corner straps. |
| Sizes | Twin, Twin XL, Full, Queen, King, Cal King, Split King |
| Colors | Marketed as "10 Color Options": White, Grey, Silver, Marine Blue, Cream, Purple, Turquoise, Sage Green, Tan, Dark Teal. Queen/King/Cal King also come in Sky Blue, Lavender, Peachy Orange and Mint Green, and Queen/King/Cal King in Floral. |
| Care | Machine wash separately, cold, gentle cycle. Tumble dry low, remove promptly. No bleach, low iron, no dry clean. |
| Certification | "OEKO-TEX® certified" (homepage FAQ, Amazon bullets). **No certificate number found** on the pages captured. |
| Claims on the page | "Natural thermo-regulating properties," "moisture-wicking and hypoallergenic," "repel common household non-living allergens," "Highest Qmax, Coolest Fabric" (cool-to-touch, Qmax comparison chart), "resort-grade slumber." Stat block: "98% of customers said they'll never go back to regular sheets," "9 out of 10 customers said they slept cooler," "95% would recommend." Footnote: "*Based on an independent survey conducted in 2024 (n=2,000)." |
| Social proof | "18k+ Google reviews" badge. The homepage says "4.8/5 Based on 100,000+ Happy Reviews" and, for this product, "4.5 Based on 2,675 Happy Reviews." The collection page shows "7216 reviews." These counts don't agree. Also an "As Featured In.." logo bar. |

### Prices (DTC, captured 2026-12-20; the compare-at price is a permanent "~50% off" anchor)

| Size | Sale | Compare-at | Implied discount |
|---|---|---|---|
| Twin / Twin XL | $87.95 | $176.85 | ~50% |
| Full | $88.95 | $178.85 | ~50% |
| **Queen** | **$88.95** | **$181.85** | **~51%** |
| King | $89.95 | $187.85 | ~52% |
| Cal King | $89.95 | $196.85 | ~54% |
| Split King | $89.95 | $201.85 | ~55% |

- Nearly the same price across sizes ($87.95–$89.95) while the compare-at climbs with size. That makes the "% off" look bigger on larger sizes.
- **Bundle:** "100% Bamboo Sheets & Luxury Pillows Bed Set Bundle." Queen $169.91 (compare-at $486.85). Twin/TXL $135.76 (vs $341.90). King/Cal/Split $180.36 (vs $495.85).
- **Single fitted sheet:** from $54.95 (the Queen fitted sheet showed sold out in a search snippet).
- **Cart mechanics** (from the cart template): a pillowcase ladder, "You're X Pillowcase(s) away from unlocking 1 FREE Pillowcase!" (buy 3, get the 4th free), gift badges, and subscription selling-plan fields (Recharge).
- **Free shipping threshold doesn't match across pages:** "FREE SHIPPING OVER $100" on the store, "FREE SHIPPING OVER $50" on the advertorial subdomain. Both say "ZERO HASSLE RETURNS."

### Guarantee, returns, shipping and warranty (these contradict each other, and the complaints follow from it)
- **PDP FAQ:** "Risk-Free Satisfaction Guarantee! If for any reason you are unsatisfied ... contact our customer service within 90 days and we will refund your entire purchase."
- **Homepage FAQ:** "90-day Risk-Free Satisfaction Guarantee ... full refund or exchange—no hassle, no stress."
- **Advertorial (try.cosyhousecollection.com):** "60 Day Money Back Guarantee ... full refund is available—no questions asked."
- **Refund policy page:** 90 days, but the "item must be unused and in the same condition that you received it ... in the original packaging." Exchanges are only for defective or damaged items. It also mentions buying an "extended warranty" to get past 90 days.
- **Shipping policy page:** "We accept returns up to 30 days after your order has been placed, if the item is unused ... refund the full order amount **minus the shipping costs for the return**."
- **Shipping:** 1–3 business days to process. Standard 4–6 business days, expedited 2–4.
- **Warranty:** Sleep Foundation (search snippet) says base coverage is a 90-day warranty, with an optional 2-year extended warranty for a fee that covers accidental damage including stains, rips and pilling. The extended-warranty provider was not confirmed.
- The gap between "risk-free, refund your entire purchase" and "unused, original packaging, minus return shipping" matches the Trustpilot return complaints below.

### Other products (DTC catalog)
100% Bamboo Bed Sheets, 100% Bamboo Fitted Sheet, 100% Bamboo Pillowcases, 100% Bamboo (duvet) Cover Set, 100% Silk Pillowcase, Luxury Pillow, Luxury Body Pillow, Luxury Mattress Protector, Luxury Down Alternative Comforter, Everyday Fleece Blanket, Luxury Duvet Cover Set, Luxury Towel Set, Essential Oil & Diffusers / Ultrasonic Diffuser, Wool Dryer Balls, and Clearance Everyday and Luxury sheets. Flannel sheets appear in the FAQ. Older sources also mention rugs.

### HSA/FSA angle
Truemed lists Cosy House 100% Bamboo Bed Sheets, Pillowcases and Duvet Cover Set (truemed.com/shop/partners/cosy-house-collection), and Sightglass shows TrueMed apps installed on the store. Truemed's own page says bedding is not eligible by default; it needs a Letter of Medical Necessity after a health survey.

---

## 2. Amazon presence (live via StefanBrain amazon tools, 2026-12-20)

| Listing | ASIN (example) | Price | Rating | Ratings | BSR / badges |
|---|---|---|---|---|---|
| "Cosy House Collection 100% Rayon Derived from Bamboo Bed Sheet Set" (Queen, Grey) | B0B4F69VMR | $88.95 (some sizes $89.95) | 4.3 | 8,002 | #29,464 Home & Kitchen; #209 Sheet & Pillowcase Sets. "Overall Pick" badge in search. "100+ bought in past month" |
| "Cosy House Collection Luxury Sheets": blend, 60% polyester / 40% rayon from bamboo | B01L2XGRUA / B07HGKNMGL | $57.95 (Twin XL) | 4.2 | 42,689 | #401,397 H&K for that variant (rank depends on variant) |
| Everyday 1500 Series (polyester) | B0CRX42QHV | $29.95 | 4.3 | 198 | — |

- Another search snippet showed a Luxury Bamboo listing at 4.0★ with 46,126 ratings. Counts vary by listing family.
- Same price on Amazon and DTC for the 100% set (~$88.95 Queen). No price advantage for buying direct.
- They also sell on **Walmart.com** ("Sold and shipped by Cosy House Collection") and **Target.com Plus** ("Sold & shipped by Cosy House LLC"). These are third-party marketplace listings, not a wholesale retail partnership. No Costco found. An old Tuesday Morning listing exists. Amazon UK and "Cosy House EU" exist (EU launched about 2025).

### Amazon review themes (Amazon's AI insight counts, 100% Bamboo listing B0B4F69VMR)
- Quality: 1,988 positive / 437 negative. Softness 1,879 / 106. Comfort 1,050 / 60. Value 582 / 198. Temperature 337 / 101. Color 326 / 95. **Fit 515 / 408 (mixed). Durability 357 / 142 (negative overall).**
- Amazon summary: "durability is a concern, as some report pilling within months and sheets coming apart at the seams ... others note the fitted sheet will not stay on the bed."
- Verbatim snippets (Amazon, no date or star shown):
  - "These were very soft & comfy at first but after a few (2-3) washes, they'd worn & pilled so bad."
  - "We have used them just a few weeks & now they are pilled and very uncomfortable. Too late to return but they will have to be thrown away."
  - "Not as advertised. If there is bamboo remotely in these sheets, I would like to know where. I have authentic bamboo sheets and I know the difference."
  - "Yes, they are very soft but they are also very hot and very thin. You can see through them."
  - "This product is cheap and not soft like my other bamboo sheets. See through, illfitting and poorly constructed"
  - "the white sheets have a lavender hue to them so I have returned them"
  - "Super soft and comfortable! However, they stretch as you sleep in them, discolored after the first wash, and wrinkle like crazy."
  - "My only complaint is that the top sheet isn't big enough to tuck both sides in." (flat sheet too small comes up more than once)
  - Positive: "So soft and they keep you cool at night! I sleep with a 200lbs man and 100lbs dog- plenty of heat, but I never broke a sweat."

### Amazon review themes (Luxury blend, B01L2XGRUA, 42.7k ratings)
- Quality is evenly split: 3,544 positive / 2,208 negative. Value 1,500 / 1,149. Cooling 1,081 / 382. Fit 1,741 / 936. Durability 1,840 / 445, "Customers report these sheets are not durable, noting they started to pill."
- Snippets: "Bought in December, had for less than 4 months, and now have pilling to the extent it feels like crumbs are in the bed." / "After two weeks of use these sheets pilled and now are scratchy and uncomfortable. For this price DO NOT BUY THESE SHEETS" / "I got them for the cooling factor and we do not find them cooling at all." / "Stitching coming undone and frayed after 1 washing!" / "I ordered Royal Blue and they look Carribean Blue." / "the turquoise color is not blue at all, it's green." / "The fitted sheet strap broke first time we used it."

---

## 3. Trustpilot (search snippets only; page not opened)

- **cosyhousecollection.com: 2,327 reviews, TrustScore 4/5 ("Great")** per the Trustpilot page titles and snippets on UK/CA/AU/NL domains. A separate **cosyhousecollection.co.uk** profile has 46 reviews.
- **Star split: not captured.**
- Snippets say Trustpilot's AI summary reports service "often described as excellent," fast delivery and some durability praise. Negatives listed: thin fabric, poor stitching, pricing, some delivery problems / lost packages. A snippet also said the company **hasn't replied to negative reviews**.

### Complaint themes (from snippet fragments; no stars or dates visible)
1. **Pilling, sometimes after 1–2 washes or one use.** "pilled terribly after one use" and the replacement also pilled. Another: two sets of "100 % Bamboo sheets," each originally priced at $125, "pilled severely after one wash." A split king set "is pilling." Sheets "bobble after a few washes."
2. **Fiber content / "not really bamboo."** "when it states on the website that it's 'Bamboo' you do not expect items to be 60% polyester." Another: "40 percent bamboo viscous, not 100 percent bamboo." Some say "the blend is different with less bamboo in the luxury sheets." Some say the labels on the sheets and the pillowcases differ.
3. **Returns and refunds.**
   - Return labels never arrive: "asked three times ... hasn't been emailed yet."
   - "will not supply a return shipping label."
   - No free return shipping; offered **30% off to keep** the item instead.
   - Offered only a **20% coupon** toward a future order instead of a refund.
   - Sent a replacement set instead of the refund requested.
   - One reviewer: "does not have a return policy."
   - Some got refunds and were told to donate the item rather than return it.
4. **Unresponsive support.** Two messages to customer service "ignored." One customer tried to arrange a return "8 times" across channels. Others got "only a generic response."
5. **Holes, thinness, shrinkage.** Holes after about 2 and about 6 months. "Thin." Top-sheet width shrank.
6. **Color mismatch.** A silver set looked "silver grey as opposed to the moss green shown in the picture." Grey that looks green.
7. **Quality vs price.** Cheaper Amazon sheets "perform as well or better." Several say the site's 5-star reviews look unreliable.
8. **Possible review bias:** some positive reviews mention getting a discount code by email.

Not found in the snippets: subscription billing problems, or complaints that the "today only" sale is misleading. These may exist; only a live check of the page can confirm.

### Praise themes (snippets)
"light, cool and buttery soft." Responsive service, with "immediate personal responses." Some long-term owners report no pilling (one purple set had no "bobbling, colour fade, shrinking or scratchyness" after about a year).

---

## 4. BBB (search snippets only; profile not opened)
- **Cosy House Inc., Clearwater, FL:** not BBB accredited, **rating C**. Snippets disagree on counts: "50 complaint(s) filed against business" on the profile page vs "42 complaints in the last 3 years" on the complaints page. The profile reportedly says the business "has failed to resolve underlying cause(s) of a pattern of complaints." It lists Cosy House, LLC as **owned by Wholesome Goods, Inc.**, and lists a management team (CEO, COO, CFO, risk manager); names omitted here.
- **Cosy House Collection, Las Vegas, NV** (a second, older profile): **B-**, not accredited.
- Themes in snippets: paid but sheets never sent, sheets "rough," pilling "after only a few nights of use," pillow marked delivered but never arrived.

## 5. Reddit (verbatim, via StefanBrain Reddit tools)
- r/Bedding, 2025-06-28, "Desperate for breathable non-pilling sheets": "I decided to splurge on 'Cosy House' bamboo luxury sheets which felt great night 1. By night 5 they pilled even more than my amazon sheets! Biggest scam ever." Later in the thread: "I demanded a refund but they insisted on a replacement sheet that is supposedly their true product lol."
- Same thread, another user: "Cozy house (not earth) used to be great but the quality went down drastically a couple of years ago. I had two sets that never pilled and then they made changes and they were a nightmare with both pilling and scratchiness." Also: "Cosy house seems like a budget cozy earth."
- r/Bedding, 2025-08-08, "Cozy house luxury sheets bad product": "My luxury sheets pilled the first time wasted." Customer service asked for photos in natural light, photos of both sewn-in tags (including the OEKO-TEX tag), and laundering details (water temperature, drying, what else was in the load). The poster: "I will never buy a product from them again." Commenters said the request was standard. One reply (2026-01-21) on the corner straps: "snapping from the smallest of tugs or in the wash. They're not sewn in reinforced they're sewn on- with a regular hem ... I could have gotten the same comfort for $25 cheaper." Another reply (2025-12-25): no pilling for about 3 years despite rough washing, "I wonder if you had a bad batch or if the quality has gone down."
- r/Bedding, 2025-08-07: a buyer compared Cosy House with One Bed because of the **corner straps**. Straps are a real reason people choose Cosy House.
- In r/Bedding, the common view on pilling and sleeping hot is "bamboo = rayon, buy cotton percale."
- Sitejabber / ResellerRatings: **not checked** (no usable search results).

## 6. Third-party reviewers
- **Hush (hush.ca / hushblankets.com):** says the fine print shows the "Luxury Series" is "60% polyester microfiber and only 40% bamboo rayon." Says it "can't confidently recommend" Cosy House for longevity, and that the feel is closer to microfiber than to smooth luxury bamboo. Hush sells competing products.
- **Sleep Foundation:** reviews the 1500 Series, the 1800 Elegant Pattern and the Luxury Bamboo blend (not the 100% line). It calls prices "above-average for microfiber collections" with "frequent discounts," and mentions the 90-day warranty and optional 2-year extended warranty.

---

## 7. Legal
- **Green v. Cosy House, LLC d/b/a Cosy House Collection, No. 1:21-cv-06385, E.D.N.Y., filed Nov 17, 2021.**
  - **Allegations:** the plaintiff is a Queens, NY consumer. The suit says "bamboo" bedding and towels sold online were falsely advertised as bamboo when they are bamboo-derived fibers (rayon/viscose). It also says the products "contain undisclosed microfiber, a polyester." The complaint argues only textiles woven directly from bamboo fiber can lawfully be called "bamboo."
  - **Proposed class:** U.S. consumers who bought a "bamboo" textile product online from Cosy House sites in the prior 4 years.
  - Snippets mention a Florida Deceptive and Unfair Trade Practices Act (FDUTPA) claim. The complaint names the defendant's sole member as Wholesome Goods, Inc., a Nevada corporation with principal offices in Florida.
  - **Status: unknown.** No dismissal, settlement or ruling found. Truth in Advertising's tracker listed it as pending at some point. The docket (PACER / CourtListener) was not reachable from here.
  - Possibly related: the Amazon and DTC titles now say "Rayon Derived from Bamboo" / "viscose from bamboo." That language may have changed after the suit (inference, not confirmed).
- **FTC:** nothing found naming Cosy House. Background: the FTC Textile Act rules allow "rayon/viscose made from bamboo" only. The FTC sent bamboo warning letters to 78 retailers in 2010, and in April 2022 got civil penalties of $2.5M from Kohl's and $3M from Walmart. Cosy House's advertorial claims "eco-friendly" and "free from harsh chemicals," and the PDP says "100% bamboo fabric." Those are the claim types the FTC has targeted.

---

## 8. Company background
- **Operator:** Cosy House, LLC (d/b/a Cosy House Collection), 5355 115th Ave N, **Clearwater, FL** 33760. A Florida entity Cosy House, Inc. was filed 2015-11-03 and is now inactive (conversion filed 2021).
- **Parent:** **Wholesome Goods, Inc.** (Clearwater HQ; Nevada corporation).
  - Wholesome's own site calls Cosy House Luxury Bamboo Sheets the launch that "truly put Wholesome Goods on the map."
  - Founders/execs: a six-person founding/executive team (CTO/CEO, COO, CSO, CMO, CFO, board member for importing/sourcing); names omitted here.
  - Sister brands: PupGrade (dog joint supplement, now in 2,800+ Walmart stores), Hey Nutrition (UK, acquired), Theonia (UK/EU).
  - Cosy House EU launched about 2025 through WGM – Wholesome Goods Madeira Lda (Portugal).
  - Wholesome claims Cosy House "has been featured several times on Good Morning America and The View." No independent confirmation found.
- **Founded:** 2015–2016. Tracxn says 2014, a press-release snippet says Sept 2015, and Wholesome says "eight years" in late 2025.
- **Amazon-first origin:** Sept 2016 Newswire release, datelined Harlingen, TX: "Cosy House Collection Launches ... Bed Sheets on Amazon." A newswire headline also claims "Sales Shoot Up to 500 Units Sold per Day" (title only seen). A 2018 advertorial quotes the owners: "We don't do retail, we don't pay middlemen."
- **Scale (estimates only):**
  - Sightglass: Shopify Plus since 2017, about **$1.1M/month estimated DTC sales**, about 166K visits/month, 54 products, "1–10 employees" (clearly too low).
  - Similarweb: about **429K visits in Nov 2026**, 96% US, bounce 42%, 3.2 pages/visit, 2:31 average visit. Similar sites: Luxome, Cozy Earth, Ettitude, Cariloha.
  - Amazon volume is likely bigger than DTC: 50k+ ratings across the sheet listings.
  - Buzzfile's "$499K revenue / 5 employees" is not credible.
- **Store tech (Sightglass):**
  - Recharge Subscriptions
  - Aftersell and CartHook (post-purchase upsells)
  - Intelligems (A/B and price testing)
  - Klaviyo (email, reviews) and Postscript (SMS)
  - Rokt (checkout ads/offers)
  - Grapevine (post-purchase survey)
  - Elevar (tracking)
  - AppLovin
  - TrueMed (HSA/FSA)

## 9. Funnel and offer mechanics
- **Permanent ~50% "sale":** every variant shows a compare-at about 2x the sale price. Seasonal collections (Black Friday, Memorial Day, Earth Day) reuse the same pricing. I did not see a "today only" countdown in the captured text; the page is JS-templated, so timers may not have rendered.
- **Advertorial / listicle:** try.cosyhousecollection.com, "7 Reasons You NEED to Upgrade to 100% Bamboo Bed Sheets (Backed by Science!)." The 7 reasons:
  1. Softness
  2. Overheating/freezing
  3. Hypoallergenic, dust-mite resistant, "eco-friendly"
  4. **Menopause and hot flashes**
  5. "91% of users reported better sleep in just one week" (*survey, 2024, **n=12,000**; the PDP footnote for the same 2024 survey says n=2,000)
  6. "89% ... fewer night sweats"
  7. **60-day** money-back guarantee

  It ends with scarcity: "limited-time deal is in high demand and stock keeps selling out."
- **Legacy fake-news advertorial** (blog, 2018, still live): "Don't buy Bed sheets till you read this! I bought these bed sheets and you won't believe what happened." Written as a "GreatLifeTips" review, with an "advertisement, not an actual news article" disclaimer and 352 moderated comments through Feb 2026. Angles: night sweats, menopause, pregnancy, kids' allergies, "getting even softer with every wash."
- **Email/SMS pop-up:** coupon aggregators consistently list **10% off first order for email signup** (not verified on site). Codes seen: 20%, 30% ("COMFORT30"), $10 off. Klaviyo and Postscript are installed.
- **Upsells:**
  - Sheets + Luxury Pillows bundle
  - Free 4th pillowcase cart ladder
  - Post-purchase upsell (Aftersell/CartHook)
  - Rokt offers
  - Subscriptions (Recharge)
  - Paid extended warranty
- **Quiz:** none found.
- **Surveys used as proof** (inconsistent across pages):
  - PDP: 98% / 9 of 10 / 95%, n=2,000
  - Homepage: 95% "slept cooler" / 9 of 10 "better sleep in their first week" / 98%
  - Advertorial: 91% / 89%, n=12,000

---

## 10. Gaps / to verify by hand
- Trustpilot star split, plus dated verbatim 1–2★ reviews. Open trustpilot.com/review/cosyhousecollection.com?stars=1 in a browser.
- BBB complaint text and exact count (Clearwater profile ID 0653-90342188).
- Green v. Cosy House docket status (PACER / CourtListener 1:21-cv-06385).
- OEKO-TEX certificate number (it should be on the sewn-in tag; their CS asks for a photo of it).
- Weave: Cosy House never says sateen. Fabric-tag photos or a sample are needed to confirm.
- "Today only" timer and pop-up offer: needs a live browser visit (JS-rendered).
- Sitejabber / ResellerRatings: not checked.
