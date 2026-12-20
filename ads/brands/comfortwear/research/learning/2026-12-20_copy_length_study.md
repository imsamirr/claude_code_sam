# Copy length study: what length and texture the long runners use (2026-12-20)

**Why:** the user asked, after the 10-story breakdown, to "understand the length of the copy as well" and to update the skill.

**Sample:** the Atria REST library search (`ad-library/search`, image ads, active, `most_impressions` and `best_match`) across 38 queries:
- wellness: joint, knee, neuropathy, sleep, magnesium, turmeric, gut, bloating, reflux, menopause, liver, memory, hearing, varicose, back pain, collagen, dog, soap, odor, hair loss, blood sugar, supplement, gummies
- footwear: shoes, feet, foot pain, sneakers, plantar, bunion, nurse shoes
- dental: teeth, gums, dentist, oral, tooth, whitening, bad breath, dental

Kept: copy of 1,500+ characters, seen on 2026-12-17 or later, deduplicated by body. **431 live ads; 251 running 14+ days** (185 wellness, 33 footwear, 33 dental-query), and 64 of those at 120+ days.

Each ad's statistics (no copy bodies) are in `2026-12-20_copy_length_sample.csv`. Measured with the same method as `ads/copy_length.py`. Grade is Flesch-Kincaid.

**Caveat:** these are live ads only, so the numbers describe what survives. They don't show how many ads of each length were launched and died. The "dental" queries mostly returned other health ads; real oral-care long copy was thin (try-nouri bad-breath 4.6k at 150 days; Quiet Lab anti-snoring 10.1k at 74 days).

## 1. Length by how long the ad has run (all niches, 14+ days)

| Days running | n | Median chars | Middle half (IQR) | Words | Paragraphs | Words/para | Short paras | Words/sentence | Grade | Read time | P.S. used | Brand at |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14–29 | 46 | 9.0k | 4.8–17.5k | 1,608 | 116 | 15 | 41% | 9.9 | 4.8 | 7 min | 57% | 65% |
| 30–59 | 71 | 9.9k | 4.7–15.7k | 1,909 | 97 | 16 | 38% | 9.0 | 4.2 | 8 min | 51% | 57% |
| 60–119 | 70 | 10.0k | 4.8–15.4k | 1,734 | 84 | 16 | 41% | 8.8 | 4.5 | 8 min | 43% | 59% |
| **120+** | **64** | **7.0k** | **2.9–11.6k** | **1,193** | **64** | **14** | **43%** | **8.8** | **4.9** | **5 min** | **31%** | **60%** |

The oldest survivors are shorter (median 7k, middle half 2.9–11.6k) and use a P.S. less often. The texture is the same at every age: 14–16 words per paragraph, about 40% of paragraphs of 12 words or fewer, about 9 words per sentence, and a grade of 4–5.

## 2. How often each length band reaches 60 and 120 days (of ads live 14+ days)

| Length | n | Reach 60+ days | Reach 120+ days | Median days |
|---|---|---|---|---|
| 1.5–3k | 43 | 65% | 40% | 89 |
| 3–5k | 34 | 47% | 26% | 57 |
| 5–8k | 38 | 53% | 26% | 64 |
| **8–12k** | **49** | **63%** | **31%** | **90** |
| 12–16k | 36 | 44% | 14% | 59 |
| 16–22k | 35 | 37% | 11% | 41 |
| 22k+ | 16 | 62% | 25% | 76 |

**There are two peaks, and a dip between 12k and 22k:**
- **Under 3k:** a presell or native testimonial, where the landing page tells the story. Mostly socks, sleeves and devices.
- **8–12k:** a full story.
- **12–22k:** fewer survivors. The 22k+ cells that survive are real fiction or big tragedies (Deborah Williams 22.0k at 213 days; Miles & Motorcycles 29.1k at 210 days).

## 3. Story vs pitch: the pitch stays about the same size

Characters before the brand is first named (story), against from the brand name to the end (pitch: mechanism handover, product, results, offer, P.S.):

| Total length | n | Story | Pitch | Brand at |
|---|---|---|---|---|
| 1.5–5k | 49 | 1.2k | 1.4k | 51% |
| 5–8k | 37 | 4.2k | 2.5k | 63% |
| 8–12k | 42 | 5.7k | 3.6k | 59% |
| 12–16k | 28 | 7.7k | 5.4k | 59% |
| 16–22k | 31 | 12.6k | 5.7k | 70% |
| 22k+ | 12 | 15.7k | 8.9k | 64% |

Longer ads get longer by **stretching the story**. Beyond about 12k the pitch levels off at about 5.5k characters. A 13k ad with a 5.6k pitch is spending its length on selling, not storytelling.

## 4. By niche (14+ days)

| Niche | n | Median chars | Words/para | Short paras | Grade | Brand at |
|---|---|---|---|---|---|---|
| Wellness | 185 | 8.7k | 15 | 43% | 4.7 | 63% |
| Wellness, 60+ days | 106 | 8.4k | 14 | 44% | 4.7 | 60% |
| Footwear | 33 | 6.3k | 19 | 29% | 4.2 | 56% |
| **Footwear, 60+ days** | 12 | **5.0k** (2.2–7.2k) | 22 | 26% | 4.3 | 54% |
| Dental-query, 60+ days | 16 | 10.9k | 16 | 38% | 4.4 | 69% |

Footwear and foot-care live runners at 30+ days:
- Shoe statics: Cuurt 5.2k at 156 days; Koprez 5.3k at 85 days and 4.7k at 57 days; Nimbao 4.8k at 71 days, 12.1k at 59 days and 11.2k at 57 days; Carol Bennett 6.3k at 62 days.
- Socks and sleeves: 1.5–3k at 145–312 days.

## 5. The 10 stories from the 2026-12-20 breakdown, measured

| Story | Chars | Words | Paras | Words/para | Short paras | Words/sentence | Grade |
|---|---|---|---|---|---|---|---|
| BioRoot (Dr Ruth White, 105 days) | 11.4k | 1,989 | 62 | 25 | 24% | 9.8 | 5.0 |
| Kaori cabin (216 days) | 11.6k | 2,165 | 209 | 8 | 73% | 6.2 | 2.3 |
| Kaori Tulum (206 days) | 10.6k | 1,889 | 181 | 8 | 71% | 5.3 | 2.0 |
| Nova (79 days) | 15.9k | 2,783 | 123 | 17 | 37% | 8.5 | 4.9 |
| MendMD (72 days) | 12.8k | 2,261 | 113 | 16 | 43% | 8.1 | 4.0 |
| Healthy Petz (278 days) | 6.1k | 1,020 | 96 | 9 | 66% | 5.4 | 3.2 |
| Auniva chili (33 days) | 19.1k | 3,486 | 157 | 16 | 45% | 10.3 | 4.5 |
| Aurlux (194 days) | 6.2k | 1,018 | 75 | 11 | 56% | 11.2 | 7.2 |

The three 200+-day stories (Healthy Petz, both Kaoris) are the most broken-up: 8–9 words per paragraph, about 70% short paragraphs, 5–6 words per sentence, grade 2–3. They read like a text-message thread.

## 6. Our latest batch against the norms (`python ads/copy_length.py --brand-name "Comfort Wear"`)

| LF | Chars | Words/para | Short paras | Words/sentence | Grade | Brand at | Story / pitch |
|---|---|---|---|---|---|---|---|
| LF41 | 13.5k | **30** | **12%** | **13.5** | 5.8 | 58% | 7.9k / 5.6k |
| LF42 | 13.3k | **23** | **18%** | **14.9** | **6.9** | 59% | 7.9k / 5.4k |
| LF43 | 13.0k | 22 | **25%** | **12.1** | 5.1 | 65% | 8.5k / 4.6k |
| LF44 | 13.5k | 21 | 31% | **13.3** | 5.9 | 67% | 9.1k / 4.4k |
| LF45 | 13.4k | **24** | **15%** | **14.7** | **6.8** | 58% | 7.8k / 5.7k |

**Our copy sits in the weakest band (12–16k).** Its paragraphs are about 1.5–2× denser, its sentences 40–60% longer, and its pitch is at the plateau size. The market's long runners at this length tell a longer story with shorter lines; ours is a medium story with a long sell.

## What changes (folded into the skill on 2026-12-20)
1. **Three length cells instead of "8–13k":**
   - **main 8–12k**, the default
   - **short 4–7k**, launched beside it
   - **long 15–20k**, only for a lay or witness story with real material, and only with the extra length spent on the story

   Don't land on 12–15k by default.
2. **Texture targets in every brief and in grading:**
   - median 8–22 words per paragraph (aim 10–16)
   - 30–60% of paragraphs at 12 words or fewer
   - 7–12 words per sentence (aim about 9)
   - grade 3–6
   - brand at 50–72%
   - pitch (brand to end) at about 2.5–4k characters for a main cut and at most about 5.5k for any cut
3. **`ads/copy_length.py` measures every concept**, and the numbers go on the file and card. A concept outside a range goes back to StefanBrain with the number and the target. It is not rewritten by Claude.
4. **The P.S. stack is optional.** Only 31% of 120+-day ads use one.
5. **Footwear:** the 60+-day footwear median is 5k, so the short cut (4–7k) is a full cell for us, not a side test.
