# Comfort Wear static ad research (WearOrtho ad account)

Pulled 2026-10-10 from Atria (WearOrtho Meta account, Jan 2024 to Oct 2026), the Atria ad library, and Trustpilot (ca.trustpilot.com/review/comfortorthowear.com).

| Input | What was pulled | File |
|---|---|---|
| Winning statics | 38 unique static creatives with **$5k+ lifetime spend** (C$4.16M combined, duplicates merged by image) | `data/winning_statics.csv` |
| Losing statics | 90 statics that spent **under $200** and were **paused at ad level** (last 12 months; C$9,975 combined) | `data/losing_statics.csv` |
| Video scripts | Atria transcripts of the 10 top video ads (spend $15k+ and ROAS 1.4+) | `data/video_transcripts.md` |
| Inspiration | 72 Atria library image ads: **launched in the last 30 days, impressions rising**, still active, foot-pain and footwear queries | `data/inspiration_rising_30d.csv` |
| Reviews | Trustpilot: 3.7 TrustScore, 3,141 reviews. 52% 5★, 21% 1★ | (summarized below) |
| Notion | Scripts 2026, Creative Tracker (old) with learnings, Ad Angle Databank (100 angles) | `data/notion_angles.md` |
| Brand inspiration | 167 long-running image ads: Vessi, Stepprs, ComfoFeet, Orthora, Orthofeet, KURU, Clove, WearStand, HIKE + non-footwear pain/nurse/bunion/arthritis brands | `data/brand_inspiration_longrunning.csv` |

> **Data caveat:** from about Feb 2025, many high-spend ads show ROAS near 0.02 in Atria (e.g. "Kyro 154v2ss2" image, $500k spend at 0.04). That looks like a purchase-tracking or attribution break, not real performance, so ROAS from that period isn't reliable. Spend (Meta's own allocation) is the ranking signal, as you asked.

---

## 1. What the $5k+ statics have in common

**1. They speak to nurses on 12-hour shifts, and the audience is in the headline.**
Seven of the top 10 statics open with the shift or the job title: *"12-HOUR SHIFT SHOES"* ($858k), *"Shoes for 12-Hour Shifts. Made for Nurses"* ($457k), *"Dear Nurses, Work 12-hour shifts pain-free"* ($230k, **4.34 ROAS**, the best efficiency of any big static), *"Game-Changer For Long Shifts At The Hospital"* ($120k), *"Healthcare Workers Top Rated Orthopedic Shoes"*.

**2. Each benefit is tied to a named condition, with arrows pointing at the shoe.**
Plantar fasciitis → arch support · bunions/hallux valgus → wide toe-box · wet floors → slip-resistant grip · blood circulation. The layout is a white or lavender background, one shoe in side profile, and four arrowed callouts. It is your most reused template (#1–#4, #14, #20, #23).

**3. Competitor call-outs.**
*"HOKA / SKECHERS / ORTHOFEET / CROCS / INSOLES"* crossed out, with a *"SOLUTION"* panel ($90k). Every top video script makes the same argument: *"running shoe cushioning lasts about 2 hours, ComfortWear lasts 12."*

**4. Social proof with real comments works best for retargeting.**
*"Didn't buy yet? Read what customers are saying"* with Facebook-style comment bubbles: $50k at **3.05 ROAS** and still active, the most efficient static running now.

**5. Offer and urgency statics scale, but only with a clear offer.**
"40% OFF ENDS TODAY + SAVE10" ($152k, $115k), "LAST CHANCE TO SAVE" ($125k), "WARNING: Only 48 hours left" warehouse photo (**3.31 ROAS**, active), "ALMOST SOLD OUT" (3.97 ROAS).

**6. Transformation hooks.**
*"I Lost 50lbs+ After Walking 20,000+ Steps Daily"* ($93k).

## 2. What the losers (under $200, paused) have in common

Many losers reuse the *same layouts* as winners, so the layout alone isn't what decides it. The patterns:

- **The audience moved away from nurses.** Cashiers, seniors, errands, teachers, gifting, travel, weight loss, neuropathy, arthritis. The *"Dear Nurses"* template, re-headlined as *"A pharmacist in Rome told me…"* (L9, $46) and *"Why 50,000 frequent travelers won't fly without these"* (L80), died. Travel works in **video** (the Kyro 293 / 369 / 373 scripts) but not as a static.
- **Holiday and sale-only creative with no reason to believe.** Black Friday, July 4th, Prime Day, Halloween, "VIP Access", countdown timers. About 20 of the 90 losers are pure promo graphics.
- **Too much text, or tall 9:16 layouts** (wall-of-text testimonials, comparison tables like *"Built for nurses, not runners"* scorecard L17, email-screenshot L70).
- **Lo-fi props didn't land** (napkin sketches L40/L51, sticky notes L86, bare-feet photos L13/L38). Be careful copying "native lo-fi" inspiration one-to-one.
- **Unanchored big claims** ("Relief instantly or your money back", "14 days to relieve arthritis", "Doctor recommended" badge). They also attract disapprovals: 186 of the ~1,100 ads pulled show DISAPPROVED, including several big winners.

## 3. Script angles from the top videos (Atria transcripts)

| Angle | Line to steal | Ad |
|---|---|---|
| Doctor dismissal | "My doctor said I'll have to live with this foot pain forever." | Kyro 141 ($108k) |
| Running shoes fail | "ComfortWear offers over 12 hours of comfort, while running shoes' cushioning lasts about two hours." | Kyro 141/99/154 |
| Price anchor | "I spent $60 on these… way cheaper than the $300 orthotics my podiatrist wanted me to buy." | 203 UGC ($100k, **3.05 ROAS**) |
| Peer contagion | "Three other nurses on my floor ordered them after seeing mine." | 203 UGC |
| Industry secret | "Three things the healthcare industry doesn't want you to know." | Kyro 172 ($70k) |
| Shift payoff | "No more limping to my car after a 12-hour shift." | 203 UGC |
| Tested and ranked | "We tested five of the most popular [travel] shoes…" | Kyro 293 ($58k, 2.15 ROAS) |
| Body-type identity | "My doctor said I'd never walk normally again because of my weight." | Kyro 170 ($106k) |

## 4. Trustpilot: customer language to use, and a warning

**Language to use (5★):** "Great for my 12 hour shifts", "fits my extra-wide feet", "the toe room sold me", "my feet aren't tired after a busy day", "traveling teacher… feet no longer hurt", "didn't worsen my diabetic nerve pain", "instant balance and stability" (78-year-old), "HSA payment accepted".

**Warning (21% 1★):** almost all 1★ reviews are about **refunds and the money-back guarantee not being honored** (partial refunds, gift cards, "proof of donation"), plus inconsistent sizing, "cheap materials" and "drop-shipping scam". Recommendations:
- Don't lead creatives with "45-day money-back guarantee / no questions asked" until operations actually honor it. It's the promise behind most of the 1★ reviews and makes ads read as deceptive.
- Sizing is the #2 complaint, so add "true-to-size guide" or "fits wide & narrow feet" messaging.
- Atria also shows a "Nurse Finds" page running ads with your exact shoe. If it isn't one of your pages, it's worth checking for knockoffs or affiliates.

## 5. Inspiration: rising image ads launched in the last 30 days

Formats worth adopting (refs match `data/inspiration_rising_30d.csv`):

| Format | Example | Why it fits Comfort Wear |
|---|---|---|
| **Stage-progression infographic** | I14 "4 Stages of Leg Swelling", I66 "4 Stages of Bone-on-Bone Knee Pain" | Maps directly to the 12-hour shift (hour 2 / 6 / 8 / 12) |
| **Symptom checklist** | I59 Senzio "Do you have plantar fasciitis?" | Self-qualification in customer words |
| **Short identity headline + lifestyle** | I25 ComfoFeet "Still mows his own lawn." | Nurse version: "Hour 12. Still smiling." |
| **Anatomy marker** | I44/I70 Neurotoned "This tissue is making my plantar fasciitis worse" | Proven mechanism story; your plantar-fascia anatomy static already won |
| **Native Facebook post / comments** | I54 "Has anyone else with swollen feet tried these?" | Same mechanic as your 3.05-ROAS comments static |
| **"5 reasons" on a real scene** | I3 Nurse Finds "5 reasons to wear these shoes for 12-hour shift" | Your $858k checklist, made photographic |
| **Sole-forward hero** | I5 The Clog Shop "Bold print. Real arch support.", I0 Musabela | Proves slip-resistance visually |

## 6. Your Notion angles (full notes: `data/notion_angles.md`)

- **2026 production is mostly video:** ranking, "podiatrist rates", Hoka/Skechers attacks, nurse identity, body-type/age, retail/servers, travel/Disney. Only 6 statics are in the pipeline (Disney ×2, teacher comparison, nurse coworkers, nurse rating website, healthcare + teachers), even though statics made up a large share of historical $5k+ spend.
- **What your own learnings say kills a concept:** a generic "rates shoes" or tier list with no ComfortWear payoff, too much on-screen text, stock footage, and "only the product, not the real problem". The concepts below follow those rules: one problem, one payoff, legible at a glance.
- **Databank angles not yet tested** that fit statics: 12-hour countdown, foam dies at hour 4, annual cost math, cashiers on concrete, vertical toe box/bunions, arthritis no-tie laces, cobblestones.

## 7. Brand inspiration: long-running image ads (`data/brand_inspiration_longrunning.csv`)

These are ads still being paid for after months, a better signal of profitability than "new and rising". B-refs match the CSV.

| Brand | Proven format | Runtime | What to take |
|---|---|---|---|
| **Stepprs** | Words written on the sole of a foot: "12 years of plantar fasciitis pain gone" (B8/B11). Old-vs-new insole split (B14). Sticky notes on product (B9). "Finish 12 hour shifts with ZERO foot pain" in a warehouse (B12) | 386 days | Pain written on the body (C18), the collapse proof (C17). Their sticky notes work, while your L86 didn't, so execution matters |
| **ComfoFeet** | "Swollen feet \| Solution" symptom split (B18). Quote headline "Ok I did it. I bought the $39 orthopedic shoe" (B20). "1 sold every 5 seconds" | 340–360 days | Symptom→solution split, quote-as-headline |
| **Orthora** | "Built for hard concrete floors" checklist incl. "cushioning that doesn't collapse mid-shift" (B38). "For her. By workers who get it." "92% of shift workers…" stat badge | 160–170 days | Concrete-floor framing for retail (C13) |
| **KURU** | "They're not cheap. It's true." 1★ reversal (B49). "KURU knows feet. Other shoes… not so much." "Are your heels in hell?" | 180–409 days | Price-objection reversal (C19) |
| **Clove** | "Healthcare's not new. The right shoe for it is." "#1 Shoe for Doctors + Nurses." Back-to-nursing-school locker shot | 50–100 days | Premium nurse identity; seasonal nursing-school moment |
| **WearStand (STAND+)** | Letter-style "You'll forget us" copy. "New life for kitchen days" chef quote. "Use your FSA/HSA" | 110–170 days | Occupation quotes (chef/kitchen), FSA framing |
| **Vessi** | "Float over cobblestones" checklist on a real street. "No more backup shoes. One pair. Door to desk." | 70–100 days | Real-scene travel (C16) |
| **Orthofeet** | Lifestyle + "Built-in orthotic insoles" callout, exploded feature diagrams | 70–165 days | "No insoles needed" message (C17/C19) |
| **HIKE** | BOGO clearance, "14 days to relieve plantar fasciitis" icon grid | ~390 days | Offer-led retargeting only |
| Non-footwear | Treatmedy "Fix bunions without surgery" (794 days). Everstride "Diabetic women are replacing their tight socks with these" (761 days). OrthoFit "1 in 3 women over 50 have a bunion" (B121). Nimbao "Hammer toes don't disqualify you from cute shoes." Lumbowrap Facebook-comment screenshot over a person (607 days). Nuvra "Day 0 / Day 7 / Day 14" | months to years | Bunion framing (C14), "women are replacing X with these", comment-over-photo (C04) |

**Nurse Babes and Snibbs** returned no image ads in Atria's library, and Atria only surfaced unrelated brands for WearStand's lookalikes.

> **Your second page:** "ComfortOrtho Shoes" (yours) has run the "Dear Nurses", "Last chance for pain-free walking" and "$59.95 12-hour shift shoes" statics for **235 days** (B91–B93). That is more evidence these templates are durable. Separately, "Foot Health Daily / Hike Balance" runs a "Dear Hikers, tackle every trail pain-free" copy of the same template (B108) plus "Best shoes for NURSES", so competitors are copying your format.

## 8. Concepts (`concepts.json`)

The first 12 come from your $5k+ winners; C13–C19 add the Notion angles and brand inspiration:

| ID | Concept | Built from |
|---|---|---|
| C01 | Dear Nurses v2 (navy, review-language callouts) | #1 efficient winner (4.34 ROAS) |
| C02 | 12-HOUR SHIFT SHOES checklist on a hospital photo | $858k winner + I3 |
| C03 | Running shoes / $300 orthotics / insoles struck out → SOLUTION | $90k winner + scripts |
| C04 | "Didn't buy yet? Read what nurses are saying" (Trustpilot) | 3.05 ROAS retargeting winner |
| C05 | The 4 stages of a 12-hour shift | I14/I66 stage format + scripts |
| C06 | Do you have "shift feet"? checklist | I59 + reviews |
| C07 | Why your heels hurt at hour 8 (anatomy split) | PF anatomy winners + I70 |
| C08 | "They wanted $300 for orthotics. I spent $59.95." | 203 UGC script (3.05 ROAS) |
| C09 | Spills happen. Slips don't. (sole macro on wet floor) | Slip-resistant callout + I5 |
| C10 | First it was me. Then 3 more nurses on my floor. | 203 UGC script + reviews |
| C11 | Hour 12. Still smiling. | I25 identity format |
| C12 | WARNING: Last restock (only with a real deadline) | Warehouse winner (3.31 ROAS) |
| C13 | "You don't walk miles. You stand on concrete for 8 hours." (retail) | Winner callout layout + Orthora + databank cashiers |
| C14 | 1 in 3 women over 50 has a bunion | OrthoFit + Nimbao + winner toe-box callout |
| C15 | Her hands don't work in the morning (arthritis, no-tie laces) | Databank + Malvay/Nuvra |
| C16 | We tested 4 shoes on cobblestones (scorecard) | Kyro 293/369 travel videos + Vessi |
| C17 | Your foam gives up at hour 4 | Stepprs split + databank + scripts |
| C18 | "12-hour shifts did this" written on the heel | Stepprs (386 days) + Neurotoned |
| C19 | Receipt: what your feet cost this year | Databank cost math + 203 UGC + KURU |

**Testing plan:**
1. **Core (nurses, highest confidence):** C01, C02, C03, C05, C07, C17 in prospecting. These are direct descendants of the $5k+ statics.
2. **Retargeting:** C04, C08, C12, C19.
3. **Audience expansion (one static per audience, kept in the winning layout):** C13 retail, C14 bunions, C15 arthritis, C16 travel. Given the losers, judge these against their own audience benchmarks, not the nurse winners.
4. **Format swings:** C06, C09, C10, C11, C18.

---

## 9. Negative-rating survey (1–3★ customers), added 2026-10-10

Source: "ComfortWear Customer Feedback (Responses)" Google Sheet, **18,406 responses, Apr 2023 – Oct 2026**, from customers who gave a 1–3 rating. The raw sheet holds emails and order numbers, so only these aggregates are kept in the repo.

> **Read this as "who ends up unhappy, and why", not "who buys".** Only negative raters see the survey, so job and age mixes are skewed toward the people the shoe or the experience failed.

**1. Sizing is the #1 product problem, and the shoe is fine when it fits.**
60% got the wrong size (33% too small, 27% too big; nurses are about the same at 59%). Average comfort among these unhappy customers is **2.98/5 when the fit was right vs 1.71 when it was too small** and 2.13 when too big. Since the miss goes both ways, "size up" isn't the fix. The fix is a better way to choose. Quotes: *"don't offer a half size option if it is the same as the whole size"*, *"your guide don't give the right sizes"*, *"I should have ordered a 1/2 size larger, when I walk my toes hit the tip"*.

**2. The free-text complaints are mostly operational.**
Of 2,666 written answers: refunds/returns 25%, size/fit 24%, shipping/delivery 19%, cheap quality 11%, no arch support 11%, "not really orthopedic / misleading" 7%. This matches the Trustpilot 1★ pattern. **Ads must not promise fast shipping or easy returns** (update 2026-10-13: the user approved the offer stack "40% OFF + 30-DAY MONEY-BACK GUARANTEE + FREE SHIPPING", so those exact words are allowed), and claims like "orthopedic" or "podiatrist-approved" invite *"Be truthful about how they're orthopedic approved"*.

**3. Who they are.**
Age: 47% are 65+ and 38% are 50–65. Job: retired 27%, nurse/healthcare 18%, retail/cashier 8%, food service 6%, teachers 4%. Foot problem: plantar fasciitis 25%, **"no foot pain, only need comfort" 22%**, arthritis 11%, neuropathy 10%, bunions 7%. Where they found us: Facebook 63%, Google 17%.

**4. What they already use.**
11% are on insoles, inserts or orthotics, 6% stretch/ice/massage, 4% painkillers, and 2–3% each wear Skechers or Hoka. 71% say "comfort" is what they shop for, 20% "support", 12% fit or width.

**5. Arch complaints are specific:** *"the heel had more support than the arch, kept pushing my foot forward"*, *"made me walk on the balls of my feet"*. The rocker sole surprises some buyers, so it's worth setting expectations ("rocker sole: feels different for the first day").

### New concepts from the survey

| ID | Concept | Built from |
|---|---|---|
| C20 | "Between sizes? Measure, don't guess." 3-step fit finder | #1: 60% wrong size, comfort 2.98 vs 1.71 |
| C21 | "Still moving your insoles from shoe to shoe?" | #4: 11% on insoles/orthotics |
| C22 | "You don't need a diagnosis to want comfortable feet." | #3: 22% "no pain, only comfort" |
| C23 | "Retired from 12-hour shifts. Not from walking." | #3: 85% are 50+, 27% retired (test against the seniors-loser finding in §2) |

**Ops note for whoever owns CX:** fixing the size guide (a cm/inch chart by foot length, a clear call on half sizes) is probably worth more than any ad. Every wrong-size order is a likely 1–2★.

---

## 10. Spanish-language ads, added 2026-10-10

Spanish has a track record in the pulled data (a live Atria re-pull wasn't possible this session):

| Ad | Format | Spend | ROAS |
|---|---|---|---|
| "@NF - V2_Hook1_063_Spanish_OrthoStretch_5_FootPainCure", nurse script *"Mi doctor me dijo que no había cura para mi dolor de pies… Soy enfermera"* | Video | C$47,989 | 1.53 |
| "Spanish Nurse image V5", headline *"Los zapatos de enfermera favoritos de 2024"* | Static | C$22,149 | 1.79 |
| "spanish mage V5" (same creative, second ad set) | Static | C$11,439 | **2.14** |
| One Spanish static in the losers list | Static | C$112 | n/a |

The two Spanish statics sit at or above the median ROAS of the $5k+ winners (1.71), and there's a
Spanish landing page (`comfortorthowear.com/es`). The existing Spanish copy reads like a translation
from Spain ("Consigue el tuyo", "120.000 reseñas"). The new concepts are written natively for US Latinos instead:
`tú`, "los pies me mataban", "parado todo el día", "doble turno", "comadre", "porfa", family and
coworker framing, and US number formats.

## 11. Personas, added 2026-10-10

Built from the 1–3★ survey (job, age, problem, current fix), the winning-ad history, forum research
and category knowledge. Reddit itself couldn't be read from the cloud environment (fetch blocked,
search returned no threads), so the forum input came from r/Serverlife via a mirror and Mayo
Clinic Connect. Colorway rules per persona live in `brand.json`.

| Persona | Evidence | Colors |
|---|---|---|
| Hospital nurse, 12-hr shifts | Top historical winners; survey nurses: PF 27%, "just comfort" 26% | black/purple, all black, black/white, navy ("WhiteBlue") |
| CNA / home health aide / caregiver | Survey n=380, 30% "just comfort"; lifting, low pay so price matters | same as nurse |
| Server / line cook / bartender | Survey n=1,055, mostly under 50; r/Serverlife: "cheap shoes will kill your ankles, knees & back", Hoka Bondi SR praised but "very pricey" | all black, black/white, black/purple, navy |
| Cashier / retail / warehouse on concrete | Survey n=1,377, PF 27–33% | all black, navy, black/mint, black/white, light grey |
| Housekeeping / janitorial | Survey n=375, **highest PF share (35%)**; strong Spanish-speaking overlap | all black, black/purple, navy, black/mint |
| Teacher / para | Survey n=775, PF 29%; forums: shoes are "comfortable or cute, hardly ever both" | navy, burgundy, all black, black/purple; test purple, grey/pink, black/mint |
| Hairstylist / salon | Survey n=152, "on my feet all day", PF 31% | black/mint, purple, grey/pink, black/white |
| Active retiree 65+ | Largest job group (27%), 47% of respondents 65+ | light grey, grey/pink, purple, navy, burgundy |
| Balance / swelling / neuropathy (older) | Neuropathy 10%; Mayo Clinic Connect: slip-ons that "accommodate daily foot swelling", grip, side support | light grey, navy, grey/pink |
| Adult child buying for a parent | Category knowledge (gifting); core wearer is 65+ | grey/pink, light grey, purple |
| Traveler (theme parks, Europe) | Travel videos 2.15 ROAS; team "Paris/Barcelona" statics | black/white, navy, burgundy, black/mint |
| New walker / weight loss (incl. GLP-1) | Winner "I lost 50lbs+ walking 20,000 steps" ($93k); team GLP-1 statics | purple, black/mint, grey/pink, navy |
| Comfort only, no diagnosis | 22% "no foot pain, only need comfort" | any |

## 12. Rising winners (iteration rule), added 2026-10-11

Rule: any ad launched in the last 30 days with **≥ $300 spend and ROAS ≥ 1.8** gets static iterations of
its concept and angle in the next weekly batch (`atria_pull.py rising`). ROAS is readable again for
recent ads (the near-zero ROAS affects the 2025 history), so spend stays the reference for older ads.

First pull (Sep 11 – Oct 10, 2026), all videos, all prospecting:

| Ad | Angle | Spend | ROAS |
|---|---|---|---|
| COM225 Kyro390, Spanish version | "Los zapatos de enfermería favoritos de 2026", 73% of healthcare staff have foot pain | $1,047 | 2.57 |
| COM211 travel | "2026's Favorite Shoes For Traveling", 50,000+ steps, long flights | $967 | 2.50 |
| Com255 | "2026's Best Shoes For Weight Loss", vicious cycle of foot pain vs. walking more | $417 | 2.18 |
| Senior page, side by side | "Podiatrist Rates Safest Shoes for Seniors": stability, slip-resistance, no laces | $477 | 1.89 |
| COM174 Kyro362 teacher mash-up | "2026's Favorite Shoes For Teachers": 5 shoes compared over 480+ hours of classroom wear | $2,157 | 1.83 |

The "2026's Favorite/Best Shoes For <audience>" headline format appears in 4 of 5. Some source copy uses
claims we avoid ("recommended by podiatrists", "free returns"); iterations keep the angle but drop those.


## 12. Creative-director feedback, 2026-10-13 (applied to brand.json, generate.py and the routine)

1. **Shoes looked compressed.** Cause: `generate.py` stretched the API image when its aspect ratio differed from the target. It now center-crops instead, and a prompt rule forbids squashed or shortened shoes.
2. **9:16s had cut or blurred tops and bottoms.** Cause: the 9:16 was a 4:5 ad with outpainted background. Now the 9:16 is composed for its full height and the 4:5 is re-laid out from it (`--layout native`).
3. **Too much purple text.** Cause: the palette asked for purple headlines. Text is now black, navy or white; purple is a small, occasional accent.
4. **Colors:** test all colors, weighted to the best sellers (in order): Black/Purple, All Black, White Blue, Black/White, Red, Turquoise/Black, about 80/20 (`colorway_priority`).
5. **Offer creatives:** ~30% of each batch shows "40% OFF + 30-DAY MONEY-BACK GUARANTEE + FREE SHIPPING".
6. **Angles:** nurses, travel, teachers, plus-size (mix and match), and ≥40% of each batch leads with a foot-pain problem from the survey and reviews.

## 13. Quality benchmarks, 2026-10-13 (`reference/benchmarks/`, keys in brand.json → `benchmarks`)

18 images: 10 the creative director picked as the quality bar, plus 8 top $5k+ winners pulled from Atria. Performance from Atria (WearOrtho, monthly top-50 windows since Jan 2024) where the ad name could be matched:

| Benchmark | Proven by |
|---|---|
| Dear Nurses callouts (`callouts_white`) | $208k at 2.92 ROAS, $27 CPA, plus a $22k ad set at 17.8 ROAS: the most efficient big static |
| Didn't buy yet comments (`comments_offer`, `comments_social`) | $50k at 3.05 ROAS, still active (RTGv1_C3) |
| Almost sold out (`lifestyle_urgency`) | $8.7k at 3.97 ROAS, $25 CPA |
| 12-hour shift list (`list_white`) | $858k across 8 ads |
| Shoes for 12-hour shifts diagram (`diagram_grey`) | $457k |
| Warning warehouse (`warehouse_urgency`) | $19k at 3.31 ROAS |
| HSA/FSA, Brooks split, Morton's, Built for 12h, teachers.org, Ditch the Hokas, PF anatomy | recent/creative-director picks (newer names don't match the older ad naming; spend not attributed) |

**What every benchmark shares (the bar):**
1. **The shoe is real studio-grade product photography**: crisp knit, exact colorway, true proportions, usually 40–60% of the frame. When a person appears it's only legs/feet, and the shoe still dominates.
2. **One message, read in 1 second**: a big headline (often 2 lines with a weight or color change on the key words), then at most one supporting line.
3. **Structure from solid shapes**: solid headline bars (Brooks, Morton's), solid pills with check icons (Built for 12h), a solid offer block or circle (Ditch the Hokas, 40% OFF circle), thin hand-drawn arrows (Dear Nurses). No translucent overlays.
4. **Backgrounds are plain or quiet**: white, soft grey, soft gradient (HSA), or a real room or street softly out of focus.
5. **Proof devices are native and specific**: real-looking Facebook comments with names and reactions; competitor named in the headline with X vs check rows; condition named in the headline with a small pain inset.
6. **Offer elements are compact**: a circle, ribbon, block or single line ("40% OFF", "Try risk-free"), never the whole canvas.
7. **Two text colors max**: black/white plus one accent (brand purple, royal blue or red) as a solid fill or for the key words of the headline.

## 14. Single-size 4:5, higher quality, 2026-10-18

User rule: ship one size only, 4:5, rendered once at high quality (`generate.py --layout feed`, default quality `high`). No 9:16. Measured cost ≈ $0.22 per ad (3-ad test), vs ≈ $0.13 for the old medium 9:16 + 4:5 pair. Sheets (`review.py csv`) now have one "Image (4:5)" column.

## 15. One 4:5 file and trend-first research, 2026-10-23

1. **One file per ad:** 4:5 only (`--layout feed`, the default). No 9:16, no duplicate sizes. (The 2026-W44-fri batch was rendered with native 9:16 + 4:5 per an older routine prompt; the `_v1.png` 9:16 files there are unused.)
2. **Trending static formats:** every run, mine Atria for the newest static formats (inspo + competitors, newest and fastest-rising first), contact-sheet them, and list 'formats trending now' here with who runs them, days running and what to borrow. Net-new batches use at least 5 of them.

### Formats trending now (Atria inspo pull 2026-10-24, statics ≤3 days old)

Shoe-in-the-trash lo-fi UGC (hand + old shoe in a bin) · "Would You Rather? A vs B" poll · "Hour One / Hour Six / Hour Twelve" 3-band stack (foam collapse, Stand+/Flexitec) · struck-through quote "Foot pain is just part of the job. It doesn't have to be." (STAND+) · story-text testimonial on a solid color/confetti card · Problem vs Answer two-column table (neuropathy) · Ice packs vs X split with X/check rows · woman pointing at shoe + "10 reasons" advertorial (Wide Comfort Shoes) · lo-fi real-life photos (break room, car after shift, worn insoles on a table) · BOGO full-bleed color block · customer-quotes bullet list ("We keep hearing the same thing…"). Carol Bennett story-post statics ("not wearing real orthopedic shoes", "$4,200 trip") jumped +50 ranks in 7 days.

## 16. Two-week focus and Black Friday week, 2026-10-26

- **Oct 26 – Nov 8 runs:** nurse and travel (Disney, Europe) only; analyze previous winners first; each concept gets a Spanish twin (`_es` id, `twin_of`).
- **Week of Nov 9:** Black Friday concepts. One offer per concept: "60% OFF SITEWIDE" OR "BUY 2 PAIRS, GET 2 FREE GIFTS" (3-pack cushioned socks + free travel bag). The 40% / 30-day / free-shipping stack is not used that week.
- Full rules: `brand.json` → `program.focus_2026_10_26`, `program.black_friday_week_2026_11_09`.

### Formats trending now (Atria inspo pull 2026-10-27) and Tue 2026-W44 sources

Newest/fastest-rising statics and story ads: Carol Bennett story posts (+240 ranks in 7 days, "F*ck this comfort sneaker", podiatrist-style senior sneaker), Glov Beauty "It's fluid, not fat" swelling explainer (11 days), Stepprs "Walk on Clouds, or it's FREE" insole quote cards, Cuurt customer-quote checklist ("Wake up pain-free, not hobbling down stairs"), VIVAIA "10,000 steps and beyond" minimal lifestyle, Buy-1-Get-1 color blocks (Konjoun, True Nutra, Tiny Explorings), 8-week timeline/plan lists. Used in T44: three-band hour timeline, swelling explainer (flight), customer-quote native cards.

Tue 2026-W44 iteration sources (`current` 2026-09-27..10-26, 18 ads; `seasonal --week 2026-W44`, 2025 ROAS unreadable): Emily RN video $4,005 / 2.99 and Kyro390 $4,841 / 2.01 (nurse PF), H3 40% OFF static $2,517 / 3.08, C3 reviews static $1,844 / 2.84, I6 warehouse $1,160 / 4.24, C1 Trusted By Nurses $860 / 3.40, TOFV1_KW1 plus-size travel $2,243 / 4.39, Kyro293 travel $2,230 / 3.09, JV1/JW1 travel $1,897 / $784, seasonal Kyro253 travel $32.6k.

## 17. New rules and wellness inspiration, 2026-10-28

User rules: English only; angles = nurse (~35%), travel incl. Disney (~25%), plus-size mash-ups (~20%), test slot for new pains (~20%); plantar fasciitis then bunions lead the pains; teacher paused (re-enable only on an Atria `current` winner); Poppins for all text; realistic, not AI; headline on the image, not in a band; direct-response copy; offer = 40% OFF + FREE SHIPPING + 30-DAY MONEY-BACK GUARANTEE, HSA/FSA ELIGIBLE up to 30% savings. Inspiration comes from ALL health & wellness brands (`atria_pull.py wellness`), and every run must bring formats not yet in `format_ledger.json`. Full rules: `brand.json` → `program.focus_2026_10_28`, `wellness`.

### Patterns in our $10k+ statics (winning_statics.csv)
Nurse is the whole top: "2024's Favorite Nurse Shoes" images at $858k / $457k / $230k / $120k / $90k, "2023's Best Shoes For Nurses" $198k, then offer statics ("Save Up To 40% OFF" $152k / $125k / $115k, "Walk Pain-Free or Money Back" $93k, "500,000+ Happy Customers" $50k, "40% OFF TODAY + FREE Shipping" $33k, "48 HOURS LEFT" $19k). Shared: white or very light ground, one big shoe, the occupation or condition named in a heavy geometric sans (Poppins/Montserrat), 3-6 body-part benefits as arrows, checks or plus-bullets, offer as one line or a compact seal.

### Formats found 2026-10-28 (45 days, image, active, 10+ days running; read 48)
| Format | Brand (category, days) | Why it works | Our version (tested in weeks/2026-W44-wellness-inspo) |
|---|---|---|---|
| Blame-shift + 3 reasons + guarantee | Osteva (joint supplement, 11d) | Takes the blame off her and names a cause | "It's not your age. It's your shoes." |
| 4-stage ladder of failed fixes | Linda Baker (edema mineral, 33-38d) | Walks her own failed attempts in order | "4 stages of nurse heel pain" |
| Symptom checklist + wooden mannequin | Osteva (knee sleeve, 15d) | Self-diagnosis quiz, crafted not AI look | "5 signs it's plantar fasciitis" |
| Thermal heat-map + money-back headline | Hollow Socks (socks, 21d) | Makes invisible pain visible; risk reversal | "Comfortable 12-hour shifts, or your money back" |
| What-to-expect timeline, product in hand | The Outgoing Co (supplement, 42d) | Sets honest expectations | "What to expect at Disney" |
| We-tested counter photo + sticky note | Lumexa (supplement, 27d) | Static version of our "we tested 5" videos | "We tested the top 4 nurse shoes." |
| Not yet used: Week 1/2/3 progression + seal (Lymphoria, 42d), apology founder letter (RYZE, Tiny Explorings), shock headline + customer results (Rhea, 28d), persona-page off-topic real photo + story (Linda Baker etc.), X-ray on lightbox (Melissa Hayes), mirror-selfie progression (50 Plus and Fabulous), age-bracket program grid (Muscle Booster). |


## 18. Feedback sheet mined, 2026-10-28

Full results: `feedback_pain_points_2026-10-28.md`. 18,452 answers (22% are 4–5★, so §9's 'only 1–3★' note is outdated). Plantar fasciitis 27% (down from 34.5% in 2023–24), 'no pain, just comfort' 22% and rising to 32% in 2026, arthritis 12%, tired feet 12%, neuropathy 11%, bunions 9%, wide feet rising to 4.4%. Insoles/orthotics are the #1 thing they tried (13%). Guardrails: sizing (only 40% good fit), don't overclaim the toe box, explain the rocker sole, guarantee is 30 days.


### Formats found this run, 2026-10-28 (net-new batch 2026-W45-fri; wellness pull, 367 kept, read the top 160)
| Format | Inspiration (category, days running) | Our concept |
|---|---|---|
| night_clock_photo | Vitality Extracts (sleep spray, 32d) + Budpop (sleep, 20d) | W45_01 5:12 AM. The first step hurts most. |
| two_beat_nurse_corridor_photo | WELLX 'Night shift. Morning legs.' (compression, 15d) | W45_02 Night shift. Morning feet. |
| timestamp_result_list | NorthAlpine 'Put it on at 8am. By 8 | W45_03 Put them on at 7 AM. At 7 PM: |
| reddit_thread | Señorita Drinks r/AlcoholFree thread (27d) | W45_04 What shoes survive 3 12s in a row? |
| group_photo_peer_proof | Maggie's Tanks / Dr. Margaret Foster (apparel, 33d) | W45_05 Half our unit wears them now. |
| trash_can_toss | Adam Herman (supplement, 21d) | W45_06 Done moving insoles from shoe to shoe. |
| struck_phrase_headline | NeuroMD 'Your back needs another failed solution' (TENS, 24d) | W45_07 Your feet don't need bigger shoes. They need room. |
| pain_glow_feet_checklist | OrthoFit Store 'Senior Womans Comfort Sneaker that may target' (footwear, 24d) | W45_08 Over 60? Which one is you? |
| quote_condition_checklist | Sweet Home Australia '"My only Nurse shoes that lasted 14hrs."' (footwear, 41-42d) | W45_09 "No back or feet pain after a 13-hour shift." |
| quote_feature_branches | FineRoot Organics 'I haven't felt this good in years' (turmeric, 31d) | W45_10 "My first Disney trip where my feet kept up." |
| mirror_selfie_triptych | 50 Plus and Fabulous (collagen, 31d) | W45_11 3 park days. Same shoes. |
| landmark_snapshot_caption | Natalie Brooks / persona pages (19-23d) | W45_12 Lisbon, day 4. My heels? Fine. |
| fridge_note_photo | Rosabella Beetroot (supplement, 19d) | W45_13 Disney packing list, item #1. |
| conditional_guarantee_headline | Grünanda 'If your balance doesn't improve after 2 walks, we'll buy your boots back' (footwear, 44d) | W45_14 Heels still sore after your trip? Send them back. |
| hand_held_price_drop | Aurivita (supplement, 12d) | W45_15 $90 $59.95: built for long days on your feet. |
| ms_paint_window | Manna Vitality '71% OFF' (supplement, 29d) | W45_16 40% OFF the nurse shoe. |
| color_swatch_row | Cosy House Collection 'Goodbye night sweats' (bedding, 18d) | W45_17 Room for your toes. In 9 colors. |
| sticker_speech_bubbles_photo | Dr. Woof Apparel 'Bye-Bye, Varicose Veins! / Hello, Healthy Legs' (socks, 35d) | W45_18 Bye-bye, squeezed toes. |
| tilted_sticker_headline | Diabetic Sock Club 'SOCK MARKS? GONE FOR GOOD.' (socks, 13d) | W45_19 Swollen by 3 PM? Stretch to fit. |
| writing_on_skin | Natural Wellness Journal (fascia supplement, 14d) | W45_20 9 miles in Rome. Heels didn't hurt. |
| sketch_symptom_quadrant | Purvival (detox, 42d) | W45_21 Heel pain? Squeezed toes? Swollen feet? |
| engraved_anatomy_etching | Yoga International 'Anatomy Trains' (course, 29d) | W45_22 Why your heel hurts most in the morning. |
| vintage_engraving_scene | Tiffany Mccomb 'The dangerous mistake in barefoot shoes?' (footwear, 39d) | W45_23 The shoe mistake most nurses make. |
| three_moment_line_icons | Balmbare 'Stiff joints? Try it risk-free' (collagen, 31d) | W45_24 Heel pain? Try them risk-free. |
| advertorial_listicle_cover | Secrets of Herbs 'The 6 Best Ways to Drain Lymph Fluid Naturally' (lymph, 29d) | W45_25 5 things nurses with plantar fasciitis wish they knew. |
| two_column_spec_list | Everlab 'Is your current health check telling you anything?' (health test, 38d) | W45_26 Built for a 5K, or a 12-hour shift? |
| number_claim_minimal | Kintoe '100 MILES. NO BLISTERS.' (socks, 42d) | W45_27 22,000 steps. One pair. |
| yes_this_is_statement | Fresh Reveal 'YES, THIS IS A COVER. IT COMES IN FIVE COLORS.' (home, 29d) | W45_28 Yes, these are comfort shoes. They come in 9 colors. |
| unboxing_handwritten_card | Mystery Shirt in a Box (apparel, 26d) | W45_29 "For your 12s. Thank me at hour 10." |
| body_part_pill_lifestyle | Pain Relief Australia 'YOUR NECK DESERVES A MASSAGE' (massager, 14d) | W45_30 Your heels deserve a better 12 hours. |
| minimal_two_word_benefit | Outback 'Opens fully.' (bag, 10d) | W45_31 No laces. No bending. |
| age_bracket_grid | Tkofitlife / Muscle Booster '28-Day Chair Tai Chi at my age' (knee sleeve, 11-18d) | W45_32 What your feet need at 50, 60 and 70. |

Patterns shared by the inspiration ads: real phone photos of ordinary objects or people (clock, fridge, trash can, group photo), a single surprising statement or a question as the headline, a timestamp or number, sticker/tilted text blocks over a real photo, and illustration styles (pencil sketch, engraving) for mechanism ads. Our $10k+ statics share: white ground, one big shoe, occupation or condition named, 3-6 body-part benefits, small offer line. Each W45 concept pairs one inspiration format with one winner or script.

## 15. Trending statics deep dive (2026-10-30, Atria MCP)

Searches: image, active, launched since Sep 1, running 7+ days, impression trend rising / rank climbing over 14 days, queries foot pain shoes, nurse shoes 12-hour shift, walking shoes travel, shoes + themes (before/after, us vs them, post-it, negative marketing, testimonial, statistics, comparison). Read 25 creatives.
What is rising right now in footwear/foot pain (and why it beats our plain layouts):
| Format | Advertiser (signal) | Device |
|---|---|---|
| "Dear Chefs, work doubles pain free" + strike-through feature list | Armadilo (+52 places in 7d) | named audience letter + ~~problem~~ → benefit pairs |
| "Dear Chefs, your clogs weigh a ton. These don't." | Armadilo (+45 in 14d) | insult the current shoe, 4 hand arrows, price bar |
| Week 0 / 4 / 9 alignment panels, "gone or your money back" | Footstr (+19 in 14d) | red→green line on legs, progress over time |
| iPad photo of side-by-side feet + sticky note "How I fixed…" | Footstr | real-life proof photo, handwritten story |
| Big banner + time-step pills (5 min / 15 min / 5 days / 2 weeks) | Foot Health Club | outcome timeline |
| "In 2026 I felt every rock… first time in 20 years" | Konjoun | first-time-in-years + illustrated cross-sections |
| "ANTI-GRANDPA WALKING SHOES" | OrthoFit | identity negation, plus list |
| "You didn't outgrow your shoes. Your feet swelled." | Senior Health Guide (+101 in 14d) | real phone before/after feet |
| "DON'T BUY BAREFOOT SHOES" engraving | Tiffany Mccomb (+30 in 14d) | negative marketing, vintage illustration |
| Colorway collage + "This offer won't last forever" | Musabela (+39 in 14d) | lifestyle grid + urgency |
| Shoes fanned in a circle, "Stabbing heel pain? There's a fix" | Bright Footwear | product burst + question headline |
| Candid nurse at the nurses' station | Kirsty Phillips advertorial | real scene, no text |
Takeaway: winners pair a NAMED audience or a sharp insult/negation with visible proof (lines, before/after, timeline) and real-life photography; plain "shoe + labels" layouts are not in the rising set.

## 2026-11-03 (Tuesday iteration run): formats found this run

Atria status: OK (current pull needed one retry). Wellness pull: 2,003 rising ads, 170 kept after filters, ranked by 7-day growth. Rows skipped in the top 57, with reasons: ranks 2/11 (4Patriots power station: borrowed only the clipboard list FORMAT, #2), 3 (Down To Ground: used, #3), 4/7 Evolv + 10 Everstride (Buy 3 Get 5 / BOGO offers we do not run), 6/9 NeuroMD, 13/20 Inner Dose (supplement/cream claims; only #13 layout borrowed), 15 Peak Footwear 1+1 (BOGO), 19 Dr. Squatch (free bag = Black Friday only), 21+ lymphatic/supplements (off-niche claims). Rank 58 (Apnée) used for the repeated-headline stack because ranks 24-57 are other categories with no transferable layout.

| Format (slug) | Brand, category, days running | Growth | Why it works | Our version (concept) |
|---|---|---|---|---|
| shift_cheat_code_arrows | OrthoFlexx insoles, 11d | rank 1, +294 | Huge two-line headline + product pair + 4 curved arrow labels, zero clutter | T45_01 nurse PF |
| clipboard_ruled_list_total | 4Patriots, 10d (33d twin) | rank 2, +235 | Looks like a real document; list "what X actually runs" makes the claim concrete | T45_02 nurse "what 3 12s add up to" |
| stacked_symptom_words_over_photo | Down To Ground, 41d | rank 3, +192 | Four short symptom words = instant self-recognition, long-runner | T45_16 nurse knee/back |
| closeup_arrow_red_label_box | BRUNT Workwear, 21d | rank 5, +158 | Extreme close-up + one huge arrow + boxed label | T45_04 bunions |
| bold_condition_question_floating_shoe | OrthoFlexx, 11d | rank 8, +145 | Condition as a question in giant type | T45_05 PF first steps |
| slip_on_quote_cream_hero | Hike, 13d | rank 12, +103 | One quote line + one shoe | T45_10 hands-free |
| soft_sage_pedestal_two_line_calm | Inner Dose, 17d | rank 13, +102 | Calm field, two-line pain headline | T45_19 ball-of-foot |
| four_tab_header_shoe_scene | Peak Footwear, 15d | rank 14, +96 | Four feature tabs, product in a scene | T45_17 wide feet |
| symptom_row_which_keeps_you_up | Konjoun, 13d | rank 16, +78 | Row of symptoms, "which one" question | T45_07 night pain (gap) |
| receipt_struck_spent_list | TheraPexa, 18d | rank 18, +73 | Receipt of everything tried, struck through, ending on the winner | T45_03 |
| warning_stamp_symptom_insets | FEM+, 14d | rank 23, +63 | Warning stamp + symptom insets | T45_06 swelling |
| repeated_headline_stack_fade | Apnée, 10d | rank 58, +21 | Repetition = rhythm, stops scroll | T45_18 |
| Hike/Stepprs statics (rivals, see core_competitors.md) | gradient two-line, UGC caption + thumbs, giant % numerals, gift-for-mom pink flowers, quote tilted + 4 insets, warning tape + struck sites, testimonial + checks | active 0-410d | - | T45_08, 09, 14, 12, 20, 11, 13 |

Shared patterns: winners and inspiration both use (1) a named condition or situation as the first words, (2) one big focal product, (3) at most 4 short labels, (4) a document-like or native device (clipboard, receipt, stamp, tabs). Our winners add the job + hours ("3 12s in a row") and a first-person quote; inspiration adds high-contrast color fields and one struck-through or circled element.

### Own copy that works (SKILL 1b, this run)
Patterns from winning_statics.csv / current_winners.csv: "12-hour shift" + audience in the headline ($857k, $457k statics), checklist rows of approved features, "$ strike-through 40% OFF TODAY + FREE Shipping" (RTGv1_H3 2.86 ROAS), "48 HOURS LEFT - 40% OFF" urgency (4.19 ROAS), Emily RN first-person script (3.07), Plus-Sized Traveling (4.02/5.65). Every headline above traces to one of these or a customer phrase (feedback sheet: "3 12s", "limping to my car", "room for my bunions", "burning pain in the palm of my foot", "pain in feet and knees after standing for 12 hours", "my feet swell").

## 14. Formats found 2026-11-06 (Friday run, Black Friday week batch 2026-W46-fri)

Sources: `atria_pull.py wellness` (151 rows, ranked by 7-day impression growth), `rivals` (Hike, Stepprs), `rivals --wide`. Our account pulls: `current` (14 ads), `rising`, `seasonal 2026-W46` ran; the `winners` and `losers` pulls failed (Atria retries) so winning_statics.csv from earlier runs was used. Notion refresh (winning_briefs.md) not possible: no Notion connector in this session; used research/data/notion_angles.md and video_transcripts.md.

| growth rank | Brand (days) | Format | Why it works | Our version |
|---|---|---|---|---|
| 1 Cellumove, 4 BioRoot, 11 BioRoot | before/after body photos | skipped: needs result claims | | |
| 2 Hike (12d) | split "40 years of thick foam" | skipped: already in ledger (cause_split_red_circle) | | |
| 3 Zanskar (10d) | numbered circle callouts on plinth | clear mechanism at a glance | W46_06 |
| 5 Evolv (13d) | "Oops, we stacked too many" overstock | reason-why story | W46_23 (needs_confirmation) |
| 6 ReliveX (10d) | "I never thought I'd fall for a ... ad" + 3 icon rows | skeptic-converted | W46_07 |
| 7 Zanskar (10d) | red buy-N pill + chips + CTA bar | offer clarity | W46_38 |
| 8 Feel (16d) | BREAKING NEWS + highlighter | news authority | W46_04 |
| 9 OrthoFlexx (11d) | PF question headline | skipped: ledger (rv45_plantar_q) | | |
| 10 OrthoFlexx (11d) | review card over street photo | proof + context | W46_05 |
| 12 Peak (18d) | 4-tab header | skipped: ledger | | |
| 13 Evolv (17d) | "Black Friday coming soon" VIP list | skipped: needs a list we do not have | | |
| 14/15 Sorviq (23-24d) | suitcase scene + tag banner; Buy 2 Get 2 Free marker | gifts offer in a scene | W46_16, W46_10 |
| 16 The Vibit (22d) | symptom questions answered by product name | agitate in her words | W46_01 |
| 17-19 NeuroMD, Lymphatic | illustration / Spanish | skipped: cartoon not worth borrowing, Spanish paused | | |
| 20 Peak (30d) | golden ticket banner | gold fits our BF theme | W46_15 |
| 23 Pure Frequencies (11d) | "For people who walk like this before 8 AM" | morning PF, relatable | W46_02 |
| 24 Earthing Harmony | grounding claims | skipped: claim risk | | |

Rival statics borrowed (Hike/Stepprs priority): Stepprs early-BF banner (W46_03), 5-pairs repeated word (W46_10), Hike honest letter (W46_09), Hike gift for mom (W46_21).
Shared patterns: our winners (Emily RN $4.1k 3.10, TOFV1_KW1 3.71, Warning-Warehouse 4.36, 40% OFF TODAY + FREE Shipping 2.85) use job + hours + what she tried + one offer line; the inspiration ads add a named kicker, repeated structure and a single big offer block.
Seasonal (2025 BF week) top spenders had ROAS below 0.2 (tracking break); used for themes only: "Podiatrist recommended" video (claim, not used), "10 Reasons Healthcare Workers" statics (nurse list format).

## 2026-11-10 (Tuesday iteration run, Black Friday week, batch 2026-W46-tue)

Atria: `current` (12 ads), `rivals` (257), `rivals --wide` (2,061; Hike image query failed after retries), `wellness` (174 rows, ranked by 7-day growth) and `seasonal 2026-W46` worked; `winners` and `rising` calls hit retry failures so winning_statics.csv from earlier runs was used. No Notion refresh (Friday task). Seasonal 2025 BF-week ads all have ROAS < 0.2 (tracking break): themes only.

Wellness list: top ranks 1, 5, 7-8, 10-11 (lymphatic/supplement claims, BOGO offers, Hike posture/gift) skipped for claims or offers we do not run. Formats borrowed (growth rank): VIVAIA photo-over-deal-card (2), Senzio block question + giant % (20), Ape Born timestamp chips (19), ReabTec round BF stickers (9), Over 60 steam message (36), Lonvera five-vs-one (46), Total Relief whiteboard (67), Mark Callahan lecture slide (98), Life with menopause "Women with X love this" (100). Rival statics borrowed: Hike half-price legs panel, 30-days-zero-risk, red field legs, BF cardboard box, heavier-women lavender; Stepprs sticky-note flat lay and "no more pain." Our proven layouts: comments_offer (C3 $1,962, 3.61), dear_nurses_callouts ($139k, 1.79), shift_feature_list.

Own copy patterns (SKILL 1b): job + hours + named condition in the headline ("3 12s in a row", $857k testimonial), risk-free 30-day close (Emily RN, ROAS 3.26), offer line "BLACK FRIDAY 60% OFF + FREE GIFT" (C3, 3.61), "hour 8" Disney story (KW1, 3.07), checklist of approved features.

Result: 20 concepts, 17 new formats + 3 proven, 16 foot-pain-led, 12 offer ads (7 sitewide, 5 gifts), 7 competitor answers, 2 angle gaps, Kie.ai 2K at $0.05/ad ($1.00 total, 4 re-rendered: 3 for text/overlap fixes... included in cost log).

## 2026-11-13 (Friday batch run early on Thursday night ET, folder 2026-W47-fri, 40 concepts, 50/50)

Atria (all pulls sequential, all OK): current 13, rising 2, winners 88, seasonal W47 15, wellness 174, rivals 260 (11 new), rivals --wide 2,136 (64 new). New pulls: **top7_spenders** had no ad above $5,000 in the last 7 days (largest TOFV1_JW1 $4,955, ROAS 1.67), so the $1,000 fallback top 10 was used (all video); **new7_winners** (launched in the last 7 days, $200+, ROAS 1.8+) = 0 ads. Video transcripts: OpenAI transcription failed (account out of credits) and no Atria transcript MCP in this session, so only existing transcripts (B6 Emily RN, HF7 travel test, B3) plus the ads' full primary text were used for the new winners (JW1, NH3, MZ1, MZ2, MO2, KW1, HF2, HI16). `ads/transcribe_ads.py` is ready for when credits or the Atria MCP are back.

Other-brand statics studied (proven = long-running and top impression share): OrthoFit "Anti-Grandpa" (91d, 56d top 0.0%), OrthoFit "Half off. Free shipping. Real toe room." (94d), WearStand "You'll forget us" (204d), Kuru "Are your heels in hell?" (213d), Kuru "Save $40" box (216d), Orthofeet "60 days to wear them out" (58d) and "Right shoe for plantar fasciitis" diagram (143d), Stryde quote + price (64d); wellness: Pain Relief Australia "Don't keep putting comfort off", Neurivo WANTED classified, Biovitic torn notes, Sorviq sticky pad, honey gummies giant number + guarantee bar, Nyoris "Does what X can't", natural-wellness weak/strong table, mom-story quote card, Stepprs worker quote box, Hike (2d-0d) half-price icons, pink heavier-women, brown risk-free header, Trick-or-treat ribbon, never-returning still life.

Result: 32 new formats + 8 proven layouts; 20 iterations (sources: top-7-day video winners, B6 Emily RN, HI16, KW1, H3, C3, I6, O1, C1) + 20 net-new (CNA, server, housekeeping, cashier, retiree x3, road-trip, steps, night-shift heel, wide feet, plus-size x4, flat feet, arthritis-prone stiffness, sensitive feet, walkers, stylist, morning first steps). 30 foot-pain-led, 16 offer ads (standard stack; Black Friday offers are for W48), 13 competitor answers, 2 angle gaps (style/anti-grandpa W47_03, not-your-age W47_27). Kie.ai 2K: 45 renders $2.25 ($0.05/ad); 5 re-rendered (condensed fonts x2, copied reference words, colored icons, margin), 2 Kie internal-error retries.

## 2026-11-17 (Tuesday iteration run, folder 2026-W47-tue, 20 concepts, 50/50)

Atria: `atria_pull.py all` ran sequentially, ALL PULLS OK (pull_status.json): current 13 (3 new: NJ1, NL1, I19), rising 3, top7_spenders 2 (JW1 $5,476 / 1.32, NH3 $5,131 / 1.55: only two ads above $5k in the last 7 days), new7_winners 3 (NJ1 $869 / 2.03, NL1 $719 / 1.82, NK2 $227 / 1.92, NK2 now paused), winners 88 (no new), seasonal (the all-pull wrote W48; W47 file from 11-13 used: 2025 "10 Reasons Healthcare Workers" nurse statics top spend, ROAS < 0.2 = tracking break, themes only), wellness 163 (133 new), rivals 248 (101 new), rivals --wide 2,152 (706 new). Video transcripts (Atria ad-account transcription, all full scripts, appended to `data/video_transcripts.md`): JW1, NH3, NJ1, NL1; NK2 timed out (not iterated). Notion "Scripts 2026" re-read (16 briefs) into `winning_briefs.md`. No Drive sheet verdicts were entered since the last runs (W46-tue, W46-fri, W47-fri sheets unmodified).

### Formats found this run (wellness pull ranked by 7-day impression growth, taken in order; sheet `sheets/wellness_growth_1117_*.jpg`)
| Rank | Brand, category, days | Growth (places, 7d) | Format | Why it works | Ours |
|---|---|---|---|---|---|
| 1 | OrthoFlexx insoles, 18d | +292 | "You have 1 GOAL" giant number statement | One goal = one pain, instantly | T47_11 |
| 2 | Hike, 12d | +228 | 40 years of thick foam split | skipped: in ledger (cause_split_red_circle) | - |
| 3 | Vsock socks, 12d | +215 | "TRIED X BEFORE AND GAVE UP? TRY Y" huge stacked type over photo | Speaks to the burned buyer | T47_15 |
| 4 | Sorviq, 10d | +208 | "90% SOLD OUT" stamp grid | skipped: needs a scarcity fact | - |
| 5 | OrthoFlexx, 18d | +170 | Question headline + product + red guarantee bar | Clear risk reversal | T47_19 |
| 6 | Everstride socks, 18d | +161 | Friends walking from behind, one caption sentence | Life outcome, not product | T47_10 |
| 7 | Sorviq, 10d | +161 | Giant price "Yes, really." | Price disbelief as the hook | T47_04 |
| 8 | Nerve Brand, 11d | +147 | "2000% better absorption" | skipped: claim | - |
| 9 | Tiny Explorings, 40d | +145 | Hand holds product + IG story text box | Native, first person | T47_17 |
| 10 | Miracle de Paris, 16d | +145 | Stockists wanted notice | skipped: B2B, no transferable consumer angle | - |
| 11 | Nerve Brand, 11d | +144 | "7 red flags" icon ring around product | Self-diagnosis checklist | T47_02 |
| 12 | Everstride, 10d | +140 | Writing on the leg | skipped: in ledger (writing_on_skin) | - |
| 13 | The Modern, 12d | +130 | "Missing half your foot" heat anatomy | skipped: claim (pain location/relief) | - |
| 14 | Onecompress, 12d | +119 | One giant word + legs + badge | Bold, simple | T47_16 |
| 15 | Koprez, 17d | +106 | Stacked "tried" list confession over worker photo | Her failed fixes + "12-hour shift" | T47_01 |
| 16 | Pulsio, 12d | +103 | Free gift hero | skipped: gift offer not in our standard stack | - |
| 17 | Hinge Health, 16d | +87 | "Not your typical X" minimal + rings | Category reframe | T47_08 |
| 18 | Onecompress, 18d | +84 | "OMG... it's a..." reveal type (rebuilt light) | Surprise | T47_13 |
| 19-27 | Vibit, Treatmedy, Dr. Squatch, Blackroll, WearStand, Joylux, Lymphoria, Cosy House | | | skipped: "gone in 30 days" claim, ledger (dont_buy, struck_phrase, not_x_its_y, illustrated_progress), gift offer, German, lead magnet, BF-only | - |
| 28 | Treatmedy, 16d | +52 | FB comment with red circle + stacked text blocks | Proof first | T47_05 |
| 29 | Wander+, 16d | +48 | Product on a calendar date | Trip countdown | T47_09 |
| 31 | Mothers Earth, 10d | +45 | "THIS IS X." frame with vertical side text | Category claim, scroll stop | T47_07 |
| 32 | Olevra, 20d | +43 | "The *cheap* X is only $60" on plinths | Owns the price objection | T47_03 |
| 33 | Stepprs, 39d | +43 | Without / with face split | Emotion, rival format | T47_18 |
| 37 | TheraPexa, 32d | +38 | "You didn't fail. You bought the wrong tools." drawer | Blame shift to the tool | T47_06 |
| 39 | The Vibit, 10d | +37 | "X? These are built for:" check list | Self-selection | T47_14 |
(30 Breescape, 34 Ape Born price math, 35 Breathe Right, 36 Vitality: ledger / unconfirmed prices / claims.) Rival layouts: Hike "Before Black Friday 40% OFF / FULL REFUND" (T47_12), Hike "Almost sold out" (T47_20).

### Own copy that works (SKILL 1b, this run)
Our winners now: travel/Disney videos carry the 7-day spend (JW1 7-shoe Disney test, NH3 plus-size park day, NJ1 Europe cobblestones, NL1 "running shoes are the worst for Disney"); the shared script spine is hours/steps (hour 4, hour 8, 20,000 steps, 10 hours) → why running-shoe foam fails (flattens, narrow toe box vs swelling, wet grip) → our features → "don't be the person on a bench" → 40% off + free shipping + 30 days. Statics: C1 Emily RN quote (4.47), C3 comments (3.91), I6 warehouse warning (3.66), H3 12-hour flash sale (2.87), I19 "$59 per pair" (1.96). Every T47 headline traces to these lines, Notion hooks (COM18, COM121, COM284, COM320, COM365) or feedback phrases.


## 2026-11-20 (Friday net-new run, folder 2026-W48-fri, 40 concepts, 50/50, Black Friday week)

Atria: `atria_pull.py all` ALL PULLS OK (pull_status.json 11:12 UTC): current 12, rising 1, top7_spenders 2 (JW1 $5,437 / 1.04, NH3 $5,054 / 1.43), new7_winners 1 (NEW: TOFV1_OL2_1 COM408 HSA/FSA nurse video $256 / 3.76), winners 88, seasonal W48 15, wellness 169, rivals 253, rivals --wide 2,136 (479 new). Atria plan allowance is used up: every MCP/API call now costs 1 workspace credit (~16 MCP + ~10 transcript calls this run).
Video transcripts added (Atria, 2026-11-20): KW1 COM284 (plus-size "we asked 500"), B5 Kyro_296 (1960s nurses), COM55 AR20 (doctor scores), NK2 COM367 (Europe 4-shoe test), OL2_1 COM408 (HSA/FSA before Dec 31). Kyro390v1_H5: transcription failed (video not found), so it is NOT iterated.
Notion (winning_briefs.md 2026-11-20): no new winners; current offer Black Friday 60% off through Dec 5 (Notion); 19 unlaunched briefs COM421-439 (hooks used as references only; their claim problems flagged).
Verdicts: the 2026-W47-fri / W47-tue Drive sheets have no edits since creation, so nothing to log.

### Formats found this run
Wellness growth list (taken in rank order): 1 Konjoun newspaper headline (12d, +292) -> W48_21; 2/4 Stepprs galaxy-brain meme (10d, +271) -> W48_06; 3 Sorviq 90% sold out (skip: scarcity fact); 8 Sorviq $13 yes really (skip: ledger price_yes_really); 10 Everstride writing on leg (skip: ledger); 15 Konjoun X post (skip: ledger x_post); 19 Treatmedy day/week bunion grid (skip: ledger dont_buy + progress claim); 20 Dr. Squatch "this bag is free" (10d, +73) -> W48_03; 25 Treatmedy bundle tiers (skip: tiers would mix 60% and gifts); 33 Sedgeia toggle VS (12d) -> W48_07; 34 Wander+ calendar (skip: ledger); 35 Omnilux 4-photo band -> W48_08; 37 Mendable question + senior + checks -> W48_25; 39 Nordic Stretch "don't sleep through this 60% OFF" (rebuilt light) -> W48_24; 40 Wander+ BF big type + dots -> W48_16. Ranks 5-7, 9, 11-14, 16-18 skipped: B2B, neuropathy/clinical claims, GLP-1, licensed/medical claims, or already in the ledger.
Atria MCP (search_library_ads proven/rising/seasonal + search_ad_templates; sheets `sheets/atria_mcp_w48fri_*.jpg`): 34 picks, 12+ seasonal backgrounds, 8 new background families (background_playbook.md 2026-11-20). Rivals (core_competitors.md 2026-11-20): Hike forearm sticky notes, Hike retirement call-out, Stepprs 12h shifts (424d), Stepprs morning heel price drop. Angle gaps (angle_gaps.md 2026-11-20): podiatrist-recommended headline, daily walkers who turn back early, "We're sorry" humor.

| Concept | Format | Source | Background | Persona |
|---|---|---|---|---|
| W48_01_vanity_sticky_shift_tonight | night_vanity_sticky_mirror_routine | Milamiamor (gut supplement), 50d, rising | 10 Real interior at a time of day: Bathroom vanity at night  | nurse |
| W48_02_nana_note_nurse_shoes | grandma_handwritten_letter_kitchen_headline | Florus Relief (migraine roll-on), 154d, proven 60+d | 10 Real interior at a time of day: Soft-focus home kitchen c | nurse |
| W48_03_free_bag_second_pair | hand_lifts_free_gift_bag_red_oval | Dr. Squatch, 10d, wellness growth rank 20 (+73) | 7 color field: warm tan seamless | nurse |
| W48_04_podiatrist_exam_room | clinic_exam_photo_bottom_caption | Carol Bennett (sneakers for senior women (advertorial)), 31d, rising | NEW 19 Clinical room (exam room, PT gym, nurses' station): P | nurse |
| W48_05_hsa_checkout_summary | checkout_order_summary_card | The Modern (compression sleeve), 185d, proven 60+d | 12 Plain studio field: White checkout card with a product ph | nurse |
| W48_06_expanding_brain_holiday_12s | expanding_brain_meme_four_rows | Stepprs (rival + wellness growth rank 2), 10d, +271 places 7d | meme 4 rows: white text cells left + glowing images right | nurse |
| W48_07_toggle_vs_disney_runner | toggle_switch_versus_rows | Sedgeia, 12d, wellness growth rank 33 (+47) | 7 color field: peach | traveler |
| W48_08_four_photos_park_hours | four_photo_grid_center_text_band | Omnilux, 12d, wellness growth rank 35 (+41) | 1 real place: 4 park/trip photos | traveler |
| W48_09_wet_cobblestone_bubble | speech_bubble_quote_boot_in_stream | Wildling Shoes (minimalist boots), 43d, rising | 9 Elements / action: Shallow forest stream with a wet mossy  | traveler |
| W48_10_packed_bag_holiday_flight | packed_bag_two_line_contrast_overhead | Basic Jane (vaginal moisturizer (travel kit)), 10d, rising | NEW 20 Travel gear flatlay (open bag/suitcase): Open weekend | traveler |
| W48_11_day3_sentence_split | sentence_split_above_below_product | Longevityrx (protein for 60+), 31d, rising | 12 Plain studio field: Warm cream gradient field | plus_size |
| W48_12_packing_list_plus_trip | grocery_list_notepad_checked_product | Anabar (protein snacks), 22d, seasonal | NEW 13 Printed paper on a real table: Spiral notepad shoppin | plus_size |
| W48_13_snow_drift_two_pairs | snow_drift_product_vault_serif | TULA (skincare), 9d, seasonal | 4 Seasonal: holiday: Snow drift with falling snow at night,  | plus_size |
| W48_14_oil_painting_first_steps | vintage_oil_painting_condensed_headline | Tiffany Mccomb (barefoot shoes (advertorial)), 62d, proven 60+d | 11 Bold illustrated / hand-drawn frame: Painterly vintage be | active_retiree |
| W48_15_skeptic_thumbs_down | skeptic_thumbs_down_product_held_street | Judy Callihan (hearing aids (advertorial)), 73d, proven 60+d | 1 Real place that carries the mood: Sunny suburban residenti | comfort_only |
| W48_16_bf_big_type_dots | bf_sale_big_type_colorway_dots | Wander+, 10d, wellness growth rank 40 (+33) | 12 plain studio: white | comfort_only |
| W48_17_try_this_if_insoles | try_this_if_hand_hero_starburst_icon_band | Advanced Bionutritionals (hydration supplement), 91d, proven 60+d | 7 Saturated color field + photo/polaroid: Deep navy field wi | retail_warehouse |
| W48_18_gift_handoff_mom | hands_passing_gift_big_percent_block | Rumpl (blankets/outdoor gear), 7d, seasonal | 4 Seasonal: holiday: Paint-splattered studio canvas backdrop | gift_for_her |
| W48_19_scrubs_legs_four_colors | legs_over_colorway_lineup_labels | Thursday Boot Company (boots/sneakers), 159d, proven 60+d | 12 Plain studio field: Chocolate-brown seamless paper | plus_size |
| W48_20_ugc_gift_plaid_box | ugc_gift_hand_caption_plaid_box | MacKenzie-Childs with Brightland (olive oil gifts), 9d, seasonal | 4 Seasonal: holiday: Open tartan plaid gift box with tissue  | gift_for_her |
| W48_21_breakroom_newspaper_bf | newspaper_front_page_headline_on_breakfast_table | Konjoun Barefoot (barefoot shoes/socks), 12d, seasonal | NEW 13 Printed paper on a real table: Folded newspaper + cof | cna_caregiver |
| W48_22_two_shoes_standing_swell | two_objects_standing_contrast_statement | (Atria template: socks) (alpaca socks), Noned, template | 7 Saturated color field + photo/polaroid: Mustard-yellow sea | housekeeping |
| W48_23_string_lights_holiday_rush | string_lights_ribbon_holiday_arrival_headline | Plant Therapy (essential oils), 22d, seasonal | 4 Seasonal: holiday: Orange field with Christmas string ligh | restaurant |
| W48_24_cream_note_dont_sleep | dont_sleep_through_offer_note | Nordic Stretch, 14d, wellness growth rank 39 (+35) | 12 plain studio: warm cream (light rebuild of a dark ad) | retail_warehouse |
| W48_25_question_senior_checklist | question_header_senior_holds_product_checklist | Mendable, 13d, wellness growth rank 37 (+39) | 10 real interior: bright living room | active_retiree |
| W48_26_burlap_free_gifts_walk | burlap_texture_doodle_big_free_headline | ShopRite (grocery), 10d, seasonal | NEW 14 Natural woven texture (burlap, linen, knit): Tan burl | walker_weightloss |
| W48_27_tiktok_kitchen_hug | tiktok_caption_gift_kitchen_ugc | Amanda Stanton (sneakers (UGC creator)), 37d, rising | 10 Real interior at a time of day: White home kitchen with a | gift_for_her |
| W48_28_lawn_sign_bunions | front_lawn_yard_sign_statement | Dr. Richard Calloway (oral health supplement), 84d, proven 60+d | NEW 18 Outdoor signage in a real place: Suburban front lawn  | comfort_only |
| W48_29_knit_stack_room | folded_knit_stack_centered_title_color_dots | We are Amma (nursing covers (apparel)), 78d, proven 60+d | NEW 14 Natural woven texture (burlap, linen, knit): Stack of | comfort_only |
| W48_30_fall_poster_ball_of_foot | autumn_leaf_border_poster_photo_window_price | My Derma Dream (skincare (eye bags)), 29d, seasonal | 3 Seasonal: fall leaves: Rust/terracotta field with real map | traveler |
| W48_31_harvest_basket_cook | harvest_basket_product_offer_pill | Proper Wild (energy gummies), 8d, seasonal | 3 Seasonal: fall leaves: Saturated orange field with a wicke | comfort_only |
| W48_32_bf_display_riser_range | tiered_display_riser_bf_banner | Bella Belts (belts), 14d, seasonal | NEW 16 Boutique display riser / shop shelf: Plum boutique ba | comfort_only |
| W48_33_forearm_sticky_features | hike_fear_falls_arm_notes | Hike Footwear (core competitor), 0d active | flat dark slate/teal | nurse |
| W48_34_hospital_corridor_12s_float | stepprs_12h_shifts_warehouse | Stepprs (core competitor), 424d active | blurred warehouse/aisle photo, light | nurse |
| W48_35_retirement_bf_red | hike_retirement_sore_feet | Hike Footwear (core competitor), 2d active | clean white to light grey gradient | steady_feet |
| W48_36_morning_after_12s_price | stepprs_morning_heel_price_drop | Stepprs (core competitor), 10d active | white with black top/bottom ticker bands | nurse |
| W48_37_podiatrist_reasons_grid | orthofeet_reasons_grid_podiatrist | Orthofeet (Noned), angle-gap ref | competitor layout | stylist |
| W48_38_walkers_turn_back | stepprs_walks_turn_back_early | Stepprs (1d), angle-gap ref | competitor layout | steady_feet |
| W48_39_were_sorry_step_count | stepprs_were_sorry_side_effects | Stepprs (1d), angle-gap ref | competitor layout | traveler |
| W48_40_grass_question_plus_swell | question_quiz_cta_feet_on_grass | Earthing (Clint Ober) (grounding products), 19d, rising | 1 Real place that carries the mood: Sunlit lawn with bare fe | plus_size |

### Own copy that works (SKILL 1b, this run)
Spend now sits on travel/Disney + plus-size videos (KW1 $6,815 2.43, JW1, NH3, NJ1, NL1) and the Emily RN nurse family (B6 3.59, B3, B5 4.68, C1 4.79). Script spine: hours/steps -> why running-shoe foam fails (flattens, narrow toe box vs swelling, wet grip) -> our features -> "not the person on a bench" -> offer + 30 days. Statics: C3 "Could 500,000+ customers ALL be wrong?" (4.00), H3 40% OFF TODAY (2.97), I6 warehouse warning (4.28), O1 product + 40% OFF (3.04). New: HSA/FSA year-end (COM408). Copy written by StefanBrain from these sources (based_on per concept).


## 2026-11-24 (Tuesday iteration run, folder 2026-W48-tue, 20 concepts, 50/50)

Atria: `atria_pull.py all` ALL PULLS OK (pull_status.json, ~11:40 UTC): current 12 (new: R7 COM325 warehouse overstock video $599 / 4.42, P3 COM284 $421 / 3.14), rising 2, top7_spenders **0 at $5k+** (no ad spent $5k in the last 7 days) -> reran `current --days 7 --min-spend-rising 1000 --min-roas 0 --sort-spend`: 12 ads $1k+ (JW1 $4,724 / 1.05, HF7 $4,644 / 1.17, NH3 $4,373 / 1.35, COM55 AR20 $3,551 / 1.40, NJ1 $2,746, KW1 $2,653 / 1.99, HI16 Spanish nurse $2,309, OR3 COM406 travel $2,078, OL2_1 COM408 HSA $1,814 / 1.78, HF2 Aubrey $1,695, NL1 $1,208, H3 static $1,057 / 2.65), new7_winners 2 (P3 COM284 $421 / 3.14, KQ37 plus-size BF static $293 / 2.08), winners 88, seasonal W49 (W48 file from 11-20 used), wellness 170, rivals 231 (69 new), rivals --wide 2,271 (885 new). Atria MCP: 3 `search_library_ads` calls (rising 45d health/apparel/beauty; holiday/seasonal/post-it/UGC since Nov 1; proven 60d+) -> `data/atria_mcp_w48tue.csv`, sheets `sheets/atria_mcp_w48tue_*.jpg`; each MCP call costs 1 workspace credit (plan allowance used up).
Video transcripts: HF2 807_Aubrey (cached) and HI16 COM225 Spanish (cached) appended; OR3 COM406 timed out and R7 COM325 "video not found": neither is iterated. P3 = COM284 (already in the file as KW1).
Verdicts: no Drive sheet edits found for earlier batches (nothing logged).
Offer: brand.json `program.holiday_sale_2026` (user, 2026-11-24): HOLIDAY SALE "60% OFF SITEWIDE" + "Free shipping & returns · 30-day money-back guarantee", $59.95 (was $120), no deadlines. Used on the 6 offer ads; T48_06 uses HSA/FSA.

### Formats found this run (wellness pull ranked by 7-day impression growth, taken in order; sheet `scratchpad` rank grid, refs saved as `reference/benchmarks/rv424_w*.jpg`)
| Rank | Brand, category, days | Growth (places, 7d) | Format | Ours / skip reason |
|---|---|---|---|---|
| 1 | OrthoFlexx insoles, 25d | +436 | "Another insole that went flat in a month?" question + product + red bar | skip: ledger (question_headline_shoe_red_guarantee_bar) |
| 2 | OrthoFlexx, 25d | +273 | Giant stacked "12-HOUR SHIFT" type, product breaks through letters | T48_05 |
| 3/5 | Stepprs, 10d | +271/+191 | Galaxy-brain meme | skip: ledger (expanding_brain_meme_four_rows) |
| 4 | Vsock, 10d | +206 | "5 FREE" giant number + boxed bundle | skip: needs a buy-N-get-free offer we don't run |
| 6 | FEM+, 25d | +172 | "TODAY IS IT. Tomorrow the $0 bottle is gone." | skip: needs a deadline fact (no end date confirmed) |
| 7 | Hike, 10d | +166 | "FINAL HOURS 50% OFF ends in 24 hours" | skip: deadline + ledger (giant_percent_numerals_shoe_float) |
| 8 | Lifepro, 10d | +148 | "3 MILLION CUSTOMERS ALREADY HAVE ONE" band + gold offer band | T48_07 (rebuilt light, 500,000+) |
| 9 | Everstride, 10d | +140 | Writing on leg | skip: ledger (writing_on_skin) |
| 10 | FEM+, 26d | +118 | Italic headline + product trio row | T48_14 |
| 11/12/16 | Lymphoria, Dr. Matthew Walker | +112/+111/+99 | no-text product in nature / lo-fi table / clinic photo | skip: ledger (no_text_real_photo, clinic_exam_photo_bottom_caption) |
| 13 | Everstride, 14d | +111 | Halloween moon compression | skip: Halloween seasonal is over |
| 14 | Lifepro, 10d | +108 | same as rank 8 | (used at 8) |
| 15 | Peak Footwear, 18d | +105 | Shoe in snow + 4 feature tabs | skip: ledger (four_tab_header_shoe_scene) |
| 17 | Lymphoria, 19d | +98 | "Goodbye beer belly" week grid | skip: men, weight-loss claim |
| 18 | Vsock, 12d | +94 | Product on car seat, snowy road, two-tone rhythm headline + pill | T48_10 |
| 19 | CloudSole, 12d | +93 | Serif spouse quote with one underlined word, product on sky | T48_03 |
| 20 | Cellumove, 29d | +86 | Framed product card + handwritten arrows + angled tag | T48_13 |
| 21/25 | Inno Supps | +84/+70 | gorilla hand / ingredient ring | skip: men's meme; ledger (material_circle_grid) |
| 22 | Hinge Health | +78 | Not your typical | skip: ledger |
| 23 | NativePath | +73 | Swollen feet before/after | skip: relief claim |
| 24 | Dr. Squatch | +73 | This bag is free | skip: ledger |
| 26 | Sorviq, 43d | +67 | Ornate vintage label offer over seasonal props | T48_08 (our offer, holiday props) |
| 27 | The Nerve Brand, 19d | +67 | "goodbye X" small line + giant serif "hello Y" | T48_12 |
| 28-38 | Sarah Johnson, Lymphoria, Sorviq, Nerve newspaper, Nordic Stretch, Vibit letter, Nurse Finds (our shoe), Nuflos, mirror selfie, Recovery Labs, Cellumove | | | skip: ledger (no_text_real_photo, newspaper, saying_goodbye, honest_long_letter, hour stack, repeated outline word, mirror_selfie), claims (hemorrhoids, veins), our own product reseller |
| 39 | Breescape, 10d | +47 | Minimal italic serif + product + HSA/FSA chip + pill button | T48_06 |
| 40-41 | The Modern, Nuflos | | | skip: ledger / weight-loss claim |
| 42 | Holistic Goddess, 11d | +42 | iOS AirDrop popup over sky | T48_11 |

Atria MCP (rising / seasonal / proven, layout refs `rv424_*`): Caldera + Lab number contrast (20d rising) -> T48_01; Lilly Pulitzer fair-isle friends (8d seasonal) -> T48_02; Enhanced Labs comment over selfie (11d rising) -> T48_04; PupBox "Dear Human" wishlist strike price (10d) -> T48_09; Wholesome Story Notes card + calendar doodle (38d rising) -> T48_15; Flawless After 40 candid drama photo (27d rising) -> T48_16; Din Tai Fung ornament on tree (6d rising) -> T48_17; Nine West staggered words (11d) -> T48_18; Braxley "Sweatpants for your wrist" analogy (12d rising) -> T48_19; The Glow comparison test card (10d rising) -> T48_20.

### Own copy that works (SKILL 1b, this run)
Spend this week sits on videos (JW1 Disney test, HF7, NH3 plus-size park day, COM55 doctor, NJ1 Europe, KW1 "we asked 500 plus-sized women", HF2 Aubrey nurse), statics H3 "Flash sale: best 12-hour shift shoes 40% off" (2.65-2.82), C3 "Could 500,000+ customers all be wrong?" (3.73), I6 warehouse warning (4.13), C1 Emily RN (4.69), I19 "$59 per pair", KQ37 "Made for plus-size feet. Now 60% off." (new). Script spine unchanged (hours/steps -> running-shoe foam collapses mid-shift / under more weight -> arch that holds, wide toe box, grip -> don't be the one on the bench -> offer + 30 days). New this week: HF2 Aubrey's "graveyard closet" ($180 Hokas, $200 Dansko, $150 Brooks dead in 2 months) and "foam arch support collapses halfway through your shift" — the hero mechanism (CREATIVE_LEARNINGS §D) in a customer's mouth.
Creative learnings applied (CREATIVE_LEARNINGS.md, 2026-11-23): every concept names its angle, the hero-mechanism link and the core emotion in `angle`; one dominant pain per ad; iterations keep the source's emotion and change the situation; one drama format (T48_16) for women 45+.


## 2026-11-27 (Friday net-new run, folder 2026-W49-fri, 40 concepts, 50/50)

Atria: `atria_pull.py all` ALL PULLS OK (pull_status.json ~11:10 UTC): current 14 (new: HF5 COM51 teacher test video $496 / 1.96 -> teacher re-enabled for 1 slot per paused_personas rule), rising 3, top7_spenders 1 at $5k+ (COM55 AR20 senior doctor $5,660 / 1.12), new7_winners 4 (P3 COM284 $618 / 3.10, P6 COM336 $293 / 5.30, P4 COM55 $269 / 2.32, P2 COM320 $218 / 2.36; all retargeting copies of known creatives), winners 88, seasonal W49 15 (last year: Kyro_293 podiatrist videos, "10 Reasons Healthcare Workers" statics, 203 UGC), wellness 120, rivals 248 (105 new), rivals --wide 2,315 (670 new). Atria MCP: 7 library/template calls (subagent) + 3 for the HF5 transcript = ~10 workspace credits (plan allowance used up).
Video transcripts: HF5 COM51 teacher transcribed via Atria MCP (appended). OpenAI transcription credits are exhausted (transcribe_ads.py failed); the other video winners are copies of creatives already in the file.
Notion (winning_briefs.md 2026-11-27): no new winners; 31 new briefs COM440-470 (StefanBrain-written ones now in the tracker); offer calendar: Cyber Monday 60% 11-30/12-1, Christmas Sale 12-6..31, Year-End Clearance 12-26..31; gift terms = spend $75 travel bag / $100 socks (conflicts with brand.json "gifts on all orders": not printed, flagged).
Verdicts: W48-fri / W48-tue Drive sheets have no edits since creation; nothing to log.
Offer: HOLIDAY SALE 60% OFF SITEWIDE + "Free shipping & returns · 30-day money-back guarantee" on 11 ads, HSA/FSA on 1 (W49_17), price-only on 1 (W49_12). No deadlines, no gifts, no "last sale".

### Formats found this run
Wellness growth list (taken in rank order; grids `scratchpad`, refs `reference/benchmarks/rv1127_w_*.jpg`): 1 OrthoFlexx question + red bar (skip: ledger question_headline_shoe_red_guarantee_bar); 2 Stepprs galaxy brain (skip: ledger); 3 Everstride 5 signs + mannequin (skip: ledger symptom_checklist_mannequin); 4 Hike 50% ends 24h (skip: deadline + ledger); **5 Stepprs dry-erase board over feet -> W49_01**; 6 Everstride box (skip: ledger open_cardboard_box); 7 Sorviq price drop (skip: ledger hand_held_price_drop); **8 Vsock "Let's talk numbers" -> W49_02**; 9 Peak snow + 4 tabs (skip: ledger); 10 Vsock car seat (skip: ledger); 11 Sorviq price tag (skip: ledger clearance_hanging_tags); **12 Nerve Brand cartoon two women -> W49_03**; 13 Dr. Squatch (skip: ledger); 14 Vibit letter (skip: ledger); 15 Cellumove (skip: ledger); **16 Whole-Leaf cost ladder -> W49_04**; 17 AirDrop (skip: ledger); 18 Breescape (skip: ledger); **19 Foamr question + split foot -> W49_05**; 20 Nordic Stretch sold out 5x (skip: scarcity fact); 21/24 FitVille wide-fit (skip: extra-wide promise); **22 Sameo caps quote over portrait -> W49_06**; 23 Vibit sciatica targets (skip: medical claims); 25 EMSense neuropathy 15 min (skip: claim); 26 Dr. Stine (skip: no fit); 27 Whole-Leaf osteo (skip: claim); **28 Musabela details + slanted 50% -> W49_07**; 29 Lifepro (skip: ledger); **30 KURU serif on sheepskin -> W49_08**; **32 Bedsure holiday panel -> W49_09**; 33 Inno ring (skip: ledger); **34 True Nutra "It's not your age" callouts -> W49_10**; 35 Brida signs (skip: ledger); **36 Fulton x-ray split -> W49_11**; **37 Musabela serif senior + price -> W49_12**; 38 belly (skip: weight claim); **39 Grounding review cards -> W49_13**; 40-42 (skip: claims / ledger / off-niche); **43 Foamr white card on orange -> W49_14**; 44-47 (skip: dark / off-niche / ledger); **48 Healo testimony bubbles -> W49_15**.
Atria MCP (subagent, 30 refs `rv1127_*`, sheets `sheets/atria_mcp_w49fri_*.jpg`, 13 seasonal): used trading card in hand (W49_16), Papabear cream poster 369d (W49_17), sticky-note-covered object 86d (W49_18), The Cloudies gradient doodle arrows 607d (W49_19), giant word behind subject (W49_20), Aura ornament giant percent (W49_33), Abercrombie holiday card (W49_34), Tushbaby snowy street (W49_35), Balega snowflake legs (W49_36), red panel + shelves (W49_37), iOS album over camera roll (W49_38), Marriott italic kicker (W49_39), Blurb cream header + ribbon gift (W49_40).
Rivals (core_competitors.md 2026-11-27): 9 answers (W49_21-29). Angle gaps (angle_gaps.md 2026-11-27): knee/back W49_30, podiatrist W49_31, winter/wet W49_32.

| Concept | Group | Format | Source | Persona | Colorway | Funnel |
|---|---|---|---|---|---|---|
| W49_01_dryerase_break_room | iteration | dry_erase_board_handwritten_over_feet | Stepprs (insoles), 10d, wellness growth rank 5 (+162) | nurse | black_purple | tof |
| W49_02_numbers_rows_plus | iteration | lets_talk_numbers_serif_ruled_stat_rows | Vsock (compression socks), 10d, wellness growth rank 8 (+121) | plus_size | navy_blue | tof |
| W49_03_cartoon_grannies_park | iteration | two_women_cartoon_drag_vs_stride_split_captions | The Nerve Brand (neuropathy cream), 21d, wellness growth rank 12 (+77) | plus_size | black_white | tof |
| W49_04_cost_ladder_closet | iteration | cost_escalation_ladder_failed_fixes | Whole-Leaf (joint oil), 10d, wellness growth rank 16 (+54) | nurse | all_black | offer |
| W49_05_morning_split_concrete | iteration | question_header_split_foot_macro_three_icons | Foamr (massage insoles, NL), 10d, wellness growth rank 19 (+44) | retail_warehouse | light_grey | tof |
| W49_06_caps_quote_parking_lot | iteration | big_caps_quote_top_portrait_outdoor | Sameo (posture shirt, FR), 11d, wellness growth rank 22 (+39) | nurse | black_white | tof |
| W49_07_details_icons_slanted_trip | iteration | details_headline_icon_column_slanted_percent_block | Musabela (orthopedic shoes), 11d, wellness growth rank 28 (+30) | traveler | navy_blue | offer |
| W49_08_sheepskin_market_serif | iteration | serif_title_product_on_sheepskin_outdoor | KURU Footwear (comfort shoes), 37d, wellness growth rank 30 (+28) | traveler | red_burgundy | tof |
| W49_09_holiday_panel_park_line | iteration | lifestyle_photo_inset_product_panel_italic_sale | Bedsure (pillows), 10d, wellness growth rank 32 (+26) | plus_size | black_purple | offer |
| W49_10_not_age_its_foam | iteration | its_not_your_age_anatomy_side_callouts | True Nutra Plus (lymph supplement), 28d, wellness growth rank 34 (+26) | active_retiree | light_grey | tof |
| W49_11_xray_split_tile | iteration | xray_vs_photo_split_floor_headline | Walk Fulton (comfort slides), 38d, wellness growth rank 36 (+22) | nurse | navy_blue | tof |
| W49_12_senior_floor_serif_price | iteration | serif_headline_left_senior_sits_price | Musabela (orthopedic shoes), 13d, wellness growth rank 37 (+22) | steady_feet | grey_pink | offer |
| W49_13_review_cards_sage | iteration | stacked_review_cards_hearts_sage | Premium Grounding (sheets), 32d, wellness growth rank 39 (+20) | plus_size | black_purple | tof |
| W49_14_orange_card_double | iteration | white_card_on_color_field_offer_button_product_below | Foamr (massage insoles, NL), 10d, wellness growth rank 43 (+19) | cna_caregiver | black_purple | offer |
| W49_15_testimony_bubbles_trip | iteration | testimony_time_quote_bubbles_around_product | Healo (castor oil), 10d, wellness growth rank 48 | traveler | black_mint | tof |
| W49_16_teacher_stat_card | iteration | shoe_stat_trading_card_in_hand | Atria template (personalized gifts), seasonal template | teacher | navy_blue | tof |
| W49_17_hsa_cream_poster_stamp | iteration | cream_poster_two_color_headline_stamp_chips | Papabear Naturals (skincare), 369d, proven | nurse | black_white | offer |
| W49_18_sticky_note_locker | iteration | object_covered_in_sticky_notes_photo | Ryan Westbrook (gadget), 86d, proven | nurse | all_black | tof |
| W49_19_gradient_arrow_callouts | iteration | gradient_field_four_corner_doodle_callouts | The Cloudies US (footwear), 607d, proven | comfort_only | black_mint | tof |
| W49_20_giant_word_behind_her | iteration | giant_word_layered_behind_subject_interior | Atria template (dining), seasonal template | active_retiree | grey_pink | tof |
| W49_21_worried_mom_winter | net_new | winter_scene_gift_question_callouts | HIKE Footwear (core competitor), 6d active | gift_for_her | grey_pink | tof |
| W49_22_feet_not_problem_plus | net_new | four_colorway_pairs_row_headline_check_chips_bar | HIKE Footwear (core competitor), 4d active | plus_size | navy_blue | offer |
| W49_23_charge_yourself_nurse | net_new | daily_habit_analogy_question_shoe_on_moss | HIKE Footwear (core competitor), 0d active | nurse | black_purple | tof |
| W49_24_billboard_city_sale | net_new | billboard_over_city_offer_shoes | HIKE Footwear (core competitor), 0d active | traveler | red_burgundy | offer |
| W49_25_ornament_globe_wishes | net_new | product_in_glass_ornament_script_words | HIKE Footwear (core competitor), 0d active | gift_for_her | purple | tof |
| W49_26_cart_not_your_walker | net_new | never_supposed_to_be_your_x_headline_shoe_pills | HIKE Footwear (core competitor), 1d active | active_retiree | purple | tof |
| W49_27_messenger_walk_group | net_new | messenger_group_chat_walking_club | HIKE Footwear (core competitor), 3d active | walker_weightloss | black_mint | tof |
| W49_28_comic_without_with_shift | net_new | comic_split_without_with_two_panels | Stepprs (core competitor), 36d | nurse | black_white | tof |
| W49_29_bad_news_full_price | net_new | bad_news_giant_type_offer_bar_light | Stepprs (core competitor), 3d | restaurant | all_black | offer |
| W49_30_knee_left_column_nurse | net_new | left_product_column_right_headline_checks | Stryde (knee strap), 83d, angle-gap ref | nurse | navy_blue | tof |
| W49_31_podiatrist_said_shoes | net_new | lifestyle_ledge_shoe_bottom_caps_statement | OrthoFit Store, 108d, angle-gap ref | housekeeping | black_purple | tof |
| W49_32_winter_porch_aide | net_new | winter_condensed_headline_product_on_ice_light | OrthoFit Store (winter boot), 1d, angle-gap ref | cna_caregiver | black_white | tof |
| W49_33_ornament_giant_percent | net_new | ornament_corners_giant_percent_pill | Aura (identity protection), 2d, seasonal rising | comfort_only | red_burgundy | offer |
| W49_34_holiday_card_italic_salon | net_new | holiday_card_inset_italic_serif_offer | Abercrombie & Fitch (apparel), 4d, seasonal | stylist | black_mint | offer |
| W49_35_snowy_street_lights_walk | net_new | snowy_street_walk_italic_side_kicker | Tushbaby (baby carriers), 24d, seasonal | plus_size | all_black | tof |
| W49_36_snowflake_legs_offer_nurse | net_new | snowflake_field_diagonal_legs_offer_right | Balega International (socks), 4d, seasonal rising | nurse | all_black | offer |
| W49_37_red_panel_shelf_bunion | net_new | vertical_red_panel_shelves_photo_right | Atria template (food), template | nurse | black_white | tof |
| W49_38_camera_roll_trip_album | net_new | camera_roll_grid_ios_new_album_dialog | The Original MakeUp Eraser (beauty), 23d, seasonal | traveler | navy_blue | tof |
| W49_39_friends_trip_kicker | net_new | italic_kicker_condensed_caps_friends_trip_photo | Marriott (travel), template | traveler | red_burgundy | tof |
| W49_40_cream_header_gift_ribbon | net_new | cream_header_band_ribbon_gift_on_deep_blue | Blurb Books (gifts), 8d, seasonal rising | gift_for_her | grey_pink | offer |

### Own copy that works (SKILL 1b, this run)
Spend now: COM55 AR20 senior doctor scores ($5.7k 7d), KW1 COM284 plus-size "we asked 500" ($8.5k 30d, 2.09), B6 Emily RN (3.37), H3 "40% OFF TODAY + FREE Shipping!" static (2.62), C3 "Could 500,000+ customers ALL be wrong?" (3.63), B3 Kyro_293 "Podiatrist Recommended" (3.23), C1 "Trusted by nurses" (5.19), B5 1960s nurses (5.71), P6 COM336 Europe (5.30 7d), HF5 teacher test (1.96). Script spine: hours/steps -> soft foam compresses through the day (HF5: memory foam "compresses throughout the day and never bounces back"; HF2 Aubrey "foam arch support collapses halfway through your shift") -> arch that holds + rocker + stretch knit -> peer proof -> offer + 30 days. Creative learnings applied: every concept's `angle` names the angle, the hero-mechanism link and the core emotion; one dominant pain per ad; iterations keep the source's emotion and change the situation; cartoon/drama-style story formats W49_03, W49_28.


## 2026-12-01 (Tuesday iteration run, folder 2026-W49-tue, 20 concepts, 50/50)

Atria: `atria_pull.py all` ALL PULLS OK (pull_status.json ~11:10 UTC): current 16 (new since 11-27: COM320_HO1 avatar Disney "we tested 7" $859 / 2.53, RTGv1_P4 COM55 AR20 copy $419 / 3.13), rising 5, top7_spenders 1 at $5k+ (COM55 AR20 senior doctor ratings $5,308 / 1.07), new7_winners 1 (COM320_HO1 avatar $859 / 2.53, same creative as JW1), winners 88, seasonal W49 15 (last year: Kyro_293 podiatrist videos $178.9k / $139.9k, "10 Reasons Healthcare Workers" statics $80.9k), wellness 155 (122 new since 11-27), rivals 254 (103 new), rivals --wide 2,291 (564 new). Atria MCP: 8 library + 3 template searches (subagent) = 11 workspace credits (plan allowance used up; each call past it costs 1 credit).
Video transcripts: nothing new to transcribe (all video winners are creatives already in research/data/video_transcripts.md; note appended).
Notion (winning_briefs.md 2026-12-01): no new winners (COM49 still the only tagged Winner); 10 new rows COM471-478, seven tagged Offer = Christmas Sale; all five briefs read use "60% off sitewide + free shipping, holiday sale, 30-day money-back guarantee, HSA/FSA eligible" (three add "through December 31st", not confirmed elsewhere, so no end date on ads). Email calendar: 12-05/06 Christmas Sale starts (terms blank in Notion), 12-26..31 Year-End Clearance.
Verdicts: W48-tue and W49-fri Drive sheets have no edits (Verdict/Notes columns empty, modified time = created time); nothing to log.
Offer: HOLIDAY SALE 60% OFF SITEWIDE + "Free shipping & returns · 30-day money-back guarantee" on 6 ads, HSA/FSA on 1 (T49_16). No deadlines, no gifts, no "last sale", no Black Friday / Cyber Monday wording.

### Formats found this run
Wellness growth list (taken in rank order; grids in the run scratchpad, refs `reference/benchmarks/rv1201_w_*.jpg`): **1-2 VIVAIA numbered colorway column with handwritten names (+381 / +319) -> T49_06** (their tiered pair discount is not our offer; layout only); 3 Nuubu (skip: Portuguese, sciatica claim); 4 Everstride open box (skip: ledger open_cardboard_box_bf_sign_sticky_note); **5 Vsock "Don't get your mum another candle" -> T49_17**; 6 Hyperice athlete (skip: men's sports device, no borrowable layout); 7 Vsock search dropdown (skip: ledger google_search_bar); **8 Cuurt audience question + two-photo split + icon trio -> T49_05**; 9 Hike 50% ends in 24 hours (skip: deadline + ledger); 10 Stepprs whiteboard (skip: ledger dry_erase_board_handwritten_over_feet); 11/13 Sorviq price drop / spider veins (skip: ledger hand_held_price_drop, vein claim); 12 ReabTec round stickers (skip: ledger round_offer_stickers_on_product_flatlay); **14 Feetures pastel field, legs up, one callout -> T49_18**; 15 Everstride writing on leg (skip: ledger writing_on_skin); **16 OrthoFlexx question + photo card + seal -> T49_07**; 17 Peak snow + 4 tabs (skip: ledger); 18 NeuroMD review card on body (skip: ledger review_card_over_street_photo); 19 Senzio mechanism line on photo (skip: ledger mechanism_statement_body_photo; swelling claim); **20 Onecompress color header + giant caps + twist line -> T49_04**; 21 "Your hip isn't in here" pill box (skip: ledger enemy_product_photo_question); 22 Feel breaking news (skip: ledger); 23 Purvival box (skip: ledger); 24 Stepprs warning (skip: our own warehouse warning format); 25 Therabody (skip: ledger elegant_lifestyle_two_line); 26 Nerve cardboard sign (skip: ledger cardboard_sign_phone_photo); 27 NeuroMD root cause (skip: results-in-weeks claim); 28 Bold Fit (skip: dark); 29 Cellumove (skip: ledger); 30 Foamr (skip: German, ledger); 31 Whole-Leaf (skip: ledger cost ladder); **32 Bumpy Cuddles four-photo story with label tags -> T49_01**; 33-45 (skip: ledger statement-on-photo, five_items_vs_one, dont_buy reverse, HSA chip, letter, struck phrases, finger press, not-your-typical, sensitive content; claims: arteries, sciatica; dark: Camel City); 46 Curapod percent bars (skip: needs on-image usage statistics we have not confirmed); 47-48 (skip: ledger mirror selfie, review cards).
Atria MCP (subagent, 27 refs `rv1201_*`, sheets `sheets/atria_mcp_w49tue_1..3.jpg`, 8 seasonal): used taped snapshots (T49_02), ring of rivals with price notes 8d (T49_03), Sproutly chalkboard diagram 181d (T49_08), red-circle story scene (T49_09), Patara hand-carried pair 16d (T49_10), Juicy Couture gift tag 20d rising (T49_19), Grönanda entryway chalkboard 12d (T49_20). Not used: AI-assistant answer and book-highlight formats (they present an invented third-party recommendation), sold-out bar (scarcity fact), meme two-column (men's tone), cost-per-day split (needs a confirmed per-day number).
Rivals (core_competitors.md 2026-12-01): 4 answers (T49_11-14). Angle gaps (angle_gaps.md 2026-12-01): guarantee as headline T49_14, bunions / toe box T49_15, podiatrist + HSA/FSA T49_16, cooking at home T49_11.

| Concept | Group | Format | Source | Persona | Colorway | Funnel |
|---|---|---|---|---|---|---|
| T49_01_four_panel_park_day_plus | iteration | four_panel_photo_story_small_label_tags | Bumpy Cuddles (bedding), 40d, wellness growth rank 32 (+51) | plus_size | black_purple | tof |
| T49_02_taped_snapshots_cruise_port | iteration | taped_snapshot_pair_tape_labels_dash_captions_button | Atria template (Hims, men's health), template, proven reference set | plus_size | navy_blue | tof |
| T49_03_ring_price_notes_senior | iteration | overhead_ring_of_rivals_price_sticky_notes_hero_center | Dr. Sarah Clarke (copper bottle), 8d, Atria MCP UGC/post-it search | active_retiree | red_burgundy | tof |
| T49_04_color_block_header_er_nurse | iteration | color_block_header_giant_caps_small_twist_line_photo_button | Onecompress (knee sleeve), 13d, wellness growth rank 20 (+96) | nurse | all_black | tof |
| T49_05_audience_split_icons_nurse_offer | iteration | audience_question_headline_two_photo_split_icon_trio_pill | Cuurt (pickleball shoes), 18d, wellness growth rank 8 (+172) | nurse | black_white | offer |
| T49_06_numbered_colorway_column_sale | iteration | numbered_circles_handwritten_color_names_curved_arrows_product_column | VIVAIA (women's flats), 10-12d, wellness growth rank 1 and 2 (+381 / +319) | comfort_only | black_mint | offer |
| T49_07_question_photo_card_seal_cna | iteration | question_headline_top_photo_card_round_seal_caption_strip | OrthoFlexx (insoles), 32d, wellness growth rank 16 (+128) | cna_caregiver | all_black | tof |
| T49_08_chalkboard_heel_sketch_pf | iteration | chalkboard_anatomy_sketch_dash_list_arrow_cta | Sproutly (reflux supplement), 181d, proven (Atria MCP 60d+) | retail_warehouse | light_grey | tof |
| T49_09_red_circle_hotel_note_trip | iteration | candid_story_scene_red_marker_circle_note_on_object | Southern Ready Families (prep product), 1d, Atria MCP UGC/post-it search (new) | traveler | black_mint | tof |
| T49_10_hand_carried_pair_market_sale | iteration | hand_carried_pair_giant_serif_top_condensed_offer_bottom | Patara Shoes (leather slip-ons), 16d, Atria MCP seasonal search | traveler | red_burgundy | offer |
| T49_11_finish_cooking_question_kitchen | net_new | moment_question_headline_product_check_grid_kitchen_scene | HIKE Footwear (core competitor), 0d active, new since 11-27 | active_retiree | navy_blue | tof |
| T49_12_notebook_them_vs_us_nurse | net_new | handwritten_notebook_page_them_vs_us_red_circled_labels | Stepprs (core competitor), 0d active, 4 variants live, new since 11-27 | nurse | black_purple | tof |
| T49_13_word_doc_break_room_flyer | net_new | word_processor_window_wordart_flyer_tilted_product_speech_bubble | HIKE Footwear (core competitor), 7d active, new since 11-27 | nurse | navy_blue | offer |
| T49_14_thirty_day_shift_timeline_server | net_new | day_by_day_guarantee_timeline_rows_product_right_footer_band | HIKE Footwear (core competitor), 1d active, new since 11-27 | restaurant | all_black | tof |
| T49_15_new_shape_not_size_trip | net_new | myth_vs_fix_two_stacked_diagram_cards_topdown_shoe_right | OrthoFit Store (angle rival), 112d active, angle-gap ref | traveler | black_white | tof |
| T49_16_notification_podiatrist_fsa_nurse | net_new | single_ios_message_banner_question_over_crossed_legs_studio | WearStand (angle rival), 0d active, new since 11-27, angle-gap ref | nurse | black_purple | offer |
| T49_17_not_another_candle_gift_mom | net_new | rejected_generic_gift_object_ribbon_headline_product_front_caption_pill | Vsock (compression socks), 12d, wellness growth rank 5 (+215) | gift_for_her | grey_pink | tof |
| T49_18_pastel_legs_up_comfort | net_new | pastel_field_two_word_gradient_headline_legs_in_air_single_callout | Feetures (running socks), 10d, wellness growth rank 14 (+144) | comfort_only | purple | tof |
| T49_19_to_me_gift_tag_nurse_sale | net_new | kraft_gift_tag_message_ribboned_product_pastel_boxes | Juicy Couture (handbags), 20d, rising (Atria MCP rising, Apparel) | nurse | black_purple | offer |
| T49_20_entryway_bench_chalkboard_plus | net_new | entryway_bench_colorway_lineup_tabletop_chalkboard_checks | Grönanda (barefoot winter boots), 12d, seasonal (Atria MCP seasonal search) | plus_size | all_black | offer |

### Own copy that works (SKILL 1b, this run)
Spend now: KW1 COM284 plus-size "we asked 500" ($10.6k 30d, 1.88; retargeting copy 3.74), COM55 AR20 senior doctor ratings ($5.3k 7d, the only $5k+ spender), B6 203 nurse UGC ($4.3k, 3.52), statics H3 "40% OFF TODAY + FREE Shipping!" ($3.8k, 3.40) and C3 "Could 500,000+ customers ALL be wrong?" ($2.3k, 3.40), B3 Kyro_293 "Podiatrist Recommended" (3.20), I6 warehouse warning (3.98), COM320 avatar Disney "we tested 7" (2.53, new), P6 COM336 Europe cobblestones (3.24), C1 Emily RN (4.59), B5 1960s nurses (5.27). Patterns that repeat: (1) a number of hours or shifts in the hook ("by hour eight", "3 12s in a row", "hour 4 on cobblestones"); (2) the named failed fix with its price ($300 orthotics, $180 Hokas); (3) peer proof (500,000+, "three other nurses on my floor"); (4) the mechanism in a customer's mouth ("memory foam goes flat under your weight", "the arch compresses under your weight"); (5) offer statics that are only offer + features still convert warm traffic at 3+ ROAS. New in Notion briefs (not yet proven): thumb-press arch test, "hundred-and-ten-pound joggers", 3 checks before a 12.
Creative learnings applied (CREATIVE_LEARNINGS.md): each concept's `angle` names the angle, the hero-mechanism link and the core emotion; one dominant pain per ad; iterations keep the source's emotion and change the situation (KW1 -> four-photo park day and cruise-port snapshots; COM55 -> ring of priced sneakers; COM320 -> the note on the shoes the night before); story formats for women 45+: T49_01 (four-panel), T49_02 (snapshots), T49_09 (drama scene).
