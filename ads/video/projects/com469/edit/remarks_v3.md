# COM469 v3: remark table (user's 14 review-platform notes on v2, 2026-12-03)

| # | Ad, time | The user's words | What was wrong | What v3 shows |
|---|---|---|---|---|
| 1 | H1 0:06, H2 0:05, H3 0:04 | "Remove the white background from my text. Let's keep the editing style consistent across the whole video" | The hook captions were boxed (copied from the reference), the body was not | One caption style from first frame to last: white text, soft shadow, no box |
| 2 | H1 1:01 | "These should be Hoka Bondi shoe designs. Make it clear with the logo as well." | A generic foam shoe under "cushioned Hokas" | New clip: a cartoon Hoka Bondi with HOKA on its side, thumb pressing the plump midsole |
| 3 | H1 1:05 | "Same hoka shoes should be flat and look worn out here." | A different generic shoe | The same Hoka, dirty and creased, midsole crushed flat; the thumb press leaves it flat |
| 4 | H1 1:11 | "Why is the custom orthotic floating here." | The second half of the clip had the insole hanging in the air | The scene now uses only the first half (he hands the insoles over, she pays), slowed slightly to cover the line |
| 5 | H1 1:28 | "Can you lower the text a bit here… The text is covering her face" | Caption at face height in the over-the-shoulder shot | Caption lowered to 74 % of the height for both shots of that angle |
| 6 | H1 1:51 | "The cartoon here should look discouraged… not excited and happy" | She smiled at "shoes that give up on you by lunch" | New take: she looks down at her sneakers, face falls, no smile |
| 7 | H1 2:03 | "Here, should show Hoka shoes sole completely go flat instead" | An abstract cutaway | The Hoka on her foot on the cobbles, plump; then the same shot with the sole collapsed and worn |
| 8 | H1 2:18 | "put the Ortho Stretch shoe higher here and focus on the premium arch support insole… an animation of the insole itself" | The shoe was the big object, the insole small | The insole is the large centre object, turning, its arch pulsing; the shoe small above it |
| 9 | H1 2:23 | "Should put the shoe higher… Everything needs to be visible within 4:5 ratio on a 9:16 video." | The cutaway sat at the bottom of the frame | Reframed so the shoe sits mid-frame; every shot checked on a 4:5 guide sheet (edit/safe45.py) |
| 10 | H1 2:30 | "Instead of pressing finger on the toe box, wiggle the toes" | A finger pressed the knit | New take: toes spread and wiggle inside the roomy front, no hand |
| 11 | H1 3:52 | "why is there a 3rd shoe that just appears here" | A shoe appeared on the sofa | New take with exactly two shoes, on her feet |
| 12 | H2 0:04 | "Put close-up of the actual cartoon design of Hoka Bondi and Brooks Adrenaline" | She held a generic sneaker | Close-up of the two shoes side by side, HOKA and BROOKS readable, her hands on them |
| 13 | H3 0:04 | "For the hook, can you put a scene of the Eiffel travel and the woman traveling, but struggling to walk" | The hook opened on packing | Opens at the Eiffel Tower: she limps, leans on the balustrade and lifts a sore foot |

Same faults looked for in the rest of the ad (a remark about one shot names a rule):
- Still images: v2 had seven (pile of shoes, chalk outline, crammed toes, shoe on the café table, single pair on the rack, piggy bank, cutaway). Six are now animated clips (p2c2, p4b2, p4e2, p4g2, p2b4, p7d2); the cutaway was already a clip. Only the end card is static.
- Captions over a face or the subject: heights set per shot where needed (edl469.py `cy`).
- 4:5 safe area: build/safe_H1_*.jpg read shot by shot.
- Named rival shoe: every Hoka line now shows the Hoka; lines about "most shoes" keep the generic thick-foam shoe.
