# garlic (Resilia aged garlic, Heart Wellness Report, Atria m1510170404256702): frame-level read

Read from: all 7 `garlic_1fps_*` sheets, `garlic_hook_01`, plus my own sheets `sheets/garlic_x_pairs_01..12.jpg` (first / middle / last frame of every detected shot), `garlic_x_diff_01..03.jpg` (first and last frame of a shot aligned and subtracted, 24 shots), `garlic_x_full4.jpg`, `garlic_x_end_61.jpg`. Motion figures come from feature-matching the first and last frame of every shot (all 135) and from a block-level search for local change after alignment (all 135). No audio heard. Note: `sheet.py` stamps are wrong when fps is not 1 (the 4 fps hook sheet shows real time divided by 4); times below are real seconds.

## 1. Summary

- 198.8 s, 720x1280, 24 fps. "Explained like you're five" history-and-mechanism ad for an aged-garlic softgel aimed at men with ED, told in six numbered steps.
- Look: warm 2D storybook pencil-and-wash on cream paper, visible hatching, thin dark outlines; a blank-faced white round-headed stick-figure guide in a rust top.
- 135 shots, all confirmed by eye against the detector list (134 hard cuts, no misses or false cuts found). Median 1.44 s, mean 1.47 s, shortest 0.57 s, longest 2.53 s.
- Every one of the 135 shots is a single still picture with an automatic slow camera move (zoom or slide). Nothing inside any frame moves: no character animation, no lip movement, no animated effects. Motion is drawn into the still as action lines.
- Voice: narrator only as far as picture and transcript show (second person, no mouth ever moves, no speech bubbles).
- Captions: small white lowercase phrase captions at about 72 % height for the whole ad. Six hand-lettered chapter cards. No end card.
- Product pack first appears at 152.2 s (77 %).

## 2. Hook, 0 to 10 s, frame level

Frame 1 (0.00): the first picture is already complete and the first caption is already on screen ("your penis"). No fade-in, no logo, no title, no headline box. Words land at frame 1.

| time (s) | picture | caption on screen (verbatim, lowercase as shown) | move |
|---|---|---|---|
| 0.00-1.40 | Everyman in rust plaid pyjamas standing by his bed at night, hands spread, looking down at a brass service bell at his crotch, glow and ring marks round the bell. Medium shot, figure centred, head at 20 % height, bell at 70 %. | "your penis" (0.0-0.5), "knows you're going" (0.5-1.25), "to have a heart" (from 1.25, carries over the cut) | still; slow zoom out 6 % |
| cut 1.40 | Doctor in a swivel chair behind a newspaper, three calendar pages falling down the right side, a small cracked heart with legs walking in at bottom right. | "to have a heart" (to ~1.75), "attack three years" (1.75-2.5), "before your" (2.5, carries over the cut) | still; slide right |
| cut 2.77 | Same doctor, closer and from the other side, feet on the desk, whistling notes, mug and keyboard. | "before your", "doctor does" (3.0-3.9) | still; slow zoom in 5 % |
| cut 3.90 | Guide sitting cross-legged on blank cream paper drawing a pipe with a crayon, toy blocks beside it. Background drops to empty paper with a soft glow behind the head. | "explained like" (4.0-4.5), "you're five" (4.5-5.4) | still; slide left |
| cut 5.50 | Chapter card: "STEP ONE." / "1983." in black brush capitals, small outline of Nevada under it. | "step one" (5.5-6.2), "1983" (6.25-7.0), then no caption 7.0-7.8 | still; slow zoom out 6 % |
| cut 7.80 | Las Vegas at sunset, marquee reading "UROLOGY CONFERENCE 1983", neon star, playing cards and dice, crowd from behind, three white coats in front. | "Las Vegas" (7.8-8.8) | still; slide right |
| cut 9.07 (runs to 11.13) | Brindley facing camera, hand on glasses, clipboard, shelves of coloured bottles. | "a scientist named" (9.0-9.9), "Giles Brindley walks" (from ~10.0) | still; slow zoom in 6 % |

Six cuts in the first 10 s (1.40, 2.77, 3.90, 5.50, 7.80, 9.07), seven pictures. The opening sentence (3.9 s) gets three pictures: the claim's subject (bell), the consequence (cracked heart, calendar pages for "three years"), the doctor not noticing (feet up, whistling). The only pause in captions in the whole hook is 7.0-7.8 on the chapter card.

## 3. Shot list

Sizes: W = whole set or full figure, M = knees or waist up / object with a figure, MCU = chest up, CU = face or single object, INS = insert without a face. "What moves" is the same in every row by measurement: nothing inside the frame; the camera move is listed. Moves run in a fixed repeating cycle of four (zoom out, slide right, zoom in, slide left), which only breaks once (#23 and #24 both zoom in).

| # | start-end (len) s | words over it | what is on screen | size | what moves | join to next |
|---|---|---|---|---|---|---|
| 1 | 0.00-1.40 (1.40) | Your penis knows you're going to have a heart | Everyman (grey hair and beard, rust plaid pyjamas) stands by his bed at night, hands spread, looking down at a brass service bell at his crotch; glow and ring marks drawn round the bell | M | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 2 | 1.40-2.77 (1.37) | …heart attack three years before your | Doctor in swivel chair behind a newspaper; three calendar pages falling; small cracked-heart character with legs walking in at right, shake marks | W | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 3 | 2.77-3.90 (1.13) | before your doctor does | Same doctor closer, feet on desk, newspaper, whistle notes, mug, keyboard | M | nothing in frame; camera: slow zoom in (5%) | hard cut |
| 4 | 3.90-5.50 (1.60) | Explained like you're five | Guide (blank white round head, rust top) sits cross-legged on cream paper drawing a pipe with a crayon; toy blocks | W | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 5 | 5.50-7.80 (2.30) | Step one. 1983. (no caption 7.0-7.8) | CHAPTER CARD "STEP ONE. 1983." + small Nevada outline | card | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 6 | 7.80-9.07 (1.27) | Las Vegas | Marquee "UROLOGY CONFERENCE 1983", neon star, cards and dice, sunset; crowd seen from behind walking in, three white coats in front | W | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 7 | 9.07-11.13 (2.06) | A scientist named Giles Brindley walks | Brindley (bald, grey side tufts, round glasses, white coat, grey waistcoat, clipboard) facing us, adjusting glasses, bottle shelves | W (full figure, fills frame) | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 8 | 11.13-11.93 (0.80) | Giles Brindley walks on stage | Brindley small, mid-stride toward podium; bar-chart slide; audience heads in foreground | W | nothing in frame; camera: slow slide left (picture drifts right 3% of width) | hard cut |
| 9 | 11.93-13.60 (1.67) | on stage at a urology conference | Brindley at podium, slide now shows a pipe with a valve; audience backs | W | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 10 | 13.60-14.93 (1.33) | Up in his hotel room | Brindley in rust robe at a vanity, holds a syringe up, Vegas neon in window | MCU | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 11 | 14.93-16.33 (1.40) | he just injected a drug straight | His face in the bulb mirror, teeth clenched, stars round head; back of his head in foreground | CU | nothing in frame; camera: slow zoom in (5%) | hard cut |
| 12 | 16.33-17.97 (1.64) | a drug straight into his penis | Closed hotel door from the corridor, "DO NOT DISTURB" hanger swinging, "YOW!" burst above | INS | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 13 | 17.97-19.80 (1.83) | Then he drops his trousers | Stage level: stick legs, coat hem, trousers round ankles, brown shoes; podium and slide behind | INS (legs only) | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 14 | 19.80-21.10 (1.30) | He's hard | Front row of four doctors gasping, "!!" marks, a dropped sheet; rows behind | M | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 15 | 21.10-22.43 (1.33) | In front | From the back of the hall over dozens of heads to a tiny lit stage | W | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 16 | 22.43-23.83 (1.40) | of a room full of doctors | Front row of four, now scowling and writing (not the same four faces as #14) | M | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 17 | 23.83-25.07 (1.24) | Nothing in that room | Brindley at podium (left of slide), bar chart; foreground audience: one yawns, one asleep | W | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 18 | 25.07-26.27 (1.20) | was turning him on | Brindley at podium (now right of slide) pointing a stick at the bar chart | W | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 19 | 26.27-27.93 (1.66) | The drug opened the pipes | Cutaway brass pipe with red handwheel (spin marks), yellow and white lumps inside, red liquid bursting out the end | CU (object) | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 20 | 27.93-29.23 (1.30) | on its own | Guide cheering beside the pipe end pouring a red puddle; a wrench with a cobweb lies unused | W | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 21 | 29.23-30.30 (1.07) | So the whole industry learns | Crowd of doctors and the guide in white coats writing on pads, a lit bulb over every head | M | nothing in frame; camera: slow zoom out (5%) | hard cut |
| 22 | 30.30-31.67 (1.37) | industry learns one thing | Boardroom table seen from its end, nine guide figures in grey suits, the one at the head raises a finger | W | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 23 | 31.67-32.97 (1.30) | It's the plumbing | Guide in white coat points at a blackboard: chalk pipe and valve, tick, wrench crossed with stethoscope | W | nothing in frame; camera: slow zoom in (5%) | hard cut |
| 24 | 32.97-35.50 (2.53) | Step two. 1992. | CHAPTER CARD "STEP TWO. 1992." + Wales outline | card | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 25 | 35.50-36.57 (1.07) | Wales | Rainy village lane, guide from behind under umbrella, stone cottages, sheep hills, red phone box, clinic with cross | W | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 26 | 36.57-38.30 (1.73) | Pfizer's testing a heart pill | Two white coats hand cups to three seated men (centre one in flat cap and red rugby shirt); heart poster, rain at window | W | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 27 | 38.30-39.93 (1.63) | It's supposed to open up the arteries | Heart character with arms and legs, vessels sticking out with yellow arrows pointing outward | M | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 28 | 39.93-40.93 (1.00) | the arteries around the heart | Bearded doctor holds stethoscope to the heart character sitting on an exam couch | M | nothing in frame; camera: slow zoom in (5%) | hard cut |
| 29 | 40.93-42.77 (1.84) | For the heart, it flops | Bald scientist face-palms in front of a whiteboard: falling red line, sad heart with thumbs down | W | nothing in frame; camera: slow slide left (picture drifts right 5% of width) | hard cut |
| 30 | 42.77-44.33 (1.56) | But when the trial ends | Woman in coat holds out an empty tray to the three men standing | W | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 31 | 44.33-46.40 (2.07) | the men won't hand the pills back | Flat-cap man runs down the rainy street hugging a pill bottle, grinning; scientist with clipboard chases | W | nothing in frame; camera: slow slide right (picture drifts left 5% of width) | hard cut |
| 32 | 46.40-47.43 (1.03) | because it opened a different set | Two scientists look at each other, lit bulb between them | M | nothing in frame; camera: slow zoom in (5%) | hard cut |
| 33 | 47.43-49.00 (1.57) | a different set of pipes | Pipe tree with a heart on top, one branch red with an arrow pointing down; guide in coat points at it | W | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 34 | 49.00-50.00 (1.00) | 1998 | "1998" banner, confetti, blue diamond pill on a pedestal, cheering guide figures | W | nothing in frame; camera: slow zoom out (5%) | hard cut |
| 35 | 50.00-51.33 (1.33) | the little blue pill | Pharmacist hands a paper bag (blue pill glowing on top) over the counter to a guide figure in a grey suit | M | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 36 | 51.33-52.77 (1.44) | then a dozen copies | Guide holds a box in front of shelves of boxes in six colours | M | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 37 | 52.77-54.77 (2.00) | faster, longer lasting | Blue capsule character sprinting with a stopwatch, red capsule behind carrying an alarm clock, speed lines and dust puffs | W | nothing in frame; camera: slow slide left (picture drifts right 5% of width) | hard cut |
| 38 | 54.77-56.77 (2.00) | and every one of them does the same thing | Five identical capsule characters in different colours marching in a line | W | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 39 | 56.77-58.33 (1.56) | It forces blood through the pipes | Guide pushes a hand pump on a cutaway pipe, small hourglass on top | W | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 40 | 58.33-59.40 (1.07) | through the pipes for a few hours | Large hourglass, tap dripping red behind it | CU (object) | nothing in frame; camera: slow zoom in (5%) | hard cut |
| 41 | 59.40-60.67 (1.27) | It doesn't clean them | Guide in coat, hand on chin, over a cutaway pipe full of lumps; a mop with a cobweb leans unused | M | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 42 | 60.67-62.63 (1.96) | Nobody asked the obvious question | Line of seven white coats shrugging | W | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 43 | 62.63-64.63 (2.00) | Why were the pipes failing in the first place? | Everyman shines a torch into the open end of a clogged pipe; five red question marks | M | nothing in frame; camera: slow slide right (picture drifts left 5% of width) | hard cut |
| 44 | 64.63-65.90 (1.27) | Step three. | CHAPTER CARD "STEP THREE." + two small pipe pieces | card | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 45 | 65.90-67.33 (1.43) | The smallest pipes | Row of six pipes from tall to tiny, the thinnest circled in red; guide hand on chin | M | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 46 | 67.33-68.67 (1.34) | The arteries in your penis are tiny | Guide in coat at a flip chart: fat pipe under a heart, thin pipe under a down arrow | W | nothing in frame; camera: slow zoom out (5%) | hard cut |
| 47 | 68.67-69.60 (0.93) | penis are tiny | Guide in glasses peers at a tiny tube next to a coin and a ruler | CU | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 48 | 69.60-71.63 (2.03) | half the width of the ones around your heart | Guide measures two pipe ends with a caliper, "1/2" marked on both | MCU | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 49 | 71.63-73.23 (1.60) | So when cholesterol and calcium | Inside a pipe: yellow and white lump characters with angry faces marching in on legs | CU | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 50 | 73.23-74.73 (1.50) | start packing into your arteries | Guide in coat frowns over a cutaway pipe, lumps lining the walls | M | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 51 | 74.73-76.13 (1.40) | and they do, with age | Guide beside a birthday cake crowded with candles; a rusted pipe end lies next to it | M | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 52 | 76.13-77.93 (1.80) | those are the first ones to clog | Two cutaway pipes: the big one flowing, the small one below packed and glowing red; guide thinking | M | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 53 | 77.93-79.33 (1.40) | The blood gets in | Red flow pouring into a cutaway pipe from the left; guide watching | M | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 54 | 79.33-80.60 (1.27) | it just can't stay | Pipe leaking red from its underside into a puddle; guide (no coat) sad | M | nothing in frame; camera: slow zoom out (5%) | hard cut |
| 55 | 80.60-82.57 (1.97) | That's why it fades halfway through | Couple in bed under a patchwork quilt; red balloon above the man sagging; he looks worried, she looks at him | W | nothing in frame; camera: slow slide right (picture drifts left 5% of width) | hard cut |
| 56 | 82.57-84.07 (1.50) | That's why switching positions kills it | Same bed; balloon bursts; man covers his face; wife's hand on his arm | W | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 57 | 84.07-84.77 (0.70) | positions kills it | Burst balloon skin on the quilt with a small puff | INS | nothing in frame; camera: slow slide left (picture drifts right 3% of width) | hard cut |
| 58 | 84.77-86.13 (1.36) | And that's why doctors call it | Red warning light flashing (ray marks) on top of a clogged pipe | CU (object) | nothing in frame; camera: slow zoom out (5%) | hard cut |
| 59 | 86.13-87.10 (0.97) | the early warning | Lighthouse beam over a night sea; guide in a small boat | W | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 60 | 87.10-88.57 (1.47) | Your penis feels the clog | Everyman in grey striped pyjamas sits on the bed edge, head down, small grey cloud at his crotch | M | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 61 | 88.57-89.30 (0.73) | about three years | Guide in coat points at a diagram: valve with warning triangle → three calendars → broken heart | W | nothing in frame; camera: slow slide left (picture drifts right 3% of width) | hard cut |
| 62 | 89.30-90.50 (1.20) | before your heart does | Cracked-heart character in an armchair with tea and a newspaper | W | nothing in frame; camera: slow zoom out (5%) | hard cut |
| 63 | 90.50-92.63 (2.13) | A 73-year-old with clean pipes | Bald white-moustached man in yellow tracksuit jogging in a park, a shining pipe piece over his head | W | nothing in frame; camera: slow slide right (picture drifts left 5% of width) | hard cut |
| 64 | 92.63-94.10 (1.47) | will outlast a 45-year-old | Jogger passes a slumped younger man on a bench (shirt, loose tie) | W | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 65 | 94.10-95.23 (1.13) | on the blue pill | The 45-year-old on the bench, sweat drop, shaking a blue pill bottle | MCU | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 66 | 95.23-96.50 (1.27) | Age isn't the problem | Guide, arms crossed, stands behind a birthday cake crossed out with a red X | W | nothing in frame; camera: slow zoom out (5%) | hard cut |
| 67 | 96.50-97.93 (1.43) | The build-up is | Magnifying glass over a cutaway pipe, the lumps circled in red | CU (object) | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 68 | 97.93-98.50 (0.57) | Step four. | CHAPTER CARD "STEP FOUR." + curved back-arrow | card | nothing in frame; camera: slow zoom in (3%) | hard cut |
| 69 | 98.50-100.80 (2.30) | The wrong fix. So when the pill | Guide in coat strains on the handwheel, pressure gauge in the red, clogged pipe bulging | M | nothing in frame; camera: slow slide left (picture drifts right 5% of width) | hard cut |
| 70 | 100.80-102.13 (1.33) | starts missing | Everyman in a bathroom, hands on hips; a blue pill-dart has missed the dartboard and stuck in the tiles | W | nothing in frame; camera: slow zoom out (5%) | hard cut |
| 71 | 102.13-103.73 (1.60) | most guys go stronger | Everyman from behind at the sink in a sweatband, flexing at the mirror, pill bottle in hand, more bottles in the cabinet | M | nothing in frame; camera: slow slide right (picture drifts left 5% of width) | hard cut |
| 72 | 103.73-104.93 (1.20) | bigger dose | Huge orange pill-bottle character beside a tiny one | W | nothing in frame; camera: slow zoom in (5%) | hard cut |
| 73 | 104.93-105.93 (1.00) | different brand | Guide swaps a yellow box for a blue box | M | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 74 | 105.93-107.77 (1.84) | a pill every single day | Guide points at a wall calendar with a blue pill in every cell | M | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 75 | 107.77-109.47 (1.70) | Your doctor calls it tolerance and books | Doctor from #2 shrugs across the desk at everyman (seen from behind) | W | nothing in frame; camera: slow slide right (picture drifts left 5% of width) | hard cut |
| 76 | 109.47-111.30 (1.83) | books the next appointment | Doctor stamps a form | MCU | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 77 | 111.30-113.00 (1.70) | But you can't push more water | Everyman in a garden holding a kinked hose, a trickle at the nozzle | W | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 78 | 113.00-114.30 (1.30) | through a clogged hose | Everyman squeezing a ballooned hose, sludge oozing from the nozzle, sweat drop | MCU | nothing in frame; camera: slow zoom out (5%) | hard cut |
| 79 | 114.30-115.80 (1.50) | You have to clear the hose | Everyman smiling, hose throws out a sludge plug and an arc of clean water | W | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 80 | 115.80-117.40 (1.60) | Step five. | CHAPTER CARD "STEP FIVE." + garlic bulb under a crescent moon | card | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 81 | 117.40-119.07 (1.67) | 20 months in the dark | Guide from behind in a dark room of steel tanks, light under a door, crate of garlic | W | nothing in frame; camera: slow slide left (picture drifts right 5% of width) | hard cut |
| 82 | 119.07-120.30 (1.23) | 1955 | Guide walks down a 1950s Japanese street: tram, lanterns, castle, passers-by | W | nothing in frame; camera: slow zoom out (5%) | hard cut |
| 83 | 120.30-121.83 (1.53) | Osaka, Japan | Guide stands on a map of Japan, red pin on Osaka | W | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 84 | 121.83-123.00 (1.17) | A scientist starts | Japanese scientist (black hair, round glasses, white coat, rust top) holds up a garlic bulb, hand on chin; tanks behind | M | nothing in frame; camera: slow zoom in (5%) | hard cut |
| 85 | 123.00-124.13 (1.13) | locking raw garlic | He lowers bulbs into an open tank; crate of garlic in foreground | W | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 86 | 124.13-125.57 (1.44) | in steel tanks | He snaps a padlock on the lid (spark marks) | MCU | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 87 | 125.57-127.60 (2.03) | No heat, no light | He reaches up to the hanging lamp; room in dark blue-grey | W | nothing in frame; camera: slow slide right (picture drifts left 5% of width) | hard cut |
| 88 | 127.60-129.57 (1.97) | for up to 20 months | Guide startled as calendar pages blow through the tank room | W | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 89 | 129.57-131.67 (2.10) | And something happens in there | Scientist lifts the lid a crack, warm glow on his face | MCU | nothing in frame; camera: slow slide left (picture drifts right 5% of width) | hard cut |
| 90 | 131.67-133.47 (1.80) | The harsh part of garlic | Angry garlic-clove character, fists clenched, green stink lines | W | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 91 | 133.47-134.93 (1.46) | the part that burns your breath | Guide breathes a green cloud at a second guide who pinches its nose; a pot plant wilts | W | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 92 | 134.93-136.97 (2.04) | slowly turns into a compound | Clove character half white, half brown, now smiling; a glowing molecule rises from it | W | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 93 | 136.97-138.83 (1.86) | called S-allyl-cysteine | Golden ball-and-stick molecule character with a face and a luggage tag "SAC" | CU | nothing in frame; camera: slow slide left (picture drifts right 5% of width) | hard cut |
| 94 | 138.83-140.27 (1.44) | S-allyl-cysteine goes | Molecule as a hero with a red cape, flexing, sparkles | W | nothing in frame; camera: slow zoom out (5%) | hard cut |
| 95 | 140.27-141.43 (1.16) | goes after exactly what's | Molecule characters fly into the end of a cutaway pipe with handwheel | M (object) | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 96 | 141.43-142.93 (1.50) | packing your pipes | Inside the pipe: molecules charge at frightened yellow and white lump characters | CU | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 97 | 142.93-144.57 (1.64) | It scrapes the calcium off | Inside the pipe: molecules with tiny scrapers chip white crust off the wall, chips flying | CU | nothing in frame; camera: slow slide left (picture drifts right 5% of width) | hard cut |
| 98 | 144.57-146.17 (1.60) | It melts the cholesterol | Guide in coat pushes a shovel through melting yellow; cleaned pink wall with sparkles behind | M | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 99 | 146.17-147.47 (1.30) | In America they sell | Guide holds a heart-labelled bottle in front of shelves of heart-labelled bottles, heart sign above | M | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 100 | 147.47-148.60 (1.13) | it as heart health | Guide jumping, arms up, beside a heart-labelled jar | W | nothing in frame; camera: slow zoom in (5%) | hard cut |
| 101 | 148.60-150.27 (1.67) | Nobody told men what it does | Everyman scratching his head, question mark, supplement shelves | M | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 102 | 150.27-152.17 (1.90) | to the smallest pipes in the body | Guide in coat smiling over a clean, sparkling red pipe | M | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 103 | 152.17-154.17 (2.00) | Step six. Resilia. | CHAPTER CARD "STEP SIX. RESILIA." + the pack and two softgels on a table line | card | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 104 | 154.17-155.00 (0.83) | Garlic aged | Pack large at left, guide behind it pointing at it, black garlic bulb and cloves in front | M | nothing in frame; camera: slow slide left (picture drifts right 3% of width) | hard cut |
| 105 | 155.00-156.57 (1.57) | the full 20 months | Osaka scientist lifts a tank lid on glowing black bulbs; calendar sheet hanging on the tank | M | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 106 | 156.57-158.17 (1.60) | Dark amber softgels | Guide in glasses, chin on hands, looks at two amber softgels on a plate | CU | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 107 | 158.17-159.23 (1.06) | completely odorless | Tilted pack pours softgels into a dish held by the guide, guide's face close | CU | nothing in frame; camera: slow zoom in (5%) | hard cut |
| 108 | 159.23-160.50 (1.27) | with CoQ10 | Heart character, thumbs up, lightning bolts, standing next to the pack | M | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 109 | 160.50-162.43 (1.93) | Not the yellow garlic oil | Guide in coat under a cone of lamp light, eyeing a yellow oil bottle | W | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 110 | 162.43-164.07 (1.64) | on Amazon that sat for a few weeks | Yellow bottle with blank label on a warehouse shelf, cobweb, cardboard box | CU (object) | nothing in frame; camera: slow slide right (picture drifts left 5% of width) | hard cut |
| 111 | 164.07-165.67 (1.60) | No S-allyl-cysteine (caption only; not in Atria transcript) | Guide in coat points at the bottle; dotted molecule outline crossed out with a red X | W | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 112 | 165.67-166.43 (0.76) | in that | Bottle tipped over, small sad grey dust-cloud character; guide droops | W | nothing in frame; camera: slow slide left (picture drifts right 3% of width) | hard cut |
| 113 | 166.43-167.50 (1.07) | Just garlic breath | Guide exhales a green garlic cloud in a living room; cat bolts off the sofa | W | nothing in frame; camera: slow zoom out (5%) | hard cut |
| 114 | 167.50-169.33 (1.83) | while your pipes stay clogged | Guide in coat, hand on chin, behind a clogged pipe with handwheel | M | nothing in frame; camera: slow slide right (picture drifts left 5% of width) | hard cut |
| 115 | 169.33-170.33 (1.00) | Two softgels | Everyman at a kitchen table holding softgels, pack on the table, steaming mug | M | nothing in frame; camera: slow zoom in (5%) | hard cut |
| 116 | 170.33-171.57 (1.24) | with your morning coffee | Guide at the same table, mug in both hands, two softgels on a saucer | MCU | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 117 | 171.57-173.27 (1.70) | Week one, more energy | Everyman strides out of the front door with a travel cup, sun rays | W | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 118 | 173.27-174.57 (1.30) | Nothing in the bedroom yet | Everyman stands by the bed and shrugs; wife sits in bed with a book; night window | W | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 119 | 174.57-175.63 (1.06) | Week two | Guide's hand flips a wall calendar to "WEEK 2", bedroom behind | INS | nothing in frame; camera: slow zoom in (5%) | hard cut |
| 120 | 175.63-176.93 (1.30) | you wake up hard | Couple asleep, man smiling, dawn in the window, alarm clock in foreground | W | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 121 | 176.93-178.13 (1.20) | before the alarm | Guide in the bed reaches across and presses the ringing alarm clock | MCU | nothing in frame; camera: slow zoom out (5%) | hard cut |
| 122 | 178.13-178.93 (0.80) | Week three | Guide's hand turns a desk calendar to "WEEK 3" with a small heart | INS | nothing in frame; camera: slow slide right (picture drifts left 3% of width) | hard cut |
| 123 | 178.93-180.43 (1.50) | you don't lose it halfway | Couple on a sofa, his arm round her, full red balloon floating above | W | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 124 | 180.43-181.90 (1.47) | not even when you switch | Same sofa, man holds the balloon string and gives a thumbs up, wife winks | W | nothing in frame; camera: slow slide left (picture drifts right 5% of width) | hard cut |
| 125 | 181.90-182.93 (1.03) | In 1983 it took | "UROLOGY CONFERENCE 1983" marquee redrawn in faded sepia, crowd from behind | W | nothing in frame; camera: slow zoom out (4%) | hard cut |
| 126 | 182.93-184.13 (1.20) | it took a needle | Brindley holding a syringe up, in the faded lab | M | nothing in frame; camera: slow slide right (picture drifts left 4% of width) | hard cut |
| 127 | 184.13-185.57 (1.44) | and a room full of doctors | Group of seven doctors in white coats, hands on cheeks, in the faded lab | M | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 128 | 185.57-187.13 (1.56) | Now it takes two softgels | Everyman holds out an open palm with two softgels, hand foreshortened toward camera | MCU | nothing in frame; camera: slow slide left (picture drifts right 4% of width) | hard cut |
| 129 | 187.13-188.27 (1.14) | next to your coffee | Pack, steaming mug and two softgels on the kitchen table, nobody in frame | INS | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 130 | 188.27-190.10 (1.83) | You get 30 days to decide | Wall calendar of green ticks with "30" in the last cell and a big tick on top; guide cheering | W | nothing in frame; camera: slow slide right (picture drifts left 5% of width) | hard cut |
| 131 | 190.10-191.93 (1.83) | or your money back | A green banknote passes from a white-coat sleeve to the guide's hand, both figures cropped | CU | nothing in frame; camera: slow zoom in (6%) | hard cut |
| 132 | 191.93-193.83 (1.90) | And because every batch takes 20 months | Guide in coat with clipboard points at a calendar hung on a tank, aisle of tanks | W | nothing in frame; camera: slow slide left (picture drifts right 5% of width) | hard cut |
| 133 | 193.83-195.80 (1.97) | when it sells out, it's gone for a while | One pack alone on an otherwise bare shelf; guide gasps, hands on face | M | nothing in frame; camera: slow zoom out (6%) | hard cut |
| 134 | 195.80-197.57 (1.77) | If the link's still below | Guide in coat, arms open, behind a row of six packs; large orange arrow pointing down under them | M | nothing in frame; camera: slow slide right (picture drifts left 5% of width) | hard cut |
| 135 | 197.57-198.78 (1.21) | there's still stock | Guide from behind reaches up to a stocked shelf of packs; green tick above | M | nothing in frame; camera: slow zoom in (5%) | end of file (no end card) |
## 4. Structure

| section | time (s) | % of length | shots | kind of pictures |
|---|---|---|---|---|
| Hook: claim + "explained like you're five" | 0.0-5.5 | 2.8 % | 4 | Symbol on a person (bell), consequence characters (cracked heart, calendars), the format promise (guide drawing a pipe on paper) |
| Step 1, 1983: the discovery story (Brindley) | 5.5-33.0 | 13.8 % | 19 (1 card) | Period story in full sets: Vegas exterior, hotel room, conference hall from five angles; ends by turning the story into the pipe metaphor (26.3-33.0) |
| Step 2, 1992 and 1998: the pill and why it is not the fix | 33.0-64.6 | 15.9 % | 20 (1 card) | Second period story (Wales clinic and street), then object characters (capsules racing) and pipe diagrams; ends on the open question (62.6, question marks) |
| Step 3: problem mechanism ("the smallest pipes") | 64.6-97.9 | 16.8 % | 24 (1 card) | Size comparisons (row of pipes, caliper, coin), inside-pipe lump characters, cutaway pipe; symptoms as a bedroom scene with a balloon (80.6-84.8); warning-light and lighthouse; old jogger vs. 45-year-old (90.5-95.2) |
| Step 4: the wrong fix (failed fixes) | 97.9-115.8 | 9.0 % | 12 (1 card) | Guide forcing a valve with a gauge in the red, everyman in bathroom, list pictures (bigger bottle, other box, pill calendar), doctor's stamp, garden-hose analogy in three pictures |
| Step 5: solution mechanism (aged garlic, S-allyl-cysteine) | 115.8-152.2 | 18.3 % | 23 (1 card) | Third period story (1955 Osaka street, map, tank room, 7 shots on that set), ingredient characters (clove, molecule hero), inside-pipe battle, then "nobody told men" in a shop |
| Step 6: product | 152.2-169.3 | 8.6 % | 12 (1 card) | Pack on card, pack with guide, softgels on plate, pack pouring, pack with heart; then the rival product (yellow oil bottle, 160.5-169.3, 6 shots) |
| Use + results by week | 169.3-181.9 | 6.3 % | 10 | Kitchen table with pack and coffee, front door, bedroom, calendar flips "WEEK 2" / "WEEK 3", sofa with full balloon |
| Callback close ("In 1983 it took...") | 181.9-188.3 | 3.2 % | 5 | Three redrawn pictures from Step 1, then palm with two softgels, then pack beside coffee |
| Guarantee | 188.3-191.9 | 1.8 % | 2 | Calendar of 30 ticks; banknote changing hands |
| Scarcity + call to action | 191.9-198.8 | 3.4 % | 4 | Tank room calendar, lone pack on a bare shelf, row of packs over a down arrow, guide taking a pack from a full shelf |

There is no separate testimonial or proof section: proof is the three dated stories (1983, 1992/1998, 1955). No price, discount or bundle is shown or spoken.

## 5. Sets and characters

Locations (shots, seconds, returns):

| set | shots | seconds | returns? |
|---|---|---|---|
| Guide's lab (bottle shelves, desk lamp); in 23 of these shots (35.9 s) the background is washed out to pale sepia so only the object and figure carry colour | 43 | 64.7 | throughout, 9.1 to 191.9 |
| Blank cream paper (no set, soft glow or small ground shadow) | 14 | 20.3 | throughout, 3.9 to 166.4 |
| Osaka tank room | 9 | 15.0 | 117.4, 121.8-131.7, 155.0, 191.9 |
| Bedroom with patchwork quilt | 9 | 11.9 | 0.0, 80.6-84.8, 87.1, 173.3-178.1 |
| Conference hall | 8 | 10.8 | one block, 11.1-26.3 (hotel room cut in the middle) |
| Chapter cards | 6 | 10.3 | 5.5, 33.0, 64.6, 97.9, 115.8, 152.2 |
| Welsh clinic | 5 | 7.2 | 36.6-47.4, alternating with street |
| Doctor's office | 4 | 6.0 | 1.4-3.9, 107.8-111.3 |
| Pharmacy / supplement shop | 4 | 5.7 | 50.0-52.8, 146.2, 148.6 |
| Shop shelf with packs | 3 | 4.9 | 193.8-198.8 |
| Inside the pipe | 3 | 4.7 | 71.6, 141.4-144.6 |
| Park | 3 | 4.7 | 90.5-95.2 |
| Hotel room | 3 | 4.4 | 13.6-18.0 |
| Living room / sofa | 3 | 4.0 | 166.4, 178.9-181.9 |
| Kitchen table | 3 | 3.4 | 169.3-171.6, 187.1 |
| Wales street | 2 | 3.1 | 35.5, 44.3 |
| Bathroom | 2 | 2.9 | 100.8-103.7 |
| Vegas exterior | 2 | 2.3 | 7.8, 181.9 (redrawn) |
| One-shot places: front door (#117), garden (#77), warehouse shelf (#110), map (#83), boardroom (#22), Osaka street (#82), heart's sitting room (#62), 1998 celebration (#34), lighthouse (#59) | 9 | 12.4 | no |

27 distinct worlds in 198.8 s; the lab plus blank paper hold 57 shots (85 s, 43 %).

Recurring characters:

- **Guide**: blank white ball head, two dot eyes with short brows, one line mouth, rust top with collar, black mitten hands, black line legs. In about 54 shots. The head, top and hands never change. Costume is used as a role marker: white lab coat when explaining (e.g. 31.7, 59.4, 98.5), no coat when reacting or playing "you" (54.8, 79.3, 147.5), round glasses when inspecting something small (68.7, 156.6), grey suit as "industry" (30.3) and as customer (50.0). It also stands in for the user in bed (176.9) and at the kitchen table (170.3).
- **Everyman** (brown skin, grey hair, grey beard): 19 shots. Face, hair and beard hold. Outfit: rust plaid pyjamas at 0.0; grey striped pyjamas at 87.1 (slip); rust sweater and grey trousers everywhere else (62.6, 100.8-103.7, 107.8, 111.3-115.8, 148.6, 169.3, 171.6, 173.3, 178.9-181.9, 185.6). Proportions shift between a short full-face body (0.0, 185.6) and thin stick legs (111.3, 171.6).
- **Wife** (grey-brown curls, yellow cardigan): 80.6, 82.6, 173.3, 175.6, 178.9, 180.4. Consistent.
- **Doctor** (bald, white side hair and moustache, round glasses, red bow tie, white coat): 1.4, 2.8, 107.8, 109.5. Consistent; office redrawn with the same props (framed certificates, exam couch, plant).
- **Brindley** (bald, grey tufts, round glasses, white coat): 9.1-26.3 and 182.9. Grey waistcoat and tie at 9.1 and 11.1; rust top without waistcoat at the podium at 11.9 and 25.1 (slip); robe in the hotel. The same design is reused for the Pfizer scientist in Wales at 36.6, 44.3 and 46.4, so two different people look alike.
- **Osaka scientist** (black hair, round glasses, white coat): 121.8-127.6, 129.6, 155.0. Rust top at 121.8-127.6 and 155.0, grey waistcoat and tie at 129.6 (slip).
- **Flat-cap man in red rugby shirt** (the trial patient): 36.6, 42.8, 44.3. Consistent.
- **Object characters**: heart with face and legs (1.4 cracked, 38.3, 39.9, 89.3 cracked, 159.2); capsules with faces (52.8, 54.8); pill bottles (103.7); garlic clove (131.7, 134.9); SAC molecule (137.0-144.6); yellow cholesterol and white calcium lumps with faces (71.6, 141.4). Colour code holds: yellow = cholesterol, white = calcium, red = blood, gold = the compound, blue = the pill.
- **Recurring props**: the cutaway pipe with brass flanges and a red handwheel (19 shots between 26.3 and 167.5, same design each time); red balloon (80.6, 82.6, 84.1, 178.9, 180.4); calendar pages (1.4, 88.6, 105.9, 127.6, 155.0, 174.6, 178.1, 188.3, 191.9); alarm clock (52.8, 175.6, 176.9).

Other continuity slips: podium is left of the slide at 23.8 and right of it at 25.1; the slide shows a bar chart at 11.1, a pipe at 11.9, a bar chart again at 21.1; the front row of four doctors has different faces at 19.8 and 22.4; the callback pictures at 181.9-185.6 redraw the conference as a different building and put Brindley and the doctors in the lab, not the hall.

## 6. How finished the animation is

- **In-frame motion: none.** For all 135 shots the first and last frame match after removing one global zoom or shift; the leftover difference is resampling noise on outlines only (see `garlic_x_diff_01..03.jpg`). No blinking, no mouth shapes, no hair or cloth, no background people moving, no particle or liquid animation. Every shot is a still with a zoom or slide; that is the complete list (0.0-198.8).
- **Camera**: one linear move per shot, picked from a fixed cycle: zoom out about 6 %, slide right about 4 % of frame width, zoom in about 5-6 %, slide left about 4 %. The amount is nearly the same whatever the shot length (0.7 s shot: 3 %; 2.3 s shot: 5 %), so short shots move faster. The cycle ignores content (e.g. zoom out on the bell at 0.0, slide on the walking shot at 11.1). Chapter cards get the same move.
- **Motion is drawn, not animated**: ring marks on the bell (0.0), shake marks on falling calendars (1.4), stars round the head (14.9), swing arc on the door hanger (16.3), spin marks on the handwheel (26.3, 98.5), speed lines and dust puffs (52.8), "!!" (19.8), ray marks on the warning light (84.8), sweat drops (94.1, 113.0), splash drops (27.9, 79.3). Each still is drawn at the peak of an action: mid-stride (11.1, 44.3, 90.5), mid-pour (158.2), mid-burst (82.6), mid-jump (147.5).
- **Sense of action comes from cutting**: an action is split over 2-3 stills instead of animated. Trousers: door + "YOW!" (16.3), legs with trousers down (18.0), gasping row (19.8). Balloon: sagging (80.6), bursting (82.6), rag on quilt (84.1). Hose: kinked (111.3), ballooned (113.0), cleared (114.3). Tank: bulbs in (123.0), padlock (124.1), light off (125.6), pages fly (127.6), lid lifted (129.6).
- **AI-image glitches seen**: few. Outfit and layout slips listed in section 5 (87.1, 11.9, 25.1, 129.6, 19.8 vs 22.4). The mirror at 102.1 shows the man's reflection facing us correctly but with the bottle in the other pose than his real arm. Labels on shelf bottles are blank shapes everywhere (51.3, 146.2); this reads as style. I found no malformed hands (mitten hands avoid fingers), no garbled lettering in any sign, and no warped pack text. Not checked at full resolution: every background detail of every shot.
- **Literalness**: close to one picture per caption phrase, and the picture shows the noun of that phrase. "three years" = three calendar pages (1.4, 88.6); "walks on stage" = mid-stride on a stage (11.1); "a dozen copies" = shelves of look-alike boxes (51.3); "for a few hours" = hourglass (58.3); "half the width" = caliper with "1/2" (69.6); "with age" = birthday cake (74.7); "different brand" = swapping two boxes (104.9); "every single day" = a pill in every calendar cell (105.9); "books the next appointment" = a stamp (109.5); "no heat, no light" = switching off the lamp (125.6); "your money back" = banknote changing hands (190.1); "if the link's still below" = arrow pointing down (195.8).
- **Metaphors**: one master metaphor, arteries = plumbing, introduced by the guide drawing a pipe at 3.9, planted on Brindley's slide at 11.9, stated at 31.7 ("it's the plumbing" on a blackboard) and then drawn as the same cutaway pipe 19 times. Abstract things become small characters with faces and legs inside that pipe (71.6, 141.4, 142.9). Second-order metaphors are single stills: lighthouse for "early warning" (86.1), garden hose for "more pressure does not clear a clog" (111.3-115.8), warning light on the pipe (84.8). Anything sexual is replaced by an object: bell (0.0), closed door (16.3), balloon (80.6, 178.9), small grey cloud (87.1). No anatomy is drawn anywhere.

## 7. Text system

- **Captions**: white rounded sans-serif (TikTok/CapCut-default look), all lowercase except names ("Las Vegas", "Giles Brindley", "Osaka", "CoQ10", "Amazon"), thin dark outline with a soft drop shadow, no box, no highlight colour, no emphasis words, no emoji. One line, centred, centre at about 72.5 % of frame height (text rows 915-942 of 1280). Letter height about 27 px including ascenders (2.1 % of frame height); "knows you're going" is 359 px wide (50 % of frame width); median caption width about 43 % of frame width. 1 to 4 words per caption, usually 2-3, shown as a whole phrase (not word by word), each on for about 0.5-0.9 s. Examples: "your penis" 0.0, "attack three years" 1.75, "into his penis" 17.0, "it's the plumbing" 32.0, "it just can't stay" 79.5, "called s-allylcysteine" 137.0, "you get 30 days" 188.5, "there's still stock" 197.6.
- Captions are laid over the art without regard to it: the caption crosses the bell at 0.0, the pipe at 26.3 and the pack's lower lettering at 154.2 and 159.2. Captions are timed to the voice, not the cuts: the same caption is on both sides of the cut at 1.40 ("to have a heart"), 2.77 ("before your"), 11.13 ("Giles Brindley walks"), 11.93 ("on stage"), 14.93 ("hotel room"), 16.33 ("a drug straight"), 30.30 ("industry learns"), 147.47 ("it as heart health"), 187.13 ("takes two softgels"). Caption gaps appear only on pauses (7.0-7.8, 34.9-35.5, 153.5-154.2).
- **Chapter cards** (6): black hand-brushed italic capitals on plain cream paper, two lines when there is a year or name, about 80 % of frame width, cap height about 5.5 % of frame height, top line at about 29-35 % height; one small pencil icon at about 75-89 % height that previews the chapter. "STEP ONE. 1983." + Nevada outline (5.5, 2.30 s); "STEP TWO. 1992." + Wales outline (33.0, 2.53 s); "STEP THREE." + two pipe pieces (64.6, 1.27 s); "STEP FOUR." + curved back-arrow (97.9, 0.57 s); "STEP FIVE." + garlic bulb and moon (115.8, 1.60 s); "STEP SIX. RESILIA." + the pack (152.2, 2.00 s). The spoken chapter titles ("The smallest pipes", "The wrong fix", "20 months in the dark") are not written on the card; they are spoken over the first picture after it. The small caption still runs on the cards ("step one", "1983").
- **In-scene lettering** (all legible and spelled correctly): "UROLOGY CONFERENCE 1983" (7.8, 181.9), "YOW!" and "DO NOT DISTURB" (16.3), "1998" banner (49.0), "1/2" on the caliper (69.6), "SAC" tag (137.0), "WEEK 2" (174.6), "WEEK 3" (178.1), "30" (188.3), pack lettering (152.2 on).
- **No hook headline, no label boxes, no lower thirds, no end card, no button or URL text.** The ad ends on shot #135 at 198.8 with no caption on the last frames.

## 8. Product

- First shown at 152.17 s (76.5 %), on the "STEP SIX. RESILIA." card. Before that the product is never shown or named; from 115.8 the ingredient (garlic, tanks, the SAC molecule) stands in for it.
- The pack is a white and orange stand-up pouch drawn in the same pencil style, with the same lettering in every appearance: leaf logo "RESILIA", "AGED ODORLESS", "GARLIC" (large, orange), "WITH COQ10 UBIQUINOL", boxed "STANDARDIZED FOR S-ALLYL CYSTEINE", four ticked claims ("Heart & circulation*", "Healthy cholesterol support*", "Cardiovascular support*", "Easy to swallow"), garlic and softgel photo-style drawing, "60 SOFTGELS dietary supplement". The lettering stays correct when the pack is tilted (158.2) and when six are lined up (195.8).
- Appearances: #103 152.2-154.2 small on the card with two softgels; #104 154.2-155.0 pack about 60 % of frame height with guide pointing and black garlic; #106 156.6-158.2 two softgels on a plate (no pack); #107 158.2-159.2 pack pouring softgels; #108 159.2-160.5 pack with heart character; #115 169.3-170.3 pack on kitchen table with everyman; #116 170.3-171.6 softgels on saucer; #128 185.6-187.1 softgels in open palm; #129 187.1-188.3 pack, coffee and softgels, no person; #133 193.8-195.8 one pack on a bare shelf; #134 195.8-197.6 six packs over a down arrow; #135 197.6-198.8 packs on a stocked shelf.
- Product (pack or softgels) is the subject for about 16.7 s (8.4 % of the ad) over 12 shots; the pack itself is in 9 shots. Plus 1.6 s of black garlic in the tank (#105).
- Scale: in the story world the pack is oversized (as tall as the guide's body at 154.2, larger than the mug at 187.1). It is held only once, tilted by an unseen hand (158.2), and reached for at 197.6. Nobody is drawn swallowing a softgel.
- Rival product: generic yellow oil bottle with a blank label, 6 shots 160.5-169.3.
- Offer pictures: none (no price, no bundle). Guarantee: calendar of green ticks with "30" (188.3, 1.83 s) and a banknote passing between two hands (190.1, 1.83 s). Scarcity: calendar on a tank (191.9), single pack on a bare shelf (193.8). Call to action: orange arrow pointing down under the packs (195.8).

## 9. Transitions and pacing

- 134 joins, all hard cuts. 0 dissolves, wipes, flashes, zoom transitions or match cuts on an object (checked every cut for blended frames: none). The six chapter cards are the only scene-change device.
- Pace is flat for the whole ad: median 1.44 s, mean 1.47 s; 80 % of shots are between 1.0 and 2.0 s; nothing reaches 2.6 s. Longest: #24 card "STEP TWO. 1992." 2.53 s, #5 card "STEP ONE. 1983." 2.30 s, #69 guide straining on the valve 2.30 s, #63 the 73-year-old jogger 2.13 s, #89 scientist lifting the lid 2.10 s. Shortest: #68 card "STEP FOUR." 0.57 s, #57 burst balloon on the quilt 0.70 s, #61 three-years diagram 0.73 s, #112 tipped oil bottle 0.76 s, #8 walking on stage 0.80 s, #122 "WEEK 3" 0.80 s.
- Cuts fall inside sentences almost every time, at phrase boundaries (one picture per phrase), and often inside a caption (list in section 7). Sentence ends are not given longer holds.
- How a change of place or a move into the mechanism world is handled:
  1. **Hall to mechanism, 26.27.** Last frame before: Brindley at the podium pointing at a bar chart, audience heads in the foreground, saturated reds and browns, full set. First frame after: one cutaway pipe with a red handwheel, red liquid bursting out, on a washed-out pale lab. Hard cut in mid-sentence ("...turning him on. / The drug opened the pipes"). The move is marked by the background losing its colour and by the object filling the frame; the pipe had been planted on his slide at 11.9 and in the guide's crayon drawing at 3.9.
  2. **Mechanism to bedroom, 80.60.** Last frame before: guide looking down at a pipe leaking red into a puddle, pale lab. First frame after: wide of a couple in bed under a patchwork quilt, lamp light, a red balloon sagging over the man. Hard cut on "That's why". The red of the leak carries into the red balloon; the bedroom is the set from frame 1.
  3. **Into the pipe, 138.83 to 141.43.** #94 (138.8): molecule hero with cape on blank paper. #95 (140.3): the cutaway pipe from outside with several molecules flying into its end. #96 (141.4): inside the pipe, molecules large in frame charging at the lumps. The outside-then-inside pair gives the entry in two stills; the same order was used at 71.6-73.2 in reverse (inside first, then the guide over the pipe).
  4. **New country, 115.8 to 121.8.** Card "STEP FIVE." with garlic and moon; #81 dark tank room (teaser of the destination); #82 Osaka street with tram and lanterns ("1955"); #83 map of Japan with a pin ("Osaka"); #84 scientist in the tank room. Street and map each last about 1.2-1.5 s. Vegas (marquee, 7.8) and Wales (rainy lane, 35.5) are set up the same way with one exterior still each.

## 10. Ten things this ad does that an AI-generated cartoon ad usually fails at

1. **A new, specific picture for every phrase**: 135 pictures for about 520 words. The list "go stronger, bigger dose, different brand, a pill every single day" gets four separate pictures in 5.6 s (102.1-107.8).
2. **One metaphor object with a fixed design used all the way through**: the brass cutaway pipe with a red handwheel appears 19 times (26.3 to 167.5) with the same colour code inside it, and is planted in the hook at 3.9.
3. **Abstract ingredients and causes as characters with a job**: cholesterol and calcium lumps march in (71.6), the molecule gets a name tag (137.0), a cape (138.8) and a scraper (142.9), and the lumps look scared when it arrives (141.4).
4. **Coverage of one event from several set-ups**: the conference is 8 stills from 5 positions (stage side 11.1, podium 11.9, floor-level legs 18.0, front row 19.8, back of hall 21.1), with a reaction shot directly after the action.
5. **Actions built from 2-3 stills at their peak pose** rather than one moving clip: balloon sag, burst, rag (80.6, 82.6, 84.1); hose kinked, swollen, cleared (111.3, 113.0, 114.3).
6. **Set-ups that pay off later**: balloon bursts at 82.6 and floats full at 178.9; the bed from 0.0 returns at 173.3; the 1983 conference returns at 181.9 against two softgels at 185.6; calendar pages recur for every statement of time (1.4, 88.6, 127.6, 174.6, 188.3).
7. **A touchy subject shown only by stand-in objects**: bell (0.0), closed door with "YOW!" (16.3), trousers at the ankles from floor level (18.0), balloon (80.6), grey cloud (87.1).
8. **Readable, correct lettering inside pictures**: marquee (7.8), "DO NOT DISTURB" (16.3), "1998" (49.0), "SAC" (137.0), "WEEK 2" (174.6), and the full pack label at every angle (152.2, 158.2, 195.8).
9. **The same product pack in 9 shots without drift**: logo, product name, claim ticks and softgel count match at 152.2, 154.2, 158.2, 159.2, 169.3, 187.1, 193.8, 195.8 and 197.6, drawn in the ad's own style and standing in its own sets.
10. **Two visual levels that tell story from explanation**: dated stories and home scenes are saturated full sets (7.8, 35.5, 80.6, 119.1); explanation shots keep one coloured object and the guide on a faded lab or blank paper (26.3, 65.9, 95.2, 164.1), and a hand-lettered card with a preview icon opens each of the six steps (5.5, 33.0, 64.6, 97.9, 115.8, 152.2).

Also relevant for us: the guide is designed so it cannot drift (ball head, dots, mittens, line legs), and because nothing is animated there are no motion artefacts to hide; all the sense of movement is from 1.47 s cutting, drawn action lines and the automatic zoom/slide.

## Could not read / uncertain

- Audio: voice type, music and sound effects not assessed. Caption on/off times are read from 4 fps and 1 fps sheets, accurate to about 0.25 s in the hook and about 0.5 s elsewhere.
- Caption "no s-allylcysteine in that" (164.1-166.4) is on screen but missing from the Atria transcript; the transcript's "Acelyl cysteine" is "S-allyl-cysteine" in the captions.
- Small print on the pack's bottom icon row and the asterisk footnote is too small to read at 720 px.
- Camera-move percentages are measured between frame 2 and the second-to-last frame of each shot at 240 px width; treat them as about ±1 point.
