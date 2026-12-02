# COM473V2 - Why nurses in the 1960s never had foot pain (retro cartoon song ad)

Notion task https://app.notion.com/p/42a23caff4448185925ff2df5ec8b842 (brief https://app.notion.com/p/42823caff44480bda107d89b96f2c5d7). The code was COM473S for the first hours of the build; the user renamed the card to COM473V2. The older Pixar card keeps plain COM473 (projects/com473): nothing there was touched.

- Format: 100% cartoon, original 1930s black-and-white rubber-hose look (Nurse Clara, Dr. Ray; no existing characters). Our shoe is drawn from the product photo (black/white colourway); the nine-colour shelf and the end card are the only colour.
- Song: the brief's script sung word for word (Kie Suno V6, the brief's song guide as the style prompt, about 108 BPM like the reference). One body take shared by the three hooks; each hook is its own short take in the same voice (persona made from the body take).
- Length: H1 3:54, H2 3:58, H3 3:58. Review: https://claude.ai/artifact/SDqfxCRYqNgyitms2iK6ss#COM473V2-H1-v1 . Masters + SRT: https://drive.google.com/drive/folders/1jcmqLgWP5f4jZ96yssWj2kzTgibW1Vdh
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
| Total logged | 1,278 |
| Possible duplicate charge: six keyframes whose first request timed out on Kie and was re-sent | up to 48 |

Target 1,000, ceiling 2,000 (user, 2026-12-02). The first pass was on course for about 980. The 300 above the target bought animation for the hook scenes (the 1960s nurse, the "attention nurses" bell, the cloud at 7 am and the drop at 2 pm, the nurses binning foam sneakers) and five body scenes (bus stop, shoe shop, good news, hour twelve, women in our shoes), which were still images with a push-in.
