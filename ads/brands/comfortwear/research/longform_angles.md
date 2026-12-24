# Comfort Wear: winning prospecting angles (source for long-form statics)

**Pulled:** 2026-11-11 with `python ads/atria_pull.py longform --brand comfortwear --transcribe`. Raw data, with full copy and transcripts, is in `data/longform_winners.md` and `data/longform_winners.csv`.

**Window:** 2026-08-13 to 2026-11-10. Prospecting only; retargeting is excluded because warm-audience ROAS says nothing about the angle.

**Baseline:** prospecting ROAS is **1.43**. A family qualifies at ≥ $3k spend and ≥ 1.36 ROAS. Families are ranked by spend × ROAS/baseline, so a winner needs both scale and efficiency. 13 of 51 script families qualify.

## 1. Angles ranked (families rolled up)

| Rank | Angle | Families (spend · ROAS · CPA) | Total spend | Signal |
|---|---|---|---|---|
| **A** | **Travel / Disney: "we tested the shoes people actually pack"**, a comparison teardown | Kyro369v2 travel test ($75.4k · 1.40 · $70) + COM211 Disney cut ($2.8k · 1.72) · COM320 Disney 7-shoe test ($8.9k · **1.97** · $52) · **COM284 plus-size Disney survey ($5.1k · 3.22 · $33)** · NH3 plus-size park day ($4.9k · 1.59) · COM374 plus-size ($3.0k · 1.54) | **~$100k** | Biggest scaler in the account. The **plus-size + Disney** version is the most efficient ad in the account. |
| **B** | **Nurse: "running shoes are built for a 5k, not a 12-hour shift"** | Aubrey "Don't waste money" UGC ($19.6k · 1.43) · Kyro390 testimonial-led ($13.9k · 1.61) · NurseNotRunners ($12.9k · 1.55) · COM225 Spanish scoreboard ($7.2k · 1.94 · $49) | **~$54k** | Steady, several scripts. Spanish is the most efficient. |
| **C** | **Teacher: "you're not walking, you're planted"** | Teacher Hook1 test ($18.4k · 1.40) · TeacherTested scoreboard ($9.4k · 1.69) · COM51 teacher test ($4.7k · 1.49) | **~$32.5k** | Scoreboard format (scores + prices) beats the plain test. |
| **A2** | **Travel to Europe: cobblestones vs running shoes** (lifetime; split out of A) | Kyro 99v3ss1, nurse on a Barcelona trip (**$241.7k · 1.87** lifetime) · Kyro369v2, Europe four-shoe test ($66.6k lifetime, $75.4k in 90d · 1.40) · Kyro373v3hook2, "worst travel advice" ($61.0k · 1.53) · Kyro_293_3, five-shoe Europe test with sandals (retargeting, $58.5k · 2.15) | **~$370k lifetime** | The strongest travel angle historically. Kyro369v2 is the Europe original that the Disney cuts reskinned. |
| D | General foot pain listicle static (neuropathy/PF callouts) | Task158 ($5.4k · 1.37) | $5.4k | Weak, borderline. Not used. |

**Below the bar** (for reference, don't build on these): TravelRetiree over-50 ($2.75k · 1.32), Hokas & Brooks worst for work, Spanish ($2.9k · 1.14), Nurse-wants-to-quit drama ($2.8k · 1.04), all PFParkDayHeel and Grandparents-at-Disney cuts (< $400, ROAS < 1).

## 2. The DNA every winner shares

Long-form copy must carry these. They are what Meta is buying.

1. **Job/occasion framing: "built for people who stand for a living."**
   - "Comfortwear doesn't make shoes for athletes. They make shoes for people whose feet have to survive real life."
   - "Built for the shift, not the 5k."
   - "Not built for a runner, a lab, or a weekend."
2. **Named competitors, priced, each with its own failure mode.** This is the main body of every winner. Reuse these exact failure modes (they're already approved and running):

   | Shoe | Price used | Failure mode (winner wording) |
   |---|---|---|
   | Hoka | $165–180 | "Felt great for 2 hours"; foam built for straight-down impact, so "on uneven ground your foot rolls side to side"; "almost twice the weight", so "knees hurt more than their feet"; unstable when you crouch |
   | Brooks (Ghost) | $140 | Built to move a runner forward; narrow tapered toe box "presses a bunion exactly where it hurts"; "a hole worn clean through at the bunion" |
   | On Cloud | $180 | "Triangle-shaped toe box, not made for your feet; real tight by lunch" |
   | Nike Air Max | $130 | Built for "running tracks and gym floors"; narrow toe box; "the air bubble is there for the look, not your arch" |
   | Skechers memory foam | $70–90 | "Compresses under your weight and doesn't recover until you take them off", so "least support right when you need it most" |
   | Dansko clogs | — | Rigid footbed "rock hard from day one", heaviest |
   | Vionic | $130 | "Rigid mold, one fixed shape, and feet don't hold one shape. They swell." |
   | Birkenstock | $110 | Cork "takes your foot shape and none of its impact"; backless, so "toes clench all day" |
3. **The mechanism: walking ≠ standing.**
   - "Your feet aren't wrecked from walking, they're wrecked from standing."
   - Running foam is "tuned to spring you through a stride, not hold you up standing still", so it "packs flat by hour four".
   - Feet **swell (up to half a size)**, so a narrow toe box squeezes: "swollen like sausages by mid-shift", "the shoe that fit at breakfast feels two sizes smaller".
   - Heavy shoes get lifted 20,000 times.
   - Wet or mopped floors.
4. **Solution features, mapped one-to-one to the failures:**
   - firm-but-flexible sole
   - structural arch support built in ("nothing to pack down")
   - **stretch knit upper that gives as feet swell**
   - wide toe box
   - slip-resistant grip
   - light
   - "looks like a clean, normal sneaker, not orthopedic"
5. **Price inversion.** "$60 outscored the $180 pair." "The highest score on my board at the lowest price on it."
6. **Outcome language** (the identity payoff, not "less pain"):
   - "Not hurt less. Didn't hurt."
   - "You're not the one sitting on a bench watching other people see what you flew there to see."
   - "Getting to the last bell with something left."
   - "Picked up an extra shift because I felt good enough to."
7. **Wasted-money opener** (Aubrey, $19.6k): "$180 for Hokas, $200 for Danskos, $150 for Brooks. All sitting in my closet."
8. **Close:**
   - 40% off (Black Friday: 60% + free gifts)
   - free shipping
   - HSA/FSA
   - "wear them for 30 days on your hardest days, and if they don't change how your feet feel, send them back"
   - "500,000+"

## 3. What the first long-form draft got wrong

`output/longform/disney_bench_grandma_v1.md` is superseded.
- It was built on the weakest Disney cuts (NH3, MO2), not on the travel test or COM284.
- It removed the competitor teardown, which is the core of every winner.
- It hid the mechanism inside a made-up mentor.
- It dropped the trial/guarantee that every winner closes on.

## 4. Claims (confirmed by the user on 2026-11-11)

- **Confirmed and used:** 30-day money-back guarantee, 500,000+, HSA/FSA eligible. These are saved in `brand.json → confirmed_claims`.
- **Offers:** follow the sale calendar in `brand.json → offers`:
  - Black Friday: 60% off + free gifts, until Dec 5
  - Christmas Sale: Dec 6–31 (% not given yet)
  - New Year Sale: 40% off, Jan 1–15
- **Still avoided:** podiatrist or doctor personas and claims, cure claims, star ratings, and free returns or fast shipping.

## 5. Copy set (2026-11-11)

- **LF01**: Angle A, plus-size Disney ("Five Days, Five Pairs").
- **LF02**: Angle B, nurse ("The Shoe Graveyard").
- **LF03**: Angle A2, travel to Europe ("Wish You Were Here"). This replaced the teacher copy at the user's request; the teacher copy is still in git history.

Europe source lines come from `data/video_transcripts.md`, which holds the lifetime top-10 videos.

## 2026-11-19 refresh (`atria_pull.py longform --transcribe`, prospecting 2026-08-21 to 2026-11-18)

Baseline prospecting ROAS 1.42; qualify ≥ $3k and ≥ 1.35; 11 of 54 families qualify. Ranking (spend · ROAS · CPA):

| # | Family (lead ad) | Angle | Spend · ROAS · CPA |
|---|---|---|---|
| 1 | Kyro369v2 hook2 (+ COM211 Disney cut) | A2/A travel test | $76.2k · 1.38 · $71 |
| 2 | Aubrey "Don't waste money" UGC | B nurse | $20.1k · 1.46 · $70 |
| 3 | COM320 Disney test (avatar) | A Disney test | $15.0k · 1.68 · $60 |
| 4 | **COM284 plus-size Disney** | A plus-size Disney | **$7.6k · 2.89 · $37** (best efficiency again) |
| 5 | Kyro390v1 nurse page | B nurse | $13.0k · 1.66 · $62 |
| 6 | NurseNotRunners | B nurse | $13.5k · 1.52 · $67 |
| 7 | COM225 Spanish nurse scoreboard | B nurse | $9.6k · 1.80 · $53 |
| 8 | NH3 general/plus-size park day | A plus-size | $10.5k · 1.55 · $68 |
| 9 | Teacher (AUGWK1 VID2) | C teacher | $9.1k · 1.63 · $70 |
| 10 | Teacher (JULYWK2 VID1) | C teacher | $10.1k · 1.40 · $80 |
| 11 | Task158 neuropathy static | D | $3.8k · 1.38 · $71 |

Changes since 11-11: COM374 plus-size dropped below the bar (1.18); COM204 shoe ranking ($3.0k · 1.76) is close to qualifying. The 2026-11-19 batch (LF05–LF10 iterations) spreads across families 1–10 (travel, plus-size Disney, Disney test, nurse ×2, teacher). No LF ads have spend yet (LF01–LF04 not in the 90-day pull), so no DR-tag results to record.

## Refresh 2026-11-26 (`atria_pull.py longform --transcribe`, window 2026-08-28 to 2026-11-25, prospecting baseline ROAS 1.39; 11 of 55 families qualify)

| Rank | Family | Spend · ROAS · CPA | Angle |
|---|---|---|---|
| 1 | Kyro369v2 hook2 (+ COM211 Disney cut) | $73.7k · 1.34 · $73 | Travel shoe test (Europe/Disney) |
| 2 | Aubrey "Don't waste money" UGC HOOK 03 | $21.6k · 1.46 · $70 | Nurse: running shoe vs standing job |
| 3 | COM320_HO1 (avatar) | $19.5k · 1.53 · $64 | Disney 7-shoe test |
| 4 | **COM284_HO1** | **$10.5k · 2.58 · $40** | Plus-size Disney (still the most efficient) |
| 5 | NH3 GeneralOverweightParkDay Hook2 | $14.8k · 1.53 · $68 | Plus-size park day |
| 6 | Kyro390v1_H5 (Nurse Page) | $12.7k · 1.70 · $60 | Nurse testimonial |
| 7 | COM225 Kyro390 Spanish | $12.0k · 1.80 · $54 | Nurse scoreboard (Spanish) |
| 8 | NurseNotRunners Hook1 | $14.0k · 1.53 · $67 | Nurse: not runners |
| 9 | AUGWK1_VID2 TeacherTested Hook2 | $7.8k · 1.47 · $76 | Teacher scoreboard |
| 10 | COM55 Senior general foot pain (expert-doctor iteration) | $7.0k · 1.47 · $62 | Senior / general foot pain, doctor expert |
| 11 | COM336 | $4.9k · 1.38 · $69 | — |

**Read:** the 11-26 plan (LF15–LF24) matches this ranking: travel ×1, plus-size Disney ×1, nurse ×2, Disney test ×1, teacher ×1, plus 4 net-new. New signal: COM55's senior "expert – doctor" iteration qualifies (doctor characters are allowed since 11-18), so a doctor-reversal concept goes into the next batch.

## Refresh 2026-12-03 (`atria_pull.py longform --transcribe`, window 2026-09-04 to 2026-12-02, prospecting baseline ROAS 1.40; 11 of 57 families qualify at ≥ $3k and ≥ 1.33)

| Rank | Family | Spend · ROAS · CPA | Angle |
|---|---|---|---|
| 1 | Kyro369v2 hook2 (+ COM211 Disney cut) | $70.9k · 1.34 · $73 | Travel shoe test (Europe/Disney) |
| 2 | Aubrey "Don't waste money" UGC HOOK 03 | $24.9k · 1.47 · $69 | Nurse: running shoe vs standing job |
| 3 | COM320_HO1 (avatar) | $19.7k · 1.53 · $64 | Disney 7-shoe test |
| 4 | NH3 GeneralOverweightParkDay Hook2 | $19.2k · 1.50 · $68 | Plus-size park day |
| 5 | COM225 Kyro390 Spanish | $15.8k · 1.67 · $59 | Nurse scoreboard (Spanish) |
| 6 | **COM284_HO1** | **$14.9k · 2.18 · $47** | Plus-size Disney (still the most efficient; ROAS down from 2.58 as spend rose 40%) |
| 7 | Kyro390v1_H5 (Nurse Page) | $13.5k · 1.72 · $59 | Nurse testimonial |
| 8 | COM55 Senior general foot pain (expert-doctor iteration) | $11.8k · 1.39 · $65 | Senior / general foot pain, doctor expert |
| 9 | NurseNotRunners Hook1 | $14.9k · 1.57 · $65 | Nurse: not runners |
| 10 | COM336 | $8.2k · 1.35 · $70 | — |
| 13 | COM408_HO1 (HSA/FSA page) | $4.3k · 1.62 · $106 | HSA/FSA (new qualifier; CPA is high) |

**Read:**
- The 12-03 plan (LF25–LF34) still matches the ranking: travel ×1 (LF25), plus-size park ×1 (LF26), nurse ×1 (LF27), Disney test ×1 (LF28), senior doctor-expert ×1 (LF29), teacher ×1 (LF30).
- **Teacher fell just under the bar:** TeacherTested Hook2 is $5.7k · 1.31 in this window (bar 1.33). LF30 stays as planned because the miss is 0.02 and the smaller teacher cuts are above baseline (COM174 $2.2k · 1.83; Teacher Hook1 $1.0k · 1.64), but if it misses again on 12-10, swap the teacher slot for a second plus-size park iteration (NH3 and COM284 together are now $34k).
- **COM55 (senior, doctor expert) grew from $7.0k to $11.8k** at 1.39: the doctor-expert slot (LF29) is earning its place.
- **Long-form statics:** only LF03 shows spend in the top-50 window ($1.6k · 1.05, 20 purchases, images A/C/D). No LF15–LF24 ad names appear yet, so witness vs self cannot be compared this week, and LF34's long cut uses LF15 (the witness model on the biggest angle) rather than a data-picked body.
- No new transcriptions were needed (all qualifying videos were cached).

## Refresh 2026-12-24 (`atria_pull.py longform --transcribe`, window 2026-09-25 to 2026-12-23, prospecting baseline ROAS 1.36; 11 of 54 families qualify at ≥ $3k and ≥ 1.29)

| Rank | Family | Spend · ROAS · CPA | Angle |
|---|---|---|---|
| 1 | COM225 Kyro390 Spanish (HI16) | $27.7k · 1.50 · $65 | Nurse scoreboard (Spanish) |
| 2 | COM284_HO1 (KW1; + $3.1k · 1.70 on a second id) | $20.3k · 1.91 · $54 | Plus-size Disney |
| 3 | Aubrey "Don't waste money" UGC HOOK 03 | $25.6k · 1.44 · $70 | Nurse: wasted money on running shoes |
| 4 | COM320_HO1 (avatar) | $22.9k · 1.58 · $64 | Disney 7-shoe test |
| 5 | NH3 GeneralOverweightParkDay Hook2 | $19.2k · 1.50 · $68 | Plus-size park day |
| 6 | Kyro390v1_H5 (Nurse Page) | $13.7k · 1.72 · $59 | Nurse testimonial |
| 7 | COM336 | $16.9k · 1.38 · $72 | — |
| 8 | NurseNotRunners Hook1 | $13.2k · 1.59 · $62 | Nurse: not runners |
| 9 | COM408_HO1 (HSA/FSA page) | $4.3k · 1.62 · $106 | HSA/FSA |
| 10 | Task158 listicle static | $4.5k · 1.42 · $67 | General foot pain listicle |

**Read:**
- **Kyro369v2 (travel test) is still the biggest spender but fell under the bar:** $65.4k · 1.27 · CPA $76 (bar 1.29). It was 1.34 on 12-03 and 1.40 on 11-11. One travel-test iteration stays in the 12-24 batch (LF51) because it is the largest family by spend; if it is under the bar again next week, move that slot to the Disney test (COM320, now $22.9k · 1.58).
- **COM55 (senior, doctor expert) is exactly at the bar:** $22.5k · 1.29 · CPA $71 (spend nearly doubled since 12-03; ROAS down from 1.39). LF55 iterates it.
- **Nurse is now the top angle by score:** four qualifying families, $80k together. The batch carries two nurse iterations (LF52, LF56).
- **Plus-size park:** COM284 + NH3 = $42.6k; COM374 is under the bar ($10.5k · 1.18).
- **Teacher is out:** TeacherTested Hook2 $2.6k · 0.68; Teacher Hook1 $0.5k · 0.72; COM51 $1.5k · 1.36 (too small). No teacher iteration this week.
- **Long-form statics with spend:** LF03 (images C/A/D) $1.35k · 1.05; LF35VC Shark Tank scroll video $1.1k · 1.91 (14 purchases). No LF41–LF50 names in the window yet.
