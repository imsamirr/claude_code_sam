# COM469 "I lived in France for 2 years" (v3)

Pixar-style 3D story ad, built like its reference (Atria m1166990789313159, reference/REF_breakdown.md). 100 % generated footage, no live action.
- Copy: StefanBrain (edit/sb_script_v2.md, edit/vo_script.json). Persona: The Mature Traveler / Walking Vacationer.
- Scene direction: edit/scenes469.py (one literal scene per line, one French-town world, three character sheets). Shot list: edit/edl469.py.
- Voice: ElevenLabs eleven_v3, Serena, speed 1.0, no tempo filter (edit/make_vo_v3.py). Music: instrumental bed generated to the reference's profile (gen2/music.json), high-passed to match its band balance.
- Rebuild: `python edit/scenes469.py`, `python ../../scripts/kie.py jobs gen2/jobs_*.json gen2` (run from gen2/; clip URLs are in gen2/_kie_log.json), `python edit/stills.py`, `python edit/make_vo_v3.py H1 H2 H3 bodyA bodyB`, `python edit/engine4.py H1 && python edit/deliver.py H1`.

## Kie credits (cap for an animated ad: 1,000)
| Item | Jobs | Credits |
|---|---|---|
| character sheets | 3 | 54 |
| keyframes | 57 | 488 |
| clips | 51 | 1370 |
| **Total** | | **1912** (about $9.56) |

Over the cap. The cap was set on two-minute ads (about 28 scenes); this script runs 4:02 like its reference and needs 59 scenes, so the spend per minute of finished ad is about 474 credits against the cap's roughly 500 per minute.
The log keeps one entry per id, so five re-rolled keyframes (44 credits) are not in the table: real spend is about 1,956 credits (about $9.80).
Where it went over plan: 11 close-up shots failed on Wan 2.6 Flash ("Internal Error", no charge) and were made on Veo 3.1 Lite (30 instead of 20 credits each); 5 keyframes and 2 clips were re-rolled after review.
Also used: 6 Atria credits for the music bed, plus Atria call fees (3 credits).

## v2 (review round 1, 2026-12-02)
Captions in the reference's style (edit/capref.py), continuous takes for same-angle pairs and caption-safe framing (edit/edl469.py), regenerated clips h1c3, p2a2, p4m3, p4i2, p4c2 (played backwards), p4f2, still p2b3. Music bed un-filtered and set 18 dB under the voice.
Kie credits for v2: about 280 (10 clips and 5 keyframes, including two takes that were not used). Total for the ad: about 2,240.

## v3 (review round 2, 2026-12-04)
14 notes: edit/remarks_v3.md; checks: edit/checks.md. Kie credits for v3: about 510 (16 clips, 9 keyframes, including 3 re-rolls). Total for the ad: about 2,750.
