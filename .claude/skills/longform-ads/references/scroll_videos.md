# Scrolling long-form video ads

**The format:** one looping background clip of the narrator's world. The full story scrolls up from the bottom in big bold outlined text, and a voice-over reads it word for word over a soft music bed. The video runs 4–5 minutes, and the Facebook caption is short.

## Studied examples (Atria, saved 2026-11)

| Ad | Length | Background | Text | Audio |
|---|---|---|---|---|
| Cat Care Corner (m1845460936626768), vet "pulled 40 senior cats", #1 of 122 in-account | 5:22 | vet in a clinic room | yellow, black outline | music/VO |
| FluffCo (m926031156988423), hotel front desk "What if I just steal one?" | 4:51 | hotel hallway, someone carrying a pillow | white, black outline | music only |
| Albert H. Benton (m1476614284352616), physical therapist on sciatica | 4:24 | PT treating a patient | white, black outline | voice-over reading the text |

**What they share:**
- **Frame:** 720×1280 at 30fps.
- **Opening:** the hook sits in the lower half at second 0, then scrolls at reading pace (about 2.3–2.5 words per second, about 650–750 words in total).
- **Text:** paragraphs of 1–3 short sentences, centered, about 86% of the frame width.
- **Caption:** 1–3 sentences (the hook plus curiosity). *2026-11-16: this applies to Mode A only. In Mode B (a re-cut static), the long runners use the full story as the primary text; see the market study section below.*

## Market study 2026-11-16: how long-running scroll videos are actually built

Source: `ads/brands/comfortwear/research/learning/market_study_2026-11-16.md`. Frames were pulled from the video files and checked.

| Ad | Run data | Length | Background | Audio | Pace |
|---|---|---|---|---|---|
| Herbal Health Findings / Estella, "wasn't really gout" (m3736136016541332) | **#1 of 551 at 106 days**; the same body ran as statics for 117–124 days | 469 s, 11.0k chars | a still of the ingredient (a black-garlic bowl), reused across stories | music only | about 4.0 words/s |
| Estella, profane gout story (m1665310724979818) | new on 11-15 | 1,133 s, 28.8k chars | the same garlic still | music only | about 4.5 words/s |
| American Health Support Community / Naturva, pulmonologist (m1130129209949753) | rank 1–2 of 133, reach up 140% in 7 days | 843 s, 21.9k chars | a still of the narrator's world (a lung-function test) | music only | about 4.3 words/s |
| Naturva, "My Wife Passed by Choking…" (older) | **188 days** as a video; the 17.1k static ran 197 days, and the video launched about 10 days after it | 795 s | n/a | n/a | n/a |
| Emma Livy / Bloomin, hysterectomy (m2200738350785208) | 43 days, now inactive; its static ran 47 days | 718 s | the hook object (a bruised belly) | music only | about 1.5 words/s (slow) |

**What this changes (evidence-based, not yet tested in our account):**
1. **Mode B, "proven-static re-cut," is the market's main scroll format.**
   - The full long-form body (11–29k chars, P.S. stack included) scrolls unchanged.
   - Every winner above re-cut a static that had already been running 1–4 weeks.
   - Our 600–720-word written-for-scroll script is now **Mode A**. Keep it, but test B against it.
2. **The pace is much faster than ours:** 4.0–4.5 words a second in the winners, against our 2.5. *(Softened 2026-11-23: two new music-only scrolls run at 2.5–2.8 words a second and rank 1/34 and 7/310. The working band is 2.5–4.5; see below.)* Nobody reads every word at that speed. The video works as a moving wall of text that signals "this is a real story", and the full text sits in the primary text too. The one slow example, 1.5 words a second, has retired. For Mode B, render with `python ads/scroll_video.py … --no-voice --px-per-frame 2` (added 2026-11-16). That's 120 px/s at 60 fps, still whole-pixel steps, about 4–4.5 words a second. The default of 1 px per frame (about 2.5 words a second) stays for Mode A.
3. **In Mode B, the primary text is the full story,** not a 1–3 sentence caption.
4. **Music only.** None of the scroll winners has a voice-over. Keep ElevenLabs voice for Mode A tests only.
5. **The background only has to be calm and on-topic.** The hook object is good (our rule), but Estella reaches #1 with one ingredient still reused across stories. A still of the narrator's world (Naturva) works too. For us, that means a still of the shoes in the story's setting is acceptable.
6. **Gap:** no footwear competitor runs scrolling-text videos. *(2026-12-07: one ComfoFeet test, m4476869422551529, ran 15 days; still no program.)* Orthora, Hike and Oobend run 300–600 s voice-over or 3D-cartoon story videos instead.

## Market study 2026-11-23: pace band, square format, and a "chapter one" mode

Source: `ads/brands/comfortwear/research/learning/market_study_2026-11-23.md`. Frames and audio were checked with ffmpeg.

| Ad | Run data | Format | Length | Background | Audio | Pace |
|---|---|---|---|---|---|---|
| Herbal Health Findings / Estella (m3736136016541332) | **#1 of 549 at 113 days**, still active | 9:16 | 469 s | ingredient still | music only | about 4.0 words/s |
| Naturva (m1130129209949753) | rank 2/131 at 21 days, active | 9:16 | 843 s | still of the narrator's world | music only | about 4.3 words/s |
| Susan Miller (m1662443618619314) | rank 1/34 at 6 days, rising | **720×720 square** | 1,035 s, the full 16.7k static body | blurred still (a man in a wheelchair); white condensed text with a dark outline | audio track present; the transcript failed | **2.8 words/s** |
| Ageless Beauty Secrets (m1543429487624419) | rank 7/310 at 4 days, rising | 9:16 | 538 s, 7.6k body | looping clip of the insider's dressing room | music only (empty transcript) | **2.5 words/s** |
| New World Publications fiction app (m1475300441229556 and 5+ duplicates) | ranks 1, 2, 3, 6 and 10 of 34 at 5 days | 9:16 | 222 s | "satisfying" ASMR slime clip, word-by-word captions | fast voice-over | about 3.6 words/s; the video covers only the first ~25% of the 18k story and stops at a cliffhanger |

**What this changes:**
1. **The Mode B pace band is 2.5–4.5 words a second.** The only long-run proof is still at 4–4.3 (Estella, Naturva). The slow pair is 4–6 days old. Test both ends on one body: `--px-per-frame 1` (about 2.5) against `--px-per-frame 2` (about 4).
2. **Square 1:1 is a live scroll format for feed placements.** *(Withdrawn 2026-11-30: its only example, Susan Miller m1662443618619314, died at 5 days, and the slow Ageless cut m1543429487624419 at 3. Keep 9:16.)* `scroll_video.py` renders 1080×1920 only. For a 1:1 test, center-crop the finished file with `ffmpeg -i in.mp4 -vf "crop=1080:1080" -c:a copy out_1x1.mp4`. Then check that the hook is inside the crop at second 0: the 9:16 render starts the hook in the lower half, which a center crop can cut off. If it does, re-render with the hook starting higher.
3. **Mode C, "chapter one":** a voice-over reads the opening 20–25% of a proven LF body, up to its master loop, over a calm on-topic clip. The video ends on an explicit "the rest is in the caption", and the primary text carries the full story. It is cheaper than a full voiced scroll (about 600 words of ElevenLabs), so it fits the 5k-credit cap. Evidence so far is one advertiser's duplicates at days 1–5, so treat it as a test.
4. **Unchanged:** music-only for Mode B, the full story as the primary text, and a calm on-topic still. Every scroll in the table follows these.

## Market study 2026-11-30: four long runners, paper skins, and a voice-over exception

Source: `ads/brands/comfortwear/research/learning/market_study_2026-11-30.md`. Frames were checked with ffmpeg; music vs voice was checked with faster-whisper.

| Ad | Run data | Background / text | Audio | Pace | Length |
|---|---|---|---|---|---|
| Estella "wasn't gout" m3736136016541332 | **#1 of 864 at 120 days** | ingredient still; white sans, dark shadow | music only | ~4.0 words/s | 469 s / 11.0k |
| Ageless Beauty "bare-faced" m1915651649406456 | **112 days**, best rank 13/1,068; relaunched unchanged 11-23 | looping AI clip of the narrator's world; white sans | music | **~2.8** | 594 s / 9.0k |
| Kathy Miller m28568188379470484 | **51 days, rank 2/66** | **typewriter: paper feeding out of the machine; black book serif**, short centered lines | music only | ~4.0 | 413 s / 9.5k |
| Kathy Miller m2141614603393713 | **50 days, rank 3–4/66** | typewriter; black monospace | music | ~4.3 | 900 s / 22.7k |
| North Ridge (Auniva) m1128182903359169 | 5 days, rank 3/1,229, up 81 places | still of the narrator outdoors; white bold sans, ~60 words on screen | **full voice-over reading the 21k body** | 2.9 | 1,282 s |
| Receding Gums m2730788924022066 / Mucus Free Reset m1089390710782215 / Radiancy m4121138841523949 | 3 days (launches) | ruled notebook + handwriting font / green chalkboard + chalk / typewriter | music | ~2.8–3.6 | 607–1,046 s |
| Dead: Susan Miller square m1662443618619314, Ageless 11-19 cut m1543429487624419, Naturva m1130129209949753 | 5, 3 and 22 days | n/a | n/a | n/a | n/a |

**What this changes:**
1. **Mode B has long-run proof from three advertisers now** (120, 112 and 50–51 days), at both ends of the pace band. Keep **2.5–4.5 words/s** and keep **9:16**; the square test lost its only example.
2. **Paper skins are the fresh variant with proof.** A typewriter page, ruled notebook paper or a chalkboard *is* the background, with dark ink text that matches it. It reads as a letter or diary, not a caption.
   - Proof: Kathy Miller's two typewriter scrolls at 50–51 days, ranks 2–4. Three more advertisers launched paper skins this week.
   - Footwear has none.
   - Render with `"text_color": "ink"` plus a `background_image_prompt` such as "top-down photo of a sheet of typewriter paper in an old typewriter, warm daylight" or "ruled notebook page on a wooden table".
   - A nurse's story fits notebook paper (a shift log). A traveler's fits a typewriter page or a letter.
   - **QA:** the page must stay light enough for dark text (render brightness is now 0, since 2026-12-14), and no typed words may be visible in the generated image.
3. **Plain still + white text is crowding in health.** Estella launched 15–20 scrolls on one still on 11-27, and Auniva runs it across 5+ pages. It still works (Estella 120 days), but when a test needs a fresh look, use a paper skin rather than a new photo.
4. **Mode B+V, full voice-over: an exception to watch, not a rule change.** North Ridge reads the whole 21k body aloud at ~2.9 words/s and is climbing. Music-only stays the default. A voiced Mode B is allowed for a confession or doctor-character narrator, within the ElevenLabs cap, so keep that body ≤9–10k chars.
5. **Re-skin rather than re-write.** Kathy Miller's 22.6k body ran 59 days as a static, then 50+ days as a scroll. Its newest video is an AI drama of a *different* character over the same caption. A proven LF body can carry several video skins with the caption unchanged.
6. **The inverse lane: a long voice-over video + a short caption.**
   - Footwear's longest video runners are 2–3-minute voice-over stories with captions under 900 chars: HIKE m2113133805898508 (139 s / 569 chars, 164 days), BWS m1298639168874132 (137 s / 899 chars, 220 days).
   - Outside footwear: Metabolae (4–6 min / 437 chars, 64–73 days) and SmoothSpine (75–160 days).
   - This is the Mode A shape (a written-for-video script, a short caption) at 2–3 minutes. Keep one such control beside the scroll cells.

## Market study 2026-12-07: skins are not equal, a voiced scroll has proof, and the footwear voice-over build sheet

Source: `ads/brands/comfortwear/research/learning/market_study_2026-12-07.md`. Frames were checked with ffmpeg; music vs voice with faster-whisper.

| Ad | Run data | Background / text | Audio | Pace | Length |
|---|---|---|---|---|---|
| Estella m3736136016541332 | **#1 of 924 at 127 days**; its 11-15 batch (17–29k) alive at 20–21 days | ingredient still; white sans | music | ~4.0 words/s | 469 s / 11.0k |
| Kathy Miller m28568188379470484 / m2141614603393713 | **58 days**, ranks 5 and 4 of 68 | **typewriter**; black serif / monospace | music | 4.0 / 4.3 | 413 s / 9.5k; 900 s / 22.7k |
| Receding Gums m1170916152032293 | **19 days, #1 of 425**; relaunched 12-06 | **typewriter**; black serif, 30–40 words on screen | music | 2.76 | 758 s / 12.2k |
| Psoriasis Reset m2545959452536698 | **26 days, rank 3 of 1,563** | **wood-framed chalkboard**; chalk handwriting, short centered lines | music | 2.72 | 708 s / 11.3k |
| Mucus Free Reset m3491586704358671, m1390284214168593 | 14–26 days, ranks 4–20 of 945 | dark medical still; white rounded sans | music | 2.5–2.9 | 510–1,704 s |
| World Prepared m1122682037238913 | 14 days, #1 of 69 | dark still; **an all-caps headline is the first block of the scroll**; text fades out through a gradient at the bottom edge | music | 2.8 | 668 s / 10.3k |
| Jessica Bennett (Auniva) m1506300948035839 and earlier ids | **36 days, then 12 days** at ranks 8 and 12 of 268 | dimmed hook-object still (a plate of food); ~90 words on screen | **full voice-over** | ~3.2 | 1,737 s / 28.8k |
| Dead: Receding Gums ruled notebook m2730788924022066 (the same 12.2k body as the #1 typewriter); Mucus Free green chalkboard m1089390710782215; North Ridge voiced m1128182903359169 (fading) | 7, 5 and 11 days | n/a | n/a | n/a | n/a |
| Launches: Kathy Miller pace grid m1695377368791890 (the 22.6k body at 1,311 s, 3,019 s and 3,297 s; text scrolls inside a street-billboard frame); silent scrolls with no audio track and one at 5.4 words/s (Orgatics); a typed page with a read-along highlight (m2157726538177986); a clay song over the proven caption (m1954453639256345) | 1–5 days | n/a | n/a | 1.1–5.4 | n/a |

**What this changes:**
1. **Treat each paper skin separately; typewriter first.** It has proof at two advertisers (58 days; 19 days at #1) and won a same-body test against the ruled notebook (7 days). A wood-framed chalkboard is second (26 days). Drop the notebook from the test list for now. Render as before: `"text_color": "ink"` on a typewriter page; for a chalkboard use white or yellow text on a dark slate image.
2. **A voiced Mode B cut is now a fair test cell,** no longer only an exception. One 28.8k body has 36 + 12 days as a full voice-over scroll at ~3.2 words/s. The 9–10k limit on voiced bodies is our ElevenLabs cap, not a market finding. Music-only is still the majority and the default.
3. **Open the scroll with the headline as a title block.** Put the ad's headline in caps as the first paragraph of the script, so it is readable at second 0 (just above the roller on a typewriter page, lower-middle on a still). No script change is needed. The bottom fade mask is not implemented in `scroll_video.py`; skip it.
4. **Run a skin test and a pace test on one body the same day** (Kathy Miller and the gums page both do). All long-run scrolls still sit at **2.5–4.5 words/s**; the 1.1 and 5.4 cells are launches.
5. **Chapter very long bodies** with rule lines and numbered sub-heads so a fast scroll still shows structure (Kathy Miller's 22.6k body).
6. **Plain still + white text is the commodity look in health** (one network runs hundreds of ids). It still works (127 days), but a first footwear scroll program should not look like it.
7. **One caption, many videos.** Kathy Miller's caption now sits under a typewriter scroll, an AI drama, a pace grid and a song. Diana's Diaries runs one 5.7k caption under six 3-minute talking heads for **140 days**, ranks 1–3 of 66. Change the video and keep the caption.

**The footwear voice-over lane (item 6 of the 11-30 section), build sheet from the runners:**
- **Proof:** HIKE m1067875769161186 (363 s, 369-char caption, **126 days, #1 of 1,404**); ComfoFeet m2313734859148907 (195 s, **219 days**) and m1688291755543225 (171 s, **172 days**; its mechanism is ours: foam goes flat under body weight, an insole that holds its shape); Bronoir m1700243207761064 (127 days); Koprez m1789141772364566 (205 s, 29 days, #1 of 1,029).
- **Hook:** a cause or a list, said flat in the first 5 seconds. None opens on the product. A matched pair works ("two women, both 74").
- **Product at 30–58% of the runtime** (median ~48%), as the answer to a question the script just asked. Features map one for one to the failures just named.
- **Proof device:** a small test told by the clock (hour 2, hour 6, hour 12, a month later) with one doubter speaking at hour 2.
- **Picture:** B-roll plus voice-over (7 of 9). A clinician or narrator is on screen for 3–5 seconds, then leaves. The first frame is odd while the words stay plain. A red headline strap for the first 3 seconds is common.
- **Pace:** 2.8–3.6 words/s. **Close:** the last 7–12%: percent off, the guarantee, a size check. HIKE's #1 adds three spoken objections after the offer.
- **Caption:** 290–700 characters: the problem as a question, 3–4 ticks, the guarantee, the link. It never retells the film.
- **A third lane with proof:** a long film with a long caption (HIKE's fall page, 481–649 s with 7–10k captions at ranks 1–3 of 480, 15–40 days; Bronoir 273–415 s with 3.7–5.7k captions, 90–133 days).
- **Don't copy:** fall and death statistics, invented doctors, fake TV stages, rivals named with made-up scores, survey frames we don't have.

## Market study 2026-12-14: the typewriter keeps spreading, long captions under silent drama, and the cartoon lane has proof in 65+ footwear

Source: `ads/brands/comfortwear/research/learning/market_study_2026-12-14.md`. Frames checked with ffmpeg; Atria transcripts for audio.

| Ad | Run data | Picture | Audio | Pace / length |
|---|---|---|---|---|
| Kathy Miller m2209305266289118 (+ sibling m1707705537643368) | launched 12-08, ranks 11–12 of 78 at 5 days | **typewriter page**, black serif | music | **3.96 w/s (684 s) and 2.99 w/s (908 s)**: a pace grid on one 15.3k body, again |
| HIKE m2635021410284670 | **47 days, #1 of 590** (same film m4007503559384568: 25 days, rank 6) | **3D Pixar-style** film, burned captions | voice-over | 507 s / 7.6k caption |
| Luhxe m2574246589764059 | launch, rank 3 of 9 | **AI cinematic drama, no voice, white subtitle boxes for the dialogue** | music | 111 s under the full **18.6k** story caption (the static of this body ran 38 days) |
| Alpha Nutrition m1582502287232580 | launch, rank 6 of 127 | AI-realistic selfie talking head (a 70+ man in his garage), one-word captions | voice | 645 s / 11.1k caption |
| ComfoFeet m1689615839472018 | launch, rank 96 of 464 | **1930s black-and-white rubber-hose cartoon**, yellow captions | voice | 242 s / 1.25k caption |
| Aerion m1867350654392537 (+8 ids) | launch, ranks 4–15 of 194 | warehouse B-roll + clinician in scrubs | voice | **one 648-char caption under 9 cuts of 172–403 s** |

**What this changes:**
1. **The typewriter page is now at 3+ advertisers** (Rejuveen, two Orgatics pages, Radiancy) and Kathy Miller keeps launching it with a pace grid (3.0 and 4.0 w/s). It is still our first skin to test, but it will look common by January. Keep MS29's cells and add one non-paper skin (below).
2. **Long caption + silent drama is a second way to "scroll" a story.** *(2026-12-21: the Luhxe drama died at 3 days and has no proof; don't test it until one survives 14 days.)* Luhxe re-cut a 38-day static body (19.4k) as a 111 s music-only AI drama with dialogue subtitles and left the full story in the caption. The caption carries the read; the video carries the stop. This is non-negotiable 11's "new video skin over the same caption" in its cheapest form. Launch evidence for the skin; long-run evidence for the body.
3. **Cartoon film has proof in 65+ footwear:** HIKE's 3D film is #1 of 590 at 47 days (40 days last week). ComfoFeet tried a vintage rubber-hose cartoon this week (launch). If we run a drama/cartoon slot (CREATIVE_LEARNINGS A.2), it has a footwear precedent now; keep the voice-over and the burned captions.
4. **Runtime grids on short captions are the footwear video norm this week** (Aerion 9 cuts of 172–403 s; Vibit/DIY Foot Pain 9+ ids of 106–146 s). For our voice-over lane, ship 2–3 runtimes of one script on day one rather than one cut.
5. **Our mechanism is being said on camera by a rival:** Orthora's swollen-feet ranked video (m1703007427874692) says "Memory foam molds to your 7 a.m. foot. By 3 p.m., you've got a different foot… It's not a size problem. It's a sinking problem," plus a tonight self-test (look at the red lines). Our scroll and voice-over scripts should prove the afternoon collapse with our own device (the clock test, the insole), not with ranked rivals or "sinking".

## Market study 2026-12-21: HIKE scales the 3D film, the silent drama and grids die, and a typewriter body lives about two months

Source: `ads/brands/comfortwear/research/learning/market_study_2026-12-21.md`. Frames were checked with ffmpeg; audio from Atria transcripts.

| Ad | Run data | Picture | Audio | Pace / length |
|---|---|---|---|---|
| HIKE m2635021410284670 | **54 days, #1 of 936** (it was 47 d, #1 of 590 on 12-14) | 3D Pixar-style film, burned captions | voice-over | 507 s / 7.6k caption |
| HIKE Fall Prevention Tips m1504279361634817 (+4 ids; a 394 s "bad balance" variant on 12-19) | launched 12-17, ranks 107–376 of 936 | **3D Pixar film**, word-by-word white captions centred low | music + VO | 341 s / 5.2k caption, ~2.7 w/s against the caption |
| HIKE Fall Prevention Tips m1662735892319590 | launched 12-19, rank 119 of 936 | 3D Pixar film (nursing-home story), word captions | VO + music | 784 s / 9.9k caption, ~2.3 w/s |
| Golden Years Solutions (HIKE) m3964842370329432 | launched 12-20, rank 30 of 97 | realistic AI footage, memoir voice | VO ("darling") | 470 s / 7.0k caption |
| Orgatics Receding Gums m1911926843140592 | **#1 of 460** at 7 days | **typewriter page** | music | 759 s / 12.2k, **2.77 w/s** |
| Orgatics Receding Gums m1475892194454735 | **48 days**, rank 12 | typewriter | music | 985 s / 22.7k, ~2.4 w/s |
| Luhxe silent drama m2574246589764059 | **dead at 3 days** | AI drama, no voice, dialogue subtitles | music | 111 s under an 18.6k caption |
| ComfoFeet rubber-hose cartoon m1689615839472018 | **dead at 9 days** | vintage B&W cartoon | VO | 242 s |
| Kathy Miller pace grid m2209305266289118; her 22.7k typewriter body | dead at 5 days; last seen 12-13 at **65 days** | typewriter | music | 3.96 / 2.99 w/s |

**What this changes:**
1. **The 3D Pixar film is the drama/cartoon slot for 65+ footwear.**
   - HIKE's first film is #1 of 936 at 54 days, and HIKE launched two more in one week (5+ ids each), plus an animated chapter lesson.
   - The build: VO, burned word-by-word captions, the full story in the caption, the product at 49–64% of the runtime, 5–13 minutes.
   - It replaces 12-14's silent-drama idea: the Luhxe drama died at 3 days and ComfoFeet's vintage cartoon at 9.
2. **Don't run silent-drama or runtime-grid cells until one survives 14 days.** Aerion's 9-runtime grid died at 7 days and Vibit's at 3; Luhxe's silent drama at 3.
3. **A typewriter body lives about two months.** Kathy Miller's body ran 65 days; Orgatics' 22.7k body is at 48 days, and a new Orgatics body is #1 of 460. Last week's "skins fade after 3–4 weeks" was too short for the typewriter: plan the next skin for a proven body at about 8 weeks, not 4.
4. **Pace band confirmed again: 2.4–3.0 w/s** (Orgatics 2.4 and 2.77 w/s; HIKE's films 2.3–2.7 w/s against their captions). Kathy Miller's grids keep dying in days; don't test outside the band.

## Pipeline: `ads/scroll_video.py`

```bash
python ads/scroll_video.py --brand <brand> --spec <variations.json> --only assets --tts openai [IDs]  # voices + Veo clips + tile sheets
# review every <ID>/bg_*_tiles.jpg; delete + re-run bad clips
python ads/scroll_video.py --brand <brand> --spec <variations.json> --music <bed.mp3> --only render [IDs]
```

### The spec (one object per variation)

| Field | What it holds |
|---|---|
| `id` | LV<nn> |
| `script` | Paragraphs separated by blank lines, 600–720 words |
| `voice` | Gender, age and accent notes for the narrator |
| `background` | Veo prompt for the narrator's world |
| `caption`, `headline`, `landing_page` | The ad's caption, headline and landing page |
| `offer_swaps`, `alt_hooks` | Dated offer replacements and alternate openings |
| `text_color` | Optional: white or yellow (outlined Montserrat), or **ink** (dark serif, no outline) for a paper-skin background. Added 2026-11-30: pair `ink` with a `background_image_prompt` of a typewriter page, ruled notebook paper or a letter. Override the font with env `SCROLL_SERIF_FONT`. |

- **Spec fields:** `background_image` holds the photo prompt; ComfortWear's `background_image_prompt` is mapped to it. `"audio": "music"` or `"voice"`. ComfortWear's `"voiceover": true` maps to `"audio": "voice"`, and a spec with no `audio` field is **music-only** (voice is opt-in). `--no-voice` forces music-only. `el_voice_id`, or `el_voice` (a name: Rachel, Matilda, Aria, Jessica, Laura, Brian), picks the voice. The default comes from the narrator's age and gender.
### Still-image backgrounds, music-only and voice specs (both brands, shared script merged 2026-11-12)
- **`background_image`** (instead of `background`): a prompt for one **bright, daylight** 9:16 phone photo of the narrator's world (see the bright native look in `image_prompts.md`; mid-to-dark was retired on 2026-12-14). It's rendered with Kie `nano-banana-pro` at 2K, then given a slow breathing zoom over the whole video (no Veo). The text's black outline keeps it readable on a bright photo, so don't darken the image.
- **`"audio": "music"`**: no voice-over. The text scrolls at a fixed reading pace (`MUSIC_WPS` = 2.5 words a second, with the hook held for 2.5 seconds) and the music bed plays at −6 dB. Write these scripts with shorter paragraphs and more one-line cliffhangers.
- **Quality (user feedback 2026-11-12: "blurry and a bit laggy"):**
  - **Resolution and encoding:** render at 1080×1920 at 60 fps, with the text layer laid out at full resolution (the font and sizes scale with the width), x264 `medium` at CRF 17.
  - **Motion:** music-only videos scroll by whole pixels: 1px every 3 frames during the 6-second ease-in, then exactly 1px per frame (60px/s). Fractional speeds make the text alternate 1px and 2px steps, which reads as stutter. The video's length follows from the text height.
  - **Background:** still-image backgrounds are static. ffmpeg `zoompan` moves in whole-pixel steps and jitters.
  - **Render time:** about 10–15 minutes per video on 4 cores.
- **Render speed fix (2026-11-19):** the final composite used to read the background and the tall text layer with `-loop 1 -i text.png`, so ffmpeg re-decoded and re-converted the ~1080×20,000 RGBA PNG on every frame (about 1 fps per render; 12 videos would have taken ~12 hours). Both stills are now decoded once and cached with the `loop` filter. Output frames are pixel-identical (checked) and the filter cost drops ~40× (3 s of video: 39 s → 0.9 s), so x264 is the only real cost. `SCROLL_X264_PRESET` (default `medium`) overrides the encoder preset if a deadline needs it.
- **ElevenLabs cost logging (2026-11-19):** the API key lacks `user_read`, so `GET /v1/user/subscription` returns 401. `tts_eleven` now appends each section's `character-cost` response header to `<ID>/el_costs.txt`; sum it for the real credits used. Turbo v2.5 billed about 0.22 credits per character on this account (900 credits for a 4,000-character script), well under the ledger's 0.5/char reservation.
- **Background must match the copy (same feedback):** the photo shows the story's hook object or the narrator in a story moment (the jelly jar with the teeth in it, the moldy case hinge, a nurse with her feet up), large in the frame. Never a generic setting. **Since 2026-12-14 it's bright and evenly lit, never with a darker lower half** (user: "the background images are way too dark"). The renderer prints each background's luma; re-render anything under 95. Check every background for burned-in text, captions, shop signs and feed-screenshot UI, and re-render any that have them.
- **Scroll speed (user feedback 2026-11-12):** the text must rise slowly from the first frame, like the references, never jump. Music-only videos scroll at one steady speed (story length ÷ runtime, about 35–40 px/s) after an ease-in at a third of that speed for the first 6 seconds. Voice videos stay at that steady speed until it reaches the voice's place, then follow the voice.
- **Music beds:** without `--music`, one Suno bed is generated per spec file (`<stem>_music.mp3` next to it) and shared by its variations. Set `music_prompt` on the first variation to change the mood.
- **ElevenLabs direct (2026-11-12):** the user added an ElevenLabs API key as the environment variable `ElevenLabKey`. Whenever it is set, `scroll_video.py` uses the ElevenLabs API directly first (`eleven_multilingual_v2`, Rachel for women and Brian for men, or `el_voice_id` in the spec), then falls back to Kie, then OpenAI. Use `--tts elevenlabs` to force it.
- **ElevenLabs credit cap (user rule 2026-11-12):** at most 5,000 ElevenLabs credits per run. The default model is `eleven_turbo_v2_5` at 0.5 credit per character, so a ~700-word script costs about 2,000 credits and at most 2 voice videos fit per run; every other video is music-only. `scroll_video.py` enforces this: each voice video reserves its credits in a per-day ledger (`elevenlabs_credit_ledger.json`, shared by parallel processes), and one that would go over `--voice-budget` (default 5000) is rendered music-only with an `audio_note`. Check the real usage with `GET https://api.elevenlabs.io/v1/user/subscription` (`character_count`) before and after.
- **Voice availability (2026-11-12):** Kie's ElevenLabs models (turbo-2-5 and multilingual-v2) returned "Internal Error", and the OpenAI fallback needs account credits. Check both before a voice batch.

### What each stage does

- **Voice:**
  - ElevenLabs via Kie (`elevenlabs/text-to-speech-turbo-2-5`) is the first choice. Both Kie ElevenLabs models returned "Internal Error" on 2026-11-11.
  - The fallback is OpenAI `gpt-4o-mini-tts` (voice `sage`, read as a real woman telling her own story) with `--tts openai`. Report which one was used (`<ID>/voice_engine.txt`).
  - The voice is generated in sections of about 110 words. Paragraph start times come from section durations split by word count. The text layer's y-position is piecewise linear, so each paragraph reaches the reading line (30% down) when the voice starts it.
- **Background:**
  - Kie `veo3_fast` makes 2 clips of 8 seconds from the **same prompt**, so they're two moments of one place. They're crossfaded, looped, darkened slightly, and Veo's own audio is dropped.
  - Never write "iPhone video" in the prompt, because Veo then draws a phone frame. Say "raw handheld footage… the camera itself is never visible". "A different angle" drifts to a different town.
- **Music:** one Suno V4_5 instrumental bed per angle (a soft piano or acoustic mood, no drums), mixed at −24 dB under the voice and faded out at the end.
- **Text:** Montserrat ExtraBold (`ads/assets/fonts`, OFL) at 46px with a 5px black stroke, white by default.

### QA, in this order

1. Tile sheets of every clip: no phone frame, no logos, no characters, the right setting. Also check:
   - **Letterbox bars:** Veo sometimes returns 9:16 with black bars baked in. Run `cropdetect` on every clip; when it isn't `720:1280:0:0`, crop to 9:16 inside the bars and scale back to 720×1280.
   - **Folded or bent geometry:** wide river and landscape scenes at 9:16 come back with the far bank bent up into a wall (LV01 failed this twice). Use an interior or close scene instead, or switch that video to a cheap-mode image.
   - **The background matches the final script:** when a story detail is changed (for example frozen peas to a foot tub), update the `background` prompt too and regenerate the clips.
2. Frames at 0.5s, 30s and 2 minutes, plus the last 10 seconds: the hook is visible at the start, the text is legible, and the CTA rests on screen at the end.
3. Duration matches the voice.
4. Spot-check that the voice is in sync with the text.

## Writing

Use the writer spec in `ads/brands/comfortwear/output/scroll_videos/scripts/WRITER_SPEC.md`. It's the long-form rules adapted for the ear:
- **prices, discounts and the guarantee in numerals with symbols** ("$165", "$59.95", "60% off", "2 free gifts when you buy 2 pairs", "30-day money-back guarantee", "within 30 days", "500,000+", "December 31st"; user rule 2026-12-22), every other number as people say it ("twelve-hour shift"); no other symbols (no &, #, emojis, bullets)
- 600–720 words
- the hook is on screen at second 0
- the source ad's DNA is kept
- 3 variations per angle, each a different story and background
- the brand's dated close

**Names:** dedupe them across the batch (narrators, messengers and towns) and against existing LF files. Never reuse a competitor's signature detail (for example Orthora's frozen peas).

## Delivery
- **Notion:** one card per angle on the brand's board (Comfort Wear's is the "ComfortWear Video Board" database, data source `fc6096bb-…`), titled `LV01–03 | Scroll Video | <Angle>`. List the 3 variations on it, each with: story, headline, caption, the video, the full on-screen script, offer swaps and alternate hooks. Escape `$` as `\$` in the content, or Notion may read prices as math.
- **Video files (superseded, see HQ mode below):** do NOT put an 18MB re-compressed full-length video on a card. The user rejected that quality. The command below is kept only for short clips:
  ```bash
  ffmpeg -i LVxx.mp4 -c:v libx264 -preset veryfast -b:v 380k -maxrate 420k -bufsize 840k -c:a aac -b:a 64k -movflags +faststart notion/LVxx.mp4
  ```
  Call `notion-create-file-upload` with `content_type: "video/mp4"`, because the default `application/mp4` rejects a `video/mp4` POST. POST the file right away, and create the card within the hour. Embed it with `<video source="file-upload://<id>">LVxx video</video>`. For anything over 20MB, use Drive (`create_file` with a `sha256:<hash>:<path>` reference) and link to it.
- **Before the final render, fact-check the on-screen text:** city and state pairs, spacing inside quotes, prices that add up. A mistake means re-rendering the video.
- **Replacing videos:** `--replace <map.json>` (local path → existing Drive link or file id) overwrites a file's content in place, so its link and the Notion links stay the same.
- **Drive API uploader (2026-11-12):** `python ads/drive_upload.py --brand <brand> --folder-id <id> --names <map.json> <files>` (also accepts `--folder <id>` and `"<path>::<Drive name>"` arguments) uploads files of any size (resumable) and prints each Drive link. It needs `GDRIVE_CLIENT_ID`, `GDRIVE_CLIENT_SECRET` and `GDRIVE_REFRESH_TOKEN`, an OAuth refresh token for the Drive owner with the `drive` scope, set up through Google Cloud and the OAuth Playground. Use it instead of the Drive connector, which caps files at about 3 MB. The folder id and naming rule live in `brand.json → longform_program.scroll_videos`.

- **Sample:** send one video with SendUserFile.


## Still-image HQ mode (the default, user decision 2026-11-11: "the main purpose of the video is the text")

> **Implementation note (shared script merged 2026-11-12):** the shared `scroll_video.py` now renders at **1080×1920, 60 fps**: whole-pixel scroll (1 px per frame after a 6-second ease-in), a static background and x264 CRF 17. The 50 fps, blur and CRF 27 details below describe the earlier ComfortWear-only version. Delivery rules (Drive, hook previews, naming) still apply.

The user rejected the first renders as poor quality. Those were 720p Veo backgrounds compressed to 380 kbps to fit Notion. Every video now uses the following.

**Background.** One dedicated still photo per video from the spec's `background_image_prompt`, made with Kie nano-banana-pro at **2K, 9:16**. It's a moment from that story, in the iPhone-snapshot style. Never share one across videos. Check every photo for readable text (shirts, signs) and logos.

**Render** (`build_still` in `scroll_video.py`):
- 1080×1920, text at 1.5× the 720p sizes (69px Montserrat ExtraBold, 8px stroke)
- **exactly 1 px per frame at 50 fps** (50 px/s, about 2.2 words a second). Whole-pixel steps don't shimmer; fractional speeds are rounded and judder.
- the hook starts at 60% height and rises slowly; the CTA rests mid-screen for 3 seconds at the end
- a light `gblur=sigma=2` on the photo. Detailed textures behind moving text otherwise double the file size (390MB vs 155MB on cobblestones), and the text is the ad.
- x264 `-preset fast -crf 27 -maxrate 4500k`: crisp text at about 3–4.5 Mbps, so 5.5 minutes is about 120–180MB
- the text layer is padded by one screen above and below, and the visible 1080×1920 window is cropped from it each frame. Overlaying the full 16k-pixel layer is 2–3× slower. Each video takes about 4 minutes to render.

**Delivery.** Full files are 90–180MB, which is over Notion's 20MB limit and the Drive connector's 10MB limit, so they go up through the Drive API:
- **Full files go to Google Drive (user setup 2026-11-12):** `python ads/drive_upload.py --folder <brand.json longform_program.scroll_video_drive_folder> <files>` uploads each full-quality video with the Drive API: resumable, about 10–20 s per 100–180MB file. Credentials are env `GDRIVE_CLIENT_ID`, `GDRIVE_CLIENT_SECRET` and `GDRIVE_REFRESH_TOKEN` (the user's own OAuth app). It prints JSON lines with `id` and `link`. Name each file like its Notion concept: `<ID>.mp4::<ID> - <Concept title> - <Angle>.mp4` (the user asked for this on 2026-11-12). Re-uploading the same name updates that file in place, so links stay valid. On each Notion card, write `[Download <ID> from Google Drive](https://drive.google.com/file/d/<id>/view) · <size, length> · full quality`. Don't write the bare file name: Notion turns "LV01.mp4" into a broken link. If the Drive variables are missing or the upload fails, fall back to SendUserFile download cards in the chat and say so.
- on Notion, attach a **30-second full-quality hook preview** (`-t 30 -c:v copy`, about 15MB), plus that "Full video" note
- never put a re-compressed under-20MB full-length video on a card. That's what looked bad.
- existing video blocks can't be matched by `update_content`. To swap videos, rewrite the card with `replace_content`.

## Cheap mode (superseded by the HQ mode above)

- **Background:** one **dedicated** still image per video, made with Kie nano-banana-pro (about 15 credits) from the spec's `background_image_prompt`, then a slow zoom in and out on a 40-second seamless loop. This costs about 10× less than 2 Veo clips (about 130 credits, or about $0.70 per video).
- **Never reuse images.** Never share one image across concepts, and never reuse the concept's static images A–D. Every video gets its own scene, in the same iPhone-realism style.
- **Music:** the angle's bed from `ads/brands/<brand>/assets/music/<angle>.mp3` (Suno, made once). Mapping: europe, disney, plussize, nurse, over50.
- **Voice:** none while Kie ElevenLabs is failing (Internal Error on 2026-11-11). The scroll runs at reading pace, about 2.4 words per second (`--no-voice`).
- **File size:** rendered at 400 kbps, so a 5-minute video is about 19MB and can be attached directly to its Notion card.

```bash
python ads/scroll_video.py --brand <brand> --spec <scroll_specs.json> --music ads/brands/<brand>/assets/music/<angle>.mp3 --only render --no-voice <IDs>
```

**Kie balance:** check it first (`GET /api/v1/chat/credit`). A negative balance means every generation fails.

## Voice-over with ElevenLabs (user rules 2026-11-12: at most 5,000 credits per run, 1–2 voiced concepts)

- **Key:** env `ElevenLabKey` (direct ElevenLabs API, not Kie). It can't read the account or list voices, so the voice IDs are fixed in `EL_VOICES` (US voices: Rachel, Matilda, Aria, Jessica, Laura).
- **Opt in per video** with `"voiceover": true` in the spec. Pick the **1–2 concepts with the strongest hooks** for voice. Every other video stays music-only.
- **Voice choice:** `"el_voice": "<name>"`, or by default from the narrator's age in `"voice"`: 55+ gets Matilda, under 42 gets Jessica, everyone else Rachel.
- **Cost:** the model is `eleven_turbo_v2_5`, at 0.5 credit per character, so a 700-word script is about 2,000 credits.
- **Hard caps in the script:** 5,000 credits and 2 voiced videos per UTC day, tracked in `output/scroll_videos/elevenlabs_credit_ledger.json` (shared script; per brand, per day) across separate invocations. Override with `ELEVENLABS_RUN_BUDGET` / `ELEVENLABS_MAX_VOICED` only if the user raises the limit.
- **Over the cap:** the video falls back to music-only and the log says so. Report the credits used in the run summary.
- **Render:** the whole script is read in one request, so the narration flows naturally. Symbols are spoken naturally (HSA and FSA, percent). The text still moves exactly 1 px per frame, with the frame rate (24–60) chosen so the scroll lasts as long as the narration. The music bed plays at about −18 dB under the voice.
