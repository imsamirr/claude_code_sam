# Dust mite capture cards: unused audience angles from YouTube and Reddit (research only, no files written, no ad copy)

All view, like and score counts are as read on 2026-12-09. Quotes are verbatim, typos included. Angles are described as ideas only; any actual copy still has to go through StefanBrain.

## 1. Tools: what worked, what failed, how much was read

| Tool | Result |
|---|---|
| `WebSearch` for YouTube discovery | Failed in practice. Returned news articles, no watch URLs or view counts. |
| `web_extract` on YouTube search pages | Partly worked: 3 of 4 pages rendered titles and rounded views, but no video URLs. Not tried on watch pages because the scraper worked. |
| Direct `curl` of YouTube search pages (Bash) | Worked best. Gave video IDs and exact view counts for 16 search terms. "Odactra" and one other query failed to parse. |
| `scrape_social_comments` (YouTube) | Worked. 24 videos submitted, 19 returned comments, 5 returned none. 749 comments with like counts. |
| `research_shortform` (TikTok) | Worked but thin: 11 of 25 videos met its filters. No TikTok comments were scraped. |
| YouTube Shorts | Titles found; view counts did not parse, so Shorts popularity is unverified. |
| `reddit_search` / `reddit_thread` | Worked. 27 searches (about 330 post excerpts) and 28 threads opened. About 16 threads returned comments (roughly 150 comments); the rest returned the post body only. |

Thin or nothing found: r/Nurses, r/Teachers, RV/vanlife, military, pregnancy, running. Singers discuss post-nasal drip but almost never name dust mites.

## 2. YouTube landscape

**Top videos (search sorted by views, mite-relevant only)**

| Views | Title | Channel | URL |
|---|---|---|---|
| 4,840,601 | Is Dust Mostly Dead Skin? | Veritasium | https://www.youtube.com/watch?v=jn5M48MVWyg |
| 3,090,241 | Meet the Dust Mites, Tiny Roommates That Feast On Your Skin | Deep Look | https://www.youtube.com/watch?v=ACrLMtPyRM0 |
| 1,193,900 | Here's how to clean your mattress | Business Insider | https://www.youtube.com/watch?v=-VNNXiTprDI |
| 770,653 | The Best Way to Clean Your Mattress! | Clean That Up | https://www.youtube.com/watch?v=ihnocJ8f_58 |
| 769,206 | Bed Mites: Allergies, Dangers… (Spanish channel) | La Guía de las Vitaminas | https://www.youtube.com/watch?v=AiFyXlAAhrc |
| 668,086 | 3 Facts About Dust Mites You'll Wish You Never Knew | SciShow | https://www.youtube.com/watch?v=6hF8y41KXDM |
| 610,484 | 15 Ways to Get Rid of DUST MITES Quickly | Natural Health Remedies | https://www.youtube.com/watch?v=VEnoDymGpwk |
| 576,932 | The Unknown Micro World: Dust Mites | Mr1in10 | https://www.youtube.com/watch?v=47CIdUld8eQ |
| 527,943 | Ventia Rapid Home Allergen Test for Dust Mites | InBio | https://www.youtube.com/watch?v=-gkNsGskXKM |
| 472,424 | How to Quickly and Easily Remove Dust Mites from Your Mattress (Spanish-language comments) | BedLab | https://www.youtube.com/watch?v=CSVVkby3upo |
| 317,260 | Dust Mites under the Microscope, in Hi-Def | Jeffrey Miller MD | https://www.youtube.com/watch?v=_vlsxTB9dHg |
| 284,894 | Do I Have Bed Bugs or Dust Mites? | Solutions Pest & Lawn | https://www.youtube.com/watch?v=d5vsoO_Gi_U |
| 269,633 | What Is a Dust Mite Allergy? | Wyndly Health | https://www.youtube.com/watch?v=tW8XXyynNns |
| 198,531 | Dust Mite Allergy Causing Bedtime Nasal Congestion | Fauquier ENT | https://www.youtube.com/watch?v=nWq47Vyxm5M |
| 183,828 (4 months old) | This Mattress Cleaner Found The Real Problem In My House | Candid Clara | https://www.youtube.com/watch?v=dZoqXngWjmg |
| 175,682 | Millions of Microbes Are Living in Your Mattress | Dr. Eric Berg | https://www.youtube.com/watch?v=qsgYXh9y0ZI |
| 68,952 | Blocked Nose or Asthma at Night? How to Eradicate House Dust Mite | Vik Veer, ENT | https://www.youtube.com/watch?v=4USV9tq932s |

Face-mite (Demodex) videos are also large (Deep Look 4.6M, Dr. EyeGuy 1.87M), but that is a different organism.

**What made them big**
- **Macro and microscope nature footage** with a "roommates in your bed" premise (Deep Look, SciShow, Mr1in10). Viewers are mostly not allergy sufferers; they come for disgust and curiosity.
- **Myth-check science** (Veritasium).
- **Mattress-cleaning how-to** from cleaning channels, where dust mites are a side topic.
- **Home-remedy listicles** (15 ways, alcohol, eucalyptus).
- **Short doctor explainers** tied to one symptom (Fauquier ENT, Wyndly).
- **Bed-vacuum reviews** are the growth format now. On TikTok almost everything returned was a TikTok Shop affiliate demo of a UV bed vacuum built on "I thought my bed was clean until I saw this" and a sensor light that changes colour. Largest genuinely on-topic one: 257,583 views (https://www.tiktok.com/@claugonzalez_official/video/7699623460330327310).

**Top comment themes**
- **Watching in bed, disgust, phantom itch** (Deep Look): "WHY AM I WATCHING THIS IN BED" (3,900 likes); "I feel so unclean." (2,700); "Itching intensifies" (2,500); "A peaceful night's sleep has left the chat" (2,000).
- **Rent-free roommate humour**: "Nobody: Dust Mite: Its free Real Estate" (903); "100,000 of these guys are living in my bed and dont even pay rent. I'm going to go wash my sheets in hot water now." (315, SciShow).
- **Absurd overreaction**: "Great, now I have to go burn my house down…" (1,500); "A nuke seems the easiest option." (314, 15 Ways).
- **Pushback on fear**: "But they clean us by eating dead skin!" (53); "That's so sad! It's terrible the FEAR they put us Humans thru." (19, Berg).
- **The workload**: "So basically in short, fighting these things becomes a full-time occupation." (57); "Il have to give up my job to do all this cleaning" (47).
- **Gadget scepticism**: quoted under angle 2.
- **DIY regret**: "This isn't CLEANING anything, it's DEODORIZING. Big difference." (385, Business Insider).
- **Symptom recognition** on the doctor videos: "I wake up regularly with stuffed nose, could this be due to dustmites?" (51, Fauquier). The incumbent already owns this.

## 3. Candidate new angles, ranked

Ranking weighs audience size, intensity, distance from the incumbent's list, and claim safety. A caution that applies to every angle: no treat, prevent or relieve claims for allergy, asthma, eczema or sleep; no "bites"; no mite counts.

**1. The protocol is a second job.** The standard advice (hot wash weekly, vacuum daily, encase, dehumidify) is exhausting, and people are burned out on it.
- Speaks to: diagnosed sufferers already doing "everything", and the newly diagnosed facing the list.
- Evidence: the two YouTube workload comments above. "I vacuum every day, but dust mites still laugh at me" (score 38, 57 comments, https://www.reddit.com/r/Allergies/comments/1t3m3fe/). "It has since become my outside of work job to manage and research…" (10, https://www.reddit.com/r/Allergies/comments/1sq6gci/).
- Size: large; it recurs on every how-to video and in most r/Allergies threads.
- Caution: position as one low-effort addition, never as a replacement for washing or covers.

**2. The grey powder from a bed vacuum is not mites.** Bed vacuums are the hot category, and the top-liked comments already doubt them.
- Speaks to: bed-vacuum shoppers and owners, CleanTok viewers.
- Evidence: "The "dust mite sensor" is a marketing ploy, it simply detects dust rather than dust mites… Besides, it's the fecal matter of the dust mites rather than the dust mites themselves that are allergens." (162 likes, top comment, Candid Clara). "You can see dust mites only under microscope! So you can only be sure the vacuum cleaners pickup a lot of dust and only hope they pickup mites as well." (12, https://www.youtube.com/watch?v=zlO9n1PoLdQ). "dust mites cannot be seen by the naked eye… probably skin flakes" (51, https://www.reddit.com/r/CleaningTips/comments/pmpuv6/).
- Size: large and growing.
- Caution: the same sceptics will ask what is actually visible on a card. Any "visible proof" needs to be literally true and ideally microscope-verified. No disparaging named brands without substantiation.

**3. The dog is the one with the dust mite allergy.** Owners get a vet result naming house dust mites or storage mites after months of paw-chewing and scratching.
- Speaks to: dog (and some cat) owners with an itchy pet. This is different from the "pet owner" human persona already found.
- Evidence: "He scratches his belly until it's completely raw… We vacuum every day" (score 64, https://www.reddit.com/r/DogAdvice/comments/1svfzka/). "She constantly licks and chews her paws, I have to pop a cone on her overnight" (https://www.reddit.com/r/dogs/comments/sddjff/). Boxer thread score 78 (https://www.reddit.com/r/Boxer/comments/1lk4gjz/). YouTube: "Happy your pooch isn't scratching as much." (34 likes, Candid Clara).
- Size: medium, high intensity and high spend (Apoquel, Cytopoint, shots).
- Caution: no veterinary claims. Storage mites live in kibble and are a different species; whether the card lures them is unverified. Pet-safety substantiation needed for use in a dog bed.

**4. Fine everywhere except one bed.** People notice they are symptom-free at college, on holiday or at their own flat, and flare in one specific house or bed.
- Speaks to: adult children visiting parents, parents of college kids, hosts preparing a guest room. Seasonal fit with holidays.
- Evidence: "No matter where I am in the world, I have no symptoms at all… But whenever I go visit my parents, my allergy starts acting up again" (https://www.reddit.com/r/AskDocs/comments/1oam8cv/). "He's fine when he's away at college or on vacation, but as soon as he's home the sneezing starts." (https://www.reddit.com/r/Allergies/comments/1lgxmfe/). "At my grandparents i sleep horrendously but I do just fine in other places" (score 27, https://www.reddit.com/r/Allergies/comments/z6u0dy/).
- Size: medium; many small threads rather than one big one.
- Caution: other causes (pets, mould) are common in these stories, so do not assert mites are the cause.

**5. The things you cannot hot-wash.** The protocol breaks at comforters labelled cold-only, the sofa, upholstered headboards, heated blankets, and homes without a hot cycle.
- Speaks to: cold-wash households, renters, sofa nappers.
- Evidence: "None of what I find have care instructions you can wash on hot." (38 comments, https://www.reddit.com/r/Allergies/comments/1hr4b0f/). "I use Eucalyptus oils in the wash, as no hot water to wash bedding." (44 likes, 15 Ways). "Do they live in couches too??" (https://www.youtube.com/watch?v=CxadELLLc-I).
- Size: large (most US laundry is cold; unverified statistic).
- Caution: no claim that the card cleans or de-allergens the item.

**6. People who hate encasements.** Zip covers feel hot, plasticky or crinkly, and some rip them off.
- Speaks to: hot sleepers, heavy latex-mattress owners, sensory-sensitive people.
- Evidence: "How tf are you guys sleeping on dust mite covers, I feel like I'm sleeping on hot glue" (score 33, 37 comments, https://www.reddit.com/r/Allergies/comments/1padev0/). "I've literally bought three different ones and hated them all" (https://www.reddit.com/r/Allergies/comments/9tfqrw/). "Those waterproof mattress protectors make me sweat" (14 likes, Clean That Up).
- Size: medium.
- Caution: allergists recommend encasements; do not claim equivalence.

**7. Roommates who do not pay rent.** The mass, non-allergic audience relates through humour about freeloaders and through the moment of watching in bed. This is a different comic frame from the incumbent's mite point-of-view.
- Speaks to: broad cold audience, younger viewers.
- Evidence: the 3,900-, 903- and 315-like comments above; "Im probably still the most disturbing thing that sleeps in my bed" (208, SciShow).
- Size: very large reach, low purchase intent.
- Caution: the "100,000" figure comes from the video; do not reuse it.

**8. The partner is the buyer.** One person sneezes or coughs in the shared bed; the other researches and shops.
- Speaks to: wives, girlfriends, husbands of sufferers; couples where a partner cannot sleep over.
- Evidence: "my boyfriend can't go to sleep without having an asthma attack and a clogged up nose" (21 comments, https://www.reddit.com/r/Allergies/comments/1okwbh2/). "My wife wakes up at 3am sneezing, itchy skin, stuffed up" (score 10, https://www.reddit.com/r/Allergies/comments/16efvrk/). "R.I.P to the dust mites who had to endure my snoring every night" (116 likes, Wyndly).
- Size: medium.
- Caution: no asthma or snoring claims.

**9. Closed-house winter and humid-climate living.** Sufferers report a winter surge and a "moved here and it started" pattern in humid places.
- Speaks to: Florida, Gulf Coast, coastal Carolinas, Hawaii; everyone in heating season.
- Evidence: "I hate having dust mite allergies ....winter is the worst!" (23 likes, Wyndly). "every winter we turn the AC off completely, and the indoor humidity shoots up" (Florida, score 13, https://www.reddit.com/r/Allergies/comments/1ycx1i2/). "here I am living in dust mite heaven in coastal SC" (https://www.reddit.com/r/Allergies/comments/1x0xzuu/).
- Size: large and geo-targetable.
- Caution: people disagree about winter ("Winter is actually best for me", 15), so tie it to humidity and closed windows, not a universal season claim. Card performance in high humidity is unverified.

**10. The new-mattress moment and the serial replacers.** People throw out mattresses and pillows and the problem returns.
- Speaks to: recent mattress or pillow buyers, people about to replace one.
- Evidence: "I have bought multiple new mattresses. But every time, after a few months it gathers enough allergen…" (30 comments, https://www.reddit.com/r/Allergies/comments/1puido2/). "we buy cheap pillows and cheap mattresses from John Lewis which get slung every 6 months" (5 likes, Vik Veer). "Getting a new mattress won't fix the problem" (Solutions Pest).
- Size: medium, with a clear purchase trigger.
- Caution: do not claim the card keeps a mattress allergen-free.

**11. The home-remedy graveyard.** Baking soda, vinegar, Vicks, Lysol, essential oils, ironing the mattress.
- Speaks to: DIY and natural-remedy viewers, including a visible Spanish-speaking audience.
- Evidence: "The biggest regret I did was put baking soda. And even after a good vacuum I still felt itchy" (282 likes, Clean That Up). "Vicks Vapor Rub Keeps Them Away" (49, https://www.youtube.com/watch?v=nT709U9cdFU). "hasta que cogí la PLANCHA Y LO PLANCHE BIEN POR TODOS LADOS" (13, BedLab).
- Size: large.
- Caution: overlaps slightly with the incumbent's anti-spray angle; keep it about DIY, not chemicals.

**12. Dreading bedtime.** The attack starts on lying down, and people avoid their own bed. The incumbent covers the morning; this is the night.
- Evidence: "Whenever I lay in bed I get massive allergy attacks instantly" (score 49, 60 comments, https://www.reddit.com/r/Allergies/comments/1wa1zon/). "Having a dust mite allergy makes me have an unhealthy relationship with sleep… I have been always avoiding lying in bed" (33, https://www.reddit.com/r/Allergies/comments/1x31z7j/).
- Size: medium, very intense.
- Caution: symptom-heavy; easy to slide into a relief claim.

**13. Keeping the plushies.** Every guide says remove stuffed animals; adult collectors and kids with a lovey refuse.
- Evidence: "I really don't want to stop sleeping with them" (https://www.reddit.com/r/Allergies/comments/1fsqls3/). r/plushies thread, score 55, 33 comments (https://www.reddit.com/r/plushies/comments/1kdp3cc/). "Peluches en bolsa y al congelador 24 horas." (inside the top comment, 145 likes, BedLab).
- Size: niche but passionate (Squishmallow, Jellycat, Build-A-Bear communities).
- Caution: the r/plushies community pushed back on fear ("You are overthinking this", 24).

**14. The make-your-bed habit.** People feed and shelter mites through an everyday routine; allergists tell them to leave the bed open.
- Evidence: "My allergist told me not to make my bed right away in the morning" (inside a 29-point comment, https://www.reddit.com/r/Allergies/comments/1t3m3fe/). "People allergic to dust: Maybe I am allergic to myself." (2,800 likes, Veritasium). Shorts titled "Do not make your bed!" and "Should You Make Your Bed? Dust Mites Say Maybe Not" exist (views unverified).
- Size: broad; low claim risk.

**15. Hotel and travel sleepers.**
- Evidence: "Can't wait to sleep in a hotel again,lol." (101 likes, Berg). "I suffer from a severe nose allergy everytime I travel" (29, Wyndly). "I always bring my own pillow and my Blue air 411." (20, https://www.reddit.com/r/Allergies/comments/1leqjo4/, thread score 43).
- Size: medium.
- Caution: a card is unlikely to matter over one or two nights (unverified); better framed around coming home, or for Airbnb hosts (host thread, 61 comments, https://www.reddit.com/r/airbnb_hosts/comments/1v9tjht/).

**16. The lost years.** Long-term sufferers grieve the time before they knew the cause.
- Evidence: "Dust mite allergy stole more than 20 years of my life" (score 278, 130 comments, https://www.reddit.com/r/Allergies/comments/1rt2ufo/). "Dust mite allergy has destroyed my life" (96, 80 comments, https://www.reddit.com/r/Allergies/comments/1ao6ix1/). "I can barely get 5 - 10 clear headed, productive days per month." (61, 84 comments, https://www.reddit.com/r/Allergies/comments/1sq6gci/).
- Size: highest emotional intensity found.
- Caution: highest claim risk. Use for empathy and identity only; these threads credit immunotherapy and medication, not environmental products.

**17. Nose-surgery and CPAP veterans.** People who had septoplasty or turbinate reduction, or use CPAP, and are still blocked at night.
- Evidence: "septoplasty + turbinate reduction helped zero" (score 21, 60 comments, https://www.reddit.com/r/Allergies/comments/1kplytx/). "I am having my 5th (!) turbinate reduction because my turbs swell up SO much mostly at night due to dust mites." (11 likes, Vik Veer).
- Size: small and desperate.
- Caution: medical territory; extends the incumbent's "tried everything" rather than replacing it.

**18. Adult-onset: "I was never an allergy person."**
- Evidence: "My dust mite allergy was triggered after I got Covid end of 2021" (https://www.reddit.com/r/Allergies/comments/1x0xzuu/). "29… this year is the first where it has been year round. Dust mites." (10, https://www.reddit.com/r/Allergies/comments/1sq6gci/).
- Caution: no COVID causation claim.

**19. Absurd extremes before a modest step.** Burning the house, moving to Arizona, sleeping in a freezer.
- Evidence: "I just sleep in my freezer now. Its the only way." (48, nT709U9cdFU). "Has anyone here relocated due to dust mite allergies" (31 comments, https://www.reddit.com/r/Allergies/comments/1pdiw82/). "I have no choice but to leave asap" (score 81, https://www.reddit.com/r/digitalnomad/comments/11ecmdt/).
- A tone more than an audience; pairs with angles 1 and 7.

**20. A bed that was someone else's first.** Dorms, sublets, furnished rentals, second-hand sofas.
- Evidence: "after i moved out of the carpeted dorms… my eczema improved by about 40%" (https://www.reddit.com/r/Allergies/comments/1ehstuz/). "The person seemingly hadn't dusted in YEARS" (16 comments, https://www.reddit.com/r/Allergies/comments/1agi21v/). "I think I have mites from a couch we got, I know it's not bed bugs but it's still freaking me out" (Solutions Pest).
- Caution: thrift anxiety is overwhelmingly about bed bugs; do not blur the two.

**21. US Spanish-speaking households.** An audience rather than an angle. Two of the top videos by views are Spanish-language or have Spanish comment sections, and the largest on-topic TikTok was Spanish.
- Evidence: "sólo sentía cuando dormia como si algo me picara… buscaba pero nunca veía nada" (20 likes, BedLab).
- Caution: the "picar" (bite) framing is common there and must not be echoed.

## 4. Tempting but weak or risky

- **Bites and crawling sensations.** Very common ("Dust mites do bite.", 17 likes, Berg; "I wish I had someone to help me… my family says I'm crazy", Vik Veer). Mites do not bite, and this audience overlaps with scabies, bird mites and delusional parasitosis.
- **Bed bug confusion.** High search volume (285K video), but the product does nothing for bed bugs and disappointment would be immediate.
- **Face, eyelash and acne mites.** Huge views, but that is Demodex. "everytime my eyelashes itch I wonder if it's dust mites" (875) shows the confusion; exploiting it would be misleading. Pillow-acne threads never implicate dust mites.
- **Mite numbers and weight myths.** "my pillow is 60% death mite" (11); Shorts titled "10 million dust mites could be in your mattress". Unsubstantiated.
- **Pure fear.** One comment (81 likes, Berg) describes a childhood mite article leading to "6 years of psychologist consultation" and an OCD diagnosis; many others say mites are harmless unless you are allergic. Fear-first creative invites backlash and policy flags.
- **Eczema, asthma, sleep apnea, gut health, children's face shape or attention.** All present in the data and all disease claims.
- **Storage mites in kibble.** A different mite and source.
- **Morning puffy face and dark circles.** Real ("you could even call it a moon face"), but it duplicates the incumbent's "you look under-slept" angle.
- **Singers, athletes, shift workers.** No meaningful mite-specific conversation found.

## 5. Native formats the incumbent is not using

- **Macro or microscope nature-documentary style** with calm narration, the format behind the two biggest mite videos, applied to a real used card. This is also the honest answer to gadget sceptics.
- **"You are watching this in bed" direct address**, built on the single most-liked comment pattern.
- **Comment-reply videos** answering real sceptic comments ("are y'all actually SEEING dust mites???").
- **Honest side-by-side with a bed vacuum**: what the canister powder is versus what is on the card, under magnification.
- **Home allergen test kit before and after.** The InBio test video has 527,943 views. Only if results are real and the claim is limited to what the test measures.
- **Pocket-microscope customer footage** ("i enjoy watching dustmites in my room with a pocket microscope", 23 likes).
- **Cleaning-channel integrations** in long-form mattress-care videos, where a protector is already the hero product.
- **Two-minute ENT or allergist whiteboard explainer** tied to one moment (lying down), in the Fauquier style.
- **Dog-bed demonstration** in pet-creator content.
- **Scale-comparison Shorts** (mite versus a grain of salt or a hair); several exist, performance unverified.
- **Daily-habit myth checks** (make the bed or not, sunlight, freezer for plushies).
- **Roommate sketch comedy** from the human side (the landlord, the lease) rather than the mite's.
- **90-day card-swap time-lapse or diary**, suited to a slow product; the opposite of the instant red-light vacuum demo.
- **Spanish-language creator versions** of the above.

Working files are in the session scratchpad (temporary): /tmp/claude-0/s/686210926097/scratchpad/c1.csv and /tmp/claude-0/s/686210926097/scratchpad/c2.csv (YouTube comments), /tmp/claude-0/s/686210926097/scratchpad/yt/all.json (YouTube search results), /tmp/claude-0/s/686210926097/scratchpad/shortform.md (TikTok results).
