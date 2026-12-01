date: 2026-12-01 (note written 2026-11-30)
task: COM458 (H1-H3 v1, full versions in Drive)
source: Notion comment, Mica (strategist)
quote: "My suggestion is to test it as it is, but it's not yet at the level of what our editors deliver, mainly in these three areas: Editing pace: the cuts and transitions feel uneven. It mixes hard cuts and dissolves, some leftover frames flash between clips (around 0:04 and 0:17), and several visuals don't match the VO, so it feels more like a collage than an edited ad. VO generation: the voiceover sounds robotic. It's fast, with very little room to breathe and not much change in emphasis between the problem, the solution and the offer. AI avatar: it doesn't feel natural or convincing enough yet to carry the authority a podiatrist is supposed to bring. […] Before launching, I'd just fix the offer. It says '40% OFF', but if we want to run it as Holiday Sale, we'd need to change it to '60% off'"
fix (v2):
- Pace. Measured v1 with scripts/pacing.py: 173 cuts in 222 s, median 1.03 s, half the shots under 1 s, and only 6 % of the cuts soft. The "mix" was our 4-frame dissolve between shots plus the creators' own jump cuts inside the shots (the old engine had no clean_inpoint). The "leftover frames" are the ghost frames of the 4-frame dissolve, plus the caption jumping to a new height on a cleaned shot. v2 runs on the COM429 v2 engine: every shot one continuous take, 1.5 s minimum, one transition style (clean cut in the breath before the word, DISSOLVE = 0), caption height constant.
- Picture matches words. Every v1 shot was checked against its own words on a labelled frame sheet; the mismatches were replaced (a step counter reading 8,934 under "20,000 steps", a deli counter under "concrete standing", a Dumbo view under "shifts your balance", a hotel bed under "squeeze your toes", clips reused two and three times).
- Voiceover. Re-recorded: eleven_v3, Sarah, speed 1.0, no atempo push (v1: speed 1.08 plus atempo 1.05, pauses capped at 0.42 s). Problem (P1-P4) and solution + offer (P5-P7) are separate takes with a 0.7 s breath between them; pauses are kept up to 0.45 s inside a sentence, 0.70 s at a sentence end, 1.0 s at a section change, and at least 0.65 s before the offer. Delivery tags change the register at the solution and at the offer.
- Avatar. Removed. The four AI podiatrist shots are now real footage of what the line names.
- Offer. StefanBrain rewrote the offer line and the end card: Holiday Sale, 60% off sitewide + free shipping, 30-day money-back guarantee; no price, no date.
rule:
1. One transition style per ad. Default is a clean cut in the breath before the word; never mix it with dissolves, and never leave a 4-frame dissolve between two unrelated shots (it reads as leftover frames).
2. Before delivery, run scripts/pacing.py on the master: no shot under 1.5 s, and the number of detected cuts must equal the number of shots in the edit list (more cuts = a creator's jump cut left inside a shot).
3. Check every shot against its own voiceover words on a labelled frame sheet (shot number + words under each frame) before the first render, not after.
4. Voiceover: speed 1.0, no tempo push; keep the breaths between problem, solution and offer (record them as separate takes and change the delivery tag at each turn).
5. No AI presenter as the authority figure. Use real footage, or the brand's own doctor creators from the Drive library.
6. The caption never changes height from one shot to the next.
scope: all long-form
