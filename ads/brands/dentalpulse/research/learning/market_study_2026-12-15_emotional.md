# DentalPULSE market study: emotional long copy, 2026-12-15

Research only. No ad copy. All copy goes through StefanBrain.

Purpose: feed 10 new EMOTIONAL long-form story concepts for DentalPULSE ($99.95 ultrasonic + medical-grade UV-C cleaner for dentures, night guards, retainers and aligners). It builds on `weekly_research_2026-12-03.md`, the comfortwear `market_study_2026-12-14.md` and the playbook, and does not repeat them. Evidence rule (SKILL.md §0.4): a market ad counts only after 14+ days; survival is read from `last_seen_date` (Atria data ran to 12-14/12-15, so "alive" = last seen 12-12 or later); a body counts as alive if any sibling id carrying it is alive.

---

## 1. Method and queries

**Tools.** Atria MCP (as asked) for the headline library query, the advertiser resolves and three free transcripts; the Atria Open API (`ad-library/search`, `ad-library/{id}`, same data, key in `ATRIA_API_KEY`) for the bulk sweeps, full bodies and survival rechecks, because every MCP call past the plan allowance was billed 1 workspace credit as a call fee. No paid generation, no paid transcription, nothing saved, no boards, no notes.

**Queries run**
1. **Dental sweep (Open API, 30 queries x 5 cuts = ~150 searches, 1,205 ads, 270 distinct bodies after grouping by the first 160 characters):** dentures, denture, retainer, night guard, aligner, teeth grinding, gums, receding gums, bad breath, oral probiotic, CPAP, dental implants, Polident, Efferdent, Fixodent, Hismile, Zima, NovaPod, Ploise, Remi, Sonic Dental, mouthguard, dental pod, partial denture, dentist, tooth, teeth whitening, tongue, plaque, Invisalign. Each with `min_body_length=700`, `language=en`, and (a) `active_since=2026-12-05` x `order=most_active|most_impressions` x `media_format=image|video`, plus (b) `launched_after=2026-10-16`, `order=most_impressions`.
2. **Direct competitors by advertiser:** `inspo_advertiser_resolve` on mynovapod.com (returned 10 persona pages: Rhea Callahan, Daphne Butler, Peyton Collins, Lucille Adams, Margaret Montgomery, Carrie Wickers, others) and zimadental.com; then advertiser-scoped searches, `active_since=2026-11-15`.
3. **Other categories (MCP `inspo_ad_search` first page, then Open API pages 2-5):** `media_format=image`, `min_body_length=3000` (5 pages) and `700-2999` (2 pages), `min_days_running=30`, `order=most_impressions`, `language=en`, `active_since=2026-12-10`, `collapse_variants=true`. 140 ads, every one of them its advertiser's #1 by impressions.
4. **Full reads:** 23 other-category bodies and 18 dental bodies pulled in full (`ad-library/{id}`, the Open API twin of `inspo_ad_get`); 3 transcripts read free with `inspo_ad_transcript_get` (Ploise Denture Dome 357 s and 795 s, Denture Care Tips 436 s).
5. **Survival recheck:** all 118 rows of `hook_loop_bank.csv` by id, plus body-level sibling checks for every dental advertiser in the bank.
6. **Images:** 26 preview images downloaded, mean luma measured, contact sheet at `/tmp/claude-0/s/060578814247/scratchpad/ms/sheet.jpg` (scratch, not kept).

**Credits:** 8 MCP calls, each billed 1 workspace credit as an over-allowance call fee (3 searches, 2 resolves, 3 transcripts). About 330 Open API calls. Paid generations and paid transcriptions: 0.

---

## 2. The 28 best ads (sorted: dental first, then by days running)

Rank = position in the advertiser's own impression pool on 12-14/15. "Last seen" is Atria's `last_seen_date`. Chars = primary-text length.

| # | Advertiser | Ad id | Niche | Chars | Days | Last seen | Rank | Emotional engine | Hook (verbatim, line 1-2) | Image |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Denture Care Tips (Ploise) | m998374879836531 | dentures / bone strips | 10,199 | 168 | 12-11 | peak 1/271 | Shame at the family table; daughter makes her post | "My daughter's been bugging me to post this. I said it was nobody's business. She said, 'It could help someone, Mom.' So I finally gave in. / I stopped eating at my own table about three years ago." | Hand holding a full upper denture under Fixodent and Poligrip tubes, kitchen counter, daylight (L120) |
| 2 | Deborah Rustad (SPNutrition) | m810729212062930 | night guard / magnesium | 11,067 | 133 | 12-15 | 11/348 | Hidden ritual + spouse who turns his head + sister witness | "I am a 48 year old woman who wears a mouth guard to bed. Like a linebacker. My husband won't kiss me goodnight when it is in." | (logged 11-11) |
| 3 | Deborah Rustad | m1020949187192917 | anxiety (sister) | 28,531 | 152 | 12-15 | 45/348 | Fear for a sister; anger at being dismissed | "If you've been lying in the middle of the night with your heart pounding while everyone around you sleeps fine..." | Young woman in a hospital bed, phone in hand, bright window light (L170) |
| 4 | PAP MD | m1030452819540694 | CPAP cleaner | 5,783 | 166 | 12-14 | 43/299 | Self-blame for a dirty device; visible face marks | "This is hands down the best way to fully clean and sanitize your equipment. / Because it only takes a couple seconds." | Close-up of a grimy CPAP mask on a man's face with red irritated skin (L60, dark) |
| 5 | Remi Wellness | m1621563455759318 | night guard (custom) | 862 | 252 | 12-14 | 1/346 | Humor + price anger ("dentist tax") | "The dog ate your $600 night guard. 🐕" | Designed offer graphic, blue case, "$99" (L212) |
| 6 | Denture Care Tips | m1093856600086288 (body since 08-18) | dentures / strips, video 438 s | 4,159 caption | 115 (body) | 12-15 | 4/63 | Insider anger: "You have not been treated. You have been managed." | "This right here tells me more about your dentures than sitting in a dental chair does." | Video, nurse holding food |
| 7 | Linda Caldwell | m4691756551148729 | cat dental | 7,345 | 95 | 12-14 | 3/22 | Grief + guilt of the diligent owner | "My special boy Arthur went into cardiac arrest while coming out of the anesthesia. They couldn't save him." | Empty cat carrier on a car passenger seat, clinic lot outside (L89) |
| 8 | PawBright | m870211782514143 | dog dental, video 485 s | 10,188 caption | 145 | 12-14 | 2/418 | Disgust + fear for a family member (the kiss) | "PLEASE stop kissing your dog on the mouth. / I am an emergency vet." | Video |
| 9 | Receding Gums Reset (Orgatics) | m2998720870464182 | gum disease | 21,992 | 44 | 12-14 | 8/397 | Grief object bookend (sister), ported from supplements | "My older sister was diagnosed with Stage 2 periodontal disease in March 2022. She never missed a cleaning in her life." | A plate of soft food (sliced egg, cottage cheese, cucumber), wooden table, daylight (L131) |
| 10 | Receding Gums Reset | m1417275447147739 | gum disease | 18,168 | 18 | 12-14 | 1/397 | Expert's own shame ("I thought I knew better") | "I'm a periodontist. I was diagnosed with gum disease at 54. I refused the surgery and used mouthwash every morning instead." | Sliced steak on a cutting board (the payoff food) (L111) |
| 11 | Ploise (Denture Dome) | m1149072620966350 | dentures, cleaner | 6,183 | 33 (body from June, relaunched 11-10) | 12-13 | 3/19 | Reluctant confession + fear | "I wasn't planning on sharing this publicly. / But I realized that what I went through might help others" | Woman pulling her lip up to show her denture, selfie, indoor daylight (L125) |
| 12 | Denture Care Tips (Dome) | m957709950473575 | dentures, cleaner | 12,527 | 33 (relaunch of the 151-day "Ricky" body), 14 dup creatives | 12-13 | peak 5/56 | Veteran near-miss; daughter makes him post | "My daughter told me to post this. / I said no. Too personal. Too embarrassing." | Worn upper and lower dentures on a lace doily (L158) |
| 13 | Denture Care Tips (Dome) | m1201387195564365 / relaunch m2541230039735507 | dentures, cleaner | 5,362 | 31, relaunched 12-14 on 3 ids | 12-15 | 31/63 | Insider pride/tenderness (lab tech's "wooden leg" speech) | "Dentures are not a replacement for your teeth. They're a replacement for no teeth at all." | Older woman's face bruised after a fall, flat indoor light (L94) |
| 14 | Ploise (Denture Dome) | m2535200603653938 | dentures, cleaner, video 357 s | 411 | 33 | 12-13 | 1/19 | Fear for a loved one ("If you love someone who wears dentures") | VO: "If you love someone who wears dentures, this 60-second video could help save their life." | Video (veteran + NASA son advertorial) |
| 15 | Denture Care Tips (Dome) | m1946340683406331 | dentures, cleaner, video 795 s (8 cuts 247-810 s) | 905 | 4 (launch) | 12-15 | 13/63 | Stranger's kindness repaid + widow's grief | (drama) pharmacy line, "you forgot your gloves", widow living in her car | Video drama |
| 16 | Trevor Langford (GoodGrove) | m1091883220400675 | sleep (wife died) | 20,975 | 68 | 12-15 | 1/50 | Grief, the object you can't move | "My wife was diagnosed with insomnia in June 2022. ... She died of dementia on October 19th, 2024 at 4:17 AM." | Golden retriever lying by the wife's headstone, winter cemetery, overcast daylight (L110) |
| 17 | Laura J. Mitchell (Purelia) | m1596789928572095 | liver (sister died) | 22,241 | 147 | 12-15 | 1/4 | Same grief skeleton, sister | "My older sister quit drinking on July 8th, 2024. ... She died of liver failure on October 19th at 4:17 AM." | Paramedics with a collapsed woman on an office floor, bright office (L111) |
| 18 | Healthy Hearts Community (Elvarim) | m2054124041907497 | cholesterol (wife died) | 34,947 | 40 | 12-14 | 1/42 | Same skeleton + expert guilt (cardiologist husband) | "My wife's cholesterol was 7.8. ... I told her this was the right path." | Ambulance in a terraced street seen through a window, rainy daylight (L111) |
| 19 | Miles & Motorcycles (RoadArmors) | m1601350528659589 | riding pants | 29,069 | 205 | 12-14 | 1/51 | Grief for a best friend + "send this to him" | "In 33 years on the Ocala Fire Department I responded to 47 motorcycle fatalities. Last August my best friend became the forty-seventh." | A man's hand holding a cracked, scraped helmet in a garage (L118) |
| 20 | Sara Garret (Kaori soap) | m1804257660950823 | body odor soap | 11,311 | 164 | 12-15 | 1/328 | Vindication: ex's smell rumor disproved by walking in | "For 11 months, my ex told our friends I was 'struggling' after the divorce. / Last weekend, I shut him up." | Misty riverside walking path, morning (L137) |
| 21 | Alice Williams (SPNutrition) | m1367842955195427 | belly / magnesium | 6,948 | 68 | 12-15 | 1/2,929 | Vindication in public: ex's new partner overhears the truth | "At 61, I ran into my ex-husband at Costco. / He was with her." | POV from her cart: the ex and the younger woman walking away down a Costco aisle (L121) |
| 22 | Shayla (bedding) | m1932070847512863 | bedding | 11,316 | 87 | 12-15 | 1/10 | A child chose someone else's home; the honest line; the return | "My 32-year-old daughter didn't come to Thanksgiving dinner this year. She instead spent it at my sister's." | Woman in a sweater sitting on a made bed, plain bright bedroom (L146) |
| 23 | Patricia Watkins (Shayla) | m1529722235868294 | bedding | 23,855 | 73 | 12-15 | 1/375 | Betrayal + revenge, product as the new life | "My husband thinks he's cheating on me with a woman named Rachel. / Tonight he's meeting her at an Airbnb two towns over." | Phone showing the husband's dating profile, held next to him asleep (L98) |
| 24 | Cooking With Mary | m1436119141874722 | chopping board | 5,440 | 158 | 12-14 | 1/2 | Disgust + "I did it right and it still smells" + self-test | "I scrubbed my chopping board with bleach every single week. I thought that made it clean. Then one night I held it up to my nose after washing it, and I nearly gagged." | Hand fanning 10 credit cards over a scarred white board, knife beside (L148) |
| 25 | Debra Peters (HappyWags) | m1764985491198393 | cat kidneys | 8,534 | 173 | 12-15 | 1/66 | Guilt of the diligent caregiver | "I gave my cat taurine every single day for two years to protect her kidneys. Last month her vet told me she's in stage 3 kidney failure." | Orange-and-white cat sitting on a sofa arm, daylight (L131) |
| 26 | Harry Harrington (caps) | m4244335139200559 | men's caps | 7,857 | 46 | 12-14 | 1/11 | Long-service witness (barber, 22 years) | "One of my customers has been sitting in the same barber chair for 22 years, and last October he finally admitted something I'd been thinking for a while." | Top of a man's forehead with a red-circled cap line (L121) |
| 27 | Holistic Wellness Diary (Healo) | m1312455987733558 | gut (wife) | 11,723 | 204 | 12-14 | 1/24 | Husband narrates the tearful payoff first | "My wife Sarah had been using a castor oil pack for exactly 9 nights when something happened that made us both cry." | Annotated abdominal X-ray (L96) |
| 28 | Florus Relief | m1507947824410559 | migraine | 701 | 179 | 12-15 | 1/14 | Legacy: a late grandmother's handwritten note | "My grandmother was a nurse for 40 years. Two months before she passed, she left me a note in her handwriting telling me how to use this little green bottle for my Migraines." | (not pulled) |

Also read in full and used as proof below: Debbie Ann m1469670828400476 (15.3k, 79 d, 1/32, neighbor's secret), Kirsty Phillips m1637382141185906 (11.4k, 95 d, 1/4, a 1919 card in a cabinet), Susan Miller m3914142658724021 (7.3k, 112 d, 1/366, mother's bracelet stolen at the sister's 60th), The Golden Years Club m2101991027065394 (21.8k, 83 d, 1/329, "I was already on the ship"), Ellena Solomon m1320595586627501 (6.3k, 96 d, 1/4, client cries in her car), Sarah L m4453783121529742 (12.8k, 52 d, 1/39, eating alone in parking lots), Renee Donnelly m1562918968494259 (45.3k, 73 d, 1/128, Amish twin), Health Dog Experts m2880843982247238 (7.4k, 286 d, 1/259, "they removed FIFTEEN teeth"), Raising Toddlers with Bec m1487999738960847 (8.3k, 356 d, 1/304).

---

## 3. Dental competitors now (what changed since 12-03)

**The headline: Ploise has moved its whole long-form machine onto the Denture Dome (a cleaner like ours), and it is running emotional stories, not specs.**
- **The June strips bodies on the Denture Care Tips page stopped together on 12-09 to 12-11** after 159-187 days: the 1.5k "$2,400 deposit" short body (187 d), the 5.6k reline/D3-K2 body (185 d, the bank's long survivor m2853810198303880), the 4.3k Fixodent post (176 d), the 10.2k "stopped eating at my own table" (168 d, peak 1/271), the 4.5k "Dentures eat your jawbone" (159 d). Only the 438 s strips video (body 115 d, rank 4/63) and two short strips cuts are still on.
- **The health-scare bodies were not retired, they were moved to the Dome.** The 12-03 study said Ploise retired its stroke set in early November. Judged by body, it relaunched them on 11-10 with a Dome link: "Ricky" 12.5k (the 151-day body, now 14 duplicate creatives, peak 5/56, seen 12-13), "I wasn't planning on sharing this publicly" 6.2k (3/19) and "My doctor said the stroke could've killed me" 6.1k (6/19). All three passed 30 days.
- **New Dome long-form:**
  - Lab-tech "wooden leg" static, 5.4k (ran 11-11 to 12-12 on 3 ids, 31 days; relaunched 12-14 on 3 new ids, rank 31/63). The emotion is tender authority, not fear: "Dentures are not a replacement for your teeth. They're a replacement for no teeth at all." It names pits in acrylic, biofilm "like moss in a sidewalk crack", the cup as "a glass of still water", a thrush story, and closes "smelling of nothing".
  - The **June and Donna drama** (launched 12-11, 8 cuts of 247-810 s, best 13/63; launch only, not evidence yet): a bakery owner buys a homeless 74-year-old widow her gloves at the pharmacy, hires her, and the widow spots her TIA because her husband Walt died the same way. Pillars: "I soak mine every night. So did Walt."; the dentist's office cleans plates with a machine "that shakes it clean with sound... then they hand it back and tell you to buy Polident"; **"a $25 machine off Amazon. Is it real UV light or a blue one that just glows? Blue."**; the off-switch test ("I stopped using it for three weeks... the metal taste was right back"); "I sold my ring. I never sold this."
  - Veteran + NASA-son advertorial video, 357 s (33 d, #1/19), opening "If you love someone who wears dentures, this 60-second video could help save their life."
  - "5 signs your dentures are making you sick" 2.1k (launched 12-14).
- **What this means for us:** the "fear for a loved one + stroke/heart" engine is now Ploise's, on a cleaner, and it attacks cheap pods by UV quality. Our $99.95 medical-grade UV-C pod is exactly what that attack describes as the good one, but buyers will now ask "is it real UV-C or a blue light?" A story that answers that in passing (a scene, not a spec sheet) is defensive white space. Do not copy the stroke and systemic-disease claims: they are outside our confirmed claims, and Ploise owns them.

**NovaPod:** no long-form at all now. Its persona pages (Lucille Adams, Carrie Wickers, Daphne Butler, Peyton Collins) have moved to butterfly houses, pet pads and seed packets. The last denture ads were Rhea Callahan's 82-character knockoff videos (stopped 11-29) and Daphne Butler's (stopped 11-19). The denture-pod long-form lane NovaPod held for 90-99 days is empty.

**Zima:** short captions only (110-154 characters). Best: "Plaque Friday" 65 s (25 d, 6/2,430), an 87 s scratches video (88 d, 5/2,430), and the "mouldy cheese" clinician video still alive at 90 d. No long-form.

**Remi (night guards):** 20+ image and video ads of 850-1,190 characters, 209-253 days, all humor or price anger ("The dog ate your $600 night guard", 1/346, 252 d; "Your phone figured it out before you did"; "Your jaw didn't used to click"). It owns night-guard **replacement** price; nobody runs night-guard **hygiene** in long copy.

**Hismile:** entered bad breath this month with a 1.1k mechanism post, "Mint doesn't fix bad breath. It never has." (8 d, 4/73), and "Another reason feral breath can come back" (14 d). Shag-carpet tongue, "they poo", "you see them in the sink". Gross-out mechanism, no story.

**SmileTherapy:** a pod for all four appliances (like ours) with 30+ ads of 700-1,130 characters running 159-836 days ("Ever cleaned your retainer, denture, mouthguard or aligner... and still wondered if it was actually clean? 😅"). Specs and Q&A; no story, no emotion. GuruNanda's retainer pod (5 d) is a 470-character product post.

**Gum, breath, CPAP and pet-dental long-form (the emotional ones):**
- **The grief "object you can't move" skeleton reached oral care.** Receding Gums Reset (Orgatics) m2998720870464182, 22k, 44 d, 8/397: the sister's "last voicemail is still on my phone. I can't delete it. If I delete it, the smile she used to have is really gone." Same build as GoodGrove (68 d) and Purelia (147 d): date and minute, bill and cost, the object, "I don't get a penny", "I'm writing this at 2:41 AM", "Share this with anyone you love... Especially then. Please." Its #1 is now the periodontist's own-diagnosis body (18.2k, 18 d, 1/397).
- **Blood Sugar Balance Community (Metabolae)** m2366060594192547, 21.8k, 33 d: a dental hygienist daughter whose 64-year-old mother "was compliant to the point that I... had run out of anything new to tell her to do."
- **NOURI** bad breath: Mark Sullivan 179 d (1/4), Dr. Calloway 144 d (body #1/126 on a sibling). Still the oral long survivors.
- **Rustad** (night guard) 133 d, 11/348, and its dentist-insider twin 132 d, 49/348; her 28.5k sister body 152 d.
- **PAP MD** (CPAP cleaner) 5.8k, 166 d, 43/299: a first-person "I cleaned it every morning and the redness got worse" story; and a 3.1k sibling at 139 d. The bank's PAP MD row died, but the brand's cleaning bodies are alive.
- **Pet dental is the most emotional oral category on Meta:** Linda Caldwell (Arthur died coming out of his 4th cleaning, 95 d), PawBright ER vet ("PLEASE stop kissing your dog on the mouth", 145 d, 2/418), Health Dog Experts (15 teeth pulled, 286 d), Cat Care Corner (44 d).
- **Implant clinics** (Lasting Smiles 846 chars, 66 d, 1/67; EvoDental 2.2k, 7 d, 1/23; Dental Centre Turkey) run offer copy, not stories. "Done with dentures" is their emotion.

**Emotional angles nobody in dental runs yet:** the smell rumor and the walk-in vindication; the grandchild/daughter who quietly stopped staying over, and her honest line; a long-service witness (hairdresser, manicurist, barber) who leans close for a living; the guilt of the diligent caregiver aimed at an appliance other than dentures; a legacy note; the household that shares one pod (Grandma's plate, Dad's night guard, the teen's retainer, Mom's aligners); and any long-form at all for night guards, retainers or aligners hygiene.

---

## 4. Survival recheck of the dental rows in `hook_loop_bank.csv` (12-15)

| Row | Logged | 12-15 | Read |
|---|---|---|---|
| Rustad night guard m810729212062930 | 11-11 | **alive, 133 d, 11/348** (was 14/424) | Still climbing. The longest night-guard long-form. |
| Rustad dentist insider m1022815634008355 | 11-11 | **alive, 132 d, 49/348** | |
| NOURI Calloway m2569520453486634 / Mark Sullivan m1842392843398763 | 11-11 | **alive, 144 d (4/126) and 179 d (1/4)** | Bad-breath pair still on. |
| Zima "mouldy cheese" m1641516337598211 | 11-11 | **alive, 90 d** (unranked) | |
| Zima "Plaque Friday" m1784009219345532 | 11-26 | **alive, 25 d, 6/2,430** | Past 14 days. |
| Denture Care Tips reline/D3-K2 m2853810198303880 | 11-11 | stopped (last seen 12-06, 182 d); sibling m877775051340510 last seen 12-09 (185 d) | **Body off.** Part of the 12-09/11 strips shutdown. |
| Ploise "reluctant confession" m4618693531744850 and "Ricky" m1320113750329087 | 11-11 | ids dead, but **bodies alive on 11-10 relaunch ids** (m1149072620966350 3/19; m957709950473575, 14 dups) at 33 d | Correct the 12-03 note: the health-scare bodies were moved to the Dome, not retired. |
| Ploise betrayal video m1660974075686814 | 11-26 | ended 12-12 at 21 d | Passed 14 days, then stopped. |
| Ploise confession video m1149689011154629 | 12-03 | ended 12-07 at 7 d | Dead. |
| DCT ICU-nurse 24.8k m2368341280668956 (and twin) | 11-26 | last seen 12-05, 11 d | Dead. |
| NovaPod Rhea Callahan m1786002520201482 | 12-03 | last seen 11-29 | Dead; brand pivoted the pages to other products. |
| Anna Janeston (all 13 rows of 12-03 and all earlier) | 11-19 to 12-03 | dead (1-5 d); "kitchen table" body last seen 12-13 on a sibling (12 d) | The whole 20+-body wave died inside a week. Volume of hooks was not proof. |
| Dr Ruth White night guard m1873921920409557 | 12-03 | last seen 12-10 at 13 d | Faded just short of 14. |
| Gum Revive Michael Anderson m1145921798031656 | 12-03 | ended 12-10 at 12 d | Dead. |
| Receding Gums Reset m1455568542766777 | 12-03 | last seen 12-04 | Dead on that id; the advertiser's sister and periodontist bodies are its long runners now. |
| QuietLab m1136123929007407 (video) | 12-03 | dead at 4 d; static version m1009694135544437 (10.1k) alive 13 d, 22/262 | |
| Pupganics, Paw Guardian, Nicole Stanley, Zima BF m1139400558885055 | 12-03 | dead (1-8 d) | |
| PAP MD m1845822613469247 | 11-11 | dead since 10-13 | Brand's other cleaning bodies alive at 139-166 d. |

**Other-niche bank rows still alive:** Raising Toddlers (356 d, 1/304), Uproot Clean (93 d), Nuflos founder (18 d, 1/111), North Valley composite (19 d, 12/682), Julie Anderson ticket booth (15 d, 1/344), Elizabeth Moore (18 d, 4/26), Naturva COPD (15 d), Noor Hair (16 d, 5/14), Herbal Health Findings gout (17 d). Artuvate (197 d) ended 12-11; Better Living Daily ended 11-29.

**Read:** in dental, the bodies alive past 30 days are (a) a wearer's hidden ritual with a witness (Rustad), (b) a clinician or insider who explains (NOURI, Rustad's dentist, DCT's nurse video, DCT's lab tech), and (c) a near-miss health story moved onto a device (Ploise). Every pure-shock or seasonal hook from 11-19 to 12-03 is dead.

---

## 5. Ten emotional engines that work in long copy, with proof

Each one: what it is, the proof (days, rank), how the best one is built, and the DentalPULSE fit (format only; StefanBrain writes the words).

### E1. The object you can't move (grief bookend)
**Proof:** GoodGrove/Trevor Langford 21.0k, 68 d, 1/50 (wife's reading glasses on the nightstand); Purelia/Laura Mitchell 22.2k, **147 d**, 1/4 (sister's birthday card on the fridge); Elvarim 34.9k, 40 d, 1/42 (wife's pill organizer, Sunday slot still full); ported to gums by Orgatics 22.0k, 44 d, 8/397 (sister's voicemail).
**Build:** "She did everything the [doctor] told her" list, then the exact date and minute; the bill and the funeral as two numbers; the object, then "If I move it, she's really gone."; "I know it's long. I know you're scrolling."; a mechanism that explains why the routine never reached the cause; the P.S. returns to the object; the P.P.S. is "I don't work for X... I'm writing this at 2:14 AM because I can't sleep" and "Share this with every woman you love who...".
**Fit:** our two scroll videos with purchases (DV02, DV08) are already parent-caregiver stories, so this engine has a foothold. It must stop short of causation: no death or disease claim for cleaning. A safe version is grief for dignity, not life: the cup on the windowsill after Dad's gone, and the last year he wouldn't let the grandkids hug him because of the smell. The skeleton wording ("If I move it...", "4:17 AM", "I don't get a penny") is now spent across 4 advertisers; keep the function.

### E2. The smell rumor, disproved by walking in (vindication)
**Proof:** Kaori soap/Sara Garret 11.3k, **164 d**, 1/328 (ex told friends "there was a smell to me now"); SPNutrition/Alice Williams 6.9k, 68 d, 1/2,929 (the ex's new partner: "You told me she let herself go."); The Golden Years Club 21.8k, 83 d (already on the ship).
**Build:** the rumor is said by someone who once loved her, repeated by friends ("People are repeating it now. To my face."); a friend who says it kindly over coffee; she refuses the product first ("Taking that feels like saying he was right about me." / "He was cruel about you. That isn't the same as right."); the event (a wedding, Costco) where the people who believed it get close to her; the rival turns on the liar; one-line close ("I just walked into the room.").
**Fit:** the strongest white space found. Denture, night-guard and retainer smell is the exact rumor. Nobody in dental runs it. Narrator 55-70, divorced or widowed, the rumor about her mouth or her "teeth in a glass". Keep it about her, never imply the reader smells.

### E3. The loved one who stopped staying, and her honest line
**Proof:** Shayla 11.3k, 87 d, 1/10 (daughter spent Thanksgiving at the aunt's; "when I stay at your house, I sleep on top of the comforter with my jacket over me"); Raising Toddlers 8.3k, 356 d (a child's problem as the mother's quiet shame); Janeston's grandchild questions died in days because they were the hook only, not the relationship.
**Build:** the discovery from a photo; a polite text; the phone call where the narrator asks the question she shouldn't; the loved one's long, honest answer that has clearly been waiting; the narrator throws the old thing out; the search; the return visit and the loved one's line ("I'm not giving this back"); the next holiday booked.
**Fit:** a grandchild who stopped sleeping over or stopped the goodnight kiss; the honest line is about the glass by the bed or the case on the nightstand. The payoff is the grandchild back on the sofa, not a cleaner shot.

### E4. The diligent caregiver's guilt ("I did everything right")
**Proof:** HappyWags/Debra Peters 8.5k, **173 d**, 1/66 (taurine every day, still stage 3); Cooking With Mary 5.4k, **158 d**, 1/2 (bleach every Sunday, still smells); Health Dog Experts 7.4k, **286 d** (15 teeth pulled); Linda Caldwell 7.3k, 95 d; Ploise's June ("I soak mine every night. So did Walt.").
**Build:** the routine listed proudly ("Fountain. Wet food. Taurine. Annual vet visits. I was doing more than anyone I knew."), the routine visit that breaks it, the reframe that the routine and the problem were two different things, and the new tool as the thing that reaches where the routine couldn't.
**Fit:** the most direct match to DentalPULSE's mechanism: soaking and brushing every night is the routine; the film in the pits is the second problem. Works for a daughter caring for a parent's plate, a mother cleaning a teen's retainer, a wife with her husband's night guard.

### E5. Do the self-test now ("go and smell it, I'll wait")
**Proof:** Cooking With Mary 158 d, 1/2 ("If you've got a white plastic board in your kitchen right now, go and smell it. I'll wait."); DCT lab tech 31 d + relaunch ("smelling of nothing"); Zima "mouldy cheese" 90 d (clinician, short).
**Build:** the narrator's own gag moment in line 1; a small family detail that makes it worse (the grandkids' fruit smelled of last week's curry); a study or a mechanism in plain words; the instruction repeated in the close ("Go and smell your chopping board. Right in the middle, where the knife marks are.").
**Fit:** night-guard cases, retainer cases and aligner trays are the white space (DCT owns dentures). "Take the case off your nightstand and open it" is a cheap, immediate action, and the cloudy water in our pod is the payoff test.

### E6. The long-service witness who leans close for a living
**Proof:** Harry Harrington (barber, 22 years) 7.9k, 46 d, 1/11 ("he finally admitted something I'd been thinking for a while"); Ellena Solomon (massage clinic) 6.3k, 96 d, 1/4 ("a client called me crying after her session"); HIKE's lay insiders in footwear (comfortwear study, 30+ d).
**Build:** the years and the small knowledge ("I've known his wife's name since 2006"); "you start noticing things"; the client says it first; the professional's practical advice; a P.P.P.S. that comes back to the client ("David owns three now.").
**Fit:** a hairdresser, dental-lab courier, manicurist or home aide who notices a client stopped talking while she works close to her face. The witness is kind, never disgusted.

### E7. Fear for a peer, and "send this to him" (near-miss warning)
**Proof:** RoadArmors/Wayne Garrett 29.1k, **205 d**, 1/51 (best friend was the 47th fatality; "send me the link again, I lost it"; a P.P.P.S. to the stranger who held his hand); Ploise "Ricky" 12.5k relaunched to 33 d with 14 creatives; Ploise veteran video 357 s, #1/19.
**Build:** credentials of having seen it many times, then it happens to someone close; the unsent link; a direct ask to forward it to a named kind of person ("a father, a brother, a husband, or a buddy in your chapter").
**Fit:** the forwarding mechanic is the useful part (adult children buying for parents). The health-scare content is Ploise's and outside our claims. Use it with a non-medical stake: a buddy's night guard that cracked, a mother's plate that "smells like the bottom of a vase".

### E8. The neighbor's (or relative's) secret, seen when you come home
**Proof:** Debbie Ann 15.3k, 79 d, 1/32 ("I left my Shih Tzu with my neighbor for a week. When I came back, I didn't recognize her."); The Odorless Cat 4.5k, **203 d**, 1/125 and The Odorless Dog 63 d, 1/3 ("I wasn't planning on sharing this publicly"); Ploise's June/Donna (launch).
**Build:** the change is noticed before it's explained; two weeks of trying to work out what the other person did; the other person turns out to be a retired professional with "standard protocol"; the P.S. lands the reveal again.
**Fit:** Mom spends a week at her daughter's; when she goes home her plate doesn't smell and she asks what the daughter "did to it". Or a teen comes back from a cousin's with a clear retainer. The pod sits on someone else's counter first.

### E9. The legacy note
**Proof:** Florus 701 chars, **179 d**, 1/14 (a grandmother's handwritten note two months before she passed); GroundingWell/Kirsty Phillips 11.4k, 95 d, 1/4 (a 1919 card taped in a cabinet); SpotMinders/Susan Miller 7.3k, 112 d, 1/366 (Mom's silver bracelet, the sister's 60th).
**Build:** a dead relative's object or handwriting carries authority; the instruction is short and specific; the product is the modern way to keep the promise.
**Fit:** DLF14 (the grandfather's dental-lab logbook) tried this lane with 1 purchase, so change the carrier: a late mother's instructions for her plate taped inside the bathroom cabinet; a grandmother's "never put them in hot water" card. Also works at 700-1,500 characters, which our long-form tests haven't tried.

### E10. The tearful payoff told first, by the spouse
**Proof:** Healo/Holistic Wellness Diary 11.7k, **204 d**, 1/24 ("something happened that made us both cry"; "Gary... my stomach is flat."); Renee Donnelly 45.3k, 73 d (the twin at the hospital door); Shayla's return; Kaori's wedding.
**Build:** the moment of relief in lines 1-3 from the partner's point of view, with her exact words; then "Let me back up"; the P.S. keeps the "before" photo on his phone.
**Fit:** a husband narrates the morning his wife put her plate in without turning away from him, or smiled in a photo again. The partner as narrator also avoids the wearer having to say "I smelled".

**Also seen, not counted as an engine:** the public-shame private ritual (Sarah L, eating alone in parking lots, 52 d, 1/39), which is close to Rustad's "take inventory of my mouth" (133 d).

---

## 6. White space for DentalPULSE

1. **Night guards, retainers and aligners have no emotional long-form.** Remi sells replacement at 850-1,190 characters, Zima runs 150-character captions, SmileTherapy runs specs. Rustad's 133-day night-guard story sells magnesium, not cleaning. The lane is open for E2, E4, E5 and E10 told by a night-guard or aligner wearer, or by the parent of a teen with a retainer.
2. **The smell rumor (E2) and the witness (E6) are unclaimed in all of oral care.**
3. **The household pod.** No competitor shows one device serving a family's four appliances. A story where the grandparent's plate, the dad's night guard and the teen's retainer share one pod is a relationship story by nature (E3, E8).
4. **Answer the UV question without attacking.** Ploise now says cheap Amazon pods have "a blue one that just glows". A scene where the narrator checks that hers is real UV-C (the box, the spec, the dentist's word) defends our price before the objection lands. We don't name rivals.
5. **Stay off:** stroke, heart, dementia, aspiration and "save their life" (Ploise owns them on a cleaner, and they need claims we don't have); bone loss and loose lower plates (Ploise strips, Janeston); "knockoff" warnings (NovaPod); the exact grief and vindication lines ("If I move it, she's really gone", "Your move", "That's not petty"), which are already in 3+ advertisers.
6. **Lengths that are working:** 5-12k for the emotional statics with long runs (Kaori 11.3k, Shayla 11.3k, HappyWags 8.5k, Cooking With Mary 5.4k, DCT lab tech 5.4k); the 20-35k grief bodies also run 40-147 days. The 700-character legacy post (Florus, 179 d) is an untested short cut.

---

## 7. Image patterns (26 images measured)

**Brightness:** mean luma 60-212, median about 120; 20 of 26 between 95 and 170. The dark outliers are the gross-out evidence shots (PAP MD mask 60, Linda Caldwell car seat 89) and one bruised-face shock (94). This confirms the bright native rule in `image_prompts.md`.

**What the emotional long runners show**
- **Grief:** the aftermath object, not the person: a dog lying by a headstone (Langford), a cracked helmet held in a hand (Garrett), an ambulance outside a window (Elvarim), a paramedic scene (Purelia). Overcast daylight, no faces looking at camera.
- **Vindication:** the place, not the product: a misty river path (Kaori, 164 d); the ex and his younger partner seen from behind from the narrator's cart (Alice Williams, 68 d). The POV is the narrator's.
- **Loved one returns:** the narrator sitting on the made bed (Shayla, 87 d), plain bright room.
- **Guilt/disgust:** the evidence object, close and flat-lit: a scarred white board with 10 credit cards fanned over it (Cooking With Mary, 158 d), a cat on a sofa (HappyWags), an empty carrier on a car seat (Caldwell).
- **Witness:** a body detail circled in red (Harrington's cap line, 46 d).
- **Dental long runners:** dentures lying on a lace doily (DCT "Ricky", L158); a hand holding a denture under adhesive tubes (DCT 168 d); a selfie of a woman lifting her lip (Ploise, 3/19); a plate of soft food (Orgatics sister); sliced steak as the payoff (Orgatics periodontist, 1/397). Only Remi (862 chars) uses a designed graphic.

**For our specs**
- A person is in about half of the long-runner images, and almost never posed or smiling at camera. When the story is grief or shame, show the object or the place from the narrator's point of view.
- The appliance shot that runs longest is the dirty, real one on a domestic surface (doily, bathroom counter), not the device.
- Food is the payoff image for dentures (steak, corn); for night guards and retainers the payoff is a relationship image (a goodnight kiss, a grandchild asleep on the sofa).
- Red circles and arrows on a real photo are fine and are used at 46+ days.
