# COM494 H3 (the original): breakdown for COM581

Source: our own master `COM494_H3_final.mp4` (Drive, folder of the COM494 card, id `1sxmbmxB3cZu1LoUdwmmcRk-FQgcuoNLA`), 1080x1920, 30 fps, 194.9 s. The card's reference (Atria CDN copy of Meta ad 120251182981740335) is the same cut at 720x1280; the 1080 master is used so the Spanish version is not an upscale. Watched whole at 1 fps (`build/sheets/ref_01-04.jpg`), the hook and every graphic at full size (`build/fr/`), word-timed transcript `reference/ref_words.json` (Whisper medium), cut list `reference/cutlist.md`, every caption with frames and box `reference/states.json` + `reference/boxes.json`.

## Quality bar (what the Spanish cut must keep)
- A finished long-form doctor teardown: one clear picture per clause, hard cuts, a caption for every phrase, a quiet bed. Dr. Brown is an AI avatar with clean lip-sync; nothing on screen wobbles.
- Three things this original does that ours must also do: (1) every cut lands on the word that names the picture (shoe name on the shoe, "hotel lobby" on the lobby); (2) captions sit in one place (73 % down) and move to the upper third only where the subject sits low; (3) the doctor returns at the reveal and at the offer, holding the pair.

## Shots
104 shots, median 1.70 s, hard cuts only (`reference/cutlist.md`). Structure:
- 0.00-4.53 hook: low-angle walk behind white running shoes on a park street (red bows), Dr. Brown keyed bottom-left for 0.00-2.70 (x 0-450, head top at y 1270), then the same walk without him (cut at 2.70).
- 4.53-11.27 setup: jogger, man checking his watch in a queue, feet in a rope queue, older woman rubbing her foot on a bench.
- 11.27-13.77 Dr. Brown full screen in his clinic (lower third), 13.77-16.27 shoe closet.
- 16.27-37.8 Nike Air Max (close-ups, cut-open shoe, gym, walk on park concrete, toe-box x-ray, joggers, crowd, tester tying her shoe, night walk).
- 37.8-57.2 On Cloud (unboxing, in hand, hotel lobby, on feet, red toe animation, park shop street, swollen feet, queue, two women on sofas, fireworks).
- 57.2-84.5 Hoka (box, unboxing, on feet, heel close-up, bridge runner, cobblestones, side-roll arrows, tester limping, white Hoka in hand, steps, crowd from behind, woman on bench holding her knees).
- 84.5-105.0 Brooks Ghost (on feet, sole, lacing, steps, crowd, queue feet, 85-min standby sign, standstill queue, foam, arch rub).
- 105.0-124.0 Skechers (pair in hand, on foot with the logo blurred, memory foam press, insole bend, green arrows, crowd, sock on rubber, insole, plantar anatomy).
- 124.0-129.9 Dr. Brown full screen holding the Comfortwear pair (reveal).
- 129.9-151.6 Comfortwear features (walk, nurse, traveller, mirror, sole layers, sole animation, toe box, toe spread red to green, arch, walk, night park).
- 151.6-168.6 result (steps, tree street, tester on bench, selfies, walk, castle, ride, family at night, fireworks).
- 168.6-189.9 offer: Dr. Brown (1.9 s), pair on a bed, blurred product shot with the offer sticker, Dr. Brown (2.1 s), HSA/FSA phone shot, woman on a bed, rides, closet pairs, grey pair in hand, walk on brick path.
- 189.9-194.9 end card (static).

## Voice
Male (ElevenLabs "Eric" on the COM494 build), middle-aged doctor, calm and direct. Median pitch 168.6 Hz, 10th percentile 119 Hz, spectral centroid 1,364 Hz (Demucs vocals stem 4-64 s). 521 words in 189 s of speech span: about 165 wpm overall, 170-180 in the teardown lists.

## On-screen text (all positions at 1080x1920)
| Element | Time | Words | Look |
|---|---|---|---|
| Captions (130 states) | 4.53-189.9, every phrase | the VO, 2-5 words a caption, no end punctuation | Montserrat Bold 76 px, black on a white rounded box (radius 20) that hugs each line with 24/12 px padding, 1-2 centred lines, centre y 1400 (73 %); moved up (y 300-640) on 11 shots whose subject sits low; on spans reused from COM320 the box is a wider white box that covers COM320's caption. Pop on and off. |
| Hook super a | 0.00-1.37 | "Biggest holiday / Disney mistake" | same caption style, 2 lines, centre y 444, x 205-875 |
| Hook super b | 1.37-2.70 | "Running shoes / fail in 2-hour lines" | same, x 164-925 |
| Hook super c | 2.70-4.53 | "We tested what / actually survives" | same, centre y 1402 |
| Lower third | 11.27-13.77 (whole doctor shot) | "Dr. Brown, DPM" / "PODIATRIST PHYSICIAN" | name: Montserrat ExtraBold 96 px white with a 4 px grey edge at x 30, y 1046; bar: blue (22,105,185) x 28-700, y 1160-1234, white ExtraBold 50 px |
| Offer sticker | 171.8-174.0 | "UP TO" / "60% OFF" / ribbon "FREE SHIPPING" | Montserrat Black 110 and 186 px, black with a 14 px white outline, centred at y 580-900 over a heavily blurred product shot; red ribbon rotated 38 degrees top right |
| End card | 189.9-194.9 | "Comfortwear" / "CHRISTMAS SALE" / "NOW LIVE SITEWIDE" / bar "UP TO 60% OFF SITEWIDE" / badges "30-DAY MONEY-BACK GUARANTEE", "FREE SHIPPING", "HSA / FSA ELIGIBLE" | cream card, red and green bands top and bottom, soft snow dots, Bebas Neue headline (190 and 104 px), red rounded bar, product photo (black and purple pair), three round badges (gold, red, green) |

Footage text that stays (it is picture, not caption): shoe logos (Nike, On, Hoka, Brooks; Skechers already blurred in the master, 108 s), "STANDBY 85 MIN" sign, box prints, the HSA card.

## Music
One quiet bed under the whole ad (Demucs `no_vocals` stem), no stingers; voice about 15 dB above it. Master at -15 LUFS.

## Speakers on camera
Dr. Brown only: hook PIP 0.00-2.70; full screen 11.27-13.77, 124.0-129.9, 168.6-170.5, 174.0-176.1. Nobody else speaks (testers are b-roll).

## Christmas content the brief wants gone
Words: "this Christmas", "holiday crowds" (x2), "holiday park days", "Holiday Disney", "for their Christmas Sale", "before the sale ends"; super a "holiday"; the end card (Christmas Sale, snow, red and green). Footage with Christmas dressing (bows, garlands, trees, Santa hats) is b-roll and stays: the brief says "Use the B-roll from the original video".
