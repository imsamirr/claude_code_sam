# TrueClean (truecleanhome.com) long-copy Meta ads: a study for NaturalAway long-form statics

Compiled 2026-12-10. Research only: no ad copy here. Every quote below is TrueClean's and is marked so that
we **don't** reuse it. Anything marked *(inferred)* is my reading, not data.

---

## 1. Method and limits

- **Source.** I couldn't read the Meta Ad Library directly because it returned 403 to automated fetches. Everything here
  comes from StefanBrain Swipes' index of the same ads (`swipes_get_ad`, with `include_comments: true`), plus
  `swipes_search_ads` (brand `ec57310d-…`, sort `top_in_brand`, `default_floor: false`) for the short-copy
  comparison ads. Swipes lists the advertiser page as **"The Natural Household"**. One ad (the GP story, 464ab2f8)
  runs from a second page, **"Clean Home Review"**, and links to a third-party-looking advertorial domain,
  `cleanhomereview.com/pages/adv-not-a-cold`.
- **Dates.** Swipes data was read 2026-12-10. "Days live" is Swipes' `running_days`, counted from the ad's first-seen
  date. Most of the long-copy set started on **2026-10-06** (64 days). The tried-everything video started 2026-08-15
  (116 days), the hotel ad 2026-10-16 (54 days), the GP ad 2026-10-27 (43 days), and the recliner video 2026-11-12,
  stopped the same day (0 days).
- **What "rank" means.** Swipes defines rank as "position in the library's ordering of the brand's indexed live ads,
  **not a conversion or spend ranking**". The brief treats rank 1 as roughly "most impressions", so treat it as an
  impression proxy at best. It also swings a lot from day to day. The rank-3 perimenopause video was 117 on 11-13,
  **203 on 12-07**, then 3 on 12-08. The rank-6 nostril video went 84, then 216, then 6. Every long-copy ad slid
  between 11-13 and 12-09; for example, 864fd343 went 177, 282, 388, 408. One snapshot's rank is weak evidence.
  **Run length plus how many live duplicates an ad has** is the steadier signal.
- **Spend, CTR and CVR are unknown.** The "tier" labels (`proven` / `scaling`) are Swipes heuristics from run length
  and placements, not performance data.
- **Comments.** None of the 10 long-copy creatives had stored public-post comments. Only 3d549e54 had a public post
  at all: 6 likes, 1 comment, 0 stored. The comment themes in §4 therefore come from the short-copy top ads (rank 3:
  129 of 315 comments stored; rank 6: 107 of 388). I read 50 of each.
- **Character counts.** The tool doesn't return a character count, and I didn't pipe the text through a counter.
  Lengths are **estimates from word counts (±10%)**. For the long ones I checked them against Swipes' own copy-length
  filter (`copy_length_chars`), which confirmed these bands:
  - ≥10,000 chars: 464ab2f8, aeca900d, 0956876a, 6ccc688f, 34784378
  - 9,000–9,999 chars: 12750726
  - <9,000 chars: everything else
- **Video ads.** Primary text is the caption. The video transcript (where Swipes has one) is described separately.

---

## 2. Table: TrueClean long-copy dust-mite ads

"Named at" means how far through the primary text (as a % of characters, estimated) the product is first named.

| # | id | Headline | Format | ≈ chars | Days live | Rank (12-09) | Narrator | Hook (first 2 lines, verbatim) | Named at | Mechanism wording (verbatim) | Proof | Offer / guarantee / CTA | Creative |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3d549e54 | "I Tried Everything For Dust-Mites. This Was The First Thing That Worked." | Video 48 s + long caption | ~2,700 | **116** (2 live copies) | 107/516 (72 on 11-13) | Self, a sufferer, gender unstated | "I tried covers, sprays, a $200 air purifier, and hot-washing my sheets every week, until I found out what the problem actually was." / "But just hear me out, because this changed everything." | **Never named in the caption.** "a card you slide under the mattress" appears at ~55% | "A plant-derived scent lures the mites up and out of the foam, and an adhesive traps them along with the dust they leave behind." | Week 1/2/4 symptom timeline; phone-light card reveal; "Over 30,000 homes" | "90-day money-back guarantee, full refund, no return needed." CTA LEARN_MORE; LP `/capturecards-tried-everything` (advertorial) | Video VO: "Sprays, covers, purifiers are expensive Band-Aids…"; cut card under phone light showing "specks right across it"; "4 for 1 bed, 12 for the whole house"; "fast-ass shipping" |
| 2 | 0956876a | "My husband slept fine. I woke up stuffy every morning." | Image | ≥10,000 (~10.5k) | 64 | 493/516 (143 on 11-13) | Self, a wife; witness messenger is her sister Lisa | "My husband slept fine. I woke up stuffy every morning." / "My nose felt blocked most mornings." | ~70% ("TrueClean CaptureCards") | "thin, passive lure and adhesive cards designed specifically to attract and trap house dust mites" | None; it's a hedged reframe only. "CaptureCards are not a medical test." | No offer and no guarantee; the bare LP link `/mites-capturecards` appears 5 times; CTA LEARN_MORE | Image not described by Swipes (unread); Swipes' read of a twin creative used a hotel-style hook *(inferred: native lifestyle photo)* |
| 3 | 6ccc688f | "My husband slept fine. I woke up stuffy every morning." **(headline does not match body)** | Image | ≥10,000 | 64 | 331/516 | Self, a wife; messengers are a pest-control tech, then friend Rachel | "### **My skin kept reacting when I got into bed.**" / "Every night, the itching started after I got into bed." | ~72% | Same "thin, passive lure and adhesive cards" + "an attractant blend centered on **neryl formate**" | None; heavily hedged ("They did not diagnose my skin.") | No offer; link `/capturecards-proof` ×5; LEARN_MORE | Swipes read: "a capture card under the mattress edge proves it" *(the image likely shows a card at the mattress edge)* |
| 4 | e3e16d3b | "It Wasn't Only Menopause" | Video 124 s + caption | ~1,650 | 64 | 465/516 | Self, a 54-year-old woman (from the video); messenger is an unnamed "she" | "I had a bathroom cabinet full of nasal sprays and antihistamines. You name it, I tried it." (paragraph 1, sentences 1–2) | ~50% ("Capture Cards") | "a plant-derived pheromone lure draws dust mites out of the fabric they hide in, rather than sealing them in the way a cover does" | Week-12 phone-light reveal; sister's P.S. text "oh my god." Video adds "In lab testing, up to 99% captured", "over 50 centimeters away" | No guarantee in the caption; SHOP_NOW; LP `/capturecards-menovsmite` | Talking-head testimonial VO, 54-year-old woman: "the change can leave you more sensitive to allergens"; "changing the tablecloth and calling the table clean" |
| 5 | 59b2ef1e | "My Allergist Asked How Often I Dust. I Almost Walked Out. Then My Niece Explained What "Clean" Can't Fix." | Image | ~6,400 | 64 | 340/516 | Self, "Linda H.", 62, a proud cleaner; messengers are an allergist and her entomology-student niece Becca | "My allergist asked me how often I dust." / "I want you to understand something about me before I tell you how that question landed." | Mechanism (unbranded "bait traps… Flat cards") at ~55%; "CaptureCards" at ~63% | "a food-grade scent inside that draws the mites out of the fabric and into an adhesive layer. They check in, they don't check out." | Allergy test result; week 2/4 symptom trend; 6-week card cut open: "Dozens and dozens of tiny dark specks"; "hundreds of thousands" per mattress | "90-day money-back guarantee"; "Ninety days, money back, nothing to return"; 👉 link ×3; SEE_DETAILS | Not described (unread) |
| 6 | 864fd343 | "You Don't Have An Allergy Problem. You Have A Mattress Problem." | Image | ~1,900 | 64 | 438/516 | Self, a sufferer; messenger is "a friend" | "For years I blamed my allergies. Turns out I never had an allergy problem. I had a mattress problem." / "I did everything right. I washed the sheets in hot water every week. I bought a $200 air purifier." | ~55% | "A plant-derived scent lures the mites up and out of the foam, and an adhesive traps them along with the dust they leave behind." | Week 1/2/4 timeline; "Over 30,000 homes" | "90-day money-back guarantee, full refund, no return needed. Click below." LEARN_MORE; LP `/capturecards-mattress-problem` (only 1 live ad points there) | Not described |
| 7 | aeca900d | "You Shed Skin Every Night. Something Eats It." | Image | ≥10,000 | 64 (2 live copies) | 437/516 | Self, a mother and Sunday-laundry routine keeper; messengers are her 12-year-old daughter, then friend Megan (vacation-rental manager) | "I washed our sheets every Sunday for seven years." / "Hot cycle." | ~75% | "thin, passive lure and adhesive cards…"; "attractant blend centered on neryl formate" | None; the reframe is "Fresh sheets and the mattress environment are not the same thing." | No offer; link `/capturecards-proof` ×5; SEE_DETAILS | Not described |
| 8 | 34784378 | "My skin kept reacting when I got into bed.." | Image | ≥10,000 | 64 | **293/516** (best-ranked long-form image) | Same body as #3 | "My skin kept reacting when I got into bed." / "Every night, the itching started after I got into bed." | ~72% | as #3 | as #3 | as #3 | Swipes read: card at mattress edge |
| 9 | 12750726 | "Back Home, My Stuffy Nose Returned." | Image | 9,000–9,999 | 54 | 498/516 | Self, a wife ("My husband slept beside me and felt fine"); messenger is her sister | "I woke up breathing clearly five mornings in a row at a hotel." / "The first morning back in my own bed, my nose was blocked again." | ~72% | "thin, passive lure and adhesive cards…" | Location pattern only ("They gave me a comparison.") | No offer; link `/mites-capturecards` ×5; LEARN_MORE | Swipes format tag "Lifestyle Photo"; on-image hook "I WOKE UP FINE AT THE HOTEL. BACK HOME, MY STUFFY MORNINGS RETURNED." |
| 10 | 464ab2f8 | "Pest Scientist: "Doctors Keep Calling It Viral. It's Coming From Your Bed."" | Image (7 copies, 6 live) | ≥10,000 (~18,000, longest) | 43 | 489/496 (75 earlier) | Self, "Dr. Helen Walsh, GP, age 65" (Australian); messengers are patient Jan and Japanese grandmother Keiko | "I don't give a sh*t if this upsets you. I'm going to say something nobody with a "cold" that never goes away wants to hear." / "On May 6th last year, I laughed at a patient in my consult room." | ~72% ("TrueClean Capture Cards") | "A lure, a sticky trap, a new one every three months."; "The lure works from up to 50 cm away" | Cites **ASCIA** quotes, "84% of households", a Victoria study and the National Asthma Council; "1,206 of 1,210 mites… Up to 99%"; week 1–12 symptom diary; colleague's patients: "Nine of them say the 2am wake ups have stopped" | "90-day money-back guarantee. If you don't notice the difference, you pay nothing."; SEE_DETAILS; LP on **cleanhomereview.com** advertorial | Not described; headline is a "Pest Scientist" quote even though the body is a GP |
| 11 | ab19804f | "Her Mother Slept In A Recliner For 20 Years😢" | Video **506 s** + caption | ~8,300 | **0 (stopped)** | (398/417 on 11-13 only) | Self, "Margaret", 66; witness to her mother's 20 years | "I saw a statistic that made me sick." / "Up to 10 million tiny arachnids could be living in your mattress right now." | Unbranded "Little cards" at ~45%; "Capture Cards" at ~75% | "a plant-derived lure that draws dust mites up out of the mattress. Once they reach the card, an adhesive holds them." | "10 million"; "about twenty droppings a day"; "In lab testing, up to 99% captured"; anonymous forum comment "Hundreds of people had thanked her" | "Try Capture Cards for 90 days… every dollar back. You don't even have to return them."; P.S. "**up to 65% off**"; LP `/capturecards-not-a-cold` | 8.4-minute video (no transcript stored) |

**Short-copy comparison (top-ranked).** These run 116, 116 and 104 days and are all videos:

| Rank | id | Headline | Caption length | Video | Hook (VO) | Claims |
|---|---|---|---|---|---|---|
| 3 | 94557834 | "3 reasons "new allergies" show up at perimenopause" | ~1,000 chars | 114 s | "I thought washing my sheets was cleaning my bed until I learned what was living underneath it." | "In a lab study, Capture Cards captured up to 99%"; "over 50 [centimeters]"; "30,000 homes"; "up to 65% off"; 90-day guarantee; ✅ bullets "Removes the dust mites deep in your mattress at the source" |
| 6 | 471164d9 | "It's Not Pollen. It's Your Mattress." | 239 chars | 75 s | "If it's always the lower nostril, the side you're lying on, that's not pollen." | caption "99% effective"; "100,000 to 10 million"; "30,000 homes"; 90-day guarantee |
| 9 | 918fdfb2 (8 copies) | "dust mites are the number #1 cause of allergies." | ~480 chars | 91 s | "So I found a study saying dust mites are the number one cause of allergies, and almost all of them live in your bed." | "neryl propionate… pulled dust mites in from up to 20 inches away"; "**Capture Cards are patented**"; "world's first trap made just for dust mites"; "risk-free for 90 days" |

Public post stats: rank 3 has 4,584 likes, 315 comments, 526 shares and ~1.05M views. Rank 6 has 5,344 likes,
388 comments, 522 shares and ~946k views. The long-copy posts have almost no public engagement (3d549e54 has 6 likes).

---

## 3. Beat outlines (hook → backstory → failed fixes → messenger → mechanism → product → results → close)

Short verbatim quotes only.

**#1 3d549e54: "Tried Everything" (caption ~2.7k, 116 days)**
- Hook: a list of failed fixes with a price ("a $200 air purifier"), then "this changed everything."
- Backstory: "For two years I woke up the same way." / "Blocked nose. Foggy head."
- Failed fixes: an anaphora list, "I tried the encasement covers… I tried a $200 HEPA purifier…", ending in "Nothing held."
  then "I honestly accepted this was just my body now."
- Messenger: "Then someone explained the part nobody had told me." (anonymous)
- Mechanism: "Washing only cleans the fabric." Mites "live deep inside the mattress foam"; "That's the cycle."
  Blame-removal: "It isn't willpower. It isn't \"just allergies.\""
- Product: unnamed, "a card you slide under the mattress… No spray. No plugs. Nothing touching your skin."
- Results: "Week one… Week two… Week four: sleeping through", then the phone-light reveal.
- Close: money math ("could have paid for this many times over"), skeptic restated, "Over 30,000 homes", guarantee,
  then the wistful last line "two years and a thousand tissues ago."

**#2 0956876a: "Husband slept fine" (~10.5k)**
- Hook: a contrast between two bodies in the same bed.
- Backstory: two years; long comic portrait of Mark ("could probably sleep in the back of a pickup truck").
- Failed fixes: ceiling fan off, detergent aisle at Target, three pillows, an air purifier "like a small airport
  runway", then self-blame ("Maybe I was paying too much attention.").
- Messenger: sister Lisa, with the reframe "Why are you using Mark's body as proof about yours?" and the
  jalapeño/salsa analogy.
- Mechanism: a soft-education passage ("House dust mites are microscopic… can be associated with mattresses"). No
  depth or "foam" claim.
- Product: Lisa's link → "TrueClean CaptureCards are thin, passive lure and adhesive cards…"; "not a medical test."
- Results: **none claimed**. "The difference was that I finally had one focused action."
- Close: a moral, "His experience could be real without canceling out mine."

**#3 / #8 6ccc688f / 34784378: "Skin kept reacting" (≥10k)**
- Hook: itching on getting into bed, then a bed-bug hunt: "Nothing. / No bites. / No dark spots."
- Backstory: "a Tuesday night in October", Googling under the covers, the "dropped an earring" excuse.
- Failed fixes: hot wash, vacuuming everything, detergent, body wash, lotion, long sleeves, the couch. A loop:
  "Feel something. / Search. / Find nothing."
- Messenger 1: a pest-control technician, "he did not see the visible signs" of bed bugs, and "House dust mites
  are different. They are microscopic." Messenger 2: friend Rachel (short-term rental manager), "Stop searching for
  the same thing a fifth time."
- Mechanism: "neryl formate" attractant + "adhesive capture surface".
- Product: same paragraph as #2. "CaptureCards are not designed for bed bugs. They are not a medical test."
- Results: explicitly **no** symptom result. "The change was that I finally stopped repeating an investigation."
- Close: "Sometimes finding nothing does not mean you imagined everything."

**#4 e3e16d3b: "Wasn't Only Menopause" (caption ~1.65k; video 124 s)**
- Hook: a cabinet of sprays/antihistamines, then "Every one of those was working on me, or on the surface of the bed."
- Backstory: sleep loss filed "in the same box as the hot flushes".
- Messenger: an unnamed "she", with "the change can make you more sensitive to allergens… It was the menopause meeting
  my mattress."
- Mechanism: lure "rather than sealing them in the way a cover does".
- Product: "Capture Cards" (~50%). Skeptic line: "A card under the mattress? After everything I'd already spent?"
- Results: week-12 phone-light reveal.
- Close: "don't spend years treating only half of it"; the P.S. sister text "oh my god."

**#5 59b2ef1e: "Allergist asked how often I dust" (~6.4k)**
- Hook: insult from an authority + "I almost walked out" pride.
- Backstory: an identity portrait, "I iron pillowcases. My spice jars face the same direction."
- Authority 1: the allergist, "This has nothing to do with how clean your house is." Test result: house dust mites.
- Mechanism lecture: "Dust mites don't eat dirt. They eat us."; "You cannot out-clean biology."
- Authority 2: niece Becca (insects grad student), "It's not a cleanliness thing, it's a habitat thing." She dismisses
  covers and sprays, introduces "bait traps", and gives the "lint screen… You get the receipt" metaphor.
- Product: Linda chooses CaptureCards herself ("She didn't have a brand loyalty."), then 3-month cards, no
  insecticide, guarantee.
- Results: "The nights improved first — somewhere in the second week"; "Not a miracle. A trend." Six-week card
  autopsy: "pepper in amber" and "It was vindication."
- Close: identity absolution ("It's happening in spite of it."), guarantee, comic P.S. ("YOUR PROBLEM NOW").

**#6 864fd343: "Mattress Problem" (~1.9k)**
- A compressed version of #1: hook reframe, then "I did everything right", "This is just how I am now", a friend's line
  "You're fighting the wrong battle", the mechanism list ("Washing cleans the fabric. Covers seal it in. Sprays hit the
  surface. Purifiers clean the air."), the product (~55%), "It wasn't overnight", week 1/2/4, 30,000 homes, "it isn't
  your fault", guarantee.

**#7 aeca900d: "Shed Skin" (≥10k)**
- Hook: a ritual, "I washed our sheets every Sunday for seven years." followed by sensory lines ("That clean laundry smell").
- Messenger 1: a 12-year-old daughter's question, "If we shed skin while we sleep, where does all of it go?"
- Backstory: the mattress's life story (sick days, Mother's Day breakfast, thunderstorm). "My entire cleaning routine
  stopped at the fitted sheet."
- Failed fixes: vacuum, baking soda ("smelled faintly like the inside of our refrigerator"), a "natural" spray,
  a zippered protector, the husband's "Maybe mattresses are just kind of gross."
- Messenger 2: friend Megan (vacation rentals), "I used to treat fresh sheets and a clean mattress like they were the
  same job."
- Product (~75%): neryl formate, no spray, "not pretending to clean the entire bedroom".
- Results: **less anxiety**, not symptoms ("that made me less anxious about the bedroom").
- Close: "The sheets were never the part I overlooked. They were simply the part I already knew how to clean."

**#9 12750726: "Hotel / Back Home" (9–10k)**
- Hook: a natural experiment (five clear hotel mornings, then blocked at home).
- Backstory: the morning check-in ritual; a blame list (pollen, fan, dog, detergent…); "My husband slept beside me
  and felt fine."
- Middle: the hotel described as deliberately ordinary ("beige carpet"). Then a memory sweep of other trips: "I had
  just never connected them."
- Messenger: sister, "What was the one thing you were around for eight hours every night?"
- Mechanism: soft education plus "Their presence is also not the same thing as a home being visibly dirty."
- Product (~72%): "one practical place to start."
- Results: none claimed. "They gave me a comparison."
- Close: "'What is different about where this happens?'"

**#10 464ab2f8: "GP / Viral" (~18k, 7 copies)**
- Hook: profanity, then a confession: "I laughed at a patient in my consult room."
- Backstory: a GP of 24 years dismisses patient Jan ("It's viral, Jan."); the tearoom gluten joke.
- Reversal: the GP moves into the spare room (2009 inner-spring mattress, wool doona); the symptom stack (nose, 2am,
  snoring, elbow-crease patches, puffy eyes).
- Failed fixes with prices: vaporiser goes mouldy, saline, Telfast, hot washes, $870 purifier, $264 mattress steam,
  $250 ENT ×2. Work errors ("Wrong dose").
- Crisis: 3:12am, an ambulance, "Heart attack." A former student registrar says "It's viral… have a chat to someone."
- Research: ASCIA quotes, "84% of households", a Victorian study on inner-spring/wool, "vacuuming… puts more allergen
  into the air for up to 20 minutes".
- Messengers: Jan returns well, then Keiko from Osaka with four objects on a table: "Nobody is cleaning inside the
  bed." / "In Japan we do not chase them. We make them come out."
- Product (~72%): "TrueClean Capture Cards", 50 cm, "1,206 of 1,210 mites".
- Results: week 1–12 diary (sleeps through on night five; elbow patches gone by week 6). The colleague's patients:
  "Nine… Seven… Two say their husbands are back in the bed."
- Close: an anti-profession manifesto ("It was never viral. It was the bed."), a "doesn't save you" list, guarantee,
  "A pest scientist in Brisbane has written up the research", two P.S.s with a share request.

**#11 ab19804f: "Mother in a recliner" (~8.3k, stopped after 0 days)**
- Hook: a scare stat, "Up to 10 million tiny arachnids… Living. Breeding. Inches under your face."
- Backstory: the mother's 20 years ("By year fifteen she'd stopped sleeping in her bed"), a $2,000 anniversary
  mattress; the narrator at 66: "I was becoming her."
- Failed fixes: hot wash, zip cover, purifier, new pillows, the spray on the nightstand.
- Messenger: a 2 AM search, then "the comment… fifty replies deep in an allergy forum."
- Mechanism: "A dead mite carries the same allergen as a live one."; "twenty droppings a day."
- Product: the narrator orders by 4 AM; "Little cards"; named "Capture Cards" late (~75%); 99% lab claim.
- Results: week 1/3/5.
- Close: a symptom checklist, a "crossroads" two-path close, "Nobody is coming to look inside your mattress",
  "Margaret", guarantee, then a P.S. with "65% off" and a P.P.S. "I'm not going to end up like Mom."

---

## 4. Patterns

### What recurs in the longest-running and best-ranked long copy
- **The only long-copy ad with real staying power is the shortest one.** That's #1 (≈2.7k caption on a 48 s video,
  116 days, best long-copy rank 72–107). The ≥9k "native story" image ads all launched as a batch on 10-06 and sit at
  ranks 293–498 and falling. *(Inferred: TrueClean is testing very long natives as a cohort, and none has broken
  out.)* The best of that batch is the skin/bed-bug story (#8, 293), followed by the allergist story (#5, 340).
- **A spine of failed fixes plus "it's in the foam, not the fabric".** Every ad lists washing, covers, sprays and
  purifiers, then tells the reader each one touches the wrong layer. The best-ranked ones state it as a 4-part
  parallel ("Washing cleans the fabric. Covers seal it in. Sprays hit the surface. Purifiers clean the air.").
- **A second-person messenger delivers the turn.** That's a sister, a niece, a friend with rentals, a daughter, a
  pest tech, an allergist, a patient or a Japanese grandmother. The narrator never works it out alone, and the
  messenger gives one quotable reframe line.
- **Blame removal and identity protection.** "It isn't your fault", "You cannot out-clean biology", "not some moral
  judgment on your housekeeping". The clean-house identity is the main emotional lever in #5, #7 and #3/#8.
- **The phone-light card reveal is their signature proof.** It appears in #1, #4, #5, the rank-3 video and the rank-6
  video. *(Inferred: it's the closest thing they have to a demonstrable result.)*
- **The product is named late.** In most of the long ones it first appears 55–75% of the way through. #1 never names
  it in the caption.
- **The link repeats 3–5 times** in the October native batch, with no offer and no guarantee in that batch.
- **Week-by-week timelines** (week 1/2/4, or 1–12) appear in the claim-heavy versions.

### Two copy "registers" running side by side
1. **Compliance-safe natives** (#2, #3/#8, #7, #9, all launched 10-06/10-16). Every symptom is hedged: "not a medical
   test", "did not diagnose", "can be associated with". There are no symptom results, no stats, no offer, and the same
   boilerplate product paragraph appears in all four. *(Inferred: written for a stricter policy review. They read
   like one template with swapped stories.)*
2. **Claim-heavy direct response** (#1, #4, #5, #6, #10, #11, and all three top short ads). These carry symptom
   timelines, 99%, 30,000 homes, 50 cm, 90-day guarantee, 65% off and "patented".

### What the stopped ad (#11, recliner) did differently
- It's the only long-copy ad built on a **scare statistic** ("10 million… Breeding. Inches under your face.").
- **It's an 8.4-minute video**, against 48 s for #1 and 75–114 s for the top short ads.
- **A discount appears only in the P.S.** ("up to 65% off"); no other long-copy ad uses a % discount.
- **The proof is an anonymous forum comment**, not a named person in the narrator's life.
- **The messenger isn't a relationship.** Every live long-copy ad has a family member, friend or professional in the
  room; this one has a stranger online.
- It uses **hard-close devices** ("You're at a crossroads… One path… Another path", "Every night you wait…").
- *(Inferred, and the 0-day stop could just as easily be a policy rejection or a delivery issue as a performance
  call; Swipes can't tell which.)* The "arachnids/breeding" disgust framing plus the medical symptom checklist is the
  most likely trigger for a review flag.

### Claims TrueClean makes that we can't use (flag, don't copy)
| Claim (verbatim) | Where | Why we avoid it |
|---|---|---|
| **Symptom relief / timelines:** "Week four: sleeping through, waking up far less blocked"; "The sneezy first hour… thinned out to almost nothing by week four"; "the rough red patches… couldn't find them"; "Nine of them say the 2am wake ups have stopped" | #1, #5, #6, #10, #11 | Health or treatment outcome claims |
| **Lab %:** "In lab testing, up to 99% captured"; "1,206 of 1,210 mites"; "99% effective" | #4 video, #10, #11, rank 3, rank 6 | Their test, their number |
| **Distance:** "from up to 50 cm" / "up to 20 inches away" | #4, #10, rank 3, rank 9 | Their lab claim (their sources disagree on the figure) |
| **Ingredient names:** "neryl formate", "neryl propionate" | #3/#8, #7, rank 9 | Their formulation (two different names in their own ads) |
| **Customer count:** "Over 30,000 homes" | #1, #6, rank 3, 6, 13 | Their count |
| **Guarantee wording:** "90-day money-back guarantee, full refund, no return needed" | #1, #5, #6, #10, #11 | Their exact offer language |
| **"Capture Cards are patented"**; "world's first trap made just for dust mites" | rank 9 | IP/priority claims |
| **Discount:** "up to 65% off" | #11, rank 3 | Their offer |
| **Scale stats:** "100,000 to 10 million"; "about twenty droppings a day"; "84% of households"; "number one cause of allergies" | #11, #10, rank 6, rank 9 | Unsourced or third-party stats framed as theirs |
| **Medical authority characters:** a GP narrator, an allergist, ASCIA / National Asthma Council quotes; a "Pest Scientist" headline on a GP body | #5, #10 | Invented professionals and third-party endorsement framing |
| **"It was never viral"**, "Heart attack" ER scene, "doesn't save you" lists aimed at medicine | #10 | Anti-medical framing |
| **Menopause causation:** "the change can make you more sensitive to allergens" | #4, rank 3 | A hormonal/medical claim |

### Comment themes (from the rank-3 and rank-6 short ads; long-copy posts had none stored)
- **"Covers already solve this."** "And this is why we have mattress protectors!" (71 likes, the top comment);
  "Covers that are zippered and less than 10 microns work just as well"; "Just go to Walmart and buy some mattress
  covers with zippers".
- **"Attracting them to my pillow."** "I don't want to "attract" them towards my pillow" (30 likes); "I'm not going to
  sleep next to a trap."; "Am I supposed to sleep with these things on the bed?"
- **New-mattress objection.** "I've got a brand new mattress and my nose still does this." (60 likes, 22 replies,
  the top comment on rank 6); "Bought a new mattress, bedding and pillows. No relief".
- **Alternative explanations.** Turbinates, gravity and blood flow (18 and 13 likes); deviated septum; "Mine get
  stuffy on the side I lay on no matter where I'm sleeping"; "I have the same problem when I sleep on an air
  mattress.. no mites there."
- **"Can't see / how do I check."** "How do I see the card… as they seem sealed?"; "How would we know if they are
  invisible?" *(The exact phrase "can't see anything on the card" doesn't appear in the 100 comments I read; these
  are the closest.)*
- **Mechanism skepticism.** "How do they get in if it is sealed?"; "Please explain how mites get inside a sealed
  mattress!?"; "I Asked Chat gpt, sounds like it doesn't work."; "Does this really work any real people try it".
- **Ad-style backlash.** "click bait style, not coming to the point… makes you look fake"; "this AI video is
  soooooo scary"; "Out of 114 comments we see only 4. Hmmm" (suspected comment hiding).
- **Practical questions.** Platform beds ("it'll fall through"), Tempur-Pedic, pillows, how long cards last, smell
  for asthmatics ("I have asthma and triggered by chemicals"), price before entering info, "Make it available on
  Amazon!!!!" (70 likes).
- **Disgust and avoidance.** "I think I'd rather not know"; "This would freak me out!"; "My skin is crawling"; also
  the counterpoint "That's disgusting. I want it."
- **Home remedies.** UV lamp, clove oil, 33% humidity, steamer, bleach on pillows, a new cheap mattress every 3 years.

---

## 5. Takeaways for NaturalAway long-form stories

Format and structure only. Brief StefanBrain on these; don't paste TrueClean lines into a brief.

### Formats and structures worth borrowing
1. **A mid-length caption on a short video beats 10k-character walls** in their own account (#1 at ~2.7k/48 s is the
   only long-copy survivor at 116 days). For statics, test ~2–4k long stories before any 9k+ ones.
2. **Natural-experiment hooks.** "Better away, worse at home" (#9) and "one partner fine, one not" (#2) are strong
   *structures*: they let the reader self-diagnose without a medical claim. Our "it's this house" and "partner in
   bed" arcs fit these patterns, with our own details.
3. **A messenger from the narrator's life who gives one reframe line.** This is the consistent hinge in their live ads.
   Our arcs supply better messengers than theirs (an adult child at a parent's bedside, a partner), and they come
   from real Reddit journeys.
4. **An identity hook ("I'm the person who cleans").** The proud-cleaner opener (#5) and the ritual opener (#7) work
   *(inferred from #5 being the best-ranked claim-heavy native)*. Our "cleaning treadmill" arc can own this
   emotionally, framed through exhaustion rather than pride.
5. **Self-blame removal before the product.** Every live ad does this. Keep the beat, in our words.
6. **Name the product late but not never.** 55–75% through is their norm; #1 never names it in the caption, which
   relies on the video. For a static, the product has to appear somewhere the image can carry it.
7. **Run two registers in parallel.** A hedged, compliance-safe native, and a claim-light DR version once a guarantee is
   confirmed *(NaturalAway has no confirmed guarantee yet; the 30-day one is Comfort Wear's)*.

### Gaps they leave that our 10 Reddit-journey arcs can own
| Our arc | What TrueClean does | Gap for us |
|---|---|---|
| Bed is the enemy | Core of everything, mostly mechanism talk | Own the *feeling*: dread of bedtime, avoiding your own bed. #11 touched it (recliner) and was stopped |
| Cleaning treadmill | Present as pride (#5) or OCD comedy (#7, #3) | The exhaustion, cost and resentment angle, with time lost every week. They play it for laughs |
| Stolen years / brain fog | Only "Foggy head" (#1) and "twenty years" (#11) | No live ad centres on lost time, career or memory. **Open lane** |
| Parent at bedside | Only #11 (mother; stopped) | An adult child caring for a parent. Their single attempt was scare-framed. **Open lane, needs a gentler tone** |
| Partner in bed | #2 (partner fine as false proof); #10 (husband to couch) | The relationship cost (separate rooms, snoring, intimacy) is almost untouched |
| Dismissed / misdiagnosed | #10 is anti-doctor; #5 has a rude allergist | The "dismissed" feeling *without* attacking doctors, which leads into our add-on arc |
| Money pit | Prices in #1 ($200 purifier) and #10 ($870, $264, $250) | A full tally of spend is still open; keep figures to the narrator's own spending, not product comparisons |
| It's this house | #9 (hotel), rank 6 ("gone the week you sleep somewhere else") | A specific house (old rental, move-in, basement bedroom) rather than a hotel. Theirs is travel |
| Skin that won't settle | #3/#8 (bed-bug hunt, heavily hedged, no outcome) | Their skin ad is all search and no resolution. Ours can carry the long journey, with outcomes kept to what claims allow |
| Turning point as an add-on to a doctor's plan | #10 says "Keep doing what your doctor tells you" once, buried in an anti-doctor rant | **A clear lane**: the product as one practical step alongside care, never instead of it. It's credible and fits policy |

### Objections our stories should answer in-story (from their comments)
- "I already have a zippered cover" (the top comment)
- "I just bought a new mattress"
- "I don't want to attract mites to my pillow"
- "How can I tell it's working?"
- Platform beds and pillows
- Smell for people with asthma
- "Is this an AI or clickbait ad?" Real-feeling, specific, unhurried narration is the answer; their 10k walls
  draw "not coming to the point" complaints.

### Lines, claims and devices to avoid because they're TrueClean's
- **Product and mechanism phrasing:** "CaptureCards"/"Capture Cards"; "thin, passive lure and adhesive cards";
  "plant-derived scent/pheromone lure"; "lures the mites up and out of the foam"; "the source, not just the surface";
  "pull them out instead of cleaning around them".
- **Their signature devices:** phone-light/flashlight card reveal, cutting the card open, "the receipt"/lint-screen
  metaphor, "pepper in amber", "check in, they don't check out".
- **Their numbers and offers:** 99% / 1,206 of 1,210, 50 cm / 20 inches, neryl formate/propionate, 30,000 homes,
  "90-day money-back guarantee, full refund, no return needed", 65% off, "patented", "world's first".
- **Their reframe lines:** "You don't have an allergy problem. You have a mattress problem."; "You cannot out-clean
  biology"; "Dust mites don't eat dirt. They eat us."; "Nobody is cleaning inside the bed"; "fresh sheets and a clean
  mattress… same job"; "changing the tablecloth and calling the table clean"; "It isn't willpower."
- **Their story details:** a GP/allergist/pest-scientist narrator; a Japanese grandmother with mite sheets; a niece
  entomologist; a vacation-rental friend; the hotel-wedding trip; the 12-year-old's skin question; the husband who
  sleeps anywhere; the four-night bed-bug flashlight hunt; the recliner mother; perimenopause/menopause "more
  sensitive" framing.
- **Their headline patterns, verbatim:** "It's Not Pollen. It's Your Mattress."; "Your Sheets Are Clean. Your
  Mattress Isn't."; "I Tried Everything…This Was The First Thing That Worked."
- **Devices that likely hurt them:** scare stats ("10 million… breeding"), forum-stranger proof, a % discount in the
  P.S., 8-minute videos, profanity openers, anti-doctor manifestos, and a headline that doesn't match the body (6ccc688f).

---

### Ad ids read
Long-copy: 3d549e54, 0956876a, 6ccc688f, e3e16d3b, 59b2ef1e, 864fd343, aeca900d, 34784378, 12750726, 464ab2f8,
ab19804f. Short-copy comparison: 94557834 (rank 3), 471164d9 (rank 6), 918fdfb2 (rank 9). Swipes brand page:
https://stefanbrain.com/swipes/brands/ec57310d-fe0b-4252-beae-1a17de1cc7c9
