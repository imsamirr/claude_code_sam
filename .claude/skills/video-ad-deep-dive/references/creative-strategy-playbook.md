# Creative strategy playbook

This is how to think about the account, not just describe it. Use it in every deep dive (the strategy
sections of the report), in `dr-concepts` (new concepts), and in the weekly plan.

Sources, studied 2026-12-06:
- **Denis Kim**: IM8 creative lead, $10M in 5 months, ran $400K–1M/day accounts. On Andromeda, diversity,
  opportunity mapping, incrementality, ascension rate and horizontal scaling.
- **Johnny Kam**: took an account from $5.5K to $49.5K/day in about 90 days. On the awareness matrix with
  spend ceilings, iteration levers at the plateau, and entering new markets.
- **Idan Frenkel**: a 2h51m live build of a winning AI-animation ad. On the research doc, choosing a
  format gap, the goal-gradient script, the checklist pass and the 3-hooks × 1-body brief.

Links (re-confirmed 2026-12-13): Matthew Volkwyn interviews "IM8's Lead Strategist Scaled to $10M In Ad Spend"
(youtube.com/watch?v=ief1qT7Noyw) and "Ex-Resilia Strategist Reveals How To Scale Ad Spend In 2027"
(youtube.com/watch?v=M3qTXb813MI); X posts by @_deniskim (2131145084569563589), @johnnykam20
(2131828291971764541) and @Idan_Frenkel8 (2129284048635998702).

Their dollar figures describe their accounts. Use them as shapes, not targets for ours.

---

## 1. How Meta now decides who sees what (Andromeda)

Delivery is a funnel:
1. eligible ad pool
2. **retrieval**: a shortlist of ads for this user
3. downstream ranking
4. auction
5. impression

Retrieval models each user on many dimensions, so **the creative is the targeting**. An ad only
reaches the people it is relevant to.

- 100 ads making the **same argument in the same format** count as one ad to retrieval. They fight
  over the same users, CPMs rise and reach stalls. This is low diversity.
- The job is to maximise the number of viable **user × ad** pairings. Each new pairing is a new
  pocket of customers.
- **Two kinds of diversity.** Track and report both.
  - **Market diversity** expands *who* you can address: angle, sub-angle/mechanism, ICP (persona,
    body, condition, occasion, language).
  - **Executional diversity** expands *how deeply* you get into each pocket: script structure,
    visual style, creator/face, narrator, voice, language.
- Red flag: one format above ~70% of spend. Diversify before it fatigues, not after.

**ComfortWear read.** The account's spend leans on one executional cell: the expert teardown over
occasion footage (COM320_HO1 style). The "500 plus-sized women" survey (COM284_HO1) is the main
second structure. Every deep dive asks: what share of spend sits in the top format, top angle and
top ICP?

Baseline from the Bet Board, 90-day prospecting:

| Dimension | Spend share (NC CPA) |
|---|---|
| **Angle** | Travel & walking days 51% ($79) · Work shifts 36% ($81). Together **87%**, so market diversity is the thin one. |
| Format | B-roll + VO 39% ($83) · AI avatar presenter 34% ($73) · UGC 16% ($88) · AI skit/drama 2% ($107). YTD B-roll + VO was 59%. |
| Structure | Comparison test 37% ($81) · Ranking/scorecard 17% ($72) · Expert 10% · Testimonial 9% |
| ICP | Travelers 33% · Nurses 25% · Plus-size women 16% ($74) · Seniors 60+ 7% |

New angles and ICPs outside travel and work shifts are the biggest diversity gap. The 60+
balance/mobility angle is the cheapest source of new customers we already have.

## 2. The awareness matrix and its spend ceilings (Johnny Kam)

| Stage | The viewer already knows… | Ease | Spend headroom | ComfortWear example |
|---|---|---|---|---|
| **Product / mechanism aware** | ComfortWear or "built-in arch" | easiest | lowest (his: ~first $5K/day) | offer/restock ads, retargeting statics, "the shoe 3,000 nurses switched to" |
| **Alternative aware** | the other options (Skechers, Hoka, Brooks, insoles, Crocs) | easy | ~$10K/day | podiatrist teardown/ranking of 7 shoes with prices (COM320_HO1), "insoles vs built-in arch" |
| **Cause aware** | why it hurts (foam flattens, no arch) | medium | $10–20K/day | "Hour-4 Foam Collapse" explainer: squeeze test, foam vs arch cutaway |
| **Symptom aware** | "my feet are killing me by hour 4" | harder | above that | "We asked 500 plus-sized women where it hurts" (COM284_HO1), nurse end-of-shift ache |
| **Unaware** | nothing; it's a story | hardest | $30K → $500K+/day | drama/skit, song ad, "my husband stopped coming on walks", story-led publisher ads |

Rules:
- **Small accounts harvest; giants educate.** Don't fight category giants with unaware drama or song
  ads first. Their ads build the demand. Harvest it with ranking ads ("A podiatrist ranked the 7 best
  shoes for standing all day"), timeline ads and product-aware ads, then climb the matrix.
- **Climb one rung at a time.** Each winner gets a version one stage *less* aware, which means more
  story and less product.
- **Why our drama failed.** It launched at the unaware stage *without a hand-off down the matrix*.
  An unaware opening must pivot to cause (Foam Collapse) and then to the alternatives (teardown)
  inside the ad. The publisher-page story videos the user saves do exactly this: a drama cold open,
  then the mechanism.
- Every analysed ad gets an **awareness tag**. The report shows spend and ROAS by stage. If 80%+ of
  spend sits in product- and alternative-aware ads, the account is near its ceiling, and the next
  bets must climb.

## 3. Incrementality and the funnel (Denis Kim, calibrated to ComfortWear)

Spend efficiency alone misleads. An ad with great ROAS that only reaches warm people is capped, and
it starves the top of the funnel. **When TOF dies, the account dies.** Prioritise ads that bring
*new* customers, even at 10–20% below target ROAS.

### Where the numbers live

The Triple Whale pixel is linked inside Atria for the WearOrtho account. Pull these per ad with
`analytics_ad_list` (`metrics=...`, max 20 ids) or per creative with
`analytics_ad_account_breakdown_get` (`group_by` a creative or ad grouping). Use the same windows as
the rest of the report.

| Metric id | Name | Use |
|---|---|---|
| `tw_ncpa` | NCPA (new-customer CPA) | **Primary incrementality metric** in prospecting |
| `tw_new_customer_roas` | NC ROAS | new-customer revenue ÷ spend |
| `tw_new_customer_orders` | NC orders | volume; the base for NC CPA by group |
| `tw_new_customers_percent` | **NC %** | new-customer purchases ÷ all pixel purchases |
| `tw_pixel_new_visitor_percent` | New Visitor % | new visitors ÷ unique visitors |
| `tw_pixel_cost_per_new_visitor` | Cost / New Visitor | cheap reach into new people (a TOF proxy for low-purchase ads) |
| `tw_pixel_roas`, `tw_pixel_cpa` | Pixel ROAS / CPA | cross-check against Meta |

The **ComfortWear Bet Board** dashboard (https://claude.ai/artifact/YDVvJYzT866HHELGLhxo9u) holds the
same data per creative, tagged by angle, sub-angle, ICP, structure and format, for YTD and the last
90 days. It's a snapshot, so check its date. Read it for baselines and cross-tabs before spending
Atria calls. By group, NC CPA = Σspend ÷ ΣNC orders, and NV% is spend-weighted.

### Calibration: Denis's cut-offs don't fit here

Denis's buckets are under 40% new visitors = BOF, 40–60% = MOF, over 60% = TOF. They separate
nothing in our prospecting, where everything is over 60%. Use the account's own distribution.

ComfortWear baseline (Bet Board, last 90 days to 2026-12-03, prospecting, 395 creatives):

| Metric | Value |
|---|---|
| Spend | CA$339K |
| ROAS | 1.38 |
| NC ROAS | 1.30 |
| **NC CPA** | **CA$81** |
| New Visitor % | 93% |
| NV % for creatives over $3K | 92–97% |
| NC % for creatives over $3K | ~85–93% |

Retargeting: ROAS 3.22, NC ROAS 1.71, NC CPA $64, NV% ~21%. That's BOF by design.

YTD prospecting: NC CPA $78, NV% 86.5%, with a p10 creative at ~54–69% NV.

### Rules

- **Rank prospecting ads by NC CPA against the account's NC CPA for the same window.**
  - **Incremental winner:** NC CPA ≤ 85% of the account's (≤ ~$69 on the 90-day baseline). Scale or
    iterate it, *even if* Meta ROAS is under target.
    - e.g. COM284_HO1 at $54
    - e.g. COM225_Kyro390 Spanish nurse ranking (HI16) at $64
    - e.g. Kyro390v1_H5 nurse page at $64
  - **At par:** within ±15%.
  - **Expensive:** ≥ 120% (≥ ~$97). Fix it or cut it, even if its ROAS looks fine.
    - e.g. COM408_HO1 at $121
    - e.g. AUGWK1 TeacherTested at $95
- **Warm-harvest flag in prospecting.** Flag NV% **below ~85%**, or **NC % below ~80%**. These are the
  bottom ~10–25% of our YTD creatives: the ad converts people who already knew us. Statics often sit
  here. For example, "Nurse text images v9 – 10 Reasons" spent $97K YTD at 70% NV. It's worth having,
  but don't count it as new-market growth.
- **NC % over 100%** in a derived figure means Meta purchases and pixel orders are being mixed.
  Read `tw_new_customers_percent` directly rather than dividing NC orders by Meta purchases.
- Report NC CPA and NC ROAS **by angle, sub-angle, ICP, structure, format and creator**, not only by
  ad. Denis's point: winners hide inside cells.
- **Group findings from the 90-day baseline** (re-check each run):
  - Aging/balance/mobility: the cheapest new customers ($72 over 90d, $63 YTD) on 4% of spend.
    Underfunded.
  - Plus-size women: $74 on 16%.
  - Ranking/scorecard structure: $72 vs $81 for comparison tests.
  - AI skit/drama: $107 on 2%. It needs the mechanism hand-off.

## 4. Ascension rate: are our bets good?

**Ascension rate** = the % of launched ads that reach each spend tier. Denis uses $5K, $15K, $50K and
$100K. Scale the tiers to the account: about 1×, 3×, 10× and 20× the top-spender threshold
(for ComfortWear, $5K / $15K / $50K / $100K lifetime spend).

ComfortWear baseline (Bet Board, prospecting creatives):

| Window | Creatives | ≥ $5K | ≥ $15K | ≥ $50K | ≥ $100K |
|---|---|---|---|---|---|
| Last 90 days | 395 | 3.0% (12) | 1.5% (6) | 0.3% (1) | 0 |
| YTD | 1,576 | 2.7% (42) | 1.5% (23) | 0.4% (7) | 0.2% (3) |

No creative reached $100K in the last 90 days. The YTD giants were Kyro_293 (ranking and comparison,
B-roll + VO) and Kyro369v2 hook2. Track whether this week's launches move the 90-day ≥ $5K rate
above 3%. Also track **NC-CPA ascension**: the share of ≥ $5K creatives with NC CPA at or below the
account's.

- Compute it by **concept family, format, angle, ICP and script structure**, using concept codes
  (COM###, Kyro###, OCTWK#_VID#, HI##).
- A low rate in one cell means either **wrong bets** (angle, ICP or format) or **weak execution**
  (copy, editing, hook). Tell them apart with hook and hold rates:
  - good hook/hold but no spend → the bet is wrong, or there's a leak after the click
  - bad hook/hold → execution
- The weekly bet mix moves budget toward cells with high ascension and away from dead ones.

## 5. Opportunity mapping: macro → micro

Map in three steps, from the widest view to our own account:
1. **All DTC right now.** Which ~5–10 script structures are scaling anywhere? Current list:
   - movie-style skits
   - Pixar/AI-animation song ads
   - timeline / day-by-day ("I tried X for 30 days")
   - reverse psychology ("we lied", "I apologise", "don't buy this")
   - yappers/rants
   - ranking ads ("I ranked every…")
   - podcast clips
   - "oracle character" drama (a wise figure explains the mechanism)
2. **Our category.** Which of those work for footwear, orthopedic, comfort and the 50+ audience?
   Source them from the 11 focus competitors, the publisher pages and the saved-ads board.
3. **Direct competitors scaling now: at most ~5.** If you list 20, you did it wrong.

Then **gap-check our own account**: which of those structures do we *not* run, or haven't
"unlocked" (got an ad into the top spend tier)? One unlocked format can be worth more than every
other test combined.

**Idan's format-gap rule.** Pick a format the competitor or category *doesn't* run but that *fits* the
angle. Plan around the format's constraints: animation can't do a real personal testimonial, so use
a third-person character instead.

## 6. Horizontal scaling: "Battleship"

Once a shot hits, fire around the hit. An ad = **script structure + angle/mechanism + visual format**.
Change one transfer at a time:

| Transfer | What changes | ComfortWear move from a winner |
|---|---|---|
| **Execution** | the same script (sometimes word for word) in a new visual style: real creator, doctor/podiatrist, AI animation, AI VO + b-roll, Zach-D-style talking head, skit | COM320_HO1 podiatrist teardown → animated "foam vs arch" version → nurse creator reading the same script on a break-room set |
| **ICP** | the same argument for a new person: "Here's what happens to a [nurse / 280 lb woman / 70-year-old on a cruise] who…" | COM284_HO1 "500 plus-sized women" → "500 nurses" → "500 women over 65" |
| **Mechanism** | the same structure with a sub-mechanism: foam collapse, arch support, wide toe box, stretch knit for swelling, no-tie laces | teardown led by swelling (stretch knit) for the 60+ swelling persona |
| **Market** | a new angle or occasion: travel, work shifts, holidays, pickleball, church | the Disney teardown → Christmas markets → cruise → Vegas |

One winner should become **20–30 diverse ads** (structures × styles × ICPs), not 20 copies of one
cell. Every expansion gets a concept code that traces back to its parent.

## 7. Iteration at the plateau: three levers (Johnny Kam)

When the account plateaus (his: $20–30K/day), more net-new concepts *lower* the hit rate. Iterate on
proven winners instead. Label every iteration idea with its lever.

**A. Retell the story**
- a new format (drama → song → animation → ranking)
- a new narrator (the husband's POV, the daughter's POV, the podiatrist's patient)
- a new story (sister → cousin → stepmother; Disney → cruise)
- a new audience (a different race or body type; Walmart shopper vs Nordstrom shopper)

**B. Recut the opening**
- new opening shots or environment
- rewrite the hook: the first ~25% of the script
- **lead with the peak**: move the highest-hold section (from p25/p50 retention) to the front
- give a different editor the same brief

**C. Swap ingredients**
- recast the face: podiatrist → nurse → physical therapist → a customer
- relocate (park → hospital corridor → cruise deck)
- a new voice
- translate EN ↔ ES (ComfortWear already runs Spanish, HI16)

Each idea names the parent's full Atria ad name, the lever, the one variable that changes, and what
stays fixed.

## 8. New markets (new angles) (Johnny Kam)

- **Product truth first.** Check that the product actually solves the new problem, using real features
  only (built-in arch, wide toe box, stretch knit, no-tie laces, slip-resistance only if claimed).
- **Find angles** among competitors in Atria (focus brands plus Top impression / Surging filters),
  then adjacent products: insoles, compression socks, recovery slides, clogs (QomfortCo), braces.
- **Don't invent brand-new categories at our spend.** Borrow market-proven angles.
- **Test about 3 angles at a time, one CBO per market.** Take the format that won on the old angle and
  run it × up to **4 market-proven mechanisms** for the new angle, changing one variable at a time.
- **Beware look-alike angles.** "Nurses" and "retail workers" may pull the same buyers. Two angles count
  as different only if the ICP *and* the pain moment differ.
- **Enter a new market product- or mechanism-aware, never unaware.** Climb later.

## 9. Research doc and script build (Idan Frenkel)

Work on **one angle per research doc.** Mixing angles produced a muddled script live.

**Research doc fields**
- avatar
- angle (and its story type: personal story or friend recommends)
- problem
- symptoms
- mechanism: the UMP (why it happens) and the UMS (why ours fixes it), plus the market sophistication
  stage
- features → benefits
- proof
- offer
- **failed alternative solutions**
- **beliefs** to flip
- **transformation moments**
- winning emotion
- winning variables

**Fill it from competitors' recent TOF winners and from customer words.** Capture verbatim phrases.
For ComfortWear, pull them from reviews, the survey and Reddit:
- "by hour 4 I'm sitting on every bench"
- "I stopped going to the parks with the grandkids"

**Sophistication check.** If the competitors' winners are all personal stories with little mechanism,
the market is at stage 3–4. A *new mechanism framing* in a *format they don't run* is the opening.

**Goal-gradient (timeline) script**, with ComfortWear as the example:
- **Hook**: "A 68-year-old who skipped every family walk tried ComfortWear for 30 days. Here's what
  happened."
- **Day 1**: an instant payoff plus an objection handled ("expected orthopedic = ugly… they look like
  sneakers"). Show the symptom scene.
- **Mechanism line**: the built-in arch holds its shape where foam flattens by hour 4.
- **Day 7**: first feelings, a belief flip ("thought it was just getting old") and the failed
  alternative ("something my $60 insoles never did").
- **Day 15**: the main benefit plus bonus benefits (energy, mood, walking further).
- **Day 30**: the full transformation, every transformation moment, and a belief reversal ("used to
  think my feet kept me home; now my shoes get me out").
- **Features and offer**: the guarantee (30-day money-back), discount, shipping.

**Checklist pass before the brief**
- goal gradient
- proof
- failed alternatives
- winning variables
- mechanism
- offer

Then tick off every symptom, belief, objection and transformation moment used, and **close the escape
routes**: every "but…" the viewer could think gets answered. Strike any line that isn't in the
audience's language, and any claim that breaks compliance.

**Brief = 3 hooks × 1 body** (3 ads), with the hooks differing by *story frame*:
1. standard ("A woman who… tried X for 30 days")
2. friend recommends ("She told her sister to try X for her swollen feet. Here's what happened in 30
   days")
3. stakes ("A nurse about to quit her job over foot pain tried X")

Add a hook that names the product type ("…tried shoes with a built-in arch"). Give the character a
visible journey, from a pained, flat expression to a lit-up, active one. An optional **purple cow**
element (a seasonal costume, an odd character) can help. Reject anything with stigma risk. Export
9:16, 4:5 and 1:1.

## 10. Weekly cadence and the bet mix

Every week the only acceptable outcomes are **winners or acquired intelligence**. Every test states
what it will teach.

**Weekly plan** (report section 9 and the Monday plan):
1. **Bet mix table.** Next week's tests by *angle/market*, by *ICP*, by *format/script structure* and by
   *awareness stage*, with % of tests and est. budget. Target mix:
   - **70% iterations** of proven winners: ads over $5K spend (levers A/B/C, horizontal transfers)
   - **30% net new**: new angles/markets, new ICPs, unlocked formats and swings (climbing a rung)
   - (user rule, 2026-12-13: "70% iterations of our winners and 30% net new concepts")
2. **Each bet names** the parent ad, the variable, the hypothesis, and the kill signal (for example,
   hook rate under 25% after 5K impressions, or no purchase by 2× CPA).
3. **Coverage gaps it closes**: the formats, ICPs and stages we're missing.
4. **Ascension and incrementality targets** for the week.
5. **Last week's learnings**, written as acquired intelligence even when nothing won.

Team mapping, if the user asks: a lead strategist places the bets; strategists own briefs and each
works with 3–4 editors; QC reviews V1s within hours; ops ships.

## 11. Compliance (always)

- Allowed: podiatrist/doctor recommended, the 30-day money-back guarantee, aggressive claims.
- Not allowed:
  - cure claims or "orthopedic approved"
  - fabricated testimonials, fake doctors or persona pages
- Story and character formats (animation, third-person stories) are dramatisations. Never present
  them as real customer reviews.
- StefanBrain writes final copy. These frameworks shape the brief.
