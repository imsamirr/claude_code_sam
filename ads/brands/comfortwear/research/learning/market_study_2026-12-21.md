# Market study: other brands' long-form ads, 2026-12-21

This is the sixth weekly study. It builds on `market_study_2026-12-14.md` and the 2026-12-20 ten-story breakdown, and does not repeat them. The big news this week is in our own category: **HIKE took its 30-day lay-insider skeleton and scaled it.** On one day it launched four new worlds on a second page, put the skeleton on a third page, and launched two new 3D films. The learning loop also killed almost every novelty format from last week.

**Scope**
- **32 ads from 24 advertisers, logged in `hook_loop_bank.csv` with `date_found` 2026-12-21:**
  - 23 long-form statics, 2.6k to 24.2k characters (median ~12k)
  - 6 long videos, 290 s to 784 s (three 3D Pixar-style films, a voiced memoir, an animated history lesson and a third-person day log)
  - 1 typewriter scroll video (759 s, 12.2k)
  - **20 of the 32 are health & wellness outside footwear:** supplements (kidney, blood sugar, neuropathy, gut ×3, iron, liver, cacao for the brain), pet supplements ×2, a seat cushion ×2, leak-proof underwear, a back device, a night patch and an oral supplement. One non-health (an RV pouch) is logged as a format reference.
  - **12 are footwear or foot comfort:** HIKE ×10 across 5 pages, Dr. Woof Apparel (travel socks) and Konjoun (toe-pocket barefoot shoe).
- **Launch window:** 2026-12-13 to 12-20 for all 32.
- **Step 2 (other ads per brand):** HIKE's Your Health Journal, 2026 Best Work Shoes (Orthora), Caregiver Today (Volosso), Riverside Veterinary Clinic and Receding Gums Reset (Orgatics) were searched by advertiser in Atria. ComfoFeet, Fall Prevention Tips and Golden Years Solutions came in through the tracked-advertisers search. Cuurt cannot be resolved by name in Atria, so it was re-checked by ad id (9 statics alive).
- **Re-checks:** 91 earlier ids read on the Atria Open API (every bank row not already dead), covering 30+ watch-list brands. Their `status_7d`/`14d`/`30d` cells are filled.

**Sources and access**
- **Atria:** about 20 MCP calls (searches, resolves, free transcripts) and about 130 Open API ad reads. The plan has a monthly allowance again (core plan: 1,200 API calls and 600 MCP calls; 15,998 AI credits at the start of the run). There were two MCP 429s, which were not retried.
- **Paid transcription:** none. The one untranscribed video (the gum typewriter scroll) is all on-screen text, so its caption is the script.
- **Frames:** ffmpeg stills of 3 videos and the main images of 8 statics were viewed.
- **Meta Ad Library:** HTTP 403 again, so Step 2 used Atria only.
- **What "alive" means:** Atria saw the ad on 12-18 or later. Evidence is labelled **long-run** (14+ days for the ad or its body) or **launch**.

---

## The learning loop (Step 4)

| Cohort | Age | Alive | Read |
|---|---|---|---|
| 11-16 (39) | 35 days | 6 (15%) | Estella scroll family (#1 of 639 at 141 days), Orthora 306 s video (39 d), TerraShell (37 d), Bear Balanced (41 d). |
| 11-19 (18) | 32 days | 3 | Nature's Paw 8.0k (**214 d**), Orthora page video (35 d), a HIKE 900-character static (38 d). |
| 11-23 (27) | 28 days | 4 | **Auniva Nerve 19.1k at 34 days, #1 of 108; Auniva Jessica Bennett 16.9k at 33 days, rank 3 of 203**; TrueForm (34 d); ComfoFeet Healthcare Heroes (70 d). |
| 11-26 (23) | 25 days | 3 | All Cuurt (64, 68 and 157 days). |
| 11-30 (51) | 21 days | 5 | Radiancy 12.9k (25 d, #1 of 293), Balmve (28 d, #1), World Prepared scroll (29 d, #1 of 94), Root Revive (24 d), Orthora static (22 d). **Nuflos' anti-sell pair died at 18 days.** |
| 12-03 (27) | 18 days | **13 (48%)** | 10 Cuurt statics (25–48 days), Orthora, Koprez, NuraCalm, ComfoFeet. |
| 12-07 (78) | **14 days** | **16 (21%)** | Auniva 20.1k and 22.1k (18–20 days, both #1), Everly 11.1k, two Nature's Paw bodies, Petmizer fogger 14.9k, three Orgatics scrolls (15–28 days, ranks 3–4 of ~1,000), Koprez anti-sell (38 d), four Cuurt (52–68 d). |
| 12-14 (30) | **7 days** | **13 (43%)** | HIKE nursing-home 14.3k (13 d, rank 7 of 936), HIKE 3D film (**54 d, #1 of 936**), Auniva cholesterol 19.7k (#1), Healyn 20.6k (rank 2), SmoothSpine 6.1k (#1), Melasmin 19.1k, BoostLabs 22.4k (relaunched on new ids 12-19), Petmizer (**204 d, #1 of 221**). |

**Whole bank, alive on 12-21 (325 rows):** image 42 of 192 (22%), video 15 of 76 (20%), scroll video 6 of 25 (24%). **Footwear statics by length:** under 5k, 3 of 11; 5–12k, 11 of 23 (48%); **12–18k, 7 of 15 (47%, up from 29% last week)**; 18k+, 1 of 1. The long footwear static is no longer the fragile cell: HIKE and Cuurt are holding it.

**Rows we were watching**

| Row | 12-21 | Read |
|---|---|---|
| HIKE florist m2282934529162188 (15.5k) | **37 days, rank 4 of 936** | Past 30 days and still climbing (rank delta −5 over 30 days). |
| HIKE secretary m1729743512047270; nursing home m1152191300557878 | last seen 12-18 at 22 days; **13 days, rank 7** | Three bodies on the skeleton now have 13–37 days. |
| HIKE 3D film m2635021410284670 | **54 days, #1 of 936** | The film format is HIKE's top ad (lesson 2). |
| Luhxe silent drama m2574246589764059 | **dead at 3 days** | A long caption under a silent AI drama is not proven. Downgrade MS40 (a). |
| Kathy Miller pace grid (3.96 / 2.99 w/s); her 22.7k typewriter body | dead at 5 days; last seen 12-13 at **65 days** | One typewriter body lasted about two months. |
| Aerion 9-runtime grid; Vibit grid | dead at 7 and 3 days | Runtime grids on a short caption did not hold. Downgrade MS41's grid. |
| ComfoFeet rubber-hose cartoon m1689615839472018 | dead at 9 days | The cartoon slot belongs to HIKE's 3D film (54 days), not the vintage cartoon. |
| Orthora swollen-feet ranked video m1703007427874692 | 10 days, rank 11 of 29 | Alive. Orthora's page now leads with a 70% clearance static (#1 of 29). |
| Noverly insider m2037102896961471 (#1 of 504); Erae clock ladder m1758516102360929 (#1 of 388) | **dead at 3 days each** | Week-one #1 rank is not evidence, again. |
| Visiovance rival-named anti-sell m2549757735519776 | 7 days | Alive, unranked. |
| Julie Anderson witnessed trial m1502168591772090 | not re-read this week (30-day check due 12-23); sibling Auniva bodies are #1 at 18–34 days | |

---

## Top 10 lessons, ranked by evidence

### 1. HIKE scaled its 30-day lay-insider skeleton: four new worlds in one day, a third page, a new product angle
**Evidence (long-run + launches):** the florist body is at **37 days, rank 4 of 936**, and the nursing-home body at 13 days, rank 7. On 12-19, HIKE's **Your Health Journal** page launched the same skeleton in three new worlds, each on 3–4 ids:
- Walt Disney World cast member, 17.1k (m1695824521896356)
- small-town hair salon, 16.5k (m1789415892139921)
- flight attendant, 15.1k (m3126672794343505)

On 12-20, **The Grounding Journal** (HIKE's checkout) ran it as a Jones Beach lifeguard selling grounding and mood, 6.1k (m1039640775868885). Brand position is 52–64% in all of them.

**What changed inside the skeleton:**
- **The angle moved from falls to knees and mood.** The mirror close became three "If your knees…" lines, each mapping one feature to one symptom.
- **The salon world is the closest yet to our personas:** a woman who stood all day for a living, in no famous place.
- **The messenger is now a stranger whose shoes the narrator recognises.** At Epcot, the narrator stops a grandmother pushing a stroller: "Where did you get those shoes?" It is the reverse of last week's "a stranger asks about her shoes".
- **The "lost and found" bridge stays:** the maker closed, she rationed two pairs, and the stranger's shoe is the reunion.

**Why it matters:** this is the strongest scaling signal a footwear competitor has sent in six weeks of studies. A body past 30 days was ported into 4 worlds and 2 new pages in 48 hours. Our equivalent is non-negotiable 11 done at speed: once one of our LF bodies passes the bar, brief 3 worlds of it for the same day.

### 2. HIKE's top ad is a 3D Pixar film, and HIKE is making more of them
**Evidence (long-run):** 3D film m2635021410284670, 507 s, **54 days, #1 of 936**.

**This week's launches:**
- Fall Prevention Tips ran two new 3D films with word-by-word burned captions:
  - "I moved to Japan at 62 with bad feet" (341 s, 5+ ids from 12-17, a 394 s "bad balance" variant on 12-19, ~2.7 w/s against the caption)
  - "I put my father in a nursing home. He had promised my mother he would die in their kitchen" (784 s, ~2.3 w/s, rank 119 at 1 day)
- An animated "history lesson" in chapters (306 s, 4+ ids).
- Golden Years Solutions ran a voiced memoir (470 s).

**Why it matters:** CREATIVE_LEARNINGS A.2 says women 45+ over-index on drama and Pixar-style story films. In 65+ footwear that is now the category leader's #1 ad and its main video bet. The other cartoon and drama skins died this week: ComfoFeet's rubber-hose cartoon at 9 days, Luhxe's silent drama at 3. So our video test should be the 3D film with voice-over and burned captions, not a silent or vintage skin.

### 3. Foam physics is selling in another category: "you cannot solve this problem with softness"
**Evidence (launch, from an advertiser with long-run proof):** Volosso, writing as Caregiver Today. Volosso's earlier ER-nurse body ran 284–306 days (11-16 study).
- **m1487215600285154** (8.4k, #1 of 25): the wound-care nurse tells the daughter "sitting in that recliner, even with a foam pillow, is like… sitting on a concrete block… The flimsy foam just flattens out completely," and "You cannot solve this problem with softness."
- **m3351844085014663** (10.9k, #2): a durable-medical-equipment coordinator says "not a single post-surgical senior… was allowed to touch ordinary polyurethane foam." The price gap: hospitals spend $5,000–12,000 on a bed, then send patients home "to sit on $20 foam".

**Why it matters:** this is our hero mechanism (CREATIVE_LEARNINGS D: soft foam compresses under body weight within hours), told by a seating brand with the reveal setup we like (an expert appointment). It carries over almost one to one:
- an adult daughter as the narrator
- a professional who explains why soft isn't safe
- what the hospital itself uses vs what we buy at home (our $300 orthotics anchor)
- an honest ceiling ("a cushion cannot replace a wound care team")

The wording is theirs. Our version needs our own proof device (the thumb test, the clock test).

### 4. Thirty-day survivors are long, lay and witnessed
**Evidence (long-run):**
- **Auniva:** 19.1k at 34 days (#1 of 108), 16.9k at 33 days (rank 3), 20.1k and 22.1k at 18–20 days (both #1)
- **HIKE:** florist 15.5k at 37 days
- **Cuurt:** 9 statics at 25–68 days, plus a 5.2k at 157 days
- **Petmizer** at 204 days, Nature's Paw 8.0k at 214

**Counter-evidence:** Nuflos' founder anti-sell and scam rebuttal both ended at 18 days, after 18 days at #1 and rank 4.

**Why it matters:**
- The bodies that pass 30 days are lay or witness stories at 15–22k (wellness) and 5–16k (footwear).
- The founder anti-sell is a 2–3-week format, not a 30-day one: of its forms, only Koprez's customer anti-sell (38 days) is still alive.
- Keep MS30 (anti-sell) as a hook cell, not a program.

### 5. Last week's novelty launches nearly all died within 3–9 days
**Counter-evidence (launches):**
- Noverly's insider (#1 of 504) and Erae's clock ladder (#1 of 388): 3 days each
- the ex-Sculptara night-nurse story: 3 days
- Luhxe's silent drama: 3 days
- Kathy Miller's pace grid: 5 days
- Alpha Nutrition's AI talking head and static: 6–7 days
- ComfoFeet's rubber-hose cartoon: 9 days
- Aerion's and Vibit's runtime grids: 7 and 3 days
- Primal Remedies' lost role, Cleantra, Eloria and Unikor: 0–3 days

**Why it matters:**
- A week-one #1 rank is not evidence (already non-negotiable 4). Several of last Thursday's test ideas leaned on launch-only references, so they need re-sorting:
  - **Downgrade:** MS40 (a), the silent drama; MS41's 9-runtime grid; MS42, the insider who sees worn shoes, which stays a hook cell only; MS43, the lost role.
  - **Keep:** MS36 counted out (98–119 days), MS37 diary (204 days), MS38 HIKE insider (37 days), MS39 witnessed trial (Auniva bodies, 18–34 days).

### 6. Time-ledger structures are this week's common thread in wellness
**Evidence (launches, 5 advertisers):**
- **Age by age:** Luvana's 24.2k leak-underwear story (m1170722532434402) has a header for each year of decline: "Age 50… Age 51…". The narrator says why: "I'm writing this down the way it happened, year by year. Because I wish someone had shown me this when I was 50."
- **Third-person projected diary:** Noverly's 290 s video, "He's 54… This is what would happen if he took [it] for 30 days. Day 1… Day 3… Day 30", with a reading every day.
- **"Fourteen years of…" ×6** as the failed-fix list: BoostLabs 22.4k, relaunched on new ids after 10 days alive.
- **"Day three. Four o'clock."** on three trips: Dr. Woof, Lisbon/Rome/Tokyo, 4.3k.
- **Every evening / afternoons:** Michelle Dawson's dog-itch post, 4.9k (#1 of 17).

**Why it matters:**
- Time is how the foam mechanism shows itself: hour 6, day 3 of a trip, the year it got worse.
- An age ledger ("at 48 my feet gave out at hour 10; at 53, by hour 6") is the clock test (loop 24) stretched over a life.
- These are launches. Use them inside proven skeletons (counted out, the diary), not as the whole engine.

### 7. The insider of a *place* keeps spreading beyond HIKE
**Evidence:**
- **Long-run, same family:** Auniva bodies at 30+ days. The Nerve body is #1 at 34 days.
- **Launches:**
  - a dialysis nurse who "used to ask every new dialysis patient the same thing… After roughly 10,400 patients… I stopped asking" (Auniva North Ridge m1735937831294765, **#1 of 525**)
  - a JFK museum docent with Rose Kennedy's index card (YouthRite m4806099622942246, rank 2 of 127)
  - an RV storage-lot owner who "can walk the rows in March and tell you which rigs…" (m1502987998710387, #1 of 53)
  - HIKE's lifeguard

**Why it matters:**
- The insider's proof is a count or a habit seen over years in one place, never a credential.
- Our nurse, teacher and hospital personas already live in such places. The hospital unit, the school, the cruise ship and the salon all fit.

### 8. A grandchild's verdict is the trigger, and the grandchild's line is the payoff
**Evidence (launches across 4 advertisers):**
- "Grandma's house smells like pee." (Luvana)
- "Grandma, why do you wear one too?" (Elvera, whose original body ran 198 days)
- "Mimi, why you crying?" (Auniva Blood Sugar Journal, #1 of 237), paid off in the last P.S.: "Mimi, you don't got anything in your eye anymore."
- "Nana, how come you just sit now?" (HIKE Disney)

**Why it matters:** grandkids is one of our listed angles (CREATIVE_LEARNINGS D). The device is a child's exact words, planted early and paid off as the last line. It is gentler than the death and fall openers that keep dying, and it matches rule 10.5: desirable stakes over humiliation.

### 9. Footwear's argument is now crowded from both sides; keep our proof device distinct
**Evidence (launches + long-run):**
- **HIKE names rivals:** its animated lesson opens "Crocs gave you clenched toes. Skechers gave you weak feet. Hokas gave you the wobble." A 19.1k advertorial blames "$140 New Balance sneakers" for a father's fatal fall.
- **Konjoun attacks barefoot from one step further:** "You were right to go barefoot. You just didn't go far enough."
- **Orthora** has moved to a 70% clearance static and short copy:
  - "My shoes felt fine… until hour 6" (39 days, rank 3 of 29)
  - "soft is only how a shoe feels before you stand in it" (m1581965193687835, 22 days, rank 7)

**Why it matters:**
- "Hour 6" and "soft only lasts until you stand in it" are now said by Orthora at 22–39 days. They are our mechanism in a rival's words.
- Konjoun shows the belief-split beat (rule 18) works as a whole ad: agree with the reader's last decision, then show the step she missed.
- Never name rivals, and never use fall deaths (both are compliance flags).

### 10. The typewriter scroll lives about two months per body; the pace band holds
**Evidence (long-run):**
- Orgatics' gum typewriter scroll m1911926843140592: 759 s over a 12.2k caption, **2.77 w/s, #1 of 460**.
- Its 22.7k sister-story scroll (985 s, ~2.4 w/s): 48 days, rank 12.
- Kathy Miller's typewriter body ended at 65 days.
- Estella's plain scroll is still #1 at 141 days.
- Orgatics' psoriasis and mucus scrolls are at 19–28 days, ranks 3–4.

**Why it matters:**
- The 2.4–3.0 w/s band is confirmed again.
- Plan a new skin per body at about 8 weeks, not 3–4 (last week's estimate was too short for the typewriter).

---

## Health & wellness outside footwear: what they ran and what carries over

| What they ran | Who (ids, run data) | Carry-over to Comfort Wear |
|---|---|---|
| **Foam physics + a hospital insider** ("concrete block", "you cannot solve this problem with softness", $5–12k beds vs $20 foam) | Volosso / Caregiver Today m1487215600285154 (#1), m3351844085014663 (#2); Volosso's earlier ER body 284–306 d | Our mechanism, with an appointment reveal. An adult daughter or a nurse narrator; a podiatrist character explains why soft isn't support; the orthotics price anchor. **MS45.** |
| **Long lay or witness stories with a P.S. ladder** (Auniva 17–22k) | Auniva Nerve 19.1k at **34 d #1**; Jessica Bennett 16.9k at **33 d**; Blood Sugar Journal 18.8k (#1/237); North Ridge 18.3k (#1/525) | 15–20k is safe in this family when the narrator is lay and the details are local (Dothan, the okra napkin). Long cut = more story, not more pitch. |
| **Age-by-age ledger** | Luvana m1170722532434402 (24.2k, launch) | "The hour my feet gave out, year by year". **MS46.** |
| **Third-person 30-day projection** | Noverly video m1154361207205072 (launch, gone in 3 days) | A diary with no testimonial claim: "This is what a shift would look like…". Hook cell only. |
| **Grandchild's words as trigger and payoff** | Luvana, Elvera (original ran 198 d), Auniva (#1/237), HIKE | **MS50**, a hook and close cell on a proven body. |
| **Insider of a place, proof = a count over years** | Auniva North Ridge (10,400 patients), YouthRite docent, RV storage lot | The nurse who has watched 30 years of shift changes; the cruise-ship crew; the school cafeteria. |
| **Begging hook + safety P.P.S.** | Riverside Vet m1434634812075192 (#1 of 1,090); same page's 24.3k unlikely-messenger story at **114 d** and 20.0k dewormer rant at **121 d** | The P.P.S. defuses "are you telling me to stop?" ("I'm not telling you to stop anything your vet gave you"). Ours: "keep your orthotics if your podiatrist prescribed them". The unlikely messenger (the kid who pulls the weeds) is the HIKE stranger in a pet story. |
| **Result-first "good problem"** | Nivara m1103696526012601 ("My doctor just told me my ferritin is 'too high'", 4.7k, #1 of 74) | A happy-problem opener: her shift partner complains she no longer sits down at break. Hook cell. |
| **Forum-post voice, brand held to an EDIT line** | Uvola m2390590551784820 (rank 2 of 1,838), Pupganics (#1 of 17) | A short native cut with no story arc. Not for our main cells (our evidence favours stories). |
| **Typewriter scroll from an expert voice** | Orgatics gums (#1 of 460, 2.77 w/s); 22.7k sister story 48 d | Our typewriter cell stays (MS29); pace 2.5–3.0 w/s. |

**Wellness claims never carry over:** dialysis, A1C, parasites, "medication deadline", fall deaths and "sells out / harvested once a year" scarcity all stay theirs.

---

## New hook, open-loop and bridge patterns (short quotes, research only)

**Hooks (added to the playbook as 39–43)**
- **39. Result-first good problem:** "My doctor just told me my ferritin is 'too high.'" (Nivara, #1 of 74; launch.)
- **40. Grandchild's verdict:** "Ava… told her mom Grandma's house smells like pee." / "Grandma, why do you wear one too?" (Luvana, Elvera; launches; Elvera's original ran 198 d.)
- **41. Physics reframe of the comfort object:** "sitting in a favorite recliner is like sitting on a concrete block." (Volosso, #1 of 25; launch; the advertiser has 284–306-day bodies.)
- **42. Glamorous insider memoir:** "Washington, D.C. 1981. I was 25, single, ambitious…" / "I knew who was having affairs…" (Golden Years Solutions m3964842370329432, HIKE; launch.) The voice is fun and flirty ("darling"), never fearful.
- **43. One step past the trend:** "You ditched the cushioned shoes… So you went barefoot. And your knees still ache." (Konjoun; launch.)

**Open loops (added as loops 29–31)**
- **29. Age ledger:** one header per year of decline; the loop is "what I wish I'd known at 50" (Luvana).
- **30. Third-person projection log:** "This is what would happen if he…" with a reading every day (Noverly).
- **31. A loop left open on purpose:** "And yes, that gentleman was there, but that's another story." (Golden Years Solutions.) A small personal loop the ad never closes, so the narrator feels real.

**Bridges and closes**
- **The narrator recognises the shoe on a stranger** and asks (HIKE Disney, on the 37-day skeleton).
- **"If your knees…" feature-to-symptom mirror:** each line names one feature and the symptom it answers (HIKE ×4 worlds).
- **Safety P.P.S.:** "I'm not telling you to stop anything your vet gave you. Ask her…" (Riverside, #1 of 1,090).
- **Brand only in an "EDIT:" line at 96%** (Uvola).
- **The last line mirrors the hook:** "I wasn't old. I was blocked." (Elvera.)
- **Homework relapse test as the CTA:** "wear them for one week… then put your old foam shoes back on for one hour." (HIKE animated lesson; loop 20/28 as the call to action.)
- **Measured brand position (23 statics):**
  - median ~60% (range 1–97%)
  - HIKE insider worlds 52–64%
  - Auniva 53–61%
  - article presells and EDIT forms 80–97%
  - anti-sells at 1%
  - in the 3D films, the product comes at 49–64% of the runtime

---

## What the long runners have in common (this week's evidence)
- **A lay narrator inside a place or a family:** HIKE florist (37 d), Auniva nerve and pomegranate bodies (33–34 d), Cuurt courts (25–157 d), Petmizer kitchen (204 d), Nature's Paw (214 d).
- **One body, many worlds or skins:**
  - HIKE: florist → secretary → nursing home → Disney, salon, flight attendant, lifeguard; and film → more films
  - Riverside: weeds-kid story and dewormer rant, both 114–121 d
  - Orgatics: three conditions on one typewriter skin
  - BoostLabs: the same 22.4k relaunched on new ids
- **Calm, local detail and a named loved one.** No long runner this week opens on a death.

## What died fast
- **Every novelty format from last week** (lesson 5): silent drama, rubber-hose cartoon, runtime grids, AI talking head, insider-who-sees-residue, clock ladder, lost role.
- **Founder anti-sell** at 18 days (Nuflos ×2).
- **A pace grid** at 5 days (Kathy Miller, again).

**Compliance flags this week (don't copy):**
- named rival shoes (Crocs, Skechers, Hoka, New Balance)
- a father's death from a fall, and fall statistics
- invented scientists and studies ("Dr. Richard Ashworth", "Cambridge 2011")
- a stale seasonal offer ("Spring sale" in December)
- "medication deadline"
- sell-out and "harvested once a year" scarcity
- parasite and detox claims
- profanity in line 1
- "I've f*cked 600 married men" shock hooks

---

## Format fatigue (Jamil Rashid lens)

| Format | Spending in our niche (footwear, foot pain, 50+ mobility) | Scaling in other niches, not yet run by us | Proof |
|---|---|---|---|
| **Lay insider long static, 15–17k, place of belonging** | **HIKE: 7 bodies, 3 pages, 4 new worlds this week**; Cuurt | Auniva (nurse insider), YouthRite (docent) | **37 d rank 4 (HIKE); 33–34 d (Auniva)** |
| **3D Pixar film + VO + burned captions** | **HIKE: #1 ad (54 d) + 2 new films this week** | rare elsewhere | **54 d #1 of 936** |
| Voiced memoir over AI footage, "darling" voice | HIKE / Golden Years (new) | n/a | launch |
| Short-caption voice-over video, 2–13 min | HIKE, ComfoFeet, Orthora, Koprez | n/a | 39–89 d this week; up to 228 d earlier |
| "N shoes ranked" / named-rival lesson | Orthora, HIKE (animated, named rivals) | n/a | crowded; flags |
| Clearance / short price static | Orthora (70% off, #1 of 29) | n/a | 39 d |
| **Foam-physics hospital-insider story** | **none in footwear** | **Volosso (seat cushions)** | earlier bodies 284–306 d; this week #1–2 |
| Age ledger | none | Luvana | launch |
| Grandchild trigger + payoff | HIKE (one line) | Auniva, Luvana, Elvera | launches; Elvera original 198 d |
| Typewriter scroll | none in footwear | Orgatics ×3, Rejuveen | 48–65 d per body; #1 of 460 this week |
| Counted-out trip static | none | Luhxe (98–119 d), Travel Insider (121 d) | long-run |
| Post-purchase diary | none | Petmizer | **204 d** |
| Silent drama / vintage cartoon / runtime grid / AI talking head | tried by ComfoFeet, Aerion, Vibit | Luhxe, Alpha Nutrition | **all dead in 3–9 days** |

**Read:**
- **Fresh for us, with proof:** the foam-physics hospital-insider story (Volosso's family), the 3D film (HIKE has it, we don't), the post-purchase diary, the counted-out trip.
- **Getting late in footwear:** the insider skeleton's exact devices ("not one guest ever thought to look down", the Luhxe close, "passed the name") are now on 7 HIKE bodies. Keep the structure (place, peer, features before name, ~60% brand) and let StefanBrain find our own lines.
- **Drop:** silent drama, vintage cartoon and runtime grids until something survives 14 days.

## Creative-learnings lens, by ad
Each row's `notes` in the bank names the hero mechanism, core emotion, reveal setup, the situational-open-loop flag and the format. Across the 32:
- **Reveal setups:**
  - **expert appointment** is back: the wound nurse, the PT who flips the shoe, the dialysis nurse
  - **peer in person** still leads in footwear: the Epcot stranger, Barbara at the door, Jess the friend
  - **phone** is absent again
- **Core emotions in the long runners:** belonging to a place (HIKE), the family's verdict (grandkids, daughters), doubt after buying (Petmizer). Fear of death sits only in launches with no proof (HIKE's father body, the helicopter doctor).
- **Situational open-loop hooks:** 25 of 32. The exceptions are expert "what I'd do" lines, anti-sells and the history lesson.
- **Angles trace to one mechanism:** HIKE's every world, film and lesson → "thick soft soles and a raised heel mute the ground and twist the knee". Volosso's two bodies → "soft foam flattens, so pressure focuses on one point". Auniva's → "punicalagins from the peel".

---

## Test ideas for Thursday 2026-12-24 (Comfort Wear)

**Offer:** the Christmas Sale runs through Dec 31 (60% off, plus 2 free gifts when you buy 2 pairs). Every concept needs the ready-to-paste **New Year Sale** swap (Jan 1–15, 40% off). `brand.json` has no offer after Jan 15, so ask the user for one before these ads run past it.

**Claims:** 30-day money-back guarantee, 500,000+, HSA/FSA eligible, doctor- and podiatrist-recommended. No instant relief, no shipping speed, no fit promises, no scarcity we can't back.

**StefanBrain writes all copy.** These are briefs, not lines. **Hero mechanism (CREATIVE_LEARNINGS D):** soft foam compresses under body weight within hours, so by afternoon the arch collapses and the heel takes every step. Each script introduces the product with the reference's own device, and names only the features that answer that script's enemy.

1. **MS44 Three worlds in one day (static, 14–17k; the HIKE scale-up).**
   - **Angle:** three lay narrators from three places of belonging, each on her feet for 30+ years: a hospital unit (nurse), a school cafeteria or front office (teacher world), a hair salon or department store floor.
   - **Mechanism trace:** the veterans of each place could tell by mid-shift whose soft shoes had gone flat.
   - **Reference modelled:** HIKE florist m2282934529162188 (**37 days, rank 4 of 936**) and the 12-19 worlds (Disney m1695824521896356, salon m1789415892139921, flight attendant m3126672794343505): place → what she saw people suffer → the shoe she lost → recognising it on a stranger → features before the name (~60%) → full-circle payoff.
   - **Launch plan:** brief MS38 (12-17) as three worlds launched together.
   - **Brief StefanBrain away from:** the "look down" line, the Luhxe close and "passed the name".
2. **MS45 "Soft isn't support": the foam-physics appointment (static, 8–12k; wellness borrow).**
   - **Angle:** an adult daughter, or a nurse buying for her mother, learns why the softest shoes made the afternoons worse.
   - **Mechanism trace:** foam flattens under body weight within hours, so the pressure lands on the heel and the arch drops. Told by a podiatrist character at an appointment (allowed) as the expert-appointment reveal.
   - **Reference modelled:** Volosso m1487215600285154 and m3351844085014663 (Volosso's earlier ER-nurse body ran 284–306 days): the confident wrong answer to the professional ("she'd have told me"), the professional's physics explanation, what the professionals use vs what we buy at home ($300 orthotics anchor), an honest ceiling, a calm close.
   - **Guardrails:** our own proof device (thumb into the flattened foam, or the hour-8 clock test); no wounds or medical outcomes.
3. **MS46 The age ledger (static, main cut 8–12k; wellness borrow).**
   - **Angle:** "the hour my feet gave out, year by year" for a teacher or nurse 50–60.
   - **Mechanism trace:** each year the foam gives out earlier because there is more weight on it and more hours on it, until a peer's pair changes the ledger.
   - **Reference modelled:** Luvana m1170722532434402 (age headers, "I wish someone had shown me this when I was 50"; launch) inside Cuurt's dated-log skeleton (loop 23; Cuurt m1854713415972486 at 68 days), so the engine has long-run proof.
4. **MS47 Day three, four o'clock (static, main cut 8–12k; Europe).**
   - **Angle:** the trip planner who is done by day 3 of every trip.
   - **Mechanism trace:** fine on day 1, aching on day 2, done by day 3, because the foam never recovers overnight between 20,000-step days.
   - **Reference modelled:** Dr. Woof m3115647132106584 (the three-trip pattern; launch) on the counted-out skeleton (Luhxe 98–119 d; Travel Insider 121 d). Carries "buy 2 pairs" through a travel companion.
5. **MS48 3D film of our best LF story (video, 5–8 min, VO + burned captions).**
   - **Angle and mechanism:** unchanged from the LF body chosen.
   - **Reference modelled:** HIKE 3D film m2635021410284670 (**54 days, #1 of 936**), plus the 12-17/19 films (Japan m1504279361634817, nursing home m1662735892319590): product at 49–64% of the runtime, the caption is the full story.
   - Replaces MS40 (a), the silent drama, which died at 3 days.
6. **MS49 The "darling" memoir (video or static).**
   - **Angle:** a glamorous retired professional (cruise director, department-store buyer, wedding planner) who hides her cane before a reunion; fun and flirty, not fearful.
   - **Mechanism trace:** years in heels, then "those enormous cushioned sneakers everyone said were better" that went flat by noon.
   - **Reference modelled:** Golden Years Solutions m3964842370329432 (HIKE; launch). A reunion invitation as the deadline, a peer at the door, a small loop left open ("that's another story").
   - Launch evidence only: pair it with the HIKE skeleton's back half.
7. **MS50 Grandchild's words as hook and payoff (hook + close cell on a proven LF body).**
   - **Angle:** "Nana, how come you just sit now?" type moments: the grandchild's exact words open the story and return as the last line, reversed.
   - **Mechanism trace:** she sat down because by afternoon the foam had given out, not because of her age.
   - **Reference modelled:** Auniva m1635200981242245 (#1 of 237), Elvera m1516862827038227 (original 198 d), HIKE Disney.

**Notes for the 12-24 batch:**
- **Brief StefanBrain away from:**
  - HIKE's skeleton lines ("not one [guest] ever thought to look down", "You need these shoes. Not because they are pretty. Though they are.", "Your move.", "passed the name to me")
  - Volosso's "concrete block" and "cannot solve this problem with softness"
  - Orthora's "until hour 6" and "soft is only how a shoe feels before you stand in it"
  - last week's spent list
- **No named rivals, no fall deaths, no "sells out".**
- **Downgraded from last week:** MS40 (a) silent drama, MS41's 9-runtime grid, MS42 (hook cell only), MS43 lost role.

**Re-check dates**
- **2026-12-28:** 7-day status of the 12-21 rows; 14-day status of the 12-14 rows; 21 days for 12-07.
- **2026-12-23:** Julie Anderson m1502168591772090 at 30 days.
- **2027-01-04:** 30-day status of the 12-03 and 12-07 rows.

**Rows to watch**
- HIKE's 12-19 worlds (Disney, salon, flight attendant, lifeguard): do 3 of 4 pass 14 days?
- HIKE's father advertorial m4819514334947144: an expert narrator with a named rival and a death. Rule 20 predicts it dies first.
- HIKE's Japan and nursing-home films; Golden Years memoir m3964842370329432
- Volosso m1487215600285154 and m3351844085014663
- Luvana's age ledger m1170722532434402
- Konjoun m4694822524129412
- Orthora clearance static m1687468993170695

## Credits and access
- **Atria:** about 20 MCP calls and about 130 Open API reads from the plan allowance. AI credits: 15,998 at the start of the run.
- **Paid transcription:** none.
- **Meta Ad Library:** HTTP 403.
- **Not done:**
  - full bodies were read for 30 ads, but most were sampled (first ~1k characters, the middle third for 3, and the last ~700 characters)
  - the Japan and nursing-home films were seen as 2 frames each plus the caption
  - Cuurt couldn't be resolved by name in Atria (re-checked by id only)
