# COM473V2 - Why nurses in the 1960s never had foot pain (retro cartoon song ad)

Notion task https://app.notion.com/p/42a23caff4448185925ff2df5ec8b842 (brief https://app.notion.com/p/42823caff44480bda107d89b96f2c5d7). The code was COM473S for the first hours of the build; the user renamed the card to COM473V2. The older Pixar card keeps plain COM473 (projects/com473): nothing there was touched.

- Format: 100% cartoon, original 1930s black-and-white rubber-hose look (Nurse Clara, Dr. Ray; no existing characters). Our shoe is drawn from the product photo (black/white colourway); the nine-colour shelf and the end card are the only colour.
- Song: the brief's script sung word for word (Kie Suno V6, the brief's song guide as the style prompt, about 108 BPM like the reference). One body take shared by the three hooks; each hook is its own short take in the same voice (persona made from the body take).
- Length: H1 3:54, H2 3:58, H3 3:58. Review: https://claude.ai/artifact/SDqfxCRYqNgyitms2iK6ss#COM473V2-H1-v2 (v2 replaced v1 before review). Masters + SRT: https://drive.google.com/drive/folders/1jcmqLgWP5f4jZ96yssWj2kzTgibW1Vdh
- Files: `reference/REF_breakdown.md`, `edit/scenes473song.py` (scene direction, Kie jobs), `edit/edl473song.py` (which scene on which lyric), `edit/build.py` (render), `edit/finish.py` (master), `edit/song.py` (song), `edit/COPY_NOTES.md` (copy record and StefanBrain's claims flags), `song/` (lyrics, word timings).
- Re-render: `python edit/build.py H1 && python edit/finish.py H1` from this folder (needs gen/ and song/ media; URLs are in gen/_kie_log.json and song/*.json, Kie keeps files 14 days).

## Kie credits
| What | Credits |
|---|---|
| Character sheet (Nano Banana Pro) | 18 |
| 42 keyframes (Nano Banana 2, 1K; two at 2K) | 344 |
| 1 keyframe re-rolled (calendar scene came back with two look-alike animal characters) | 8 |
| 12 Veo 3.1 Lite clips, first pass | 360 |
| 10 Wan 2.6 Flash clips (no-face shots) | 200 |
| Song: body + three hooks (Suno V6, 4 generations) | 48 |
| Second pass: 10 more Veo 3.1 Lite clips (hook scenes and four body scenes that were held stills) | 300 |
| Third pass (hook coverage after the 2026-12-02 cartoon-editing study): 6 close-up/insert keyframes 48, 1 re-roll (split panel) 8, 6 Veo 3.1 Lite clips 180 | 236 |
| Total logged | 1,514 |
| Possible duplicate charge: six keyframes whose first request timed out on Kie and was re-sent | up to 48 |

Target 1,000, ceiling 2,000 (user, 2026-12-02). The first pass was on course for about 980. The 300 above the target bought animation for the hook scenes (the 1960s nurse, the "attention nurses" bell, the cloud at 7 am and the drop at 2 pm, the nurses binning foam sneakers) and five body scenes (bus stop, shoe shop, good news, hour twelve, women in our shoes), which were still images with a push-in.

The third pass gave each hook an insert of the thing its line names and a second set-up inside the first 5 seconds.

## v2 (same day, before review): hook scenes and transitions
Applied `animation_kie.md` "Hook scene and transitions (study 2026-12-02)". Checks (`python edit/checks.py H1 H2 H3`):
- Cuts: all hard cuts (the renderer has no dissolve); 67 to 68 cuts per hook.
- Caption runs across the cut: 72% (target 60%); cuts land on the second word of the phrase, except step cards.
- Hook: first cut at 2.97 / 2.60 / 2.03 s; 3 / 2 / 3 set-ups in the first 5 s; frame 1 is the problem happening (Clara hobbling with burning heels; the bell and the nurses in foam sneakers; Dr. Ray rejecting the track shoe).
- Every cut inside a scene changes size (punch-in `z`) or subject.
- Camera: 47 locked-off clips, 16 stills with a slow push-in (25%), 5 step cards.
- Shot length: median 3.3 s (song range 2.4 to 3.5), 42% over 4 s, longest 6.5 s.
- Product: one contact sheet of all 16 product shots beside the product photo; same shoe in each.
- Kept from the reference and the brief where the study differs: the hook label (0 to 3 s; the reference and the brief both have one), feet/shoe shots longer than 1.5 s (the reference holds them, and the shoe is the subject), our shoe first shown at the "good news" line (48%; the script places it there).

## v3 (2026-12-04, after the Loom review of H3 v2)
18 remarks: `edit/remarks_v3.md`; script table: `edit/script_table.md`; checks: `edit/checks.md`. Review: #COM473V2-H1-v3. Lengths 3:27 / 3:31 / 3:30.
Kie credits for v3: about 1,150 (26 keyframes incl. 4 props on Nano Banana Pro, 34 Veo 3.1 Lite clips, 2 clip re-rolls, 3 song generations). Logged total for the ad: 2,698 plus 36 for the v3 song takes.
