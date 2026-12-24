# COM581: COM494 H3 in Spanish (3 hooks, v1)

Brand: ComfortWear. Card: https://app.notion.com/p/43f23caff4448109aa14caeea752f2fb · Brief: https://app.notion.com/p/43a23caff4448111a8f8ffcf12cdfb46 · Strategist: Mica · Persona: the Disney-trip traveller (mom or grandmother planning long park days), US Hispanic / Latin American.
Skill: `.claude/skills/spanish-ads`. Original: our own master COM494_H3_final.mp4 (1080x1920, 194.9 s; the live Meta ad 120251182981740335). Study: `reference/ORIGINAL_breakdown.md`, `reference/cutlist.md`, `reference/states.json`.

## Words on the card and the standing rules (quoted)
- Mica, brief comment 2026-12-18: "Reference video for the Spanish translation: COM494 H3 (TOFV1_RH3, Meta ad ID 120251182981740335)."
- Brief: "Translate the live ad COM494 H3 into Spanish (voiceover, on-screen text, ad copy). Keep the structure, cuts and pacing the same." · "The English version runs the Christmas Sale offer. Swap any Christmas or end-of-December lines for the evergreen offer, since the Spanish version will launch after the sale." · "LANGUAGE RULE: neutral, colloquial Latin American Spanish (US Hispanic audience). NEVER Castilian / Spain Spanish." · "Voice: a Latin American male voice (neutral Mexican is fine) for Dr. Brown." · "Do not translate or reword anything yourself: copy the VO and Super lines below exactly." · "3 videos (H1, H2, H3): different hook, same body." · "\"Disney for the holidays / Christmas\" is now Disney for New Year's (Año Nuevo). Remove any on-screen text or graphic that says Christmas or holidays." · "Replace the Christmas Sale / 60% OFF end card with the evergreen offer: HASTA 40% OFF, MENOS DE $60, ENVÍO GRATIS, GARANTÍA DE 30 DÍAS." · "Say and show only \"Comfortwear\"." · "If the Spanish VO runs long, trim pauses or speed it up to 1.1x. Never cut lines." · "Use the B-roll from the original video."
- No comments on the board card itself (2026-12-24).
- User, standing: "For spanish translation tasks moving forward, can we change the voiceover to sound like someone from latin america rather than someone from Spain. Our viewers are from latin america." / "Can you also ensure that the avatar is mouthing the lines in spanish and not english. That's crucial" / "Can you watch the original video and ensure it is EXACTLY the same, but in spanish" / "Copy the original" / "Can you make the text captions bit bigger".
- Mica on COM578, 2026-12-22: "can we make the podiatrist's voice a little deeper ... right now she sounds too young" / "podiatrist looks glitchy".

## Deliverables (Drive "COM581 - COM494 H3 Spanish (in review)", folder id `1--zmOt7uJ_F7Uave2-incfEkQBTR_mmU`)
`COM581_COM494 H3 Spanish_Ortho_Disney_Ever green_AI+ExistingFootage_Iteration_Disney_Claude_Mica_H1|H2|H3.mp4` + `.srt`, 1080x1920, 30 fps.
- H1 (COM494 H3's hook, translated) 3:52.9 · H2 (new, New Year's Eve fireworks) 3:55.9 · H3 (new, "¿Hoka, On Cloud o Nike...?") 3:51.7. Same body.

## What changed and what did not
- **Picture = COM494 H3's own frames, same 104 shots in the same order** (`qa/sbs_1-5_*.jpg`: original top row, ours bottom, beat-matched). Each shot is stretched to the Spanish so its cut lands on the same words (`edit/timeline.py`; factors in `edit/rows.md`: median 1.23x, 0.83-1.50x, b-roll by frame hold, Dr. Brown by motion interpolation).
- **Dr. Brown mouths the Spanish** in all five on-camera shots: his own COM494 takes re-mouthed with Kie `volcengine/video-to-video-lip-sync` (mouth only; `edit/mk_lip.py`, `edit/smooth.py`). Order per the skill: caption area made one constant white rectangle, stretch + motion interpolation to 25 fps, lip-sync, one interpolation to 30 fps. Hook 1's corner PIP: cropped x2, lip-synced, pasted back through a person matte over the stretched b-roll.
- **Captions**: every English caption box is covered exactly where COM494 drew it (per-shot OCR + white-box growth, `edit/capbox*.py`, 215 caption/shot groups) and the Spanish label is drawn on it with COM494's own renderer settings (Montserrat Bold, white rounded box hugging each line, radius 20), at 90 px = 1.2x the original's 76 px (user: "bit bigger"). A Spanish caption takes the English label's line count (one line where the original's is one line), so no box is taller than the original's; long chunks become consecutive captions, words unchanged. Brand names spelled as the original spells them (Nike Air Max, On Cloud, Hoka, Brooks Ghost, Skechers).
- **Graphics rebuilt in Spanish, same design and place**: hook supers (76 px, same boxes), lower-third bar, offer sticker (the blurred shot under it is filled from its own blur, no patch), end card (COM494's card layout re-drawn: `edit/endcard.py`).
- **Christmas / holiday**: no word of it is said or shown. Footage with Christmas dressing (bows, garlands, trees, Santa hats) stays: it is the original's b-roll, which the brief asks to keep. The end card loses its snow dots and its red-and-green pairing (green → the card's own navy).
- **Skechers**: the logo is already blurred in the COM494 master (shots at 105-109 s); no other brand is blurred.
- **Music**: COM494 H3's own bed (Demucs stem) at its original level, lengthened by repeating 40-150 s with a 1.5 s crossfade, its own ending under the end card. -15.1 / -15.2 / -15.2 LUFS (original -15.0).

## Words
- VO and captions: Mica's Spanish, word for word (`edit/lines.py`, `edit/rows.md`). Nothing translated, tightened or reworded.
- StefanBrain (chat_e637abb45b3d4a6c8dfa7ab6326527d6, 2 turns; `stefanbrain/run1_review_and_graphics.md`) wrote every on-screen string that the brief did not give or that did not fit the original's box:

| Element | Provided (Mica) | As used (StefanBrain) | Why |
|---|---|---|---|
| Hook 1 supers (3 slots in the original) | one super: "Los tenis para correr fallan en filas de 2 horas" | a "El peor error para / Disney en Año Nuevo" · b "Los tenis para correr / fallan en filas de 2h" · c "Probamos cuáles / aguantan de verdad" | the original shows three 2-line supers of at most 21 characters a line; hers is 48 characters |
| Hook 2 supers | "Que tus pies no se rindan antes de las 12" | "Que tus pies aguanten / hasta pasar las 12", then "Los tenis para correr / no son para eso" | 21 characters a line; a second super so the screen does not hold one for 9 s |
| Hook 3 supers | "¿Hoka, On Cloud o Nike en Disney? Error caro" | "¿Hoka, On Cloud / o Nike en Disney?", then "Error caro" | her words, in two supers (StefanBrain proposed "Un error caro"; kept Mica's "Error caro" so the super matches the VO) |
| Lower third bar | "Podólogo" | "DOCTOR EN PODOLOGÍA" | the burned-in English bar is 20 characters wide; an 8-character bar would leave more than half of it to patch on his shirt |
| Sticker | (none) | "HASTA" / "40% OFF" / ribbon "ENVÍO GRATIS" | same three pieces as the original |
| End card | "HASTA 40% OFF, MENOS DE $60, ENVÍO GRATIS, GARANTÍA DE 30 DÍAS" | headline "HASTA 40% OFF" / "DISPONIBLE HOY", bar "MENOS DE $60 EL PAR", badges "GARANTÍA DE 30 DÍAS", "ENVÍO GRATIS", "HSA / FSA ELEGIBLE" | her four items laid into the original card's pieces; "DISPONIBLE HOY" and the HSA/FSA badge (the original has it) are StefanBrain's |

- **StefanBrain's review of the VO: nine wording suggestions, NOT applied** (the brief forbids rewording), for Mica to decide: Hook 3 "Error caro." → "Un error caro."; P4 "los propios pies" → "los pies"; P5 "no significa que aguante estar parada en una fila" → "... que aguante cuando estás parada en una fila"; P7 "viajeros" → "viajeras"; P8 "20,000 pasos" → "22,000 pasos" (the English says 22,000 there), "todos dijeron lo mismo" → "todos nuestros probadores dijeron lo mismo", "No menos, cero dolor." → "No es que les dolieran menos: cero dolor."; P9 "garantía completa de 30 días para probarlos" → "garantía completa de reembolso de 30 días para probarlos", "los devuelves y listo." → "los devuelves."

## Voice (`edit/voice.md`)
ElevenLabs eleven_v3, stock voice **Eric** (the voice of the English Dr. Brown) + "[natural Mexican Spanish accent]", `language_code: es`. Body median 166.7 Hz against the original's 168.6 Hz; every line within -1.6 / +1.2 semitones of the body median; tempo 1.00-1.10x. Every take word-exact on Whisper medium. Not confirmed by ear.

## Timing
The Spanish is 617 words against the English 521; at a natural pace with pauses capped at 0.28 s and tempo at most 1.10x it runs 3:52-3:56 against the original's 3:15 (the brief: "about 3:10 (Spanish may run longer) ... Never cut lines"). No line is cut and no shot is dropped.

## New hooks (brief: "Hook 2 (new)", "Hook 3 (new)")
Picture is COM494 H3's own b-roll, the part of the frame above its burned caption enlarged 1.5x (so no English exists in them): H2 = the Part 8 fireworks (slowed 1.86x with frame blending), the packed standby crowd, then the white running shoes on park concrete; H3 = Hoka, On Cloud, Nike in rapid cuts, then the low-angle walk on the park's cobblestones. Dr. Brown bottom-left at the original PIP's size: Kie `kling/ai-avatar-pro` on a green keyframe of him (`gen/keys/K_final.png`, cut out with isnet from a generated portrait of the same man), the way COM494 made its own hook PIPs.

## Checks
`edit/checks.md`.

## Brief lines not followed, or followed differently (for Mica / the user)
1. Offer: the brief's evergreen offer (up to 40 % off, under $60, free shipping, 30 days) is used as written; the brand profile's current offer is still the 60 % holiday sale, so this cut is for launch after that sale ends, as the brief says.
2. Lower third "Podólogo" → "DOCTOR EN PODOLOGÍA" (table above).
3. Hook supers fitted to the original's boxes (table above).
4. "Remove any ... graphic that says Christmas": text and the end card done; Christmas dressing inside the b-roll stays (the brief also says to use the original's b-roll).
5. "about 3:10": 3:52-3:56 (Timing).
6. "Spanish landing page and headline needed if we have them" / Ad Copy (Meta): the brief's own Spanish ad copy is on the brief page; no Spanish landing page exists in the repo. Not part of the video.

## Spend
- Kie: 390.7 credits (cap 1,500; quoted about 350-400 before the jobs): lip-sync D1 24, D2 48, D3 16, D4 24, PIP 24 = 136; avatar H2 127.2, H3 91.6 = 218.7; keyframes 2 x 18 = 36 (both nano-banana-pro tries kept the office behind a green halo; the keyframe used is the second one cut out locally). Revana and VidLab: $0 (cannot pay; dispatcher brief).
- ElevenLabs: about 14,500 characters (20 voice-test clips, 154 takes). StefanBrain: 2 turns.

## Rebuild
`reference/COM494_H3_final.mp4` (Drive id above) → `python3 -m demucs --two-stems=vocals -n htdemucs -o build/demucs build/ref.wav` → `edit/transcribe.py` → `edit/capstates.py`, `edit/capbox.py`, `edit/capbox2.py`, `edit/capbox3.py` (+ the Brooks-shot patch noted in checks.md) → `edit/voicetest.py`, `edit/make_takes.py 581|582|583` (+ 584, 585 for eight lines), `edit/vo.py P7f=585` → `edit/timeline.py`, `edit/mix.py voice` → `edit/mk_lip.py`, `edit/lip_seq.sh D1 D2 D3 D4 PIP`, `edit/kie_task.py gen/av/jobs.json gen/av` → `edit/smooth.py conv D1 D2 D3 D4`, `av H2 H3`, `pip` → `edit/endcard.py` → `edit/render.py hook H1|H2|H3` → `edit/mix.py final H<n>` → `edit/final.sh` → `edit/sbs.py`. Fonts in `edit/fonts/` (Montserrat Bold from Google Fonts; the rest from `ads/video/fonts`). Media is not in git.
