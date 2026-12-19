# Drama ads: study of seven top spenders (2026-12-19)

The user's request: "I want to ensure you are knowledgeable in video editing skill. Particularly, drama ads. I will provide you 5 different examples of drama ads. Study them, and master everything you can about them in terms scene transitions, editing quality, voiceover, storyline, etc". They sent seven Atria ads. All seven have run 22–29 days and are top spenders for their advertisers. Their Meta copy and stats were pulled by the dispatcher; no Atria credits were spent here.

**Method.** Each ad was watched in full, not sampled:
- Every cut was scene-detected (PySceneDetect adaptive + content detectors, merged with ffmpeg scene-score spikes). Each scene change, card and soft-looking join was checked frame by frame (14 consecutive frames).
- Contact sheets show the first frame of every shot, plus a frame every 2 s.
- Each ad was transcribed with Whisper medium (word timestamps), and the words were mapped onto the shots.
- Captions were measured on full-resolution frames.
- Loudness was measured with EBU R128, silences with silencedetect, and the music bed as RMS in the gaps between words.
- **Not done:** nobody listened. Music, stings and voice identity are inferred from levels and timing, and marked as inferred in the logs.

Per-ad files are in `2026-12-19/`: `adN_<name>_log.md` (full log), `_transcript.txt`, `_shots.tsv` (every shot, with the words spoken in it), and `tools/`, which holds the scripts. Sheets and frames stay outside git.

| # | Ad (Atria) | Length | Look | Placement |
|---|---|---|---|---|
| 1 | Over 40 & Fabulous / Goda Silk Body Oil, crepey skin ([m1843217273372597](https://app.tryatria.com/ad/m1843217273372597)) | 8:09 | photoreal, studio-bright plus a B&W flashback | drama |
| 2 | Heart & Circulation Report / Resilia aged garlic, "the prisoner doctor" ([m27155539177477057](https://app.tryatria.com/ad/m27155539177477057)) | 8:25 | photoreal, cinematic | drama |
| 3 | Koriderm wrinkles, "Who is he?" ([m961904260112720](https://app.tryatria.com/ad/m961904260112720)); koriderm_b1g2 in the 12-07 study | 3:02 | photoreal | drama, the floor of the format |
| 4 | Quasi collagen mask, "Berlin / the bride" ([m2310309389514185](https://app.tryatria.com/ad/m2310309389514185)) | 4:34 | photoreal, cinematic | drama |
| 5 | Cardiovascular Health Journal / Resilia aged garlic, "98-year-old apple seller" ([m1454933092901104](https://app.tryatria.com/ad/m1454933092901104)) | 4:12 | photoreal, cinematic | drama |
| 6 | Smooche peptide collagen lifting mask ([m1640387667566313](https://app.tryatria.com/ad/m1640387667566313)) | 5:09 | 3D cartoon | drama in cartoon style (user ruling, §10) |
| 7 | Primal Queen beef organs, "touched out" ([m1994182071540450](https://app.tryatria.com/ad/m1994182071540450)) | 7:21 | photoreal, cinematic and mostly locked off. Atria's "UGC handheld" tag is wrong; only the end card is filmed footage | drama |

All seven are 720x1280, 9:16, 0.55–1.0 Mbps; 30 fps, except ad 7 at 24 fps.

## 1. The numbers side by side

| | 1 Goda | 2 Resilia prisoner | 3 Koriderm | 4 Quasi | 5 Resilia apples | 6 Smooche (3D) | 7 Primal Queen |
|---|---|---|---|---|---|---|---|
| Shots (real) | ~150 | ~134 | 11 | ~106 | 106 | 109 | ~110 |
| Median / mean shot | 2.68 / 3.09 s | 3.08 / 3.77 s | ~15 s | 2.0 / 2.5 s | 2.10 / 2.36 s | 2.30 / 2.83 s | 3.75 / 3.97 s |
| Median per quarter | 1.9 / 3.7 / 2.9 / 1.8 | 2.3 / 3.0 / 3.1 / 3.7 | – | 1.7 / 2.3 / 2.0 / 2.2 | 2.1 / 1.9 / 2.0 / 2.5 | 2.0 / 2.1 / 2.6 / 3.5 | 3.3 / 3.8 / 4.0 / 3.8 |
| Shots over 5 s / longest | 13 % / 16.5 s | 25 % / 18.8 s | all / 52 s | 11 % / 14.1 s | 7 % / 6.4 s | 10 % / 12.1 s | 21 % / 13.4 s |
| Places (a new one every) | ~20 (25 s) | 11 (46 s) | 7 | 13 (21 s) | 9 (28 s) | 12 (26 s) | 12 (37 s) |
| First sound / first full line | gasp 0.96 s / 12.8 s | gasp 2.9 s / 9.7 s | 2.4 s | 4.5 s | 0.0 s | 0.0 s | 0.0 s |
| Speech coverage, words/min | 49 %, 102 | 78 %, 130 | 67 %, 164 | 71 %, 111 | 67 %, 148 | 92 %, 154 | 41 %, 77 |
| Cuts while a line runs | 22 % | 56 % | in pauses | 67 % | 54 % | 90 % | 18 % |
| Soft joins (all at a place or time change) | 6 fades/dips to black (3 with typed cards on black), 2 white flashes | 13 dips to black + 4 black chapter cards | 1 dissolve (a repair) | 3 dissolves + 1 light leak | 7 dips to black | none | none |
| Shots under 0.35 s | photo-shoot strobe burst (diegetic) | 1 (0.33 s logo insert) | 0 | 0 | 0 | 1 (cut on action) | 0 |
| Voices | dialogue ~270 s, lead VO ~60 s | dialogue ~300 s, lead VO ~85 s, to camera ~52 s | dialogue, then lead VO over the flashback | dialogue only | dialogue, then lead VO recap, 5 s to camera | narrator 92 % | dialogue, lead VO + inner monologue, end-card VO |
| Product first seen / brand first said | 29 % / 45 % | 60 % / 93 % | 32 % / 86 % | 32 % / 70 % | 66 % (written at 61 %) / 61 % | 34 % / 96 % | 62 % / never ("Liver") |
| Close | lead VO over the payoff, packshot | recap montage, selfie to camera in his car, end card | to camera, husband behind | offer said in scenes, 5 s text end card | lead VO recap, 5 s to camera, end card | narrator, "links below" | offer said by the mentor; end card + VO |
| Captions (y = % from top, line pitch = % of height) | white sentence-case sans, shadow; y 62–68 %, 2.8 % | white bold lowercase on a dark translucent box; y 70–75 %, 2.5 % | yellow bold italic; y 66–72 %, 2.7 % | white sans + an ALL-CAPS speaker name line; y 58–65 %, 1.8 % | white sentence-case sans, shadow; y ≈ 64 %, 2.3 % | yellow bold caps outlined; y ≈ 70 %, 1.5 % cap | white condensed serif; y ≈ 70 %, 2.3 % |
| Loudness | −17.3 LUFS | −17.2 | −17.0 | −17.6 | −16.9 | −17.6 | −17.1 |
| Music bed under speech | ~18 dB | 10–12 dB | ~20 dB | ~6 dB | ~16 dB | ~9 dB | ~17 dB |

None of the seven has a headline, top text, logo bug or lower-third name super at any point. That makes 17 of 17 across both studies.

## 2. Per-ad logs (condensed; the full logs are in `2026-12-19/`)

**1. Goda body oil (8:09).**
- **Opening:** a wordless 12 s discovery of her husband with a young model; the model says "Let her go. She'll get over it". Then a fade to black with "4 HOURS EARLIER" typed letter by letter on black. The ordinary morning follows (the lasagna he likes), then the same discovery replayed with captions (12–15 %).
- **Wound:** the lead's voice-over (VO) over a black-and-white flashback: "too old… touching me felt like sandpaper" (15–22 %), then the mirror (22 %).
- **Mentor:** a friend at a café; the oil comes out of her handbag at **29 %**. The reason is that creams "are just water" and oils "sink in".
- **Use and proof:** a wordless application montage, "2 WEEKS LATER" typed on black, a video call, and the brand spoken at 45 %.
- **Second act, a long reward arc (52–96 %):** an invitation to model, the boss romance, and the ex as the photographer. His opening line "Grace, why are you here?" is now the ex's, at 67 %, and the insult is returned word for word at 85 %.
- **Offer:** a new model reads it off her phone ("Buy two, get three free for $59", 94 %), then the lead's VO over her billboard and a packshot.
- **Edit:** fast, slow, fast (quarter medians 1.9 / 3.7 / 2.9 / 1.8 s). 6 fades or dips to black (0.3–0.4 s), a camera-flash white-out inside the photo shoot plus a strobe of 0.13–0.47 s pose stills cut to the shutter, and a light leak into the packshot.
- **Not usable:** profanity, the affair, underwear, collagen claims, and a younger face standing in as the result.

**2. Resilia, the prisoner doctor (8:25).**
- **Opening:** an officer collapses while escorting a prisoner. The prisoner radios for help and gives a mystery order: "Don't sign up for that life yet. Come find me first". First full line at 9.7 s.
- **Hospital:** the doctor discredits the prisoner and prescribes pills, with the numbers said aloud. The officer refuses: "My father… didn't make it to 62".
- **Mentor:** a laptop investigation (an unlicensed healer with 300 patients), then the prison-booth mentor scene (31–50 %). The scene ends on a cliffhanger: the guard takes him away as he shouts "Aged garlic! It has to be aged a long time. Most of it isn't."
- **Research and product:** the lead's VO research with studies and a colour test against fakes. The product is seen at **60 %** (pouch on the morning table); the brand is said at 93 %.
- **Proof:** a WEEK 1–5 VO montage, a stair rescue, and WEEK 8 with the same sceptical doctor: "whatever you've been doing, keep doing it".
- **Payoff and close:** the release day ("You look ten years younger", "Front seat this time": he rode in the back in cuffs), a recap VO over re-used shots, a selfie-style close to camera in his patrol car, and an end card (60 % off, 30-day seal, ORDER NOW).
- **Edit:** the pace slows across the film (2.3 → 3.7 s). 13 dips to black and 4 black chapter cards of about 1 s; the week cards are on live picture.
- **Not usable:** the "after" is a leaner, different face; medical claims; "never took a single one" of the pills.

**3. Koriderm, "Who is he?" (3:02; re-watch of the 12-07 floor example).**
- **Shots:** 11 real shots, a median of about 15 s, each a whole generated clip (8, 10 or 15 s, or a 20–26 s extension). Coverage comes from camera moves the model makes inside a clip.
- **Story:** the husband accuses her ("Who is he?"); she tells him, and that becomes her VO over the flashback. The peer scene is played as dialogue, with the back-of-hand demo and the tube at **32 %**. Use over time is spoken, with no cards.
- **Payoff:** a store clerk cards her, then back in the opening kitchen (the spilled mug is still there): "There's your other man".
- **Close:** to camera (brand first said at 86 %, buy one get one, 90 days).
- **Dissolve:** one dissolve of about 0.4 s hides a prop jump between two clips of one scene. It is a repair, not a style. (12-07 counted 14 shots and no dissolve; both corrected here.)
- **Weak spots:** a 30 s opening on one two-shot, face drift between the before and after looks, and props that jump.

**4. Quasi, Berlin / the bride (4:34).**
- **Opening (0–14 %):** a bouncer refuses "older women", only her. The bride: "She's so ugly… I'm going in." The first word comes at 4.5 s, after the rejection is shown.
- **Deadline:** a cross-dissolve to "HOTEL BATHROOM 04:00AM" ("When did this happen?"), then the airport and the wedding email with its date on screen.
- **Failed fixes:** a wordless glow-up montage (the body changes; the face doesn't), then the music drops out on "Why do I still look so old?". A 14 s mirror take lists the brands and "$2,000".
- **Mentor:** a friend with a sachet "from my dermatologist" at **32 %**. One reason ("creams sit on top; this sinks in") and three objections answered.
- **Proof:** a dissolve to "TWO HOURS LATER", the peel-off, and a light leak into "THE NEXT MORNING"; a getting-ready run of 0.5–0.8 s inserts.
- **Payoff:** a dissolve into the wedding. A guest whispers, the groom stares, the bride says "Eyes here."
- **Reception:** the brand is said at 70 % with "they sell out", and the callback "Next time we're in Berlin, you're going in first."
- **Second arc (76–96 %):** she gives the bully the mask, the bully apologises, and the last line is the CTA as advice: "Just don't forget to try the mask."
- **Close:** a 5 s text end card (30-day guarantee). No to-camera close, no narrator.
- **Captions:** an ALL-CAPS speaker name over every line, including off-screen speakers over reaction shots.

**5. Resilia, the apple seller (4:12).**
- **Opening:** a tycoon buys every apple from a 98-year-old seller ("How much for one apple?" at 0.0 s). Chest pain; the old man springs up to help.
- **Car:** his age, his back-story and a second chest pain ("That's twice, sir"). The failed fixes are listed by him: pills, salt, cholesterol.
- **Mentor scene:** the barber makeover, then the mentor scene in the mansion study (29–66 %). The mechanism comes in plain words with sceptic questions every 10–15 s and the garlic-oil teardown. The name is written on paper at 61 %, then a delivery box; the product is seen at **66 %**.
- **Proof:** Day 14, 30 and 60 cards (upper fifth, held across two shots, 2.5–3.5 s) and a nurse: "keep doing it".
- **Callback:** at the pool, before the offer (79 %): "How much for all of this?" "For you? One dollar."
- **Close:** the lead's past-tense VO recap with the offer, 5 s to camera ("Take care of your heart… for the people who would miss you"), then an end card (70 % off, guarantee, ORDER NOW).
- **Edit:** 7 dips to black of about 0.5 s at every change of place or time, with the caption and voice running across the black. The music sinks to near silence under the explanation and comes back for the montage.

**6. Smooche (5:09, 3D cartoon): placed in cartoon-ads.**
- **Voice:** a first-person narrator speaks for 92 % of the runtime. Other characters' lines are reported ("she said"), apparently in the narrator's own voice; nobody is lip-synced. All 109 cuts are hard, and the pace slows across the film (2.0 → 3.5 s).
- **Story:**
  - Hook: the husband's text, "married a 10… next to a 4". A second, worse message comes at 0:29.
  - Mentor and product: a Korean soccer-mum peer; the product comes out of her bag at **34 %** and is handed over at 44 %.
  - Use and payoff: one night of use, a 3D ingredient mechanism, then the reactions of the son and the husband.
  - Callback: the husband is overheard calling the same friend (90 %), mirroring the opening text.
  - Close: the brand is said at 96 %; no offer, price or guarantee.
- **Not usable:** the before/after is carried by the render (a realistic wrinkled face becomes a smooth Pixar face) and the "after one night" claim.

**Verdict on ad 6: cartoon-ads.** It fails both halves of the drama-ads format test: the script can be, and is, read by one voice over pictures, and it is not photoreal. It is the same neighbour as lymph_new in the 12-07 study. Its story mechanics still transfer to drama: the second, worse reveal, a callback that mirrors the hook's device, the brand held back, and a pace that slows across the film.

**7. Primal Queen, "touched out" (7:21).**
- **Opening (flash-forward):** at a kids' soccer game she shoves her husband away at 0.0 s while a rival mother watches; the scene replays in context at 18 %.
- **Back-story:** "9 YEARS EARLIER" on live picture. The lead's past-tense VO compresses nine years in a minute. The same kitchen is re-lit warm, then cold, to show the years.
- **Worse at home:** the husband on the phone ("She looks at me like I'm the enemy"), overheard in depth. The rival brings a casserole and a text (a threat). "THAT NIGHT": a 13.4 s locked close-up of her crying, carried by an inner-monologue VO with her mouth closed. The turn: "No! Not my husband!" (45 %).
- **Mentor (46–70 %):** a near-stranger team mom gives 1:46 of alternating coverage on one set. One idea ("It's not that you're cold, babe. You're empty"), then a teardown of each failed fix by name ("the gummies are candy"). The pouch appears at **62 %**. She says the offer and answers an objection inside the scene.
- **Proof:** DAY 1 to WEEK 10 cards on live picture.
- **Payoff:** at a 4th of July barbecue the rival asks "What is she on?" "Liver." Then a 30.6 s wordless payoff: she leads him inside.
- **Close:** an end card with logo, offer, a green "Tap below" button, a 365-day guarantee and a narrator recap.
- **Edit:** all hard cuts; median 3.75 s; 90 of 110 cuts land in pauses on a reaction; 38 % of the runtime is picture and music.
- **Not usable:** profanity and sexual themes.

## 3. What is common to all six photoreal dramas (rules)

1. **The opening is a scene in motion from frame 1, with no headline, logo or top text** (17 of 17 across both studies). Something happens in the first second; a line or a reaction sound comes inside 3 s in five of six. Ads 1, 2 and 4 let the picture carry the wound for 4.5–12.8 s before a full line.
2. **Inside a scene every cut is hard** (about 600 cuts across the six). Every soft join in this set sits on a change of place or a jump in time.
3. **No glitchy flash cuts between shots.** Apart from ad 1's diegetic photo-shoot strobe, the only sub-0.35 s shot is a 0.33 s insert (ad 2), and it carries garbled text. This supports the user's COM510 rule.
4. **A new place opens on an establishing wide**, and the lead is carried across most scene changes (ad 4: 10 of 12).
5. **The mentor gives one reason in everyday words and tears down the failed fixes by name** (all six): "creams are just water"; "sits on top / sinks in"; "the pill fixes the number, nothing touches the buildup"; "the gummies are candy". In four of six (2, 4, 5, 7) the lead's objections are spoken and answered inside the scene.
6. **The product enters as an object** (out of a bag, a hand, a delivery box, a name on paper), **and the brand name is held back.** It is first said at 45–93 % of the runtime, or never, and usually when someone asks or at the close.
7. **Time passing is shown on screen** with white caps cards (5 of 6; ad 3 says it aloud). Cards on live picture hold for 2–3.5 s, often across two shots.
8. **The same people react, and the opening is called back.** The callback mirrors the opening's line or device (the line returned by the other person, the reversed price, "front seat this time", the touch she refused). In 5 of 6 it lands in the payoff at 67–90 %, not as the last line.
9. **There is never dead air.** A bed runs under everything (silencedetect finds 0–4 gaps per ad, all at black cards). Music is lowest, or out, under the long explanation (ads 2 and 5) or at the low point (ad 4: near silence on "Why do I still look so old?"). It comes up for the wordless beats: the montage, the delivery and the payoff (1, 2, 4, 5, 7). Masters sit at −17 LUFS ±0.4.
10. **Faces, wardrobe and the product pack hold** across 100–150 shots. Wardrobe changes only at a scene change. The real label is clean, composited or reference-locked in every insert. Garbled text survives only on background props held under a second (ad 2's logo, ad 4's snack bag).
11. **Captions are small, centred and just under the chin.** The line pitch is 1.8–2.8 % of frame height and the block sits 58–75 % from the top: inside our 4:5 safe area, higher than a true lower third. There is one style per film and 1–2 lines.
12. **A ticking stake is set early**: a deadline (ad 4, a wedding date on screen), a threat (ad 7, the rival), or a health scare that repeats (ads 2 and 5).

## 4. What varies (options, with who uses them)

| Choice | Options seen |
|---|---|
| Join at a place or time change | hard cut with carry-over (7; all four frame-checked 12-07 ads) · dip to black 0.4–0.5 s (2, 5, 1) · cross-dissolve 0.4–0.5 s (4; 3 as a repair) · white flash or light leak (1, 4, never as the main style) |
| Time cards | on live picture (4, 5, 7, 2's weeks) · chapter cards on black of about 1 s inside a dip (2) · typed on black (1) |
| Opening | in the middle of the wound (3, 4, 6) · flash-forward to the climax, "X EARLIER", replay in context (1, 7) · rescue or kindness plus a mystery (2, 5) |
| Voice | dialogue only (4) · dialogue plus the lead's own past-tense VO for back-story, research, the weeks montage, an inner confession or the recap (1, 2, 3, 5, 7) |
| Mentor | close friend or peer (1, 3, 4) · near-stranger or older outsider with lived authority (2, 5, 7) · hand-over (1, 3, 4, 7) or she buys it herself (2, 5) · a cliffhanger exit (2) |
| Where the offer is said | to camera (3; 2 selfie-style; 5 for 5 s) · the lead's VO recap over the same world (1, 2, 5) · inside a scene by a character: the mentor (7), a stranger reading her phone (1), the lead telling guests where to buy (4) |
| End card | none (1, 3) · 4–5 s text end card with offer, guarantee and CTA button (2, 4, 5, 7) |
| Pace | flat around 2 s (4, 5) · slowing across the film (2, 6) · fast, slow, fast (1) · slow throughout, 3.75 s (7) |
| Long holds | none over 6.5 s (5) · 1–4 holds of 13–19 s at emotional turns: the mirror (4), the confession (7), the back-story (2), the reveal (1) |
| After the payoff | ends (3, 5) · a second arc: a reward escalation (1, 44 % of runtime) or the antagonist's redemption (4, 20 %) |
| Grade | one look per place (2, 4, 5) · the grade follows the story state: a B&W past (1), the same set re-lit cold then warm (7, 2) |
| Captions | white sentence case, no box (1, 4, 5) · white lowercase on a box (2) · yellow italic (3) · serif (7) · speaker-name line (4) |

## 5. Against the 12-07 study and our skill

**Confirmed:**
- no headline or top text;
- hard cuts inside scenes;
- one world with recurring characters;
- establishing wides;
- the insert between two faces;
- the friend's single reason;
- the same people react;
- time cards in white caps;
- small captions inside the safe area;
- garbled prop text as the AI tell to avoid.

**New, not in the skill:**
- a flash-forward open with a replay;
- the teardown of failed fixes and objections answered on screen;
- a cliffhanger exit for the mentor;
- the brand name held back after the product appears;
- an antagonist's threat or a deadline;
- wordless music beats and a music drop-out at the low point;
- long emotional holds carried by VO over a closed-mouth face (ads 7 and 3; useful for AI, because nothing needs lip-sync);
- the same set re-lit to show time;
- a recap montage of re-used shots (2);
- speaker-name captions (4);
- the offer said by a character inside a scene;
- a second arc after the payoff;
- an end card.

**Contradicted:**

| Skill line | Evidence |
|---|---|
| "Hard cuts only… no dissolve, fade, wipe or flash" | 5 of 6 use dips, fades or dissolves at place or time changes (1, 2, 3, 4, 5); only 7 is all hard cuts. True inside scenes only. |
| "a time card sits on live picture, never on black" | 1 and 2 put chapter cards on black |
| "there is no narrator" | the lead's own VO in 1, 2, 3, 5 and 7 (no outside narrator in any) |
| "dialogue inside 2 s" | 1, 2 and 4 open on picture and sound; full lines at 12.8, 9.7 and 4.5 s |
| "product first appears between 45 % and 65 %" | 29, 32, 32 % (1, 3, 4); 60, 62, 66 % (2, 7, 5) |
| Beat 7 "the lead turns to camera" | no to-camera close in 1, 4 or 7 |
| "The voice runs on and the picture changes mid-phrase" as the norm | true for 2, 4 and 5 (54–67 % of cuts); 1 and 7 cut 78–82 % in pauses, onto reactions |
| Median 2–3 s; "no shot over 6 s outside the to-camera close" | medians 2.0–3.75 s; 7–25 % of shots over 5 s; holds of 13–19 s in 1, 2, 4 and 7 |
| "a new place every 30–50 s" | every 21–46 s (median about 27 s) |
| "music … up at beats 1, 6 and 7" | music is up on the wordless beats; under the explanation it is down or out; under the close it varies (up in 5, down in 2) |
| Callback "tag" in the last 3–5 s | 5 of 6 put it in the payoff at 67–90 %; 3 has it at 98 % |
| Default captions "white bold with a dark outline" | none of the six uses an outline; 3 of 6 are white sentence case with a soft shadow and no box |
| "One look, one grade" | the grade follows place or story state in 1, 2, 4 and 7, always deliberately |

**Not adopted, even with evidence:**
- **White flashes and light leaks (1, 4) and the strobe burst (1).** They sit closest to what the user called "glitchy" on COM510, and the 0.35 s rule stays. Ad 6's 0.17 s cut on action would also break it.
- **Profanity, sexual themes and affairs (1, 7).**
- **A face swap as the result (1, 2), and "after one night" (6).**
- **Medical, collagen and anti-pill claims (1, 2, 5, 6).**

## 6. How the long ones (7–8.5 min) hold

- **They are serial.** Ads 1, 2 and 7 have a chapter card or dip every 30–60 s, a new place about every 25–45 s, and a mid-film question that is paid off later: ad 1 "why is he with her", ad 2 "what is the remedy", ad 7 "will the rival take him".
- **They stack more than one payoff.** Ad 1 has the line returned, the firing and the billboard. Ad 2 has the doctor's numbers, the rescue and the release day. Ad 7 has the husband noticing, the rival asking and the wordless reunion.
- **The long explanation is broken up** by questions every 5–15 s, an interruption (the guard), or objections.
- **The pace changes on purpose.** It slows once the viewer is invested (2) or speeds up for the reward act (1).
- **The selling arguments are plot.** The colour test is the mentor's shouted warning, the studies are the hero's own research, and the deal is a stranger's discovery.

## 7. What changes in our skill (done in this commit)

1. **Transitions** (frames_and_cuts, SKILL, checks): inside a scene, hard cuts only. At a change of place or time, either a hard cut with carry-over, establishing wide and sound bridge, or a dip to black or dissolve of 0.4–0.6 s. Use one style per film, with the voice or caption bridging. Nothing under 0.35 s, and no flashes or light leaks (ads 1, 2, 3, 4, 5; user COM510).
2. **Time cards**: on live picture by default, 2–3 s, or as about 1 s chapter cards on black inside a dip (ads 1 and 2).
3. **Opening**: motion in frame 1. First line by 2 s by default; a picture-led wound may run up to 5 s; the flash-forward open is an option (ads 1, 2, 4, 7). No headline, unchanged.
4. **Voice**: no outside narrator. The lead's own past-tense VO is allowed for back-story, research, the time-skip, an inner confession or the recap, but the wound, the mentor and the reaction stay dialogue (ads 1, 2, 3, 5, 7). The format test is unchanged (ad 6 fails it).
5. **Product timing**: the product is first seen at 30–65 %, as an object; the brand name is said later, when someone asks or at the close (all seven).
6. **Mentor beat**: one reason, a teardown of the failed fixes by name, and the objections asked and answered. The mentor may be a friend or an outsider with lived authority (all six).
7. **Close**: three options (to camera in the world, the lead's VO recap ending on one to-camera line, or the offer said inside a scene), plus an optional 4–5 s end card. The end card's words come from StefanBrain and sit inside the safe area (ads 2, 4, 5, 7). It is an open question for the user.
8. **Pacing**: median 2–3.75 s; up to three planned holds of 8–15 s at emotional turns, preferably VO over a closed-mouth face; a new place every 20–45 s; one or two wordless music beats (ads 1, 2, 4, 7).
9. **Sound**: a continuous bed and no dead air. Music low under dialogue, down or out under the explanation and at the low point, up for the wordless beats. The house master stays at −15 LUFS; the references sit at −17.
10. **Captions**: the default changes to white sentence case, geometric sans, soft shadow, no box. Line pitch 2–3 % of frame height (about 40–55 px at 1920), centred, baseline 60–72 % from the top. Speaker-name lines are an option for ensembles (ad 4).
11. **Callback**: mirror the opening's line or device, in the payoff at 65–90 % (ads 1, 2, 4, 5, 7).
12. **Grade**: one world and one stock; the grade may follow place or story state on purpose (ads 1, 2, 4, 7).
13. **Stakes**: a deadline or a threat inside the first 20 % (ads 2, 4, 5, 7).
14. **Screen inserts** (phone, email, laptop) work as plot devices, built as clean composited UI and checked letter by letter (ads 1, 2, 4, 7).
15. **beat_map variants**: flash-forward (1, 7), outsider mentor with a debt (2, 5), slow cinematic with a VO spine (7), second arc (1, 4). **examples.md**: all seven added.

## 8. Open questions for the user (answered, see §10)

1. The skill now allows a short dip to black or dissolve (0.4–0.6 s) at time jumps, as five of these six do. Do you want them, or hard cuts only?
2. Four of the six close on a text end card (offer, guarantee, "Order now"). May our drama ads end on one, or should the offer stay spoken only?
3. Five of six use the lead's own voice-over for back-story or the recap. Is that fine for ours, or should every word stay on-camera dialogue?
4. Speaker-name captions ("SOPHIE: …", ad 4): want them on ensemble scenes?
5. Should ad 6 (Smooche) also go into the cartoon-ads examples? It is a 5-minute narrated 3D drama story.

## 9. What could not be watched or measured

- **Nobody listened to the audio.** Music genre, stings, swells and whether one voice actor reads several parts (ad 6, ad 7's end card) are inferred from levels and timing only.
- **The scene detector misses or invents cuts.** It missed every dip to black in ad 2 and the dissolves in ad 4, and counted camera moves as cuts in ads 1, 3 and 7. The shot counts above are corrected by eye from frame strips, so they are ±3 %.
- The Atria copy and stats were not re-pulled (the dispatcher holds them).

## 10. The user's answers (2026-12-19), now in the skill

1. Transitions: "This should be the same as the reference videos you watched." Joins at changes of place or time follow the references: one 0.4–0.6 s dip-to-black or dissolve style, and a hard cut only for continuous action. Flashes and light leaks stay out under the COM510 rule.
2. "No endcards. Make character say it at the end while holding product but keep it subtle, not like an ad." There is no end card. A character says the offer while holding the shoe in the last scene.
3. The lead's own voice-over: "Yes".
4. "No speaker name".
5. Smooche: "No, this is also a drama style ad but made with cartoon style." It stays in drama-ads (story, beats and edit), with the render taken from cartoon-ads. This overrides the verdict in §2.

Feedback file: `.claude/skills/drama-ads/feedback/2026-12-19_study_user-answers.md`.
