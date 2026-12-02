# Reference breakdown: Oobend "Why the Japanese never switched to foam" (Atria m2347244392717846)

Watched 2026-12-02: 1 fps contact sheets of all 265 s (`sheets/`, not committed), 4 fps sheet of the first 4 s, whisper transcript (`REF_transcript.txt`), `scripts/pacing.py`.

## Why it works
- A history lesson told as a nursery-simple cartoon: "explained like you're five" promises an easy answer, and five numbered steps keep people watching for the next one.
- The villain is a thing (foam), not the viewer. The viewer's problem (balance) is named in the first sentence, and hope ("it can be rebuilt") arrives in the same breath.
- An open loop at 1:07 ("foam isn't the only thing wrong… we'll come back to it") carries the viewer from Step 2 to Step 4.
- Every abstract idea is a character: foam is a sleepy blob, foot muscles are little strongmen, time is an hourglass.

## Beat map
| Time | Beat | Picture |
|---|---|---|
| 0:00–0:05 | Hook: "There's a reason your balance is getting worse every year, and it can be rebuilt" | Granny over a magnifying glass on her foam sneakers, then wobbling on a block tower, then helpers rebuild the tower |
| 0:05–0:14 | Contrast: "Everyone in America switched to foam in the 1970s. The Japanese didn't. Explained like you're five" | 1970s street, disco, Kyoto lane, easel with a shoe drawing on a curtained stage |
| 0:14 | Step 1 card (black, ornate white frame, small icon) | |
| 0:15–0:34 | History: foam arrived, cheap, under every foot in 20 years; Kyoto didn't take it | shoe shop day/night, delivery truck of foam blobs, bus stop, shrine keeper refuses the blob salesman |
| 0:34 | Step 2 card | |
| 0:35–1:16 | Why the old makers refused: "does it make the shoe better or just cheaper"; open loop | cobbler's workshop, scales, blob salesman |
| 1:17–2:20 | Step 3: mechanism (foam = mattress, feet can't feel the floor, muscles weaken, foam packs down, study, good news) | foot cutaway with three tiny strongmen, blob squashed under a shoe, calendar pages, researcher with stopwatch, hourglasses, sun "good news" |
| 2:21–2:59 | Product logic: flat, flexible, real rubber, cushioned insole | curtained stage, shoe under a cloth, reveal |
| 3:00–3:46 | Step 4: second problem (pointed toe box) and the fix (wide front, stretch knit) | |
| 3:47–4:19 | Step 5: brand, product name, washing machine, 50% off, nine colours, "batch" urgency, "the link is below" | washing tub, scissors cutting a price tag, colour shelf (the only colour in the film), heroine dancing in the shoes, pointing down |
| 4:23 | Logo on black | |

## Hook
- Scene first: the persona (older woman) and the problem object (her sneakers under a magnifying glass) in frame one. Three scene changes in 5 s.
- Headline: two lines of small white uppercase with a thin dark outline at the very top (about 5% of frame height), no box. It stays for 13 s in the reference; our rule keeps it for 0–3 s only.
- The sung/spoken words and the headline are different words.

## Root cause / villain
Cheap foam that the big shoe companies adopted because it was cheaper. Shown as a soft, sleepy blob character.

## Story and authority
- No single hero arc; the granny returns at each step as the person it happens to. Authority = the Kyoto shoemaker and a lab-coat researcher (no named doctor).
- For us: Nurse Clara carries the arc (heels on fire by noon → learns why → glides through hour twelve), Dr. Ray is the authority.

## Product reveal and mechanism
- Product hinted under a cloth at 2:22, shown at about 2:30 (57%), named only at 3:47. Late for our account: we show our shoe at the "good news" beat and keep it on screen through the chorus.
- Mechanism is always ONE foot from the side with characters inside it.

## Proof and offer
A cited balance study (we have none: no invented study). Offer: 50% off, nine colours, price going up. Ours: 60% off sitewide + free shipping through December 31, 30-day guarantee, HSA/FSA (from the brief).

## Visual system (what I copy)
- Black-and-white rubber-hose, soft grey wash, heavy vignette, film grain; pie eyes; stage curtains and spotlight for "presenting" shots.
- Limited animation: each scene is 2–4 held poses that swap on the beat (pacing.py reads 312 "shots", median 0.43 s, because every pose swap counts; real scene changes come every 2–4 s). So: gentle clip motion plus beat-synced pose changes, not fluid acting.
- Step cards: black, ornate white frame, "Step N", one tiny icon. About 1 s each.
- Product shelf is the only colour in the film: colour = the product. We do the same (monochrome world, our shoes in colour at the nine-colour shelf and the end card).
- Captions: small white sentence-case words with a thin dark outline, 2–4 words, placed mid-frame at about 55–58% height, changing with the phrase. No boxes. The offer ("50% OFF") and "The link is below" are the only larger words.

## Audio
One female voice over a bouncy vintage swing bed for the whole ad; lyrics are plain, short lines. Ours per the brief: 1930s novelty swing, 108 BPM shuffle, stride piano, walking bass, muted brass, clarinet, brushes, woodblock; bright vintage female vocal, talk-singing.

## What I change for ComfortWear
- Hook label 0–3 s only; lyrics as captions; no other top text except the numbered step cards.
- Our mechanism is support, not barefoot feel: firm arch that holds, rocker sole, wide stretch-knit toe box.
- No study, no named doctor; "1960s nurses" is a story device.
- Original characters only (Nurse Clara, Dr. Ray); nothing Disney.
- 100% cartoon: the brief's "real product footage" moments become our real shoe drawn into the cartoon from the product photo.

## Measured audio (librosa, first 120 s)
- Reference: about 108 BPM, one sentence every 4 to 5 s, a short instrumental breath before each "Step N".
- Our song (Kie Suno V6, body take 1): about 103 to 108 BPM by the same measure, 217 s for the full script, "Step N" shouted before each section, an 8 s instrumental break after "Step four!".
- The brief's song guide (genre, 108 BPM, instruments, vocal style) was used as the style prompt word for word.
