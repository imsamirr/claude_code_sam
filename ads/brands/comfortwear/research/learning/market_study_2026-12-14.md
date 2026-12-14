# Market study: other brands' long-form ads, 2026-12-14

This is the fifth weekly study. It builds on `market_study_2026-12-07.md` and does not repeat it. Its main job this week was the learning loop: last week's rows hit 7 days, the 11-30 rows hit 14, and several "launch-only" patterns from earlier weeks now have (or lost) their proof.

**Scope**
- **30 ads from 26 advertisers, logged in `hook_loop_bank.csv` with `date_found` 2026-12-14:**
  - 18 long-form statics, 2.2k to 26.0k characters (median ~14k)
  - 10 long videos, 111 s to 645 s (story dramas, voice-over B-roll, a 3D film, an AI talking head, a cartoon)
  - 1 typewriter scroll video (684 s and 908 s cuts of a 15.3k body)
  - 1 long-run reference body read in full for the first time (Petmizer, 197 days)
- **Launch window:** 2026-12-07 to 12-13 for 24 of them. Six are older ads logged as evidence: HIKE's 3D film (47 days), HIKE's school-secretary static (17 days), Luhxe's widow static (98 days) and its grandson-trip re-cut, Orthora's swollen-feet video, and Petmizer.
- **Brands:** HIKE (Fall Prevention Tips page), Orthora (2026 Best Work Shoes), ComfoFeet (Healthcare Heroes), Armadilo Aerion, Luhxe (Donna Miller), Auniva (Cholesterol Support Group, Julie Anderson), Healyn, Alpha Nutrition (Susan Miller, Mike Jackson), SmoothSpine (Janine Porter), Unikor, BoostLabs (Sarah Mitchell), Rosabella (Heart Health Project), Erae (Linsay), BioRoot, Noverly (Ashley Williams), Melasmin (MyDermaDream), Eloura (the former Sculptara "Dr. Amanda Kirsten" page), Rejuveen (Kathy Miller), Visiovance (Deborah Smith), Eloria (Loretta Brenner), Primal Remedies, Vibit Health, Cleantra (Linda Calloway), Petmizer (Joanne Hill), and a psychic-reading page (Marie Peterseon).
- **Step 2 (other ads per brand):** HIKE, Cuurt, Orthora, ComfoFeet, Aerion, Luhxe, Erae and Noverly pages were searched in Atria by advertiser. Cuurt launched nothing new long-form this week; its existing stories carry it.
- **Re-checks:** 157 earlier rows queried by id on the Open API (every row from 12-03 and 12-07, the 11-30 rows not already dead, and the 11-16/19/23/26 rows not already confirmed dead), plus 23 watch-list ads cited in last week's study but not in the bank.

**Sources and access**
- **Atria MCP and Open API.** The plan's included calls are used up, so every call was billed: **235 credits** (5,673 → 5,438; resets 2026-12-18). About 25 MCP searches and transcript reads, about 210 Open API ad reads. A few MCP calls hit 429 rate limits and were not retried.
- **Transcripts:** Atria's free transcripts for 6 videos. No paid transcription was used.
- **Frames:** ffmpeg stills of 7 videos were viewed (format and skin).
- **Meta Ad Library:** blocked again (HTTP 403), so Step 2 used Atria only.
- **Method notes:** "alive" means Atria saw the ad on 12-11 or later. Evidence is labelled **long-run** (14+ days for the ad or its body) or **launch**.

---

## The learning loop (Step 4): what survived

| Cohort | Age at check | Rows alive | Read |
|---|---|---|---|
| 11-16 (39 rows) | 28 days (30-day check due 12-16; interim in `status_30d`) | **6 (15%)**, down from 11 at 21 days | Orthora's 306 s video (32 d), Estella's scroll family (#1 of 967 at 134 d), TerraShell, Bear Balanced. |
| 11-19 (18) | 25 days | 3 | Nature's Paw 8.0k (206 d), Orthora page video (30 d, rank 6/27), a HIKE 900-char static (33 d). |
| 11-23 (27) | 21 days | 4 | Two Auniva bodies (16.9k and 19.1k) at 26 days, ranks 1–2; ComfoFeet insider ranking video at 62 days. |
| 11-26 (23) | 18 days | 3 | All three are Cuurt statics (57, 61 and 150 days). |
| 11-30 (51) | **14 days** | **8 (16%)** | Nuflos founder anti-sell (18 d, #1/111) and scam rebuttal (18 d, rank 4); Radiancy UTI (18 d, #1/260); World Prepared scroll (21 d, #1/89); Kathy Miller typewriter (65 d). |
| 12-03 (27) | 11 days | **13 (48%)** | 9 are Cuurt (5.7–17.8k, 23–41 days). |
| 12-07 (78) | **7 days** | **24 (31%)** | Includes 10 old long runners logged as evidence; of the 12-07 launches about 1 in 5 is alive. |

**By length, statics, whole bank (173 rows, alive on 12-14):** under 5k 6 of 27 (22%); 5–12k 16 of 64 (25%); 12–18k 10 of 53 (19%); 18k+ 4 of 29 (14%). **Footwear only:** under 5k 3 of 11; **5–12k 11 of 26 (42%)**; 12–18k 5 of 17 (29%); 18k+ 0 of 5.

**By format:** image 36 of 173 (21%), video 15 of 66 (23%), **scroll video 10 of 24 (42%)**.

**Watch rows from last week**

| Row | 12-14 | Read |
|---|---|---|
| HIKE florist m2282934529162188 (15.5k) | **alive at 30 days, rank 5 of 590**; its 15.9k sibling m1692056572535621 at 23 days, rank 10 | Past 30 days. The 14–16k lay insider static is proven in 65+ footwear. |
| HIKE secretary m1729743512047270 (14.6k) | **alive at 17 days, rank 3 of 590** | Second body on the skeleton past 14 days. |
| HIKE "Damn these shoes" m1689502079454477 (7.1k short cut); Buffalo mail carrier m2178371662760321 (13.4k) | **dead at 3 and 4 days** | The short cut of the HIKE skeleton died; so did one long front half. Not every world works. |
| Cuurt 12.6–14.8k stories | **alive at 57, 61 and 42 days** (ranks 15, 16, 13 of 522); 13.5k m1444993761107735 at 63 days | Three of them past 40 days. |
| Aerion 17.8k cobblestone static m3628004414029635; Everstride m1167361312473473 | dead at 6 and 3 days | Long cobblestone listicle-story did not hold. |
| Julie Anderson witnessed trial m1502168591772090 (17.8k) | **alive at 20 days, rank 7 of 332** | Hook 34 now has proof. |
| Nuflos anti-sell m1625813628608052; Radiancy UTI m4562317200713664 | **alive at 18 days, #1 of 111 and #1 of 260** | Both past 14 days. |
| Kathy Miller pace grid on one 22.6k body | **1,311 s cell (~3.0 w/s) alive at 10 days, rank 2 of 78; 3,019 s and 3,297 s cells (~1.2–1.3 w/s) dead at 3 and 5 days** | The slow cells lost. The 2.5–4.5 w/s band holds. |
| Typewriter gums scroll m1170916152032293 | last seen 12-07 at 22 days | Faded after 3 weeks at the top. |
| Chalkboard Psoriasis scroll m2545959452536698 | ended 12-09 at 29 days | Ran a month. |
| Jessica Bennett voiced scroll m1506300948035839 | ended 12-06 at 12 days; the 12-07 id m1027522720409031 alive at 7 days | Voiced scroll still only ~5 weeks of proof across ids. |
| North Ridge voiced scroll m1454931349450104 | last seen 12-09 at 16 days | |
| Metabolae anti-sell m1757522315517439 | seen 12-11 at 73 days (unranked) | Still on. |
| Primal Edge anti-sell port; Everly founder anti-sell; Nature's Paw anti-sell | dead at 4 days; alive at 8 days (rank 15 of 149); alive at 5 days (rank 169) | Ports of the anti-sell are mixed. |
| Orthora blog stories | ended 12-05 at 24 days | Confirmed. |
| Travel Insider m1583803093299338, m1598258301679845 | **alive at 121 days**, ranks 3 and 16 of 472 | |
| HIKE matched pair m1067875769161186 | **132 days, #1 of 1,281** | |
| ComfoFeet m2313734859148907; m1688291755543225 | **228 days**, rank 5; **178 days**, rank 14 of 86 | |
| Koprez m1789141772364566 (205 s video); Koprez anti-sell static m2542112076283008 | **35 days, #1 of 1,123**; **31 days, rank 5** | Koprez's anti-sell static is now past 30 days. |
| Petmizer diary m1804981020477477 | **197 days, #1 of 199** | Body read this week (lesson 3). |
| HIKE two brothers m1704145494388259 | seen once (11-28) | Dead; the matched pair's proof is HIKE's #1, not this film. |

---

## Top 10 lessons, ranked by evidence

### 1. "Counted out" now has a 98–119-day source, and the close everyone is copying comes from it
**Evidence (long-run):** Luhxe (a travel bag, page "Donna Miller"):
- m1612958897062530, 21.0k static, **ran 98 days** (08-05 to 11-11): a widow's friends give her place on the annual couples' cruise to someone else. "You have to understand." / "I smiled. I understand."
- m969732162789051, the same story as a 1,278 s video, **ran 119 days**.
- m1086814697663590, a 19.4k grandson-trip version ("Grandma's basically senile now"), ran 38 days; re-cut on 12-10 as a 111 s silent AI drama with the full 18.6k story in the caption (m2574246589764059, launch).

**How it is built:** a polite verdict from people she loves → one calm line of acceptance → she books the trip herself → the trip is told as a ledger of everyone else's trouble (fees, scraped luggage, creased dresses) → "she asked where I got it" → the close.

**The close:** three "If they've…" lines that mirror the verdict; "You need this bag. Not because it's beautiful. Though it is."; one image of the villain struggling; "That's not petty. That's just accurate."; a tally ("One bag. Ten days. Zero fees. Zero help from anyone."); "Your move."

**Where it went:** HIKE's fall page uses the same close on every body of its 30-day skeleton ("You need these shoes. Not because they are pretty. Though they are." … "Your move."), and a psychic-reading page used it on 12-10 (m1159443443802183). Primal Remedies' lost usher's badge (m2963808370666153, #1 of 34) is the same engine with a role instead of a trip.

**Why it matters:** last week's lesson 9 (Travel Insider, "counted out of the trip") was one advertiser. Now a second advertiser has 98 and 119 days on it, and our own category leader borrowed its close. Europe travel is our biggest lifetime angle. The engine fits it; the exact close wording is now spent (3+ advertisers in 4 niches).

### 2. HIKE's lay insider skeleton passed 30 days; its short cut and one front half died
**Evidence (long-run):** florist 15.5k **30 days, rank 5 of 590**; florist sibling 15.9k 23 days, rank 10; school secretary 14.6k **17 days, rank 3**; a fifth body (nursing home, 14.3k, m1152191300557878) launched 12-07 at rank 9. **Counter-evidence:** the 7.1k "Damn these shoes" cut died at 3 days and the 13.4k mail-carrier body at 4.

**What the survivors have that the dead two don't:** a narrator whose identity is a long-held *place* (42 years at the White House, 31 years at St. Mary's, the house on Maple Street); a "not one person ever thought to look down" line in the first three; the peer who "passed the name"; the Luhxe close. The dead 7.1k cut is the same back half without the place; the mail carrier is outdoors and on the move, not a place she belongs to.

**Why it matters:** the 14–16k cut is now our safest long-static length in 65+ footwear. The world has to be a place of belonging the narrator lost, not just a job.

### 3. The post-purchase diary is a 197-day body, and its build is a returns-reducer
**Evidence (long-run):** Petmizer m1804981020477477, 6.9k, **alive at 197 days, #1 of 199** (body fetched this week; last week's MS31 asked for it).

**Build:** brand in line 1 ("I ordered PetMizer on a Sunday night… and then I panicked") → "Let me tell you exactly what happened. Day by day. So you know what to expect." → arrival → day 1–4, each told against the day the old problem always came back → a week-1 before/after tally → weeks 2–4, one line each → **week 5: a new problem on a spot she didn't treat goes the old way, and that is when she understands** → refill → a **"What to expect if you just ordered" checklist** → **"Still there after 10 days?"**, which names a non-product cause and sends her to the vet → guarantee → a **split close** ("If you just ordered… take a breath." / "If you haven't ordered yet…"). It is one unbroken paragraph with no line breaks.

**Why it matters:** it lowers day-one expectations on purpose ("it barely has a scent… that's the whole point"), which is exactly our "firm, not soft" and size-chart problem. It is the longest-running static in this study, and nobody in footwear runs it.

### 4. Scroll videos: the pace band is confirmed by a same-body test, and skins have a ~3–4-week life
**Evidence (long-run):**
- **Pace test on one 22.6k body (Kathy Miller):** the ~3.0 w/s cell (1,311 s) is alive at 10 days, rank 2 of 78; the ~1.2–1.3 w/s cells (3,019 s and 3,297 s) died at 3 and 5 days. Her 22.7k cell at ~4 w/s (m2141614603393713) is at 64 days.
- **Skin lifetimes:** typewriter gums #1 for ~3 weeks then faded at 22 days; chalkboard ended at 29 days; Kathy Miller's typewriter body at 64–65 days; World Prepared's pinned-headline still #1 of 89 at 21 days; Estella's plain still #1 of 967 at 134 days.
- **Scroll format has the best survival in our bank:** 10 of 24 alive (42%) against 21–23% for statics and other videos.
- **Launch:** Kathy Miller launched a second pace grid on a new 15.3k body (3.96 and 2.99 w/s, ranks 11–12 of 78).

**Why it matters:** don't test below 2.5 w/s. Expect a paper skin to fade after 3–4 weeks and plan the next skin, not a new body.

### 5. The witnessed trial and the founder anti-sell both passed 14 days
- **Witnessed trial (hook 34):** Julie Anderson m1502168591772090, 17.8k, **20 days, rank 7 of 332**.
- **Founder anti-sell + scam rebuttal:** Nuflos m1625813628608052 (18 days, #1 of 111) and m2054824721887839 (18 days, rank 4).
- **Customer anti-sell in footwear-adjacent:** Koprez m2542112076283008, 7.1k, **31 days, rank 5 of 1,123**.
- **The anti-sell is escalating:** "Please don't buy PreserVision." (Visiovance m2549757735519776, a rival named in line 1; launch), Eloria's "fibro-dont-buy" landing page, BioRoot's "Please don't buy the cheap ones". The Primal Edge port died at 4 days.

**Why it matters:** both MS30 (anti-sell) and a witnessed-trial static are now proven forms. The anti-sell must stay about our own brand; naming a rival is where the market is going and where we don't follow.

### 6. A proven close or list travels across niches within weeks
- The Luhxe close → HIKE (fall page, every body) → a psychic page (lesson 1).
- HIKE's "three quiet warnings" caption (525 s video m1125913986736934, **47 days, rank 2 of 590**) → a supplement network's static 6.4k (Susan Miller m1456509166155399) and its 645 s talking head (Mike Jackson m1582502287232580) by 12-07.
- "And by the end of this, you're gonna be furious/pissed… three things happening right now" (hook 5) at three more advertisers this week (NaturaNoura, Healyn's gastroenterologist, Mike Jackson).
- "In Germany, we…" / a doctor met abroad at three more (Fungus Free Reset, Eloria ×2, one on an Alaska cruise).

**Why it matters:** by the time a structure shows long-run proof, its exact lines are already in other niches. Our briefs should carry the function (mirror the verdict, a tally, a numbered warning list), and StefanBrain should be steered off the wording.

### 7. The footwear video lane is still the deepest, and this week it was all runtime grids and cartoons
**Evidence (long-run):** HIKE's matched pair 363 s at **132 days, #1 of 1,281**; ComfoFeet 195 s at **228 days**; ComfoFeet's foam-goes-flat video at **178 days**; Koprez 205 s at 35 days, #1 of 1,123; Senior Health Insider (Bronoir) 293 s at 134 days; HIKE's 3D film (507 s, 7.6k caption) at **47 days, #1 of 590**.

**This week's launches:**
- Aerion: one 648-character caption under **9 cuts of 172–403 s**.
- Vibit / DIY Foot Pain: one plantar-fasciitis caption under 9+ ids of 106–146 s.
- ComfoFeet: a **1930s black-and-white rubber-hose cartoon** telling men 60+ that soft foam mutes ground feel (m1689615839472018).
- Orthora: a swollen-feet ranked video (m1703007427874692) that says our mechanism: "Memory foam molds to your 7 a.m. foot. By 3 p.m., you've got a different foot… It's not a size problem. It's a sinking problem." Plus a tonight self-test (the red lines) and a guarantee measured by the symptom ("if the dents are still there, send them back").

**Why it matters:** ship our voice-over scripts as 2–3 runtimes on day one. The cartoon slot (CREATIVE_LEARNINGS A.2) has a footwear precedent at 47 days. Orthora now owns "sinking"; our proof device must be our own.

### 8. The page that ran expert-lecture shoe ads switched to a lay nurse
**Evidence (launch, agrees with long-run rule 20):** the "Dr. Amanda Kirsten" page (Sculptara's three dead waves of expert-lecture shoe bodies) now runs an 11.4k first-person night-shift nurse story for a cosmetic (m2182711765679994, #1 of 3): "At 3:10 AM a patient sprayed me in front of a doctor, and what slid off my face is why I'm writing this." A coworker is the messenger.

**Why it matters:** it confirms the 12-07 reading from the other side: the advertiser that kept losing with experts abandoned the expert narrator. Nurse-world detail ("you walk in at 6:45 PM looking like a person and by 3 AM…") is exactly our nurse persona's world.

### 9. Insiders who see the residue, not the person
**Evidence (launches, 4 advertisers):** a washing-machine repairman who can tell which houses have a bed-wetter from the worn-out washer (Unikor m1482351236739142); a clinic's check-in weigher who sees 50 women a week (Noverly m2037102896961471, **#1 of 504**); a neurologist frying fish at the chippy (BioRoot m1929486321821836); a night-staff nurse who "knew the whole time" (HIKE m1152191300557878).

**Why it matters:** this is the "expert friend in person" reveal (CREATIVE_LEARNINGS B.6) without a lecture: the insider's proof is what they see every day. Our version: the person who sees worn-out shoes (a cobbler, a hospital locker room, the airport security tray, a church coat closet).

### 10. Symptom-by-clock is spreading, and the afternoon is being claimed by other mechanisms
- **The clock ladder:** "First the line is gone before your coffee. Then it's still there at lunch. Then one night… it never left." (Erae m1758516102360929, **#1 of 388** at 2 days.)
- **"Swollen by evening":** a drops brand tells our afternoon symptom as fluid ("By 4 PM every day, my ankles were gone… My shoes fit in the morning and cut into me by dinner", Cleantra m1819893629062621, rank 4 of 224) and closes on an honest ceiling ("Long days on my feet still show").
- **Orthora's swollen-feet video** (lesson 7) says foam sinking causes the dents.

**Why it matters:** "fine at breakfast, different by 3 p.m." is now a shared frame across shoes, supplements and skincare. Our clock test (loop 24) is the proof that keeps it ours; let swelling be true and keep foam collapse as the reason the arch and heel hurt.

---

## New hook, open-loop and bridge patterns (short quotes, research only)

**Hooks** (added to the playbook as 36–38)
- **36. Calm exclusion:** "We gave your spot to someone else. You have to understand." / "I smiled. I understand." (Luhxe m1612958897062530, 98 days; video 119 days.)
- **37. Lost role:** "They gave his head usher's badge to a boy he trained." (Primal Remedies m2963808370666153, #1 of 34; launch.)
- **38. Professional confession:** "I told women to sleep on their back for twenty years. Not one of them could." (Erae, #1 of 388; launch.) "I told other people to do that for 22 years. I was wrong." (Visiovance; launch.) An expert voice, so not for our narrators.
- **Also seen:** a hidden expert in an ordinary job (the chippy); a trade insider who sees residue (the washer); a reunion invitation as the deadline (Auniva ×2); "Call her Joyce. She isn't one woman. She's a composite." as line 3 (Rosabella).

**Open loops and devices** (added as loops 26–28)
- **26. Clock ladder of the symptom** (Erae).
- **27. Pass-it-on close:** "Joyce passed the name to me, so let me pass it to you." (HIKE m1729743512047270, 17 days, rank 3 of 590.)
- **28. Relapse on the untreated spot** (Petmizer, 197 days).
- **Also seen:** a weekly "thank you" that becomes the last line ("Mr Pinto still won't let me pay on a Friday. So I bring him a cake instead." BioRoot); a P.P.P.S. with a future date ("cochairing the 55th reunion with her in 2030", Auniva #1 of 143).

**Bridges and closes**
- **Mirror + tally close ("Your move.")**: source Luhxe (98–119 days); HIKE (30 days); now spent as wording.
- **"What to expect if you just ordered" + troubleshooting + split close** (Petmizer, 197 days).
- **Guarantee measured by the symptom:** "if the dents are still there, send them back" (Orthora; launch).
- **Re-check object at the close:** "Next time you're in that aisle, turn the bottle around." (Visiovance; launch.)
- **Measured brand position (18 statics):** median ~56% (0–99%); HIKE bodies 60–62%; brand-first forms 0–2%; article-link presells 76–99%. In the voice-over videos the product came at 45–70% of the runtime.

---

## What the long runners have in common (this week's evidence)
- **They are about what happens next, not about pain:** a trip taken anyway (Luhxe 98–119 days, Travel Insider 121), the first week after ordering (Petmizer 197), a game she didn't quit (Cuurt 42–150).
- **A place of belonging** for the narrator (HIKE's White House basement and St. Mary's office; Cuurt's courts).
- **A calm voice.** The 98-day Luhxe line is "I smiled. I understand." The fear-of-death bodies are still the ones dying.
- **The reader is told what to expect,** including what won't happen (Petmizer's day 1; HIKE's walk-to-the-mailbox trial; Cleantra's honest ceiling).
- **One body, many skins:** Luhxe static → 1,278 s video → silent drama; Kathy Miller static → typewriter → pace grid; HIKE film → four statics.

## What died fast
- **HIKE's short cut and the mail-carrier front half** (3–4 days) beside two 14–16k bodies at 17–30 days.
- **Slow scroll cells** at ~1.2–1.3 words a second (3–5 days) beside the ~3 w/s cell at rank 2.
- **Aerion's 17.8k cobblestone static** (6 days) and **Everstride's compression-sock story** (3 days).
- **First-id ports:** Primal Edge's anti-sell (4 days), Rosabella's witnessed-trial port (2 days), HIKE's two-brothers film (0 days).
- **The 11-16 cohort** fell from 11 alive at 21 days to 6 at 28 days: half of the three-week survivors still drop before day 30.

**Compliance flags this week (don't copy):** rivals named in the hook ("Please don't buy PreserVision"); named rivals with scores (Orthora's ranked video); "I broke my colon" shock injuries; anti-medication undertones and "medication deadline" urgency; sell-out and "small batches, 4–6 week wait" scarcity; seasonal-pause and "price goes up 20%" scarcity (Luhxe); fall statistics ("thousands of fall incident reports"); "orthopedic arch support" in ComfoFeet's caption; AI-generated people presented as real (Cleantra adds a disclosure; none was visible in the Alpha Nutrition talking-head frames we checked).

---

## Format fatigue (Jamil Rashid lens)

| Format | Spending in our niches (footwear, foot pain, 50+ mobility) | Scaling in other niches, not yet run by us | Proof |
|---|---|---|---|
| Short-caption voice-over video, 2–6 min, B-roll | **The main lane:** HIKE, ComfoFeet, Koprez, Bronoir, Aerion, Orthora, Vibit | n/a | **132–228 days** in footwear |
| Same caption × 9 runtimes | Aerion, Vibit (this week) | n/a | launches |
| Lay insider long static, 14–16k | HIKE fall page, Cuurt | cosmetics (the ex-Sculptara page) | **17–30 days (HIKE), 42–63 days (Cuurt)** |
| 3D Pixar-style film + VO | HIKE | n/a | **47 days, #1 of 590** |
| Vintage rubber-hose cartoon | ComfoFeet (new this week) | n/a | launch |
| "Counted out" trip/vindication static | none | **travel bags (Luhxe), passport holders (Travel Insider), psychic, skincare** | **98–121 days** |
| Same story as a long video / silent subtitle drama | none | Luhxe | **119 days** (long video); drama launch |
| **Post-purchase diary static** | none | Petmizer | **197 days** |
| Customer / founder anti-sell | Koprez (31 days) | Nuflos (18 d), Metabolae (73 d), Visiovance (rival-named, launch) | 18–73 days |
| Witnessed-trial long static | none | Auniva | 20 days |
| Typewriter scroll | none | Rejuveen, Orgatics ×2, Radiancy | 17–65 days; fades after ~3–4 weeks per id |
| Plain-still scroll | ComfoFeet (one test) | commodity in health | 134 days (Estella) |
| AI talking-head selfie, 10 min | none | Alpha Nutrition | launch |
| "N shoes ranked" video | **crowded:** Orthora (now swollen feet), ComfoFeet, Sculptara, BWS, ours | n/a | Orthora's ranked cut rank 16 of 27 at 3 days |
| Expert-lecture long static | gone from footwear | supplements (Healyn, Erae, SmoothSpine) | dies in footwear |

**Read:**
- **Fresh for us, with proof:** the counted-out trip story (with our own close), the post-purchase diary, the witnessed trial, the long video re-cut of a proven static.
- **Late:** ranked-shoe videos, the Luhxe close wording, "three quiet warnings", "In Germany", typewriter as a *new* look (still fine as our first skin, but plan the next one).
- **Drama / Pixar / song for women 45+** (CREATIVE_LEARNINGS A.2): HIKE's 3D film is the only footwear proof (47 days). Luhxe's silent drama is the cheapest way to put a proven caption under a drama.

## Creative-learnings lens, by ad
Per-ad hero mechanism, core emotion, reveal setup, situational-open-loop flag and format are in each row's `notes`. Across the 30:
- **Reveal setups:** the expert friend or peer **in person** leads again (Norm at coffee hour, the chippy neurologist, Dottie Mae at the reunion, a coworker on nights). The phone call is absent. Self-discovery belongs to the diary and anti-sell forms.
- **Core emotions in the long runners:** being counted out by people she loves (Luhxe, Travel Insider, Primal Remedies); belonging to a place (HIKE); relief from doubt after buying (Petmizer). Fear of death and shock injury sit in the launches that have no proof yet.
- **Situational open-loop hooks:** 15 of 18 statics. The exceptions are pattern hooks (anti-sell, diary, professional confession).
- **Angles trace to one mechanism:** HIKE (five front halves → "thick soft soles mute ground feel"), Luhxe (every story → "one bag means no help needed"), Kathy Miller (every skin → iron co-factors). Sculptara's page changed mechanism *and* product.

---

## Test ideas for Thursday 2026-12-17 (Comfort Wear)

**Offer:** Christmas Sale through Dec 31 (60% off, plus 2 free gifts when you buy 2 pairs); ready-to-paste swap for the New Year Sale (Jan 1–15, 40% off). Ads launched 12-17 will run into January, so every concept needs the swap.

**Claims:** 30-day money-back guarantee, 500,000+, HSA/FSA eligible, doctor- and podiatrist-recommended. No instant relief, no shipping speed, no fit promises, no scarcity we can't back.

**StefanBrain writes all copy.** These are briefs, not lines. **Hero mechanism (CREATIVE_LEARNINGS D):** soft foam compresses under body weight within hours, so by afternoon the arch collapses and the heel takes every step. Each script introduces the product with the reference's own device and names only the features that answer that script's enemy.

1. **MS36 Counted out of the trip (static, 12–15k; Europe or a cruise).**
   - **Angle:** a woman 60+ whose family or travel group quietly decides she can't keep up with the walking.
   - **Mechanism trace:** they judged her by the day-2 limp her soft shoes gave her; in a pair whose arch holds, day 2 is the day she out-walks them.
   - **Reference modelled:** Luhxe m1612958897062530 (21.0k, 98 days; video 119 days): polite verdict → one calm line → she books it herself → the trip as a ledger of everyone else's trouble → "she asked where I got it". Travel Insider (121 days) for the companions' pairs bought inside the plot (carries "buy 2 pairs").
   - **Close:** brief StefanBrain for a mirror-and-tally close *in our own words*; the Luhxe/HIKE wording is spent. No revenge on a named relative; the payoff is her walking, not their humiliation.
   - Replaces last week's MS32 with a stronger reference.
2. **MS37 First-week diary (static, 6–7k).**
   - **Angle:** the skeptical buyer between ordering and her first long shift.
   - **Mechanism trace:** firm on day one because the arch holds its shape; "the old pair always went flat by hour 6" is the day she watches.
   - **Reference modelled:** Petmizer m1804981020477477 (197 days, #1 of 199): brand in line 1; days told against the old failure point; week-1 tally; a relapse on the day she wore the old pair; a "what to expect if you just ordered" checklist (firm not soft, ordered from the size chart, the first long shift is the test); "still sore at day 10? see your podiatrist"; the guarantee; a split close.
   - This is MS31 with the body now broken down; it also answers the 12-03 feedback guardrails.
3. **MS38 HIKE-style lay insider, 14–16k, with a place she belonged (static).**
   - **Angle:** 30 years in one place on her feet (a hospital unit, a school cafeteria, a church kitchen, a department store floor) and what the people there knew about shoes.
   - **Mechanism trace:** the veterans of that place could tell by mid-shift whose shoes had gone flat.
   - **Reference modelled:** HIKE florist m2282934529162188 (30 days, rank 5 of 590) and secretary m1729743512047270 (17 days, rank 3): features described before the name, the peer who passes the name on (loop 27), the brand at ~60%. **Not** the short cut (the 7.1k died at 3 days).
4. **MS39 Witnessed trial (static, 12–17k).**
   - **Angle:** a husband or daughter watches the nurse/teacher in the family wear the new pair for one week of shifts.
   - **Mechanism trace:** the witness notices the change at the hour the old foam used to give out (where she sits down, when she takes them off in the car).
   - **Reference modelled:** Julie Anderson m1502168591772090 (17.8k, 20 days, rank 7 of 332): "[Spouse] tried [X] to see if it could… I watched every day of it." Witness-buyer offer ("one for her, one for her sister").
5. **MS40 Long video re-cut of our best LF static (video).**
   - **Angle and mechanism:** unchanged from the body.
   - **Reference modelled:** Luhxe's 21.0k static (98 days) → 1,278 s video (119 days), and its 111 s silent AI drama with dialogue subtitles over the full caption (m2574246589764059). Cells: (a) a 90–120 s music-only drama of the hook scene with the full LF caption; (b) the typewriter scroll at ~3 w/s (MS29). Never below 2.5 w/s (lesson 4).
6. **MS41 Voice-over runtime grid (2–4 min, caption ≤650 chars).**
   - **Angle:** "fine at breakfast, different by 3 p.m." for women who stand all day.
   - **Mechanism trace:** a clock ladder of the symptom (loop 26), then the clock test as proof (loop 24).
   - **Reference modelled:** ComfoFeet m1688291755543225 (178 days) for the clock test; Aerion's 9-runtime grid for the launch plan (ship 150 s, 210 s and 300 s of one script). Not Orthora's ranked rivals or its "sinking" line.
7. **MS42 The insider who sees worn-out shoes (static 4–7k, or a hook cell for an existing body).**
   - **Angle:** a cobbler, a hospital locker-room attendant, or a church volunteer who sorts the coat-room shoes.
   - **Mechanism trace:** they see the flattened heels and collapsed arches every week and know which brands go first.
   - **Reference modelled:** Unikor m1482351236739142 (the washer repairman) and Noverly m2037102896961471 (#1 of 504): the insider's proof is what they see every day, not a credential. Launch evidence only, so test it as a hook cell on a proven body first.
8. **MS43 Lost role (hook for a static or a 60–90 s drama).**
   - **Angle:** the charge nurse moved to the desk, the tour guide put on the bus, the grandmother told to sit out the family's Christmas walk.
   - **Mechanism trace:** they decided she couldn't stand the shift or the walk; what was failing by the afternoon was the foam.
   - **Reference modelled:** Primal Remedies m2963808370666153 (319 s, #1 of 34; launch): a dated holiday deadline, a peer messenger at coffee hour, the replacement who comes to ask her. Launch evidence; pair it with a proven back half.

**Notes for the 12-17 batch:**
- **Brief StefanBrain away from:** the Luhxe/HIKE close wording ("Not because they are pretty. Though they are." / "That's not petty. That's just accurate." / "Your move."); "three quiet warnings"; "by the end you'll be furious… three things"; "In Germany" or a doctor abroad; "Let me back up."; plus last week's list (the 2–3 a.m. timestamp, the recliner, crying in a parked car, "nobody ever told me", the cast analogy, a stranger asking about her shoes, the care-home brochure).
- **Never name a rival in an anti-sell line,** and no ranked rivals with scores.
- **Short cuts of the HIKE skeleton died;** if a concept is modelled on it, keep the 14–16k length and the place of belonging.
- **New Year swap:** every concept launched 12-17 needs a 40%-off version for Jan 1–15.

**Re-check dates:**
- **2026-12-16:** 30-day status of the 11-16 rows (28-day interim is in `status_30d`).
- **2026-12-21:** 7-day status of the 12-14 rows; 14-day status of the 12-07 rows; the 12-03 rows at 18 days.

**Rows to watch:**
- HIKE florist m2282934529162188 and secretary m1729743512047270 (do they pass 45 and 30 days?); HIKE nursing-home body m1152191300557878
- Luhxe's silent drama m2574246589764059 (does the drama skin hold a proven caption?)
- Kathy Miller's new pace grid m2209305266289118 / m1707705537643368 (3.96 vs 2.99 w/s)
- Aerion's 9-runtime grid (which runtime survives?)
- Orthora's swollen-feet video m1703007427874692 and ComfoFeet's rubber-hose cartoon m1689615839472018
- Visiovance's rival-named anti-sell m2549757735519776
- Noverly's insider m2037102896961471 (#1 of 504) and Erae's clock ladder m1758516102360929 (#1 of 388)
- Julie Anderson m1502168591772090 (30 days on 12-23)

## Credits and access
- **Atria:** 235 billed calls (5,673 → 5,438; resets 2026-12-18). About 210 were Open API ad reads for re-checks and full bodies; about 25 MCP searches, resolves and transcript reads. Atria notes that a higher plan includes more MCP calls.
- **Paid transcription:** none.
- **Meta Ad Library:** HTTP 403.
- **Not done:** full bodies were read for 30 ads but only sampled (first/last ~700 characters plus brand position) for most; the Luhxe 1,278 s video was not watched; the Aerion and Vibit runtime grids were seen in search rows only.
