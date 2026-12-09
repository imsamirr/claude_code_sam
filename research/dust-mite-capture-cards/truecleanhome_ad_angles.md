# TrueClean CaptureCards: angle catalogue (Swipes data, pulled 2026-12-09)

## 1. Coverage

- **Paging was exhaustive at one ad per creative.** The brand-wide search returned 495 creatives (pages of 60 until `next_cursor` was null and the next offsets came back empty). No tool cap was hit.
- **450 creatives are CaptureCards: 321 live, 129 stopped.** The other 45 are toilet and washing-machine ads and were ignored.
- **Cross-checks agreed.** The CaptureCards product filter (first 420, newest first) matched my set exactly. The "Clean Home Review" and "TrueClean" Meta pages surfaced no creative I didn't already have; nearly all volume runs from "The Natural Household". I did not run the separate "CaptureCards" / "dust mite" text queries, since the product filter covers the same ground.
- **Ad records behind those creatives:** Swipes shows 470 live / 649 total for the product, including copies. First CaptureCards ad seen 2026-06-25; 100 creatives started in December alone.
- **Same advertorial under a second Swipes brand:** cleanhomereview.com (brand id 2b9a5135-9e3d-44ec-a253-3999ed467216) runs the "Pest Scientist" advertorial.

Limits you should know about:
- **Family counts are approximate (about ±3 per family).** I clustered by rules on headline, hook and landing page, with manual corrections.
- **I read 21 ads in full with `swipes_get_ad`, not 25 or more.** Six of those returned no transcript. Hooks for everything else come from the search results.
- **About 110 creatives had no hook text** (Swipes still "analyzing"). I clustered those from headline and primary text; they are marked "hook n/a".
- **Formats are inferred from transcripts and Swipes' sparse format labels.** I could not view the videos, so "cartoon" or "UGC" is unverified wherever I say so.
- **Engagement exists for only 9 creatives** (public Facebook post counts).
- **Library links exist only for ads I opened.** Other ads can be opened at `https://stefanbrain.com/swipes/brands/ec57310d-fe0b-4252-beae-1a17de1cc7c9?ad=<id>`; I give 8-character id prefixes, which the tool does not accept on their own.
- **`running_days` tops out at 167** and several long runners show 116 (a shared 2026-08-15 start).

Standard claims in nearly every ad: "plant-derived pheromone lure" (neryl propionate / neryl formate), "up to 99% captured in lab testing", "30,000+ homes", "one card lasts about 3 months", "90-day money-back guarantee, no return needed", "up to 65% off", "patented".

Landing pages, all on truecleanhome.com/pages/ (creative counts):

| Page | Creatives |
|---|---|
| mites-capturecards (listicle "10 Reasons Why Allergy Sufferers Are Ditching Sprays…") | 178 |
| capturecards-not-a-cold | 62 |
| capturecards-tried-everything | 33 |
| capturecards-tried-everything-v2 | 31 |
| capturecards-menovsmite | 20 |
| capturecards-proof | 19 |
| capturecards-cant-stop-itching | 16 |
| capturecards-not-just-tired (plus -ww: 4) | 11 |
| capturecards-derp1 | 11 |
| capturecards-wake-rested | 10 |
| capturecards-wash | 7 |
| capturecards-dust-mite-traps | 7 |
| capturecards-underslept | 6 |
| capturecards-mattress-problem, -listicle-pollen-sneezing, -listicle | 5 each |
| capturecards-rested | 4 |
| capturecards-night-cough-parents, household-report | 3 each |
| capturecards-3am-nose, -whole-home-offer, -pdp, -tried-everything-v3 | 2 each |
| cleanhomereview.com/pages/adv-not-a-cold and /household-report | 1 each |

## 2. Angle families

"Copies" is the highest `same_creative_ads` count for one creative in the family.

| # | Family | Core idea | Persona / awareness | Live / total | Longest run | Best engagement | Formats | Landing pages |
|---|---|---|---|---|---|---|---|---|
| 1 | It's not a cold / not pollen | Morning congestion that clears by lunch is the mattress; includes lower-nostril self-test, checklists, "3 signs" | Chronic morning-stuffy adults, problem aware | 48 / 76 | 167 d | 946,164 views, 5,344 likes | Talking-head video 40-215 s, native-article statics, infographic statics | not-a-cold, mites-capturecards, listicle-pollen-sneezing |
| 2 | Tried everything | Covers, sprays, purifiers, pills, filters all skip the mattress | Solution aware, has spent money | 36 / 48 | 116 d | 150,061 views | Spokesperson, testimonial video, comparison, "For the person who…" statics | tried-everything, -v2, mites-capturecards |
| 3 | Clean sheets aren't a clean mattress | Hot washing only cleans "the lid of the jar" | Diligent weekly washers, problem/solution aware | 22 / 34 | 64 d | n/a | Video 40-185 s, headline-card statics | tried-everything-v2, mites-capturecards, wash |
| 4 | Visible proof / test your mattress | Leave the card, hold it to your phone light, see the catch | Skeptics, solution aware | 22 / 26 | 143 d | 165,130 views | Story video, evidence close-up statics, demo | proof, mites-capturecards |
| 5 | Itching in bed | Itch only in bed, no bugs found | Night itchers, problem aware | 16 / 23 | 64 d | 230,944 views, 1,307 likes | Long video 140-370 s, statics | cant-stop-itching, proof |
| 6 | Killing isn't removing | A dead mite is as allergenic as a live one; sprays leave bodies and droppings | Spray buyers, sensitive airways, solution aware | 15 / 23 | 76 d | n/a | Explainer video 60-135 s | derp1, tried-everything-v2/v3 |
| 7 | Not your age / not just tired | Fatigue, fog, puffiness blamed on age or stress | 50+ women, problem aware or unaware | 11 / 22 | 64 d | 1,272,160 views, 4,333 likes | "3 signs" video about 77-90 s, POV 15 s, statics | not-just-tired (-ww), rested |
| 8 | Menopause sensitivity | "New allergies" at perimenopause are a sensitised reaction to the bed | Women 45-60, problem aware | 15 / 20 | 116 d | 1,049,772 views, 4,584 likes | Video 90-135 s, 10-minute videos (stopped), doctor character | menovsmite |
| 9 | Product-led / generic | "Meet the card", no sprays, slide and forget | Solution/product aware, likely retargeting | 17 / 17 | 143 d | 112,782 views | Short demo video 47-70 s, static | mites-capturecards |
| 10 | Mites' point of view | Dust mites narrate how she never gets them, until the card | Problem aware, entertainment | 10 / 15 | 51 d | n/a | Character voiceover 100-180 s (animation unverified) | mites-capturecards |
| 11 | Japanese way | Japan traps mites under the futon, never sprays | Solution aware, curiosity | 11 / 14 | 50 d | n/a | Documentary voiceover 105-255 s | mites-capturecards, wake-rested |
| 12 | What happens after 48 hours | Night 1, 48 h, week 1, 2, 4, 12 | Solution/product aware | 10 / 14 | 54 d | n/a | Voiceover timeline 100-190 s, before/after static | mites-capturecards, not-a-cold |
| 13 | Mechanism | The colony moves toward warmth, so give it somewhere else to go; sticky-trap analogy | Solution aware | 8 / 12 | 26 d | n/a | Short explainer 46-78 s | mites-capturecards, listicle |
| 14 | Clear away, blocked at home | Fine on vacation or at a relative's, blocked the first night home | Problem aware | 9 / 11 | 64 d | n/a | Video 54-270 s, statics | mites-capturecards, 3am-nose, whole-home-offer |
| 15 | Fake negative "3 reasons I regret" | Regrets are really benefits | Solution/product aware | 6 / 10 | 119 d | n/a | Testimonial-style listicle about 54 s | mites-capturecards |
| 16 | Historical / medicine got it wrong | 1552 archbishop, 1917 Boston doctor, 1926 statistic, "proved in 1982" | Unaware/problem aware, older | 10 / 10 | 23 d | n/a | Long documentary 220-390 s | mites-capturecards, dust-mite-traps |
| 17 | Mattress Face | Puffy eyes and swollen look come from the bed, not age | Women 40+, appearance | 9 / 9 | 116 d | n/a | Statics (6), video about 70 s | underslept |
| 18 | Ease / delete the routine | One card replaces strip, wash, spray, filter | Solution aware, women 40+ | 8 / 8 | 57 d | n/a | Testimonial-style 58-74 s | tried-everything-v2, wake-rested |
| 19 | Expert insider | Sleep-lab tech, GP, practitioner, menopause clinician | Problem aware | 3 / 7 | 63 d | n/a | Long story video 134-258 s, long-caption static | mites-capturecards, mattress-problem, cleanhomereview adv-not-a-cold |
| 20 | Future pacing | "10 more years" in the same bed; "Her Mother Slept In A Recliner For 20 Years" | 50+ women | 3 / 6 | 2 d | n/a | Long video 260-506 s | mites-capturecards, not-a-cold |
| 21 | Guarantee-led | "every penny back" | Product aware | 5 / 5 | 7 d | n/a | Video about 93 s | mites-capturecards |
| 22 | Parents / child night cough | Cough only at bedtime; kid wakes blocked | Parents, problem aware | 5 / 5 | 30 d | n/a | Statics only | night-cough-parents, not-a-cold |
| 23 | Spotless house | "Queen of Clean" still stuffy | House-proud women | 5 / 5 | 64 d | n/a | Short video, long-caption statics | mites-capturecards |
| 24 | Diagnosed but still exhausted | Antihistamine manages, doesn't remove | Most aware allergy patients | 0 / 5 | 1 d | n/a | Video about 100 s | mites-capturecards |
| 25 | Marriage / separate rooms | "Six months in separate rooms" | Couples | 0 / 4 | 3 d | n/a | 14-minute video | tried-everything |
| 26 | Explained like you're 5 | Simple explainer | Problem aware | 4 / 4 | 50 d | n/a | Explainer video about 147 s, static | mites-capturecards, tried-everything |
| 27 | Pets | Dog's bed has mites; dog blamed for owner's bad sleep | Dog owners | 4 / 4 | 35 d | n/a | Rhyming dog-voice video 138 s, dog POV about 330 s | dust-mite-traps |
| 28 | "The Goodbye Smell" | "I feel bad making my bed now." | Unclear | 0 / 4 | 1 d | n/a | Video 69-164 s, no transcript | mites-capturecards |
| 29 | Native "trick" curiosity | "The Mattress Trick For Dust Mites? (MUST READ)" | Cold, unaware | 2 / 2 | 116 d | n/a | Native-article statics | not-a-cold, derp1 |
| 30 | Sleep apnea look-alike | Gasping awake with a clean sleep test | Snorers | 2 / 2 | 64 d | n/a | Short video about 40 s | household-report |
| 31 | Founder | "Accidently built the no.1 solution for dust-mites" | Solution aware | 2 / 2 | 64 d | n/a | Founder-voice video about 80 s | pdp |
| 32 | Rental host | Cleanest bedroom caught the most | Hosts | 2 / 2 | 64 d | n/a | Video 84 s | mites-capturecards |
| 33 | New mattress | A 3-month-old mattress is worse than the old one | Recent mattress buyers | 1 / 1 | 2 d | n/a | Video 249 s | mites-capturecards |

Notes on single creatives:
- Family 1: the 167-day ad is a static, "SNEEZING ALL MORNING? IT'S NOT POLLEN." (id 7840a8ea). Copies up to 8.
- Family 2: copies up to 8. Family 4: copies up to 8. Family 5: copies up to 7.
- Family 7: the 1.27M-view ad sits on a 54-day-old creative with 7 copies.
- Family 9: the 143-day ad is the oldest live video. Swipes returned no transcript for it; its primary text is "No spraying. No washing. No plugs. You slide a Capture Card under your mattress, leave it 3 months, then hold it to your phone light…".
- Family 15: Swipes ranked the main regret creative #1 in the brand on 2026-11-13.
- Family 16: nine of the ten started after 11-25; "It was never the dust" has 12 copies, the most of any creative.
- Family 29: the "MUST READ" static has 10 copies.

Example hooks with Ad Library links:
- **Not a cold:** "If it's always the lower nostril, the side you're lying on, that's not pollen." https://www.facebook.com/ads/library/?id=1038400608786397
- **Not a cold (static):** headline "How To Stop Waking Up Blocked Fast", image text "Blocked every morning, clear by lunch? That's not a cold." https://www.facebook.com/ads/library/?id=1992313804794130
- **Tried everything:** "Don't buy another dust mite product until you hear this." https://www.facebook.com/ads/library/?id=1327838587068440
- **Tried everything:** "So I found a study saying dust mites are the number one cause of allergies, and almost all of them live in your bed." https://www.facebook.com/ads/library/?id=1109012694787808
- **Proof:** "2 cards, 2 beds, one of us was about to be very wrong." https://www.facebook.com/ads/library/?id=2205008740072169
- **Product-led (oldest live video, hook n/a):** https://www.facebook.com/ads/library/?id=1479246607561377
- **Killing isn't removing:** "A dead mite is just as allergenic as a live one." https://www.facebook.com/ads/library/?id=1849601046411200
- **Not your age:** "3 signs of dust mites you've been blaming on stress." https://www.facebook.com/ads/library/?id=1642904567611526
- **Menopause:** "I thought washing my sheets was cleaning my bed until I learned what was living underneath it." (headline: `3 reasons "new allergies" show up at perimenopause`) https://www.facebook.com/ads/library/?id=1565356225132394
- **Mites' POV:** "She thinks changing the sheets gets rid of us." https://www.facebook.com/ads/library/?id=1789830095674695
- **Japan:** "The Japanese secret to stopping dust mites." https://www.facebook.com/ads/library/?id=4331649760454476
- **Timeline:** "This is what happens when you slide a capture card under your mattress and go to sleep." https://www.facebook.com/ads/library/?id=1585239672884002
- **Mechanism:** headline "The Colony Doesn't Sit Still. It Moves." (hook n/a) https://www.facebook.com/ads/library/?id=1156351060664437
- **Regret:** "3 reasons I regret buying Capture Cards." https://www.facebook.com/ads/library/?id=27954970947501854
- **History:** headline "It was never the dust"; primary text "In 1917, a Boston doctor wrote three words on a patient's chart." https://www.facebook.com/ads/library/?id=1381649493855429
- **Ease:** "I didn't add a dust mite product to my routine, I deleted the routine." https://www.facebook.com/ads/library/?id=953459134026416
- **Expert:** "I've watched strangers sleep for 16 years." https://www.facebook.com/ads/library/?id=1088993393918337
- **Guarantee:** primary text "If these dust mite cards fail to pull mites out of your mattress, I'll give you every penny back." https://www.facebook.com/ads/library/?id=1335915541960513
- **Pets:** "Mom, I'm not licking my paws to drive you mad." https://www.facebook.com/ads/library/?id=1103980955887689
- **Native trick:** "Most people don't know this trick pulls dust mites out of a mattress, but did you know..." https://www.facebook.com/ads/library/?id=4041732059292032

## 3. Hook variations in the biggest families

**Not a cold / not pollen**
- "If you wake up stuffy and exhausted every single morning, I need you knew to watch this." [sic] (0b647d1a, 116 d)
- "If you feel like garbage every single morning, I need you to watch this."
- "You don't keep catching colds. You keep sleeping on the cause."
- "Did you know: a cold that only shows up in the morning usually is not a cold at all"
- "A cold? Every single morning? And clear by lunch?" (new 12-07)
- "I wake up stuffed up and sneezing every morning before my feet hit the floor." (new 12-07)
- Nostril test: "If it's your lower nostril that always blocks, do this 10-second test tonight." / "I was today years old when I learned that weird lower nostril block that wakes me up every night isn't pollen." / "Pay attention to which nostril feels blocked when you're lying in bed." / "ONE NOSTRIL BLOCKED AT NIGHT?" (stopped at 8 d)
- Pollen: "Sneezing all morning? It's not pollen." / "7 WARNING SIGNS. It's not pollen, it's your mattress" / "Okay, so this is your sign to stop blaming the season or pollen when it's actually microscopic bugs living in your mattress." / "I was today years old when I learned dust mites can't drink."
- Dirty mattress (8 copies): "The dirtiest part of your bed might be the part you never clean, and that part is causing your nasal congestion." Stopped siblings: "Experts agree that what's inside your mattress is more than likely causing your nasal congestion..." / "Your mattress might be dirtier than you think..."
- Statics: "YOU'RE NOT "ALWAYS SICK." YOU'RE SLEEPING ON THE CAUSE." (ran 112 d, now stopped) / "8 SIGNS YOUR 'ALLERGIES' MAY BE CAUSED BY YOUR BED" (6 copies) / "Top 5 signs your mattress has dust mites." / "10 Morning Symptoms That may be caused by your Mattress" / "Your stuffy mornings aren't "just allergies.""
- Checklists, all stopped at 1 day: "If you wake up congested every single morning, start checking boxes." / "3 signs your stuffy nose is coming from your mattress and not seasonal allergies." / "Your doctor says allergies. Your antihistamine helps by noon."
- 3 AM, stopped at 1 day: "At 70, I figured waking up blocked at 3 AM just came with my age." / "Every night around 3 AM, the same side of your nose shuts."

**Tried everything**
- "Sprays, covers, purifiers are expensive Band-Aids." (116 d)
- "The one thing every dust-mite fix misses" / "You wash the sheets on hot. You vacuum the mattress."
- "If a woman over 55 finally went after the source of her stuffy nose instead of the surface, her mornings could feel…" (116 d; truncated in my extract)
- "Every night, I had this expensive air purifier running right beside me, and every morning, still stuffy, still sneezing"
- "Hot washes, covers, sprays, purifiers. I did all of it and still woke up blocked."
- Statics: "THE MORNING CONGESTION THAT SURVIVED 3 ALLERGISTS, 2 ENTs, AND EVERY SPRAY IN THE PHARMACY" / "For the person who's tried every dust mite fix. Except this one." / "Purifier on high. Still waking up stuffed up." / "Why Covers, Sprays and Purifiers Never Fixed Your Mornings (It's Not What You Think)..." (90 d)
- "Before you buy sprays, covers, or purifiers, hear this first." / "Do not buy another dust mite fix until you understand the method difference."
- New 12-07, "Break the Cycle": "You put dust mite covers on the bed and the pillows, and you're still waking up stuffy and tired." / "Sheets washed every week, dried on high heat, and the power bill to show for it."
- New 12-07, "Meet the gang": "Meet the gang on your nightstand that never fixed your stuffed-up, tired mornings."
- Stopped at 8 d, cost sub-angle: "I added it up once. Years of filters, shots, and covers." / "I almost bought a $1,300 new bed out of pure frustration." / "Preventative is a marketing word. That's all it is."
- Stopped at 3 d: "That antihistamine you take every morning isn't solving anything."
- Stopped at 0 d: "POV: Your Mattress Rates Every Fix 0-10"
- New 12-03: "5 Dust-Mite Hacks Compared" (5 variants, hooks n/a)

**Clean sheets aren't a clean mattress**
- "I washed my sheets on hot every single week for 30 years and still woke up congested"
- "You can wash the sheets. You cannot wash what's living 3 inches underneath them."
- "Dust mites don't live on your sheets. They live underneath them, in the foam…"
- "She washed her sheets every week for 2 years, still woke up stuffed every morning."
- Statics: "stop just washing your sheets start emptying your mattress" / "CLEAN SHEETS ARE JUST THE TIP."
- Primary text: "Turns out I was cleaning the lid of the jar."
- Stopped at 1 d: "You wash your sheets for the dust mites." / "Dust mites in your nose are called congestion."

**Visible proof**
- "My sister told me I'd wasted my money, so I put one under her bed without telling her." (107 d)
- "You've never cleaned the inside of your mattress." (98 d, 6 copies)
- "Researchers found dust mite allergen in 84 out of every 100 beds they tested." (90 d)
- "I bought this to win an argument. I did not expect to lose it to a card."
- Statics: "THIS CAME OUT OF A BED THAT GETS WASHED EVERY SINGLE WEEK." (116 d) / "YOU DON'T NEED A MICROSCOPE TO CHECK YOUR MATTRESS FOR DUST MITES." (6 copies) / "ONE CARD. ONE SPECIFIC JOB." (7 copies) / "Washed every week. Stayed here 7 years." / "You Shed Skin Every Night. Something Eats It."
- Four "test" statics ran 104 d, now stopped: "PLACE THE CARD. CHECK WHAT IT CAPTURED." / "THREE WEEKS. THEN INSPECT WHAT THE CARD COLLECTED."
- New 12-03: "What's Inside a Clean Mattress?" (cut-open mattress, 5 variants, hooks n/a)

**Itching in bed**
- "Itchy skin every night, but only after you get into bed?" (56 d, 6 copies, 334 s)
- "This is the main warning sign of a dust mite problem that no one should ignore at night." (7 copies)
- "Every night, same bed, same itch, and you still can't find a single bug."
- "Waking up at 3 AM scratching before you're even fully awake?"
- Statics: "WHY AM I ITCHY IN BED... BUT I CAN'T FIND ANY BUGS?"
- New 12-07: "3 signs of dust mites you've probably been blaming on bed bugs." / "…blaming on dry skin." / "Itchy every night, fine all day."
- Stopped at 8 d: "New hives at 47. No explanation." / "Just stop scratching!" / "Switch your detergent. Try an antihistamine."

**Not your age ("3 signs… you've been blaming on X")**
- X = "stress" is live with 7 copies, plus a 6-copy duplicate on the -ww page.
- "getting older", "your age", "bad sleep", "allergy season" were all stopped (0-15 d).
- Others: "Brain fog, fatigue, a blocked nose every morning." / "I can't remember a day in my life where I didn't wake up exhausted before learning this." / "POV: Capture Cards emptied your mattress so now you get woken by your alarm instead of your nose." (15 s)
- New 12-07: "You've been waking up tired every morning and calling it your age." / "8 hours in bed, and you still wake up exhausted, stuffy, and puffy."

**Menopause**
- "I thought my new allergies were just part of menopause until I learned what was actually inside my mattress."
- "Here's a question I ask every menopausal patient who wakes up congested: When did anyone last check your bed?" (doctor character)
- "If you're treating your menopause and still waking up blocked and exhausted, there's one thing your protocol probably missed."
- "I never had a single allergy in my life." (new 12-05)
- Stopped at 7 d (10-minute videos): "I spent 3 years blaming hormones for my stuffed up nose." / "Eczema on my eyelids, a nose sealed shut by 3 AM, eyes so puffy my daughter asked if I had been crying"

**Killing isn't removing**
- "You sprayed. It probably worked. That's the problem." (56 d, 6 copies)
- "Most dust mite sprays are a complete waste of money." (stopped at 20 d)
- "The spray you bought to help you breathe is the reason you can't breathe, and you already know it." (stopped at 7 d)
- "This is Sarah. Her answer to sneezy mornings used to be another dust mite spray for the mattress."
- New: "Stop managing dust mites. Start removing them." (primary text: "Three red flags every dust mite product shares.")
- New 12-07: "Scientists collect what's living in a mattress without washing it, vacuuming it, or spraying it."

**Mites' POV**
- "I'm the dust mite living in your mattress. This is how you pull me out for good."
- "You can't see me, you can't feel me, but I'm the reason you wake up congested every morning."
- "There could be millions of us in your mattress right now."
- "That blocked nose at 3 AM?" (6 copies)
- November relaunch headline "You're Not Allergic to Dust. You're Allergic to What's Inside Your Mattress.": 5 live, 5 stopped.

**Japan**
- "Japanese bedrooms should be the worst place on earth for dust mites."
- "No one in Japan stops at a dust mite cover anymore." / "A dust mite cover doesn't remove a single mite."
- "Where I grew up, we beat the futon in the sun." (stopped at 0 d)
- "The Japanese Secret to Stopping Dust Mites": 5 variants on wake-rested, 15 d, live.

**Regret**
- "3 reasons I regret buying the viral card that pulls dust mites out of my mattress."
- "Everyone says dust mite products are a scam."
- "If you wake up blocked every morning, don't fix it the way I did."
- "I regret buying these dust mite cards." (ran 79 d, stopped)

## 4. Winners versus short-lived tests

Likely winners (long run, several copies, new duplicates created 11-12/13 or later):
1. **Lower-nostril "It's Not Pollen. It's Your Mattress."**: 116 d, 946k views; the same idea was respun as the "10-second test" and "Your Stuffy Nose Is the Clue".
2. **`3 reasons "new allergies" show up at perimenopause`**: 116 d, 1.05M views, 3 copies, five new variants added 11-12 to 12-05.
3. **"3 signs… blaming on stress"**: 54 d, 1.27M views, 7 + 6 copies; "stress" beat every other blame word.
4. **"3 reasons I regret buying Capture Cards"**: 119 d, 8 copies, new copies 11-12/13.
5. **"2 cards, 2 beds" sister story**: 107 d, 8 copies.
6. **"So I found a study…" purifier testimonial**: 104 d, 8 copies, brand rank #9.
7. **"Don't buy another dust mite product until you hear this"**: 107 d, 7 copies, 150k views.
8. **Native statics**: "The Mattress Trick For Dust Mites? (MUST READ)" (116 d, 10 copies) and "Blocked every morning, clear by lunch? That's not a cold." (7 copies; the original ran 120 d).
9. **"A dead mite is just as allergenic as a live one"**: 76 d, 7 copies.
10. **Scaled October launches, all 50-57 d with 6-8 copies:** "What Happens 48 Hours…", "The Japanese secret…", mites' POV "She thinks changing the sheets…", "I deleted the routine", itch long-form (231k views), "4 things in your bedroom that secretly make you wake up exhausted every morning", "The dirtiest part of your bed…".
11. **Newest scaling:** "It was never the dust" (23 d, already 12 copies), "The Colony Doesn't Sit Still" (7 copies), sleep-lab tech (5 copies).
12. **Quiet long runners:** Mattress Face static (116 d, 4 copies), "This came out of a bed that gets washed every single week" static (116 d), "You've never cleaned the inside of your mattress" (98 d, 6 copies).

Stopped quickly (0-8 days):
- "Six months in separate rooms" 14-minute marriage videos (3 d).
- "Her Mother Slept In A Recliner For 20 Years" 8-minute videos (0 d).
- 10-minute menopause videos "Same nose. Same hormones. Different bed." (7 d).
- "Still Exhausted After Your Dust Mite Diagnosis?" (1 d).
- "The Goodbye Smell" (1 d).
- "POV: Your Mattress Rates Every Fix 0-10" (0 d).
- "The Sticky-Trap Logic Nobody Applied to Your Mattress" (1-3 d).
- "Years of filters. Still dust mites." cost angle (8 d).
- Antihistamine-led "Every Other Fix Skips the Mattress" (3 d).
- "Sprays Kill Mites but doesn't remove them" for sensitive airways (7 d).
- "Why did this start now?" hives/itch shorts (8 d).
- "Blocked Nose at 3am?" at-70 variants (1 d).
- "Here's What Happens To Your Airways" (0-1 d).
- "Why Your Nighttime Congestion Disappears When You Leave Home" hospital/practitioner story (3 d).
- Checklist and "Three Clues / Three Signs" batches (0-1 d).

A cluster of about 60 creatives shows last-seen 11-11/12 with 0-1 running days. That may be a bulk test-and-kill or an indexing artifact, so treat those as weak evidence. Overall pattern: very long videos (8-14 minutes) and "already diagnosed / on medication" angles die, while self-diagnosis patterns, fake-negative, proof, and solution-comparison angles last.

## 5. What they are not using

Based on headline, hook and primary-text search across all 450:
- **No seasonal or event offers.** Zero mentions of Black Friday, Cyber Monday, holiday or gift. The offer is always "up to 65% off" plus the 90-day guarantee, with light scarcity ("before this batch runs out").
- **No asthma** (0 mentions); eczema appears once.
- **Very little for children.** Only 5 statics; no baby, crib or nursery video, no grandparent angle.
- **No cats**; pets are dogs only (4 creatives).
- **No men as the target.** Men appear only as the snoring husband or the dad in the dog ad.
- **No sofas, carpets or other rooms as the lead**; everything is the bed or pillow.
- **No review, star-rating or press proof.** Proof is the lab figure, the "30,000 homes" count, the phone-light catch, and one survey line ("92% said they're sleeping deeply").
- **No named real doctors or institutions.** Expert figures are unnamed characters.
- **No price-led hooks**, apart from "$30 on a piece of card" inside a story.
- **No winter or heating-season hook.**
- **No Spanish or other-language CaptureCards ads** in this set (their washing-machine ads do run in German and French).
- **Probably no carousels**; media is 382 video / 68 image. I did not separately check for carousels.
- I could not confirm any microscope or lab footage of live mites; one static says "YOU DON'T NEED A MICROSCOPE…".

## Files

Working data is in /tmp/claude-0/s/686210926097/scratchpad/tc/ (scratch, may be cleared):
- /tmp/claude-0/s/686210926097/scratchpad/tc/cf2.json: all 450 CaptureCards creatives with family tag, hook, headline, landing page, days, copies
- /tmp/claude-0/s/686210926097/scratchpad/tc/tc.json: all brand creatives
