# Cartoon ads: study of six reference ads beside our own (2026-12-08)

The user sent six Atria links: "Can you study these animation/cartoon/pixar style ads. I need you to improve your skills so you can make ads like using with our Kie.Ai account and editing skills. I want you to realize your past mistakes and how we can avoid it. THe end goal needs to be for us to create this type of quality for the ads". On cost: "Yes, no worries on the costs."

What is in this folder:
- `sources.md`: the six ads (ids, advertisers, run dates, rank signals, video URLs, transcripts).
- `shots/<name>.md`: one frame-level read per reference ad (hook at 4 fps, a row per shot, structure, sets and characters, how finished the animation is, text system, product, transitions, ten things it does that AI cartoons usually fail at). `shots/ours.md`: the same read of our eight delivered cartoon masters.
- `sheet.py`, `cuts.py`, `motion.py`, `audio.py`: the tools. Sheets and video are media and are not committed (`.gitignore`); re-make them from the URLs in `sources.md`.
- Numbers marked [M] are measured by script or counted by eye on 2 to 5 fps sheets; [R] are read from the sheets. Nobody here can hear: anything about sound is a measurement (word timing, tempo estimate), not a listening judgement.

## 1. The six ads

| # | Name here | Advertiser, product | Look | Length | Real shots [M] | Median shot | Running | Rank in advertiser's pool |
|---|---|---|---|---|---|---|---|---|
| 1 | garlic | Heart Wellness Report, Resilia aged garlic | 2D storybook pencil-and-wash | 198.8 s | 135 | 1.44 s | 21 days, active | best 1 of 77 |
| 2 | knee | "Margaret Davis", knee vitamin VSL teaser | 1930s black-and-white rubber-hose | 261.4 s | about 124 (detector 154) | about 1.9 s | 15 days | best 5 of 1,995 |
| 3 | gleefull | GleeFull, menopause supplement | Pixar-type 3D, golden hour | 249.6 s | 63 (detector 152) | 3.2 s | 15 days, active | best 1 of 129 |
| 4 | peanut | Pick Peanut, BetterBlend dog probiotic | needle-felt miniatures, macro lens | 175.1 s | 113 (detector 131) | about 1.3 s | 27 days, active | best 2 of 167; reach 1.52 M |
| 5 | orthofit | OrthoFit, men's wide-toe-box shoes | semi-realistic 3D | 138.2 s | 39 (detector 46) | about 3.1 s | 17 days, active | 128 of 9,984 |
| 6 | therapet | Pet Parent Insider, TheraPet diffuser | Pixar-type 3D | 206.1 s | 77 (detector 81) | 2.60 s | 26 days, active | best 1 of 76, rising |

Atria gives no spend for any of the six. Four of them are the number 1 or 2 ad in their advertiser's pool; OrthoFit (our own category) is the weakest by rank.

The cut detector over-counts on these ads (camera flashes, fast camera moves, objects flying in): the handover's shot counts for gleefull (107) and knee (154) were too high. The counts above were checked by eye.

## 2. What each ad is, in a paragraph

**1. garlic.** A six-step "explained like you're five" history and mechanism story. **Nothing in it is animated**: all 135 shots are single illustrated stills with an automatic 4 to 6 % zoom or slide [M, first against last frame of every shot]. The feeling of movement comes from a new, literal picture for every phrase (median 1.44 s, nothing over 2.6 s), action lines drawn into the stills, and actions split over two or three stills at their peak pose (balloon sagging 80.6, bursting 82.6, rag on the quilt 84.1). One metaphor (arteries are plumbing) is one cutaway pipe drawn 19 times; a ball-headed guide character cannot drift. Six hand-lettered chapter cards. The pack arrives at 77 % and its lettering is identical in all nine pack shots.

**2. knee.** A VSL teaser with no product on screen. One heroine (a granny) and one villain (black blob "zombie cells") in a period style held on every shot for 261 s. The mechanism lives in ONE set, a tailor's workshop inside the knee with a striped pillow for cartilage, visited 8 times; the state of the pillow tells the story (whole 79.5, cracked 100.0, crumbled 101.7, replaced 179.3). Every action completes inside its shot. Label words are lettered on the metaphor objects ("INFLAMMATION" on the iceberg tip, "ROOT CAUSE" under water).

**3. gleefull.** The most finished of the six. 63 shots, including four back-to-back takes of 9.8, 16.3, 12.7 and 17.2 s (54.9 to 111.0). Mouths move only when the line belongs to the person on screen (the boss's quoted speech 57.8 to 81.1; the narrator to camera for the offer 216.4 to 222.8 and the guarantee 233.4 to 236.3) and stay shut under narration. The mechanism is one glass hourglass vessel in a lavender studio, 51 s over three visits, where every beat is a change of state (rose shrinks, fill rises, padlock snaps on, diet, sneaker and dumbbell bounce off it, padlock breaks). The bottle is planted unbranded five times before the label is readable at 76 %.

**4. peanut.** A sung rhyming story. One caption is one sung phrase is one or two shots; list lyrics get one shot per item at 0.56 to 0.7 s. Everything on screen is made of the same material (felt bile, felt foam, a felt receipt that runs off the counter). Each result shot mirrors an earlier symptom shot in the same framing (bile puddle 13.7 against cobwebbed mop 126.7). The dog's condition is a colour state that flips once (magenta patches until 126.7, clean from 128.3). A real hand lifts the felt bottle out of the set and a whip pan lands on the real bottle in a real vet's hand (144.9 to 147.4), then three customer clips under 1.1 s each.

**5. orthofit.** Our category. The shoe is on the neighbour's feet from 3.3 s and is somewhere in frame for about 55 % of the ad, yet it is the sole subject for only 9.7 s: one ground-level insert the camera flies into without a cut (37.9 to 40.5) and the mechanism (98.4 to 105.5). The mechanism is an x-ray overlay on the worn shoes in the narrator's own living room: ground level with a bunion glow that fades, then a top view of both shoes with arrows growing outward from the toes. No separate mechanism world, no pack shot, no end card. The guarantee is an action (box handed back, banknotes handed over, 131.0 to 133.6). Shoe detail holds in the four large views and drifts in the wide walking shots; the narrator's face and both men's wardrobes drift between scenes. It is the least consistent of the six and also the lowest ranked.

**6. therapet.** 77 shots of almost constant length (59 of 77 are 2.4 to 3.0 s): one finished action per caption phrase. The hook is four shots lifted from later in the story (fur in the hall, cat behind the washer, the vet's ultimatum, the shelter manager laughing), and the story then arrives at each in order. One flat holds 46 shots (58 %) with fixed markers; time and mood change by light and by planned outfit changes. The product is on the shelter wall at 11.0 s (5 %), is pointed at, handed over, unboxed and plugged in by the characters, then stays fixed at the frame edge for the last 70 s. Place changes are joined by an object or a screen position (box to box 131.2; the heroine held frame right across vet to shelter 8.2; phone to phone four times 164.7 to 178.6). All 76 joins are hard cuts.

## 3. What the six share

1. **Every phrase has its own literal picture.** Not one of the six uses a filler shot. "6 a.m. sharp" is a watch at 6:00 (gleefull 42.5); "two bowls, three feet apart" is a top view of two bowls (therapet 148.8); "different brand" is two boxes being swapped (garlic 104.9); "100% of your money back" is banknotes handed over (orthofit 131.0). List lines get one picture per item (peanut 49.3 to 53.8; garlic 102.1 to 107.8).
2. **One world, one look, held to the last frame.** Each ad has one render style and never leaves it, including inserts, mechanism and offer (knee: grain and halftone on every shot for 261 s; peanut: even the laptop screen is felt). Where a second visual level exists it is a rule, not a slip (garlic: full-colour sets for story, one object on pale paper for explanation).
3. **The same people, drawn to be hard to get wrong.** Leads keep face, hair and a signature outfit (gleefull's boss: bob, pearl studs, white dress, gold buckle, watch at 0, 62, 111, 186, 244 s; therapet's heroine in the gray sweatshirt in 30-plus shots). Outfit changes are planned and tell time. Designs are simple where consistency matters most (garlic's ball-headed guide, knee's blob villain).
4. **Few sets, used many times.** therapet: one flat, 46 shots. gleefull: one office, 5 visits; one studio, 3 visits. knee: one workshop, 8 visits. Fixed markers make a set recognisable (the washer at the end of the hall).
5. **The mechanism is ONE object or ONE place that changes state**, never a new diagram per phrase: garlic's pipe (19 times), knee's pillow (8 visits), gleefull's vessel (51 s), peanut's window in the dog's side, orthofit's bones inside the worn shoe, therapet's two cats in their own hallway with a colour glow.
6. **An action starts and finishes inside its shot.** Capsules land in a palm, a box changes hands, a key ring is hung and swings, a cat walks out and the other turns its head. Nothing loops and nothing is cut off mid-move.
7. **Captions are small, sentence case, one style, same place.** Letter height about 2 to 2.3 % of frame height; one line of 2 to 6 words (two lines at most); centre at 60 to 75 % of frame height; whole phrase replaces whole phrase; no highlight colours, no emoji, no word-by-word build. No hook headline in five of six (knee has one for 7 s). No top labels. [Three of the six box their captions (orthofit dark box, therapet and peanut white box or none); our user has ruled boxes out, so we take the size and placement, not the box.]
8. **Hard cuts.** 134 of 134 (garlic), 76 of 76 (therapet), 117 of about 121 (knee), 107 of 112 (peanut), 57 of 62 (gleefull), 36 of 38 (orthofit). The exceptions are all at a change of world or time: a blur smear into the mechanism studio (gleefull 81.0), a 0.3 s dissolve to Japan (115.5), white flashes around a flashback (orthofit 60.6, 92.2), wipes on a coat passing the lens and whip pans (peanut 46.4, 65.4, 68.0, 147.1).
9. **A change of place is carried by something.** An object (box to box, phone to phone, bottle to bottle), a screen position held, the word naming the place said on the outgoing picture (gleefull "Japan"), a prop planted earlier (the knee workshop's pillow appears in the hook), or the camera staying on the same shoes while only its height changes (orthofit 98.4, 102.4).
10. **The product lives in the story world.** It is in a character's hand, on her wall, on a neighbour's feet. Five of six have no floating pack shot on a plain background and no end card; the sixth (peanut) ends on lettering mown into a lawn. The pack is planted early and unbranded, named late (therapet seen 5 %, named 62 %; gleefull seen 18 %, legible 76 %; orthofit on feet 2 %, named 58 %).
11. **Readable, correct lettering inside the picture is used as evidence**: "$680.00" bill, "TIGER AM / JINX PM" note, "UROLOGY CONFERENCE 1983", "WEEK 2", shop sign, box logo.
12. **Results answer the problem shots.** Peanut and therapet replay the hook's set-ups with one thing changed (she checks the same washing machine at 154.0; the same ear is groomed in close-up at 162.2).

## 4. Where they differ

| | garlic | knee | gleefull | peanut | orthofit | therapet |
|---|---|---|---|---|---|---|
| Animated shots | 0 % (stills with a 4 to 6 % move) | 100 %, about 1 in 5 with a camera move | 100 %, most with a slow camera move | 100 %, about 30 with a larger camera move | 100 % | 100 %, camera locked off |
| Pace | 1.44 s | about 1.9 s | 3.2 s, four takes over 9 s | about 1.3 s | about 3.1 s | 2.6 s, very even |
| Voice | narrator | narrator | narrator, plus lip movement on quoted speech and to camera | sung | narrator, mouths move on reported speech | narrator, mouths move on quoted lines |
| Mechanism | one pipe, pale lab | one workshop set | one vessel, lavender studio | inside the dog | overlay on the worn shoe | the same cats, colour glow |
| Product first seen / named | 77 % / 77 % | never | 18 % / 82 % | 62 % / 63 % | 2 % / 58 % | 5 % / 62 % |
| Product is the subject | about 9 pack shots | about 6 s | about 19 s (8 %) | about 10 s (6 %) | 9.7 s alone, about 39 s with tablet, shop, box (28 %) | about 26 s (13 %) |
| Offer and guarantee | calendar "30" | "tap below" | spoken to camera; one purple lettering line | laptop grid, mown lawn | shop, courier with banknotes | cats sniffing boxes; box held to lens |
| End card | none | none | none (bottle still life) | lettering mown into a lawn | none | none |

Two things follow. First, quality in these ads is not one technique: garlic reaches rank 1 with no animation at all, and gleefull with 16 s acted takes. What every one of them has is items 1 to 6 of section 3. Second, the fully animated ones split into two ways of making a shot: **one short finished action per phrase** (therapet, peanut, knee: 1.3 to 2.6 s) and **long acted takes with blocking and speech** (gleefull, orthofit: 3 s and up, takes of 8 to 17 s). The first is what an 8 s image-to-video clip gives reliably; the second needs a model that holds two characters and props through a long move.

## 5. Stopped here (user, 2026-12-08: "Ok, i think you can stop now")

The study was stopped at the user's request after the six reference ads were read. Status of each part of the brief:

| Part | Status |
|---|---|
| Six reference ads fetched and read frame by frame | Done: sections 1 to 4 above and `shots/<name>.md` |
| Sound (voice timing, tempo) | Not done. `audio.py` was written but its run was stopped; nothing here is a listening judgement |
| Our own masters beside the references | Started, not finished. H1 masters of COM469, 471, 472, 473, 473V2, 478, 480 v2 and 485 v2 were pulled from Drive and sheeted; the frame read (`shots/ours.md`) was stopped before it wrote anything. Two things seen on the sheets so far: COM485 v2 still has white boxes behind its captions (ruled out by the user on 2026-12-03) and changes render style between scenes (Pixar-type warehouse, near-photoreal factory and money shots at 34 to 36 s and 48 to 50 s, a pink inside-the-shoe world at 62 to 70 s); COM480 v2 holds its kitchen set and both characters, but most of its shots are wide two-shots with small figures where the references use close framing and acting |
| Gap table | Not written |
| Kie model list, prices and tests | Not done. `api.kie.ai`, `kie.ai` and `docs.kie.ai` could not be reached from this session for the whole run (the proxy answered 502 on every attempt, and a second fetch route failed on name lookup), so there is no balance reading, no current price list and no test. No Kie credits were spent |
| cartoon-ads skill update (winners, recipes, production, checks, gates, changelog, feedback file) | Not done. Nothing in `.claude/skills/cartoon-ads/` was changed by this study |

Tool caveat: `motion.py` (still / moved-still / animated per shot) is NOT calibrated. It scored the garlic ad as 134 animated shots although every shot is a still with a camera move (confirmed by eye and by the garlic read). Do not use its numbers until it is fixed.

Atria: no calls were made by this session (the 12 calls in `sources.md` were the earlier session's).
