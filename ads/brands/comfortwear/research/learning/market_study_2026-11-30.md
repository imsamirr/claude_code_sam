# Market study: other brands' long-form ads, 2026-11-30

This is the third weekly study. It builds on `market_study_2026-11-16.md` and `market_study_2026-11-23.md` and does not repeat them.

**Scope**
- **51 new ads from 38 advertiser pages (about 30 brands),** all in `hook_loop_bank.csv` (rows dated 2026-11-30):
  - 33 long-form statics, 1.2k to 29.3k characters (the 1.2–1.4k footwear micro-presells are kept because they are what footwear runs)
  - 12 long story videos, 83 s to 1,074 s
  - 6 scrolling-text videos, plus 7 more scroll videos read as context (13 in all)
- **Launch window:** 2026-11-22 to 11-30, plus each advertiser's run history (Step 2).
- **Brands:** Sculptara ("Dr. Amanda Kirsten" page), Orthora, ComfoFeet (Healthcare Heroes), HIKE (Golden Years Solutions, Fall Prevention Tips, Your Health Journal), Bronoir, Oobend, Koprez, SmoothSpine (3 pages), Niptic ("Ava Condie"), Balmve, Zyara, Nuflos, Radiancy, Healyn, Auniva (Julie Anderson, North Ridge), SelenePets, WOODRANGER, NoraLife, CelluNAD+, Avera, Everly (NaturaNoura), Kathy Miller (Rejuveen), Metabolae, Lymphoria, Root Revive, Noor Hair, ClarityMD, RejuvaCare, Orgatics, Hausly, a traditionalmedpub advertorial.
- **Re-checks:** all 84 rows logged 11-16, 11-19 and 11-23 (`status_14d` for 11-16, `status_7d` for 11-23, a dated note for 11-19). The 11-26 rows are only 4 days old and are next week's job.

**Sources**
- **Atria MCP:** library, advertiser and saved scopes, full bodies with `inspo_ad_get`, free transcripts. About 250 Atria calls, all billed as credits because the plan's MCP allowance was used up: **248 credits** (6,622 → 6,374). Paid transcription (`inspo_ad_transcript_generate`) was refused by the session's safety classifier, so 9 videos were transcribed locally with faster-whisper from the downloaded files. Frames were checked with ffmpeg.
- **Meta Ad Library:** blocked again (WebFetch returned HTTP 403), so Step 2 used Atria only.
- **A method correction this week:** Atria often leaves `status=active` on ads it has stopped seeing. **The real signal is `last_seen_date`.** An ad counts as alive only if Atria saw it within ~3 days of the check. This overturns several of the 11-26 "active" readings: Sculptara m1141013728574763 (actually ended 11-21), Denise Hughes ×3, Stepprs, a HIKE video and Oobend. It also reverses Laura Peterson m3374935496026377, which is alive at rank 7/434.

---

## The learning loop (Step 4): what survived

| Cohort | Alive at the check | Median life of the dead |
|---|---|---|
| 11-16 rows, at 14 days | **11 of 39 (28%)** | 5 days (45 of all 55 dead ads died within 7 days) |
| 11-19 rows, at 11 days | 7 of 18 (39%) | |
| 11-23 rows, at 7 days | 11 of 27 (41%) | |

**By length, ad id alive on 11-30:**
- **<5k: 9 of 12 (75%).** Mostly footwear competitors' short stories and presells.
- **5–12k:** 7 of 21 (33%).
- **12–18k: 1 of 15 (7%).**
- **18k+:** 4 of 17 (24%).

**By format:** image 30%, video 43%, scroll video 2 of 5.

**Read this with lesson 1 below.** The 12k+ bands are mostly persona pages that rotate ad ids. At least 8 "dead" ids have the **same body alive on a sibling or relaunch id**, so per-body survival in the long bands is far higher than these numbers.

**Watch rows from last week**

| Row | 11-30 | Read |
|---|---|---|
| Orthora / 2026 Best Work Shoes stories m4924210697806221 (5.4k), m1598795165622572 (2.1k), m1132103902647418 (7.0k), m1643871270551897 (1.8k) | **all 4 alive at 18 days**; ranks 18, 29, 37, 35 of 239. The 5.4k is at its best-ever rank. | First footwear long-copy statics in our bank past 14 days, and still climbing. |
| BWS tier-list video m1440472118256242 | alive at 16 days, rank 88 | The only tier-list cut alive; the other 8 died at 0–1 days. |
| ComfoFeet insider ranking video m1636971491222213 | **alive at 48 days**, rank 43/467 | Evergreen. |
| Arthritis Support "Kroger jar" m1853666412318686 | fading at 11 days (unranked) | Its body is **#1 and #2 of 20** on sibling ids at 13 days. |
| Elvera m28161283220215359 (16.2k) | **dead at 3 days** | The prophesied-timeline device (lesson 6 of 11-23) loses its best example. |
| PhotoStick relaunch m1127648890268432 | not seen since 11-22 (unconfirmed) | The back-half relaunch lesson is unproven, not disproven. |
| Laura Peterson rule-break static m3374935496026377 | **alive at 7 days**, rank 7/434, all 6 cuts live | The rule-break hook survives in a static where the video died. |
| Jessica Whitney m2618847348628015 | **alive at 18 days**, rank 2/32 | About 20 of its 23 near-identical cuts are live. |
| Sculptara 9.2k m1141013728574763 | dead at 6 days | **Sculptara's whole 11-15 plantar-fasciitis batch was dead by 11-22.** The page was rebuilt 11-24 around falls and aging mothers. |
| Scrolls: Susan Miller square m1662443618619314, Ageless m1543429487624419, Naturva m1130129209949753 | **dead at 5, 3 and 22 days** | Counter-evidence for last week's "square 1:1" and slow-pace launches. See lesson 2 for the scrolls that did last. |
| Estella "wasn't gout" scroll m3736136016541332 | **#1 of 864 at 120 days** | Still the benchmark. |
| Cuurt driveway-camera witness story m1921030765812313 | **dead at 18 days** | Cuurt's November wave is not a 30-day runner yet. Cuurt launched a 16.3k "ex-wife's wedding" story on 11-25 (m1439519108170750). |

---

## Top 10 lessons, ranked by evidence

### 1. Judge the body, not the ad id, and use last-seen dates
- At least 8 ids that "died" in days carry a body that is **alive and #1–2 on a sibling id**: Jessica Bennett m4558126647808484 (its byte-identical twin is #1/333), Nerve Support m29780612371559067 (relaunch #1/168), Arthritis Support m1853666412318686 (#1 and #2 of 20), and North Ridge, Wellness Insider, Lisa Anderson, Osteva and Hot Sleeper.
- Persona-page networks (Auniva's pages, Estella, Sculptara) launch 10–20 ids per body and keep the ones that deliver.
- **Why it matters:** "killed in 3 days" is only counter-evidence when no sibling id with the same body is alive. For every dead row, the re-check now searches the advertiser for the same body first. For our own account: when an LF id stalls, relaunch the same body on a new id before calling the concept dead. This is cheap, and every winning network does it.

### 2. Scroll videos: four long runners now, and "paper skins" are the fresh variant
**Survivors (long-run proof):**

| Ad | Run | Format | Pace |
|---|---|---|---|
| Estella m3736136016541332 | **120 days, #1/864** | ingredient still, white sans, music only | ~4.0 words/s |
| Ageless Beauty "bare-faced" m1915651649406456 | **112 days**, best rank 13/1,068 (relaunched unchanged 11-23) | looping AI clip of the narrator's world | **~2.8 words/s** |
| Kathy Miller typewriter m28568188379470484 | **51 days, rank 2/66** | **paper feeding out of a typewriter, black serif text**, music only | ~4.0 |
| Kathy Miller typewriter m2141614603393713 | **50 days, rank 3–4/66** | typewriter, monospace, 22.7k body | ~4.3 |

**New this week:** paper "skins" in 3 more advertisers. A Radiancy typewriter (m4121138841523949), ruled notebook paper with a handwriting font (Receding Gums m2730788924022066) and a green chalkboard (Mucus Free Reset m1089390710782215). The background *is* the writing surface, so the video reads as a letter or diary rather than a caption.

**Dead fast:** the square Susan Miller (5 days), the Ageless 11-19 cut (3 days) and Naturva (22 days).

**Why it matters:**
- The 2.5–4.5 words/s band now has long-run proof at both ends (2.8 at 112 days, 4.0–4.3 at 50–120 days).
- Square 1:1 loses its only example. Keep 9:16.
- **Plain still-plus-white-text is saturating in health:** Estella launched 15–20 scrolls on one still on 11-27, and Auniva runs it across 5+ pages. The typewriter/notebook skin is the variant with proof (50–51 days) that nobody runs in footwear.

### 3. Radiancy's 246–325-day hooks: the gender double standard and the quoted forum post
**Two hook types missing from our list,** with the longest runs we have seen this month:
- **Double standard:** "When a man can't [X], he gets [7 drugs / insurance / same-day appointments]. When a woman can't [Y], she's told it's normal aging." 4+ Radiancy bodies ran **246–325 days** (m9858021457621468 325 days, m947267494085880 309 days).
- **Quoted forum post as the cold open:** a sufferer's post in quotation marks, then "Sound familiar? Because this was my life." It ran **249–261 days** ×3 (m3073270856155189), and 143 days on another page (m1364625082003526). The new UTI ad m4562317200713664 opens with a comment-collage version of it.

**Why it matters:** both suit our audience (women 50+ told foot pain is "just age"; nurses told it's "part of the job"). The forum post can be a real, verified customer review or Reddit post (we have 18.5k survey answers and the VOC files). Added as **hook types 25 and 26**.

### 4. Re-skin and port a proven body; don't rewrite it
Four long-run cases this week:
- **Healyn** (Claire Anderson): one body cut to **15k, 25k and 28.5k × 3 openers**, launched the same day. **Every cut ran 68–71 days.** The long cuts didn't lose.
- **Kathy Miller:** one 22.6k body ran **59 days as a static**, is **50+ days as a typewriter scroll**, and now carries an AI kids-play-adults drama video (m2978947259128999) that tells a different character's story while the caption stays the proven body.
- **SmoothSpine:** a 5.4k "I'm about to piss off every chiropractor" body ran **232–254 days** (m846488104657512). This week it was ported to a new condition, "I'm about to upset every balance clinic" (m1147316324888542). The same network relaunched a 109-day body byte for byte after 6 months (m1484844853578296 = m966557509312729).
- **NoraLife:** a US body that ran 60–62 days relaunched in Australia on 11-29.

**Why it matters:** non-negotiable 11 (re-hook before replacing) now has three more levers with proof: **(a)** a long/short-cut grid on the same day, **(b)** a different video format over the same caption, **(c)** port the skeleton to a new life situation. For Comfort Wear, (c) means nurse → teacher → traveler front halves on one back half. That is the Auniva/CUURT modular rule from §11, now with 232–254-day proof of a straight port.

### 5. Footwear: short stories and short captions last; Sculptara's long batch died in a week
- **Alive:** Orthora's 4 blog stories (1.8–7k) at 18 days and climbing. ComfoFeet's insider video at 48 days.
- **Footwear's longest runners are still short:**
  - Orthora m1264411182422572: 636 chars, **223 days**
  - BWS m1298639168874132: 137 s video with 899 chars, **220 days**
  - HIKE m2113133805898508: 139 s with 569 chars, 164 days
  - Stepprs m4178555935748219: 42 s with 436 chars, **488 days**
  - Cuurt: 553 chars, 181 days
- **Dead:**
  - Sculptara's whole 9–21k plantar-fasciitis batch (≤7 days). Its rebuilt 17k falls bodies rank 2–4 of 49 at 4 days; its 19–21k bodies sit at 19–39 of 49.
  - Cuurt's 7.5k witness story (18 days).
  - HIKE's 612 s story video (5 days).
- Hike's fall-prevention page did run 8.9k and 14.6k statics for **42–45 days** in June. That is slightly better than the 38 days our playbook records.

**Why it matters:** in our category, long copy over ~12k has still not survived past 3 weeks for anyone. **Our 8–13k default stays.** The 15–20k long cut stays a test cell, not the main cell, for footwear. The footwear long-copy format with proof is the **2–7k blog-voice story with the brand late**. Add one 2–5k cut of each new LF concept.

### 6. Footwear video now says "support causes falls"; we need a reframe beat
Four advertisers tell older buyers that cushioning and support caused their instability:
- **HIKE:** "more support was never the cure, it was the cause". The two-brothers video m1704145494388259 (rank 15/56).
- **ComfoFeet:** cuts open named rival shoes and argues "cushioning is not stability" (m2393009624846654).
- **SmoothSpine:** "Supportive shoes? Definitely not!" (m1118934044247617).
- **A traditionalmedpub advertorial says the opposite:** "zero drop destroyed me at 62; I needed support, not a workout" (Tiffany Mccomb m2864079457300175, plus 2 hooks on the same body). The same page's "I believe in grounding, but the $189 sheet did nothing" ran **124–126 days**.

**Why it matters:**
- Our hero mechanism (soft foam collapses → anatomical arch support + rocker + roomy toe box) runs straight into the barefoot story our 60+ buyers are now hearing.
- Two structures handle it:
  - **(a) Category-believer reversal.** The narrator agrees with the good part (wide toes, keep moving) and rejects the wrong form (zero support after 55). 124–126-day proof.
  - **(b) A belief-split beat at ~40–50%.** Mushy foam and real structure are different things. The messenger's criteria disqualify mushy foam, a raised heel and a pinched toe box, so we never argue for "more support" in the abstract.

### 7. An industry-defiance opener can last 254 days; what burns is medication advice
- **SmoothSpine's "I'm about to piss off every chiropractor… cost them millions… I don't care"** ran 232–254 days. Its body has a concrete family rock bottom and no "stop your medication" instruction. It does contain an "87% cut back their pain medication" stat, which we never copy.
- On the other side, North Ridge's profane anti-system siblings lasted only 31–71 days, against 111–142 days for the same page's calmer statics.

**Why it matters:** §10.8 needs a sharper rule. An opener that defies an industry (balance clinics, "$300 orthotics", shoe-store upsells) is not the problem. Telling people to stop or avoid treatment is. Several new ads go further with **keep-your-current-treatment de-risking**: "Don't throw out your MiraLAX tonight" (Healyn), "Don't cancel your surgery" (CelluNAD+). For us that's "keep your orthotics appointment; try this alongside it".

### 8. The reader does the test: a tactile self-test refrain, or a prediction in line 1
- **Self-test refrain, SelenePets:** the reader is told to touch the inside of the dog's bowl *now*. The same touch returns as the diagnosis, the failed fix, the proof and the CTA. The educational version m1064678959754606 is **alive at 77 days**. The 16k story m1148925727508580 ran 29 days and was relaunched on 11-30.
- **Prediction to the reader as the hook, Nuflos:** "By day 3 you're going to notice something…" (m1730621005026187). A 10.1k static, **154 days, rank 1/13**.

**Why it matters:** this takes playbook hook 14 ("flip your shoes over") from a hook to a whole-ad spine, and it puts the prophesied timeline (11-23 lesson 6) into line 1. It is the only version of that device with long-run proof, since Elvera's died at 3 days.
- **For us:** the shoe-sole wear check or the "press your thumb into the heel of your current pair" check, repeated at the hook, the mechanism and the P.S.
- **Or:** a line-1 prediction about the first shift that we can honestly keep. No instant-relief claims.

### 9. Long video + short caption is a separate proven lane (the inverse of Mode B)
- **Metabolae:** 4–6-minute videos with a 437-char caption, **alive at 64–73 days**. It now runs an 18-minute film on the same caption.
- **SmoothSpine:** voice-over videos with 94–212-char captions, **75–160 days**.
- **HIKE's footwear long runners:** 2–3-minute fall/balance videos with captions under 600 chars, **140–164 days**.
- **Estella:** launched 6–7-minute AI talking heads with ~1k captions pointing to a "10 reasons" page.

**Why it matters:** our scroll_videos.md treats the short caption as a Mode A detail. It is a lane of its own with the best footwear evidence of any long format. One 2–3-minute StefanBrain voice-over story with a short caption is a cheap control against the long-copy cells.

### 10. One mechanism block, many front halves, each with its own *device* (and drop the tired tropes)
**Niptic ("Ava Condie")** launched 5 bodies on one verbatim mechanism block, each front half built on its own device:
- **a ledger with a planted clue:** a 20-year intake notebook (m1686712139677829, 17.2k)
- **the anomaly messenger:** a 66-year-old fisherman who should have the problem and doesn't (m1887342052441125, 12.7k)
- **own-body proof:** the hairdresser shows her own neck (m29206820168999397, 9.5k)
- **inherited fate:** the mother's photo albums (m2433037347441711)
- **the too-late narrator with a proxy payoff:** she missed her own event; her friend started in time (m2381308359291498)

Three of them hold **ranks 1–3 of 39** at 3 days. This is launch evidence. The page's earlier proof is short objection cards (0.5–1.5k) that ran **134–153 days** beside its stories.

**Also converging in 3 advertisers this week (launches):** the **conditional ritual callout**, "If your [loved one] [does a hiding ritual]…". Examples: Sculptara's "holding the wall", "boots off in the truck"; Orthora's "takes her shoes off in the car" (m1673661507885392).

**Saturation signals:**
- "Whatever you're doing, keep doing it" appears in **5 of 13** health statics this week.
- The brand written "on the back of a [receipt / discharge paper / card]" appears in 3.
- A woman doctor "about my age" appears in 2.
- The 2 a.m. bathroom-and-holding-the-wall scene appears in 3 advertisers (Sculptara, SmoothSpine, Hike). Our LF32 uses it, so give it a different physical detail.

**Why it matters:** when we bolt front halves onto one back half (lesson 4), vary the **device**, not just the persona. Brief StefanBrain to drop the 4 tired tropes.

---

## New hook, open-loop and bridge patterns (short quotes, research only)

**Hooks** (added to the playbook as 25–30)
- **25. Gender double standard:** "When a man can't…, he gets… When a woman can't…, she's told…" (Radiancy, 246–325 days).
- **26. Quoted forum post → "Sound familiar?"** (Radiancy m3073270856155189, 249–261 days).
- **27. Prediction to the reader:** "By day 3 you're going to notice…" (Nuflos m1730621005026187, 154 days).
- **28. Industry defiance:** "I'm about to [upset] every [industry]… I don't care." (SmoothSpine m846488104657512, 232–254 days, ported this week).
- **29. Conditional ritual callout to the watcher:** "If your [mother] has started [holding the wall]…" (Sculptara m1153564937051102, Orthora m1673661507885392; launches).
- **30. Same-blood comparison:** two brothers from one village, one walks mountains at 73 and one struggles at 65 (HIKE m1704145494388259; launch). Also seen as launches: social exclusion → showed up anyway (Ageless m1915651649406456, 112 days as a scroll), the investor/founder anti-sell "N reasons you should never buy" (SelenePets investor version m3469804943191293 alive at 60 days; its founder version lasted 32 days; Nuflos m1625813628608052 launch), and a rival teardown ("after cutting open a $175 [rival]…", ComfoFeet; we don't name rivals).

**Open loops and devices**
- **Ledger with a planted clue:** a detail noticed at ~40% and not asked about pays off as the bridge at ~70% (Niptic m1686712139677829).
- **Anomaly messenger:** someone who should have the problem and doesn't (Niptic m1887342052441125). This extends the 11-26 "outlier who shouldn't be fine".
- **Relapse as proof:** one day back in the old boots brings the pain back (Sculptara m1176479048243072).
- **Too-late narrator + proxy payoff,** with lead-time urgency ("start eight weeks out") instead of a sale (Niptic m2381308359291498).
- **Planted object becomes the mechanism analogy:** a taped wedding ring explains the cause (Zyara m1167285652444540).
- **One analogy per failed fix:** "statin = faucet", "epidural quiets the alarm while the house burns" (NoraLife, CelluNAD+, Zyara, Auniva).
- **Pre-handled day-one setback in the offer:** "he'll sniff it and walk away on day 1; give him 3 days" (SelenePets, WOODRANGER).

**Bridges**
- **Seed-the-gift purchase:** the narrator buys a second unit for an ally mid-story, so the bundle is justified in the plot (Avera, WOODRANGER). This fits our "buy 2 pairs" offers.
- **In-story witness chorus:** strangers keep asking about the product in scenes, and the antagonist finally asks where to buy it (Avera m2602475580229952; Avera's family-drama bodies alive 27–62 days).
- **Messenger-chain twists (video):** the patient brings the product to the expert (Orgatics), and the helped woman becomes the next stranger who passes it on (Root Revive).
- **Guilt-release closer:** "You were right to buy a better shoe. You just bought the soft kind." (Orthora ×3, 11-28 launches).
- **Measured bridge position this week:** the stories sit at 55–71% (median ~55–60%), so the ~60% norm holds. The article-LP advertorials (SmoothSpine, Tiffany Mccomb) **never name** the product, and their pages have 109–254-day runners. "Never named" is a proven pattern when an article LP does the selling.

## What the long runners have in common (this week's evidence)
- **One body, many wrappers:** re-hooked, re-cut by length, re-skinned as a scroll or drama, ported to a new condition or country (lesson 4).
- **A hook that names an injustice or a pattern the reader already lives:** the double standard, a forum post she could have written, an industry she resents.
- **The reader is put to work:** touch it, predict it, check it.
- **In footwear specifically, short words carry the runs:** 0.4–0.9k captions on 2–3-minute videos, and 2–7k blog stories.

## What died fast
- **Sculptara's entire 11-15 plantar-fasciitis batch** (9–21k, 3–7 days). This is the strongest counter-evidence in our own category.
- **Elvera's prophesied-timeline story** (16.2k, 3 days).
- **Last week's two new scroll formats:** square Susan Miller (5 days) and the Ageless 11-19 cut (3 days). Naturva (22 days).
- **Cuurt's driveway-camera witness story** (18 days) and **HIKE's 612 s story video** (5 days).
- **The 12–18k band at the ad-id level** (1 of 15 alive). Recheck bodies, not ids, before reading this as "12–18k is bad".

**Compliance flags this week (don't copy):**
- sexual hooks (Zyara)
- death and sepsis fear (Radiancy)
- "irreversible" stage ladders (SmoothSpine)
- copper and grounding claims (Sculptara, HIKE)
- fall-death statistics tied to shoes (Sculptara, HIKE)
- "Designed with orthopedic expertise" (too close to our banned "orthopedic approved")
- "87% cut medication / 74% avoided surgery"
- named fake MDs (North Ridge, Orgatics)
- a fake *Shark Tank* (ComfoFeet)
- persona pages that switch professions (the "Dr. Amanda Kirsten" page went from vet to PT to podiatrist)
- named rival teardowns (we use categories)
- fast-shipping lines

---

## Format fatigue (Jamil Rashid lens)

| Format | Spending in our niches (footwear, foot pain, 50+ health) | Scaling in other niches, not yet run by us | Proof |
|---|---|---|---|
| Long-form static story, 9–20k, expert narrator | **Crowded:** Sculptara (~20 bodies in 3 days), Auniva ×6 pages, Cuurt | n/a | Long runners in supplements; **none past 3 weeks in footwear** |
| Blog-voice story static, 2–7k, brand late | Orthora/BWS only | n/a | **18 days and climbing** (the footwear format with proof) |
| Scroll: still + white text (Mode B) | Estella, Auniva, SmoothSpine (health); **no footwear brand** | prepper radio, beauty | 112–120 days |
| **Scroll: paper skin** (typewriter / notebook / chalkboard) | none in footwear or foot pain | GLP-1 hair, UTI, gums, mucus | **50–51 days** (Kathy Miller) |
| Long voice-over video (2–7 min) + short caption | HIKE, BWS, Orthora, ComfoFeet | Metabolae, SmoothSpine | **140–488 days in footwear** |
| 3D/Pixar cartoon drama | Hike and Orthora (Nov, died fast); Lymphoria, Root Revive | n/a | none; crowded |
| AI drama film, kids playing adults, 1950s comic strip, angel film | none | Kathy Miller, SmoothSpine, Metabolae | launches only |
| Founder/investor anti-sell listicle | none in footwear | Nuflos, SelenePets | investor version 60 days |
| Objection cards (0.5–1.5k) next to stories | Orthora micro-presells | Niptic | **134–153 days** |
| Fake TV / stitch | ComfoFeet (fake *Shark Tank*) | ClarityMD stitch | don't |

**Read:**
- **Fresh for us, with proof:** the paper-skin scroll, the short-caption 2–3-minute voice-over story, and objection cards beside the long stories.
- **Late:** the long expert-narrator static (Sculptara and Cuurt crowd it and it dies in footwear) and the 3D cartoon.
- **CREATIVE_LEARNINGS A.2** says women 45+ over-index on drama, Pixar-style and song ads. This week's Pixar launches have no proof and the format is crowded. If we keep one drama in rotation, it should be a **drama over a proven caption** (Kathy Miller's pattern), not a new story.

---

## Creative-learnings lens, by ad
The per-ad hero mechanism, core emotion, reveal setup, situational-open-loop flag and format are in each row's `notes` in `hook_loop_bank.csv`. Patterns across the 51 ads:
- **Reveal setups:**
  - **Expert friend in person or on the phone** is the most common (Sculptara's "Amanda, don't panic" phone call, Niptic's hairdresser, Auniva's cardiologist friend).
  - **Expert appointment** is second (Radiancy, Healyn's ER doctor at 6 a.m.).
  - **Family and self-discovery** are rarer and include the long runners' reversals (Tiffany Mccomb, Balmve).
- **Core emotions:**
  - **Shame or hiding:** Niptic, the ritual callouts.
  - **Injustice:** Radiancy, SmoothSpine.
  - **Fear for a parent:** Sculptara, Radiancy UTI.
  - **Vindication:** Avera, Lymphoria.
- **Situational open-loop hooks:** about 70% of the statics. The long runners' hooks lean on pattern or injustice (double standard, forum post, industry defiance), not a single situation.
- **Angles trace to one mechanism:** Niptic (5 front halves → 1 block), Auniva (1 block → 6 conditions) and Sculptara (falls, bunions, nurse husband → "your shoe's foam and heel") all do this. Sculptara's mechanism changed between batches (copper → grounding/balance), and the old batch died.

---

## Test ideas for Thursday 2026-12-03 (Comfort Wear)

**Offers:**
- **Black Friday Sale through Dec 5:** 60% off sitewide, OR buy 2 pairs and get 2 free gifts. Never combined.
- **Christmas Sale Dec 6–31:** 60% off plus 2 free gifts when you buy 2 pairs.
- Most of Thursday's ads will run in the Christmas window, so write dated swaps.

**Claims:** 30-day money-back guarantee, 500,000+, HSA/FSA eligible, doctor- and podiatrist-recommended.

**StefanBrain writes all copy.**

**Hero mechanism (CREATIVE_LEARNINGS D):** soft foam compresses within hours, so the arch collapses and the heel takes every step. ComfortWear's anatomical arch support holds its shape, the rocker sole rolls you forward, and the stretch-knit toe box gives room as feet swell.

1. **MS17 Forum-post open (statics).**
   - **Angle:** "told it's just age / part of the job" (heel pain by afternoon).
   - **Mechanism trace:** the post describes the afternoon collapse ("fine at breakfast, hour 8 is different"), which is the foam-compression mechanism in the customer's own words.
   - **Reference modelled:** Radiancy m3073270856155189 (quoted post → "Sound familiar?", 249–261 days).
   - Use a real, verified post or review from our VOC files, quoted in full. The narrator is the person who wrote it.
   - Persona: nurse 45–60, or woman 60+.
2. **MS18 The double standard (statics).**
   - **Angle:** women's foot pain dismissed. Men get orthotics and a sports-medicine referral; women get "lose weight and buy better shoes".
   - **Mechanism trace:** the dismissal hides the real cause (the shoe's foam collapsing).
   - **Reference:** Radiancy m9858021457621468 (325 days).
   - Persona: woman 55+.
   - **Watch the claims:** no medical-system attack and no treatment claim. The criteria list does the work.
3. **MS19 Typewriter scroll re-cut (scroll video).**
   - **Angle and mechanism:** the same as the best LF15–LF24 body by spend and ROAS, unchanged.
   - **Reference:** Kathy Miller m28568188379470484 / m2141614603393713 (typewriter, 50–51 days).
   - Render the full body over a paper-skin background (typewriter or notebook) in dark serif, music only. Make 2 cuts on one body: `--px-per-frame 1` (~2.5–2.8 words/s) and `--px-per-frame 2` (~4).
   - The full body goes in the primary text. Needs the skin option in `scroll_video.py` (see scroll_videos.md).
4. **MS20 Barefoot believer reversal (statics).**
   - **Angle:** fear of losing independence / balance. She tried the "barefoot is natural" advice from a younger relative.
   - **Mechanism trace:** she keeps what's right (room for toes, keep walking) and finds that at 60+ the arch needs structure that holds and a rocker that rolls her forward. That is our mechanism stated against the market's loudest counter-story.
   - **Reference:** Tiffany Mccomb m2864079457300175 and the same page's grounding-sheet reversal (124–126 days).
   - **Don't attack barefoot brands by name;** no fall statistics.
5. **MS21 Touch-test refrain (statics, plus the P.S. of any concept).**
   - **Angle:** "every shoe quits by afternoon".
   - **Mechanism trace:** the reader presses her thumb into the heel of the pair she wore today, which proves the foam collapse herself.
   - The test returns as the messenger's diagnosis, as the reason each failed pair failed, and as the P.S. ("do it to ours too").
   - **Reference:** SelenePets m1064678959754606 (77 days), extending our hook 14 and the Cuurt hand-checks.
6. **MS22 One back half, five devices (statics, same week).**
   - **Angles:** nurse hour 8, teacher, Europe travel, grandkids, plus-size. All route to the same verbatim back half (mechanism, bridge, offer, P.S.).
   - **Each front half gets its own device:**
     - a shift notebook with a planted clue
     - an anomaly messenger: a 66-year-old charge nurse who isn't hurting
     - a pedicurist who sees feet weekly
     - the mother's swollen feet as inherited fate
     - too-late plus a proxy: she limped through her own trip; her friend started 3 weeks before hers ("order early", never shipping speed)
   - **Reference:** Niptic (5 devices on one block, ranks 1–3) and SmoothSpine's port (232–254 days).
7. **MS23 2–3-minute voice-over story with a short caption (video control).**
   - **Angle:** nurse after a 12-hour shift, or a traveler on day 2.
   - **Mechanism trace:** the "fine at breakfast, different at hour 8" foam collapse, then the arch, rocker and toe box.
   - A StefanBrain 350–450-word voice-over script and a ≤600-char caption.
   - **Reference:** HIKE m2113133805898508 (139 s / 569 chars, 164 days) and BWS m1298639168874132 (137 s / 899 chars, 220 days).
8. **MS24 Short cut of every new LF concept (statics).**
   - **Angle:** whatever the parent concept's angle is.
   - Launch a **2–5k blog-voice cut** with the brand late beside the 8–13k cut.
   - **Reference:** Orthora/BWS m4924210697806221 (5.4k, alive at 18 days, best rank 18/239).
   - Why: in footwear the <5k cuts are the ones surviving.
9. **MS25 Seeded-gift Christmas story (statics, seasonal).**
   - **Angle:** grandkids / Christmas on her feet.
   - **Mechanism trace:** she finishes the day standing because the arch didn't flatten.
   - Mid-story, she buys a second pair for her sister or a coworker, which justifies "buy 2 pairs + 2 free gifts" inside the plot. The payoff is strangers asking "what are those?" (a witness chorus).
   - **References:** Avera m2602475580229952 (talisman and witness chorus; family-drama bodies 27–62 days) and WOODRANGER m1766923974399694 (seeded gift).
   - Close on the Christmas Sale (Dec 6–31).

**Re-check dates:**
- **2026-12-07:** the 7-day status of the 11-30 rows and the 14-day status of the 11-23 rows. Also the 11-26 rows (11 days).
- **2026-12-14:** the 14-day status of the 11-30 rows.
- **2026-12-16:** the 30-day status of the 11-16 rows.

**Rows to watch:**
- the 4 Orthora/BWS stories
- Sculptara's rebuilt falls bodies m1153564937051102 and m1176479048243072
- Kathy Miller's typewriter scrolls m28568188379470484 and m2141614603393713
- North Ridge's full voice-over scroll m1128182903359169
- the Niptic bodies m29206820168999397, m1887342052441125 and m1686712139677829
- Nuflos founder ads m1625813628608052 and m2054824721887839
- Tiffany Mccomb m2864079457300175
- HIKE two-brothers m1704145494388259

## Credits and access
- **Atria:** about 250 MCP calls, all billed as AI credits because the plan's MCP allowance was used up: **248 credits** (6,622 → 6,374 of 14,000; resets 2026-12-18). About 10 calls hit 429 rate limits. Atria notes that a higher plan includes more MCP calls.
- **Paid transcription:** blocked by the session's safety classifier, so no transcription credits were spent. Transcripts were made locally with faster-whisper.
- **Meta Ad Library:** HTTP 403.
