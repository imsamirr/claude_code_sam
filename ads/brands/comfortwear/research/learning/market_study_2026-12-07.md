# Market study: other brands' long-form ads, 2026-12-07

This is the fourth weekly study. It builds on `market_study_2026-11-30.md` and the mid-week scan `2026-12-03.md` and does not repeat them.

**Scope**
- **77 competitor ads from about 45 brands,** all in `hook_loop_bank.csv` (rows dated 2026-12-07), plus one row that turned out to be our own page (The Senior Step Show; marked, not counted):
  - 43 long-form statics, 1.0k to 32.2k characters
  - 21 long story videos, 62 s to 649 s
  - 13 scrolling-text videos, 185 s to 3,019 s
- **Launch window:** 2026-11-30 to 12-07 for the new ads. 14 rows are older long runners logged as evidence (5 Cuurt statics at 36–54 days, the user's saved footwear videos at 36–219 days, scroll survivors at 14–58 days).
- **Brands:** HIKE (4 pages), Orthora / 2026 Best Work Shoes, ComfoFeet (5 pages), Sculptara, Cuurt / Active Court Community, Koprez, Oobend, Bronoir, Optilife, Everstride, Aerion (Armadilo), Auniva (Julie Anderson, Laura Peterson, Blood Pressure Journal, North Ridge, Jessica Bennett), Rosabella, Healyn, Primal Edge, Muoria, Noobru, Lanural, Everly, Rejuveen (Kathy Miller), Lumine, SpotMinders (Travel Insider), Nature's Paw, SmoothSpine, Elvarim, MAIA, Petmizer, Grow Spark, HaloClear, StaySafers, Orgatics (Psoriasis, Mucus, Gums and Fungus "Reset" pages), YouthRite, Vevival (Diana's Diaries), World Prepared, Gold Seal, Outfield Organics, NeuroDreams, Holior, Grounding Co, and three smaller pages.
- **Re-checks:** 110 earlier rows queried by id (all 11-26 and 11-30 rows; every 11-16, 11-19 and 11-23 row not already confirmed dead). 12-03 rows are 4 days old and are next week's job.

**Sources**
- **Atria MCP and Open API.** The plan's included calls were already used up, so every call was billed: **332 credits** (4,700 → 4,368 of 14,000; resets 2026-12-18).
- **Transcripts:** local faster-whisper on the downloaded files. No paid transcription was used.
- **Frames:** ffmpeg stills of every video were viewed.
- **Meta Ad Library:** blocked again (HTTP 403), so Step 2 used Atria only.
- **Method notes:** "alive" means Atria saw the ad on 12-04 or later. A first-week rank is not proof. Evidence is labelled **long-run** (the ad or its body at 14+ days, or the advertiser's same format at 60+ days) or **launch**.

---

## The learning loop (Step 4): what survived

| Cohort | Age at check | Ad ids alive | Read |
|---|---|---|---|
| 11-16 (39 rows) | 21 days (interim; the 30-day check is due 12-16) | **11 (28%)**, the same 11 as last week | Nothing died between day 14 and day 21. Survive two weeks and you tend to stay. |
| 11-19 (18) | 18 days | 5 (28%) | |
| 11-23 (27) | 14 days | 8 (30%) | |
| 11-26 (23) | 11 days | 4 (17%) | Three of the 4 are Cuurt statics at 50–143 days. |
| 11-30 (51) | 7 days | 15 (29%) | |

**By length, statics, ad id alive on 12-07 (108 rows):** under 5k 9 of 21 (43%); 5–12k 7 of 33 (21%); 12–18k 8 of 35 (23%); 18k+ 2 of 19 (11%). **Footwear only:** under 5k 6 of 9; 5–12k 3 of 12; 12–18k 2 of 7; 18k+ 0 of 2.

**By format:** image 26 of 108 (24%), video 12 of 39 (31%), scroll video 5 of 11 (45%).

**Watch rows from last week**

| Row | 12-07 | Read |
|---|---|---|
| Orthora / BWS blog stories m4924210697806221 (5.4k), m1598795165622572, m1132103902647418, m1643871270551897 | last seen 12-05 at **24 days**; best ranks 14–30 of ~240 on 12-03/05; out of the ranked pool on 12-07 | They ran 24 days. Orthora has launched no long static for three weeks and moved the same beats into 150–310 s videos. |
| Cuurt / Active Court Community m1037192322676083 (12.6k), m2579691852551144 (13.7k), m1391342299583333 (5.2k) | **alive at 54, 50 and 143 days**, ranks 16, 15 and 3 of 354 | The "nothing over 12k survives in footwear" rule is wrong (lesson 1). |
| Sculptara rebuilt falls bodies m1153564937051102, m1176479048243072 | dead at 5 and 4 days; no sibling alive; page rebuilt a third time on 12-05/06 | Third wave of expert-lecture long statics with nothing past 7 days. |
| Niptic ("Ava Condie") 5 bodies | no ad on the whole page seen since 11-30 | Page pause, not a per-body verdict. The "one block, five devices" lesson stays launch evidence. |
| Kathy Miller typewriter scrolls m28568188379470484, m2141614603393713 | **alive at 58 days**, ranks 5 and 4 of 68 | |
| Estella "wasn't gout" scroll m3736136016541332 | **#1 of 924 at 127 days**; its 11-15 batch (17–29k) alive at 20–21 days | Still the benchmark. |
| North Ridge full voice-over scroll m1128182903359169 | fading at 11 days; voiced sibling m1454931349450104 at 13 days, rank 18 of 902 | See lesson 3 for the voiced scroll that does have proof. |
| Receding Gums ruled-notebook scroll m2730788924022066; Mucus Free green chalkboard m1089390710782215 | dead at 7 and 5 days | The same gums body in a typewriter skin is #1 of 425 at 19 days. |
| Nuflos founder anti-sell m1625813628608052; scam rebuttal m2054824721887839 | alive at 12 days, ranks 1 and 4 of 112 | Two days short of the bar. |
| Radiancy UTI m4562317200713664 | alive at 11 days, rank 1 of 214 | |
| Tiffany Mccomb barefoot reversal m2864079457300175; SmoothSpine balance-clinic port m1147316324888542 | seen once (11-29), never again | The ports of two long runners did not take on their first ids. |
| ComfoFeet insider ranking video m1636971491222213 | alive at 55 days, rank 44 of 474 | |
| HIKE two-brothers video m1704145494388259 | not seen since 11-28 | But the matched-pair hook has 126-day proof elsewhere (lesson 6). |
| Cuurt driveway-camera story (11-19), Elvera, Susan Miller square scroll | unchanged: dead | |

---

## Top 10 lessons, ranked by evidence

### 1. Long footwear statics do survive. The narrator decides it, not the length
**Evidence (long-run, the ads themselves):**
- **Cuurt's Active Court Community page:** 12.6k at 54 days (m1037192322676083, rank 16 of 354), 13.7k at 50 days (m2579691852551144), 13.5k at 55 days (m1444993761107735), 14.8k at 36 days (m2096154951013839), 11.1–11.8k at 55–56 days, 9.4–9.7k at 51–54 days (m1414029917597662, m1007823718384668), 4.3k at 54 days (m1854713415972486), and a 5.2k body at **128–147 days on six ids** (ranks 3–10 of 354).
- **HIKE's Fall Prevention Tips page:** a 15.5k static at **23 days, rank 6 of 480** (m2282934529162188); a 14.6k sibling at 10 days, rank 4. An older 15.2k HIKE static ran 68 days last winter.
- **Cuurt main page:** a 17.1k story at 24 days (m1665397221660367).
- **Still dying:** Sculptara, three waves of 11–21k expert-lecture bodies, nothing past 7 days. HIKE's own 15.2k batch of 11-21 died in 0–2 days.

**What the survivors share and Sculptara's dead bodies lack:**
- a **lay narrator or a witness** (front-desk worker, wife, retired florist), never an expert lecturing in the first person
- a **peer messenger**
- the **product described before it is named** ("the shoe the staff wore")
- the **offer spoken or reasoned inside the story** ("one for him and one for you")
- **no death statistics**

**Why it matters:** SKILL.md §2.3 and playbook §9 / §10.12 said no footwear copy over ~12k survives 3 weeks. That is withdrawn. The 12–15k long cut is a real cell for a lay or witness story. The short cut still earns its place: Cuurt's 4.3k and 5.2k bodies sit beside the long ones at 54–147 days.

### 2. The short-caption voice-over video is footwear's deepest lane, and our own mechanism has 172 days of proof in it
**Evidence (long-run):**
- HIKE m1067875769161186: 363 s with a 369-char caption, **126 days, #1 of 1,404**.
- ComfoFeet m2313734859148907: 195 s / 465 chars, **219 days**, rank 5 of 474.
- ComfoFeet m1688291755543225 (saved by the user): 171 s / 464 chars, **172 days**. Its mechanism is ours: foam built for lighter people goes flat under your weight; the fix is an insole that holds its shape.
- ComfoFeet m1727224525709605 (75 days), Bronoir m1700243207761064 (127 days), Oobend m902412779474379 (61 days), Koprez m1789141772364566 (29 days, #1 of 1,029).
- Outside footwear, found by filters: 2–3-minute videos with captions under 900 chars at 311–851 days (Nordic Comforts seat cushion m791117616830660 at 437 days, Liraé, Asarai, Lunavia).

**How the long runners are built:**
- **Hook:** a cause or a list, said flat. None opens on the product.
- **Product at 30–58% of the runtime** (median ~48%), earlier than the ~60% of statics. It arrives as the answer to a question the script just asked.
- **Features map one for one** to the failures just named.
- **B-roll plus voice-over** in 7 of 9. A clinician appears for 3–5 seconds, then leaves. The first frame is odd (a burger out of a car window, a family in Santa hats in a ditch) while the words stay plain.
- **Pace** 2.8–3.6 words a second. **Caption:** a question, 3–4 ticks, the guarantee and the link. No story.
- **Close:** the last 7–12%. HIKE's #1 adds three spoken objections after the offer.

**Why it matters:** this is the one long format in our category with 100+ day runners at several brands. Last week's MS23 idea stands, now with a mechanism match and a build sheet.

### 3. Scroll videos: typewriter and chalkboard have proof, notebook lost a same-body test, and a voiced scroll has run 36 days
**Evidence (long-run unless marked):**

| Scroll | Skin | Audio | Pace | Run |
|---|---|---|---|---|
| Estella m3736136016541332 | ingredient still, white sans | music | 4.0 w/s | **127 days, #1 of 924** |
| Kathy Miller m28568188379470484 / m2141614603393713 | **typewriter** | music | 4.0 / 4.3 | **58 days**, ranks 5 and 4 of 68 |
| Receding Gums m1170916152032293 | **typewriter** | music | 2.76 | **19 days, #1 of 425**; relaunched 12-06 |
| Psoriasis Reset m2545959452536698 | **wood-framed chalkboard, chalk hand** | music | 2.72 | **26 days, rank 3 of 1,563** |
| Mucus Free Reset m1390284214168593, m3491586704358671 | dark medical still | music | 2.5–2.9 | 14–26 days, ranks 4–20 of 945 |
| World Prepared m1122682037238913 | dark still with a **pinned all-caps headline block** and a bottom fade | music | 2.8 | 14 days, #1 of 69 |
| Jessica Bennett (Auniva) m1506300948035839 and earlier ids | hook-object still | **full voice-over** | 3.2 | **36 days, then 12 days** at ranks 8 and 12 of 268 |
| Ageless Beauty 11-19 ids | looping clip | music | 2.8–5 | 17 days |

- **Same body, two skins:** the 12.2k gums body died as a ruled notebook at 7 days and is #1 as a typewriter at 19.
- **Launch-only experiments:** Kathy Miller's same-day **pace grid** (the 22.6k body at 1,311 s, 3,019 s and 3,297 s; the slow cuts rank no worse at 3 days), text scrolling inside a street billboard, silent scrolls with no audio track, 5.4 words a second, a "typed page" with a read-along highlight, a clay song over the proven caption.
- **Footwear:** ComfoFeet ran one scroll (m4476869422551529, 185 s, 15 days, on a fake TV stage). So "no footwear brand runs scroll text" becomes "one short test".

**Why it matters:** treat each paper skin separately, typewriter first. A voiced Mode B cut is now a fair test cell. All long-run scrolls still sit at 2.5–4.5 words a second, 9:16, with the full story in the caption.

### 4. "Please don't buy [product]" and results-before-mechanism
**Evidence:**
- **Long-run:** Metabolae m1757522315517439 (6.3k caption on a video), **alive at 68 days**; sibling at 64. Koprez's 7.1k footwear-adjacent static m2542112076283008, **24 days, rank 5 of 1,029**.
- **Launch:** Primal Edge m1129939946333084 (a find-and-replace of Metabolae's), Everly's founder version m1126093880196464, Nature's Paw m2520747351786291.

**How it is built:**
- One imperative line with the product name, then a fake complaint that is a benefit ("they did not warn me how fast…"). Brand at 0–2%.
- **A dated results log comes before the mechanism** (log at ~5–60%, disqualifiers at 70–82%). Koprez does the same: the guarantee gets the trial, the result lands, and only then does he read why.
- It is one line on a normal body, not last week's "N reasons you should never buy" list. The proven version is a customer, not a founder.

**Why it matters:** it is a third brand-first form that lasts (beside the scam reversal and the investigator), and it reverses the playbook's mechanism → brand → results order. For shoes the log must be honest: firm on day one, shift by shift, no instant relief.

### 5. A post-purchase diary has the longest static run found this week
**Evidence (long-run, seen in search rows, body not fetched):** Petmizer m1804981020477477, 6.9k, **191 days, rank 1 of 247**; sibling ids at 166–168 days hold ranks 2–3. It opens with the order and the doubt ("I ordered [brand] on a Sunday night… and then I panicked") and tells the buyer what to expect day by day.

**Why it matters:** it speaks to the reader between the click and the first week, which is where our returns and 1–2 star reviews come from (sizing, "firm, not soft"). No footwear brand runs it. Fetch and break down the body before briefing (first job next Monday, or Thursday's research step).

### 6. Hook evidence moved: the matched pair is proven, industry defiance is crowding, and long first lines are not a problem
- **Hook 30 (matched pair) now has long-run proof:** HIKE m1067875769161186, "two women, both 74", #1 of 1,404 at 126 days.
- **Hook 28 (industry defiance) went from one advertiser to at least five in a week** (Muoria m1795303054908782, Nature's Paw m1566633985302752, SmoothSpine's own port). Only line 1 is ported; the Muoria body is the opposite build (a widow tragedy with drug avoidance). No port has passed 14 days. The source ran 232 days, but this will look old by January.
- **Hook 20 (dated domestic incident) is the workhorse and is crowding:** all three Auniva #1s and Noobru's #1 use it. The fresh part is the setting.
- **"Line 1 ≤ 15 words" is not a rule the runners follow:** Travel Insider's statics open with 40–58-word paragraphs at grade 8–10 and are **alive at 104–114 days**, ranks 4–20 of 477 (m1583803093299338, m1598258301679845). The four rank-1 Auniva-style launches open with 27–44 words.
- **Calm beats profane on one page again:** the Blood Pressure Journal's "F*ck my cardiologist" died at 2 days while its church-pew story is #1 of 441.

### 7. The "support causes it" story is not a trend; it is the 65+ balance market's proven message
**Evidence (long-run):** HIKE's #1 video (126 days) and its 40-day film say more support is the cause. ComfoFeet's 219-day ad lists a rocker sole as a fault. The "cast for your feet" analogy is in 6 ads from 3 advertisers.

**But the same market sells our mechanism to a different buyer:** ComfoFeet's heavy-men scripts ("memory foam goes flat under your weight… a firm insole that holds its shape", 172 days and 29 days at rank 6 of 474), Orthora's new tile and swelling videos ("It's not a size problem. It's a sinking problem."), and Koprez ("cushion without structure").

**Why it matters:** the split is by buyer, not by brand. Our mechanism is safe on shift, travel, standing and plus-size angles. It meets the counter-story only on balance and independence angles at 65+. Keep the belief-split beat for those and don't spend it elsewhere.

### 8. One back half, an "insider world" per front half, and a short cut made from the long one (HIKE)
**Evidence:** HIKE's fall page runs one skeleton through a White House florist (15.5k, 23 days, rank 6 of 480), a school secretary's five falls (14.6k, 10 days, rank 4), a Buffalo mail carrier (13.4k, launch) and "Damn these shoes" (7.1k, launch), all descended from a 40-day #1 film. Fixed parts: four features described before any name, the brand in a peer's mouth at 58–65%, a relative who reads the offer aloud and orders two, a stranger who asks about the shoes, a three-line mirror and a tally close.

**Different from the playbook:**
- The 23-day florist body spends its **first 18% on place detail with no pain** (the playbook says open in the worst moment). One body, so a test.
- A **"lost and found" bridge**: she wore the product years ago, the maker closed, and a stranger is wearing it today.
- **Nature's Paw** launched three hook types the same day (anti-sell 9.0k, defiance 17.5k, history 6.2k) with **no shared text**, only a shared mechanism idea. Its page's longest runners are 22.0k at 201 days and 22.7k at 170–172 days.

### 9. Travel stories that last run on being counted out, not on pain
**Evidence (long-run):** Travel Insider (a passport holder) keeps 3.9–9.6k first-person statics alive at 104–114 days. The engine is a villain who says she is too old for the trip, the trip told as a cost ledger, a public redemption scene, and three units given away inside the plot. Its first-person framings outlive its third-party ones (104 days alive against 34 days dead).

**Crowding signal:** "5 shoes tested in Europe" was launched by Sculptara (11-30), ComfoFeet (12-04) and Orthora ("Pack for More Than the Hotel") within five days, and "4 shoes I would never recommend" is at six pages including ours. ComfoFeet's 12-04 ranking cuts sit at ranks 288–352 of 474.

**Why it matters:** Europe travel is our biggest lifetime angle. The test format is being copied in video this month; the "counted out" story engine is not in footwear at all.

### 10. Trope turnover, and two rules that need softening
- **"Whatever you're doing, keep doing it"** is at 0 of 19 in one batch and 4 of 14 in the other, and is being bent (a trainer says it; a villain says it). Its replacement, **"What changed?"** at the re-check, is already at 4 of 19.
- **New shared furniture this week:** a 2–3 a.m. timestamp (13+ bodies), the recliner (4), crying in a parked car (6), "nobody ever told me" (7), "first time in N years" (7), "not sold on Amazon / the Amazon one is fake" (6), "small batches" (5), the cast analogy (6), a stranger asking about her shoes (3), the care-home brochure on the table (2, plus our own Senior Step Show film).
- **The receipt/bulletin trope is tired, not dead:** it is in a body with 36 + 12 days (Jessica Bennett) and three HIKE bodies.
- **Continuity errors do not always kill:** SmoothSpine's 232-day ad has a second ad pasted under it, and Metabolae's 68-day ad ends with its editor's notes. Rule 10.9 stays as hygiene, not as a predictor.
- **"Every winner is first person":** Rosabella's third-person "Picture a woman. Call her Bev." bodies ran 61–64 days on 16+ ids (ended 11-18).

---

## New hook, open-loop and bridge patterns (short quotes, research only)

**Hooks** (added to the playbook as 31–35)
- **31. One-line anti-sell:** "Please don't buy [product]. They said it would [benefit], but they did not warn me [bigger benefit]." (Metabolae m1757522315517439, 68 days; Koprez m2542112076283008, 24 days.)
- **32. Post-purchase panic diary:** "I ordered [brand] on a Sunday night… and then I panicked." (Petmizer m1804981020477477, 191 days.)
- **33. Dated symptom log:** "I can name the month every one of them showed up." / "It's all in the notes app on my phone." (Cuurt m1854713415972486, 4.3k, 54 days.) The log is also the payoff: "Nothing new in the note."
- **34. Witnessed trial:** "[Spouse] tried [X] to see if it could [result]… I watched every day of it. Here is what happened." (Julie Anderson m1502168591772090, 13 days, rank 5 of 372; ported to three conditions and to Rosabella. One day short of proof.)
- **35. Out-of-character oath:** a 77-year-old who has never sworn says one mild word (HIKE m1689502079454477; launch). A soft cousin of hook 6 that suits a 60+ buyer.
- **Also seen:**
  - **Number-gated advice:** "If your [measurement] is between 4 and 6…" The number ladder is the spine and the last line (Receding Gums body, 19 days at #1).
  - **Foreign-practice insider:** "In Germany, we don't tell a 62-year-old… it's his age" (Cuurt m2031401187578953, 6.9k, 38 days). The expert abroad is at 4+ advertisers this month, so it is crowding.
  - **Review as line 1:** a one-star review, then "the product I bought was fake" (SmoothSpine m1651938526948071, launch). Related proof at another advertiser: HaloClear's review-contradiction static, 154 days.
  - **Caption-to-photo opener:** "This is my belt." The copy annotates the image as evidence (5 of 19 bodies and 7+ more advertisers; launches).
  - **Doctor reversal as the cold open,** then the story rewinds (Lauren Forman m1432511795534956; launch).
  - **Refusing the backstory:** "I'm not going to walk you through two years of pain. You're living it." (Diana's Diaries caption, 140 days.)

**Open loops and devices**
- **The clock test:** proof told by hour of day (hour 2, 6, 12, a month later) with a doubter speaking at hour 2 ("But so did my Hokas at first"). ComfoFeet m1688291755543225, 172 days.
- **A planted maxim becomes the mechanism:** a drill sergeant's line about checking a man's boots, planted at 8%, is the diagnosis at 45% (Cuurt m2096154951013839, 14.8k, 36 days).
- **Line-1 thesis returns as the close** (Cuurt m2031401187578953).
- **Authority's object as bookend:** the pamphlet the dismissive expert handed over returns at the end (Nature's Paw; launch).
- **A group-chat nickname that gets renamed** (public record → new record; Gold Seal scroll; launch).
- **Hook claim retracted mid-ad:** "I broke my colon" becomes "You didn't break anything" at 33% (Healyn; launch).

**Bridges**
- **Described before named:** the reader knows the four features for a third of the ad as "the shoe the staff wore" (HIKE m2282934529162188, 23 days).
- **Lost and found** (same ad).
- **Offer spoken by a character:** a sister reads the discount aloud and orders two (4 HIKE bodies, one at 23 days). A sharper form of the seeded gift.
- **Bundle justified by a cycle:** "3 bottles is 90 days and 90 days is one full lab cycle" (Auniva #1s; launch). For shoes: a second pair so each pair rests a day.
- **The analogy comes from the listener's own trade** (two Auniva #1s; launch).
- **Self-measured guarantee:** "count on day one, count on day sixty" (Sculptara, Aerion, Nature's Paw; launches).
- **Measured brand position this week:** statics median 64% (story ads 45–81%); the footwear statics sit at 48–75%; voice-over videos 30–58%; scroll bodies 43–90%. The ~60% norm holds for statics.

## What the long runners have in common (this week's evidence)
- **A lay or witness narrator and a peer messenger.** True of every footwear long static past 21 days, and of Travel Insider, Petmizer and Metabolae.
- **The reader is given something to check or keep:** an insole to stand on, a notes-app list, an hour-by-hour test, a day-by-day diary.
- **The offer lives inside the story** or is absent (Cuurt's physiotherapist ad has no offer at all at 38 days).
- **An honest ceiling near the close:** "Shoes don't undo what already happened." "I am not going to tell you a shoe fixed my back."
- **One body, many ids and skins.** Cuurt's 5.2k on six ids; HIKE's film → four statics; Kathy Miller's caption under a typewriter scroll, a drama, a pace grid and a song.

## What died fast
- **Sculptara's third rebuild in a row** (expert narrator, copper, death statistics): 4–5 days.
- **Paper skins that are not the typewriter:** the ruled notebook (7 days) and the green chalkboard (5 days).
- **Ports on a first id:** Tiffany Mccomb's barefoot reversal (1 day), SmoothSpine's balance-clinic port (0 days), Rosabella's source body at Auniva (2 days).
- **3D cartoons again:** TryRestural (3 days). **Named-rival teardown:** ComfoFeet m1497625035615129 (1 day).
- **Profane anti-doctor openers:** Blood Pressure Journal (2 days).
- **Persona pages for hire:** the Anna Janeston page has no long-form past 24 days.

**Compliance flags this week (don't copy):** fall and death statistics tied to shoes; "orthopedic" wording and surgeon personas; invented doctors and a fabricated White House history; a fake *Shark Tank* stage and a TV-chef likeness; named rivals with made-up scores; "cancel the appointment" lines; cure claims for sciatica, arthritis, neuropathy and bunions; instant-comfort, shipping-speed, sold-out and size-range lines; "not on Amazon" and "small batches" scarcity; copy lifted between brands with the name swapped.

**For our own page:** the Senior Step Show film (m1208920141807265, links to comfortorthowear.com) has three lines worth a claims check: "the first morning… instead of that sharp, stabbing ache" (reads as instant relief), "Made For Wide & Narrow Feet" in the caption, and a wheelchair in a care-home hallway as the close.

---

## Format fatigue (Jamil Rashid lens)

| Format | Spending in our niches (footwear, foot pain, 50+ mobility) | Scaling in other niches, not yet run by us | Proof |
|---|---|---|---|
| Short-caption voice-over video, 2–6 min, B-roll | **The main lane:** HIKE, ComfoFeet, Oobend, Koprez, Bronoir | seat cushions, skincare, face yoga | **126–219 days in footwear; 311–851 days outside** |
| Lay or witness long static, 4–15k | Cuurt, HIKE's fall page | pets, travel gadgets | **23–147 days in footwear** |
| Expert-lecture long static | Sculptara | Auniva, Orgatics | dies in footwear (3 waves) |
| "N shoes ranked / tested in Europe" video | **Crowded:** ComfoFeet, Sculptara, Orthora, BWS, Bronoir, our own page | n/a | 55 days for the oldest; this week's cuts rank low |
| Long film + long caption (5–11 min, 4–10k) | HIKE's fall page, Bronoir | n/a | 15–40 days; 90–133 days (Bronoir) |
| 3D cartoon, song | HIKE ×4, Orthora ×4 this week | n/a | launches; HIKE's cartoon film 40 days |
| Scroll: plain still + white text | one ComfoFeet test (15 days) | **commodity in health** (Orgatics: hundreds of ids) | 127 days (Estella) |
| **Scroll: typewriter page** | none | Rejuveen, Orgatics ×2, Radiancy | **19–58 days** |
| Scroll: wood chalkboard | none | Orgatics | 26 days |
| Scroll: full voice-over | none | Auniva pages, Gold Seal | 36 + 12 days |
| **Post-purchase diary static** | none | Petmizer | **191 days** |
| **One-line anti-sell** | Koprez (24 days) | Metabolae (68 days), Everly, Nature's Paw | 24–68 days |
| Mid caption (5–6k) + 3-min talking head, many faces on one caption | none | Diana's Diaries | **140 days** |
| Photo-caption static, 2–5k, written to the image | Everstride (socks) | Lumine, Nature's Paw | launches |
| Objection cards, 0.5–1.5k | Orthora presells | Niptic, Kathy Miller checkout-clarity cards | 134–153 days (Niptic) |
| Gift film, 60–170 s | HIKE ×4, ComfoFeet | n/a | ComfoFeet 36 days (launched in October) |

**Read:**
- **Fresh for us, with proof:** the typewriter scroll, the post-purchase diary, the one-line anti-sell with a results log, and the clock-test voice-over video.
- **Late:** ranked-shoe and Europe-test videos, the 3D grandmother, the plain-still scroll look, the industry-defiance opener.
- **Drama, Pixar and song for women 45+** (CREATIVE_LEARNINGS A.2): HIKE and Orthora launched eight this week and both HIKE songs use classic rhyme. None has proof except HIKE's 40-day cartoon film. Hold our one drama slot for a re-skin of a proven caption.

## Creative-learnings lens, by ad
The per-ad hero mechanism, core emotion, reveal setup, situational-open-loop flag and format are in each row's `notes`. Patterns across the 77 ads:
- **Reveal setups:** the expert friend or peer in person leads (Cuurt's front desk, HIKE's church friend, Auniva's pharmacist). The expert appointment is second. The phone call is rare this week. Self-discovery by search belongs to the anti-sell and diary forms.
- **Core emotions in the long runners:** being counted out or quitting the thing she loves (Cuurt, Travel Insider, HIKE); belonging (HIKE's florist); relief from guilt ("Feet don't grow at 64. The day does."). Fear of death sits in the fast-dying ads.
- **Situational open-loop hooks:** about 75% of statics. The exceptions with proof are pattern hooks (anti-sell, matched pair, number-gated).
- **Angles trace to one mechanism:** HIKE (4 front halves → "your shoe is a cast"), Cuurt (every story → the shoe's shape, proved by standing on the insole), ComfoFeet (place and buyer change, the foam test stays). Sculptara changed its mechanism again and died again.

---

## Test ideas for Thursday 2026-12-10 (Comfort Wear)

**Offer:** Christmas Sale, Dec 6–31: 60% off, plus 2 free gifts when you buy 2 pairs.

**Claims:** 30-day money-back guarantee, 500,000+, HSA/FSA eligible, doctor- and podiatrist-recommended. No instant relief, no shipping speed, no fit promises.

**StefanBrain writes all copy.** These are briefs, not lines.

**Hero mechanism (CREATIVE_LEARNINGS D):** soft foam compresses under body weight within hours, so by afternoon the arch collapses and the heel takes every step. Each script introduces the product with the reference's own device and names only the features that answer that script's enemy.

1. **MS26 Lay-insider long cut (static, 12–15k, beside its 4–5k cut).**
   - **Angle:** on her feet all day in a job with its own world (hotel housekeeping, a school cafeteria, a hospital unit desk).
   - **Mechanism trace:** the veterans in that world know which shoes are flat by hour 6, and that is the foam collapse seen from the inside.
   - **Reference modelled:** HIKE m2282934529162188 (15.5k, 23 days, rank 6 of 480) for the skeleton: features described before the name, a peer messenger, the offer reasoned by a character. Cuurt m1414029917597662 (9.4k, 54 days) for the anomaly regular.
   - Fits LF34-style long cuts and the planned LF44. No expert narrator, no statistics.
2. **MS27 Dated log, short cut (static, 4–5k).**
   - **Angle:** "every shoe quits by afternoon", or bunion pressure by afternoon.
   - **Mechanism trace:** her own list (by hour of the shift, or by month) shows the pain arriving at the same point each day, when the foam has gone flat.
   - **Reference:** Cuurt m1854713415972486 (4.3k, 54 days). The log is the hook and the payoff; an honest ceiling near the close; a disclosure line if the story is built from customer messages.
   - This is the proven form of last week's MS24 short cut.
3. **MS28 Clock-test voice-over video (2–3 min, caption ≤600 chars).**
   - **Angle:** plus-size or heavier women who stand all day (our best-efficiency persona).
   - **Mechanism trace:** more weight flattens foam faster; a small test told at hour 2, hour 6 and hour 12, with one doubter at hour 2.
   - **Reference:** ComfoFeet m1688291755543225 (171 s, 172 days) and HIKE m1067875769161186 (126 days, #1 of 1,404). Product at ~45–50% as the answer to a spoken question; features one for one against the failures; B-roll and voice-over; an odd first frame.
   - No "we asked 500" survey unless we have the survey. No named rivals' scores.
4. **MS29 Typewriter scroll grid on the best LF25–LF34 body (scroll video).**
   - **Angle and mechanism:** unchanged from the body.
   - **Reference:** Kathy Miller m28568188379470484 (58 days), Receding Gums m1170916152032293 (19 days, #1 of 425), World Prepared m1122682037238913 for the pinned headline block, Jessica Bennett m1506300948035839 for the voiced cell.
   - **Cells:** typewriter at ~2.8 words/s; typewriter at ~4; one voiced cut at ~3 words/s on a dimmed hook-object still (body ≤9–10k for the ElevenLabs cap). Start with the headline in caps as the first block. Skip the notebook skin.
5. **MS30 One-line anti-sell with a shift-by-shift log (static, 5–8k).**
   - **Angle:** nurse at hour 8, or a retail lead in December.
   - **Mechanism trace:** the log shows the afternoon no longer falling apart; only then does she learn why (foam versus an arch that holds).
   - **Reference:** Metabolae m1757522315517439 (68 days) and Koprez m2542112076283008 (7.1k, 24 days, rank 5 of 1,029). Brand in line 1; results before mechanism; she tried it because of the guarantee.
   - The "complaint" must be a true, modest benefit. Firm on day one. No instant relief.
6. **MS31 First-week diary (static, 6–7k).**
   - **Angle:** the skeptical buyer between ordering and the first week ("did I just waste money again").
   - **Mechanism trace:** firm on day one because the arch holds its shape; what each day of the first week does and does not feel like.
   - **Reference:** Petmizer m1804981020477477 (191 days, rank 1 of 247). **Fetch and break down the body before briefing.**
   - Answers the 12-03 feedback guardrails directly (order from the size chart; firm, not soft).
7. **MS32 Counted out of the trip (static, 7–10k; Europe).**
   - **Angle:** Europe travel at 60+; someone decides she is too old for the walking.
   - **Mechanism trace:** day 2 is where soft shoes fail on cobblestones; hers hold.
   - **Reference:** Travel Insider m1583803093299338 / m1598258301679845 (104–114 days): the trip as a cost ledger, a public redemption scene, pairs bought for her travel companions inside the plot (which carries "buy 2 pairs + 2 free gifts").
   - A story, not another "5 shoes tested in Europe" ranking: three competitors launched that in five days.
8. **MS33 Matched pair (hook for a static or the MS28 video).**
   - **Angle:** nurse hour 8, or two sisters at a park day.
   - **Mechanism trace:** same age, same shift, same floor; the only difference is what the foam under each of them did by afternoon.
   - **Reference:** HIKE m1067875769161186 ("two women, both 74", 126 days, #1 of 1,404).
9. **MS34 The receiver becomes the giver (Christmas; 60–90 s video or 2–4k static).**
   - **Angle:** the gift for the woman who stands all day.
   - **Mechanism trace:** she is the one who finishes Christmas Day standing because the arch didn't flatten.
   - **Reference:** ComfoFeet m1035201359596135 (89 s, 36 days): the receiver testifies and then buys for others, and the CTA goes to the giver. OrthoShoe Solutions m1141661108542370 (60 days): the second pair goes to a named coworker.
   - Close on the Christmas Sale through Dec 31. No delivery-by-Christmas line.
10. **MS35 Number-gated opener (a hook cell for LF40's re-hook).**
    - **Angle:** whatever the proven body's angle is.
    - **Mechanism trace:** the number is one she already holds (hours on her feet, steps on a park day), and the advice changes at the hour the foam gives out.
    - **Reference:** Receding Gums body m1170916152032293 (19 days, #1 of 425).

**Notes for the 12-10 batch (LF35–LF44):**
- **LF35 (shuttle driver, travel test)** and any ranking format: the ranked-shoe and Europe-test formats are crowded in video this week. Keep the witness story forward and the ranking light.
- **LF39 (phone call with a retired podiatrist):** fine, but she should ask and check, not lecture. Expert-lecture narrators are what dies in footwear.
- **LF40 (re-hook):** add hook 33 (dated log), hook 30 (matched pair) or MS35 to the three planned openers.
- **Brief StefanBrain away from:** "What changed?" at the re-check; a 2–3 a.m. timestamp; the recliner; crying in a parked car; "nobody ever told me"; "first time in N years"; the cast analogy; a stranger asking about her shoes; the care-home brochure; the name written on a receipt or bulletin.
- **Belief-split beat:** only for balance and independence angles at 65+ (lesson 7). For the afternoon symptom, let swelling be true too (a compression-sock brand is now explaining "fine at breakfast, agony by 4" as fluid): the upper gives as feet swell, and the foam collapse is why the arch and heel hurt.

**Re-check dates:**
- **2026-12-14:** 7-day status of the 12-07 rows; 14-day status of the 11-30 rows; the 12-03 rows (11 days).
- **2026-12-16:** 30-day status of the 11-16 rows (the 21-day interim is in `status_30d`).

**Rows to watch:**
- HIKE "Damn these shoes" m1689502079454477 and the Buffalo body m2178371662760321
- HIKE's florist m2282934529162188 (does it pass 30 days?)
- Cuurt's 12.6–14.8k stories (do they pass 60?)
- Aerion's 17.8k cobblestone static m3628004414029635 and Everstride m1167361312473473
- Julie Anderson's witnessed trial m1502168591772090 (14 days on 12-08)
- Nuflos m1625813628608052 and Radiancy m4562317200713664 (14 days on 12-09)
- Kathy Miller's pace grid m1695377368791890 / m3957421034395667 / m1195681799783561
- North Ridge's voiced scroll m1454931349450104 and Radiancy's typewriter m4121138841523949
- the Primal Edge, Everly and Nature's Paw anti-sells
- the Orthora blog stories (mark ended at ~24 days if still unranked)

## Credits and access
- **Atria:** 332 billed calls (about 160 by the four research passes, 110 re-checks, about 50 ad fetches and a dozen searches). Balance 4,700 → 4,368 of 14,000; resets 2026-12-18. About 20 calls hit 429 rate limits and were not billed. Atria notes that a higher plan includes more MCP calls.
- **Paid transcription:** none used; transcripts were made locally.
- **Meta Ad Library:** HTTP 403.
- **Not done:** Petmizer's 191-day diary body was not fetched; several Orgatics scroll skins and the non-footwear short-caption runners were found by filters and not opened; three surviving scrolls were sampled for 90 seconds only.
