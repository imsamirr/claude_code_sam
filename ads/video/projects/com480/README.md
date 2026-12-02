# COM480 "Plus-size woman kept from moving by foot pain" (soul song story, v1, 2026-12-02)

Pixar-style 3D sung story, 100 % generated, original characters (Louise, her daughter, her husband, her cousin). One hook (the brief gives one). 4:39, 1080x1920, 133 shots.
Review: https://claude.ai/artifact/SDqfxCRYqNgyitms2iK6ss#COM480-H1-v1 · Drive (in review): https://drive.google.com/drive/folders/1OynA8VQq0vFW4eXGJQEH9QU5hWwzc0pi

- Format: set by the reference (Atria m2199408547322926, a 3D cartoon), not by the brief's "real product footage" note. `reference/REF_breakdown.md`.
- Lyric: the brief's script, sung word for word (`edit/lyrics.json`). Song: Suno V4_5 via Kie, gospel-soul, take `H1_a_0` at 99.4 BPM (reference: 99.4 BPM; the brief's note said 82).
- Persona: plus-size woman, Creator Type "Overweight". Her body is the same before and after; no weight or shape claim anywhere.
- On-screen words: captions = the lyric; three numbered feature labels from the brief; end card by StefanBrain (chat_713744b59333428f8e6128a98397135c), offer as the brief states it.
- StefanBrain's claims flags were reported, not applied (song rule): "Hokas", "I've got curves too", "Free shipping today".
- First ad built on animation_kie.md "Hook scene and transitions (study 2026-12-02)": coverage sets per beat (`edit/scenes480.py`: master, faces, inserts, each generated with the master keyframe as a reference), hard cuts, cuts inside the sung phrase (`edit/edl480.py`), captions that run across cuts (`engine4.caption_chunks`).

## Checks before delivery (`python edit/checks480.py H1`)
| Check | Result | Target |
|---|---|---|
| Clean cuts (no mixed frame) | 120 of 132 (90.9 %); the other 12 are white flashes on jumps in time; 0 dissolves | ≥ 85 % |
| Caption the same on both sides of the cut | 115 of 132; 9 of 10 sampled strips | ≥ 6 of 10 |
| Product contact sheet | 15 product shots beside the photo: same purple knit, white dot panel, white wavy sole. Lace colour varies (purple in most shots, black in the photo) | same object |
| Camera | 69.9 % locked-off, 27.8 % push-in, 2.3 % following | ≥ 40 % static, ≤ 30 % push-in |
| Shot length | median 2.02 s, p10 1.17, p90 3.06; 3.0 % under 1 s; 0.8 % over 4 s (the end card) | reference median 1.57 s; song range 2.4–3.5 s |
| First 5 s | voice at 0.45 s; cuts at 2.23 and 2.90 s (3 set-ups); caption only | first cut by 3.3 s, 2–3 set-ups |
| Deadline / after-state | calendar and a flash-forward of the dance (our shoe on her feet) at 0:40–0:44 | by 0:25 (not met: the lyric reaches "six weeks till the cookout" at 0:40) |
| Loudness per 10 s (song) | 0.109–0.217 RMS; master −14.9 LUFS | quietest no more than half the loudest |

## Kie credits (target 1,000; ceiling 2,000)
| Item | Count | Credits |
|---|---|---|
| Character sheets (Nano Banana Pro 2K) | 2 | 36 |
| Keyframes (Nano Banana 2, 1K), 8 re-rolls included | 78 | 624 |
| Clips (Veo 3.1 Lite 720p, 8 s) | 40 | 1,200 |
| Song (Suno V4_5, 2 takes) | 1 | 13 |
| Total | | **1,873** |

The 873 above target bought coverage: 78 scenes for 72 sung lines (a master, each face and inserts per beat) so the picture can change inside every line, on a 4:39 song.
38 of the 78 scenes are stills with an engine push (no video credits). `wan/2-6-flash` was tested on one no-face shot and sat in "waiting" for over 25 minutes, so every clip ran on Veo 3.1 Lite.
Failed tasks (one Veo "third-party content" refusal, one "Audio generation failed") cost nothing and passed on a calmer prompt.

## Files
`edit/scenes480.py` scenes and prompts · `edit/edl480.py` shot list · `edit/checks480.py` delivery checks · `edit/song.py` · `edit/engine4.py`, `edit/text376.py` (hard cuts, caption system) · `edit/tools/` stills builder and contact-sheet helpers (run from the project folder).
