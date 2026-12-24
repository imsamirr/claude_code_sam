# COM579: COM472 H1 in Spanish, 3 hooks (v1)

Brand: ComfortWear. Card: https://app.notion.com/p/43f23caff44481a38598d329392332b3 · Brief: https://app.notion.com/p/43923caff44480389922da2f96379e46 · Strategist: Mica · Persona: plus-size women (200-250+ lb) on their feet all day; viewers US Hispanic / Latin American.
Skill: `.claude/skills/spanish-ads`. Original: COM472 H1, the live English ad (720x1280, 130.3 s), study in `reference/ORIGINAL_breakdown.md`.
Note: `ads/video/projects/com472` in this repo is a different ad (the Pixar nurse story that carried the same code); the live COM472 H1 was cut by another editor, so this version is built from the finished MP4.

## Words on the card (quoted)
- Mica, brief comment, 2026-12-17: "Translate this ad to spanish + create 2 new hooks to test"
- Samir, brief comment, 2026-12-18: "Reference video for the Spanish translation: COM472 H1, the live English ad (TOFV1_RE1, Meta ad ID 120251182880920335; Dec 11–17: $467 spend, 9 purchases, 1.77 ROAS)."
- Brief callout: "LANGUAGE RULE: neutral, colloquial Latin American Spanish (US Hispanic audience). NEVER Spain Spanish." ... "Do not translate or reword anything yourself: copy the VO and Super lines below exactly."
- Brief: "3 videos (H1, H2, H3): different hook, same body." · "Same format and resolution as the reference, MP4, ~2:05–2:20." · "Keep its structure, cuts, pacing, AI scenes, animations and footage. No new UGC." · "Where someone speaks on camera (including the presenter in blue scrubs), dub in Spanish and lip-sync." · "Replace every burned-in English caption with the Spanish Super: same white pill style, position and phrase-by-phrase timing. No English text may remain visible." · "Replace the holiday 60% OFF / HSA-FSA end card with the evergreen offer: HASTA 40% OFF, MENOS DE $60, ENVÍO GRATIS, GARANTÍA DE 30 DÍAS." · "Say and show only \"Comfortwear\"." · "Spanish runs longer than English: trim pauses or speed the VO up to 1.1x, never cut lines."
- No comment on the task card itself. The card names the hooks (H1 = the original's opening, H2 and H3 new openers from existing footage), so all three were made; the dispatcher's fallback (H1 only) was not needed.
- Standing user rules applied (dispatcher brief, verbatim): "change the voiceover to sound like someone from latin america rather than someone from Spain" / "ensure that the avatar is mouthing the lines in spanish and not english. That's crucial" / "watch the original video and ensure it is EXACTLY the same, but in spanish" / "Copy the original" (brand spellings) / "Can you make the text captions bit bigger".

## Deliverables (`out/`, 1080x1920, 30 fps; source is 720x1280, enlarged with Lanczos, Spanish text drawn at 1080)
| File | Hook | Length |
|---|---|---|
| COM579_H1_v1.mp4 + .srt | the original's opening, in Spanish | 2:18.7 |
| COM579_H2_v1.mp4 + .srt | "Si pesas más de 200 libras..." | 2:19.0 |
| COM579_H3_v1.mp4 + .srt | "¿Eres mujer de talla grande y al final del día...?" | 2:18.0 |

## What changed and what did not
- **Picture = COM472 H1's own picture**, every shot in the original's order from 5.4 s on (the body is the same in all three). Nothing added, nothing dropped, no new footage.
- **Voice**: the brief's Spanish, word for word (`edit/lines.py`, `edit/rows.md`). ElevenLabs eleven_v3, stock voice Charlotte with a Mexican-accent tag (`edit/voicetest.py`: 13 stock voices against the original speaker, 207 Hz median; Charlotte's takes sit at about 175 Hz, 2.9 semitones under her, never above; the voice COM578 r2 moved to after "sounds too young"). Six takes per line (three calm, three brisk), the shortest take whose Whisper-medium transcript matches the brief and whose pitch is within 1.6 semitones of the voice's median (`edit/select_takes.py`, `gen/vo/picked.json`). Tempo 1.10x (the brief's ceiling). Sent to the voice: "Comfortwear" as one word, Hoka as "Hóhka(s)" (heard as "joca/hoca"), numbers and prices in words, "hinchan" without the h. Not confirmed by ear: accent and naturalness.
- **Timing** (`edit/plan.py`): each Spanish sentence sits on its own original sentence; where the Spanish is longer the picture of that sentence is slowed just enough by repeating frames (b-roll only), never cut. Factors over 1.02: P1a 1.16, P1b 1.24, P1c 1.04, P1e 1.16, P2a 1.18, P2b 1.09, P3a 1.24, P3b 1.12, P3c 1.05, P3d 1.52 ("Esto fue lo que pasó", a 0.8 s shot), P4a 1.06, P4b 1.24, P4c 1.13, P4f 1.21, P5a 1.30, P5b 1.12, P5c 1.17, P5e 1.08, P6b 1.06, P6c 1.14, P6d 1.06. Body 117.1 s → 127.1 s before the end card. End card held 5.4 s (original 10.1 s: 8 s of it music only), so the total stays inside the brief's 2:05-2:20.
- **Presenter mouths the Spanish** in all three hooks: her own take, stretched to the Spanish with motion interpolation (no repeated frames), face crop to Kie `volcengine/video-to-video-lip-sync` (mouth only), pasted back on its own frame, one interpolation to 30 fps, split at the background cuts (`edit/hooks.py`). Never regenerated.
- **Captions**: one Spanish label per original caption state, changing on the very frame the English one does, same place, same look (white rounded label per line, black TikTok Sans ExtraBold, matched letter by letter). Size: 1.2x the original's 78 px on 71 of 94 captions; the rest between 1.08x and 1.32x where that is what covers the English label under it (the original's captions already fill the frame's width, and Spanish runs longer). Words = the brief's VO, split over the states (`edit/chunks_auto.json` + `edit/chunks_override.json`). "Sk*chers" copied from the original's captions; "Comfortwear" as the brief writes it.
- **English removed**: every English label sits under its Spanish label; the few edges a Spanish label does not reach are filled from the same frame (whole English label treated as unknown, Telea). No blur box anywhere.
- **Title** (first seconds of each hook): the original's two white boxes, black line + red line, Open Sans ExtraBold. Wording fitted by StefanBrain to the original's line lengths (`stefanbrain/titles_endcard.md`).
- **Offer** (brief): the "60% OFF" + "FREE SHIPPING" overlay is rebuilt as "HASTA 40% OFF" + "ENVÍO GRATIS" ribbon in the same style and place. The original's overlay is burned over the hand-flexing-the-sole shot, so the clean first second of that shot plays forward and back under the Spanish overlay while the offer line is spoken (5.7 s).
- **End card**: the original card's layout without the Christmas art (one Kie nano-banana-pro edit of the original frame for the clean shoes plate), carrying only the brief's four elements: HASTA 40% OFF, MENOS DE $60, GARANTÍA DE 30 DÍAS (seal), ENVÍO GRATIS (badge). No HSA/FSA, no holiday words.
- **Logos**: only Skechers blurred. The original already blurs the S on the shoe; the readable Skechers box behind the hands in the same shot (9.4-10.8 s of the original) is blurred as well. Hoka, Brooks, New Balance stay sharp.
- **Music**: the original's bed (Demucs stem) at its original level under the voice, lengthened by replaying about 13 s from 70 s with a 1.5 s crossfade so the end-card music lands on our end card; never slowed. Sound effects inside the stem keep their original times, so a few no longer sit on their cut.

## Hooks
- H1: original 0-5.4 s → 6.2 s. Title "SI ERES TALLA GRANDE, / ESTO ES PARA TI", then captions "Probamos tenis reales / en cuerpos reales, / no en corredoras."
- H2 (6.5 s): Hoka walking indoors (2 shots, original 13.1-15.4 s) → the Hoka Bondi unboxing (5.4-6.9 s, at 0.83x speed) → sore feet (41.1-42.1 s) → presenter over the caliper shot (2.2-3.5 s) on "Y lo comprobamos." Title "¿PESAS MÁS DE 200 LB? / NO AGUANTAN TU PESO".
- H3 (5.5 s): sore feet (41.1-44.2 s) → presenter over the caliper shot and the next shot of her take (2.2-4.5 s) on "No eres tú, son tus tenis." Title "¿NO AGUANTAS LOS PIES? / SON TUS TENIS".

## Decisions for the user / Mica
1. **Offer**: the brief asks for the evergreen offer (up to 40% off, under $60, free shipping, 30-day guarantee); the user's standing offer is the Holiday Sale 60% off. Built as the brief says because the card is marked "Ever green"; say if it should carry 60% instead (voice line P7c, the overlay and the end card change).
2. **Captions vs "Supers"**: the captions are the voice-over's own words phrase by phrase, as in the original (user: "EXACTLY the same, but in spanish"; COM578 did the same). The brief's shorter Super lines are used only for the hook titles.
3. **Caption size**: 1.2x on most captions, 1.08-1.32x on 23, so every English label is covered without a blur or extra white box. A single size would need either English edges painted out on moving footage or boxes with empty white space.
4. **H2 title line 2**: "NO AGUANTAN TU PESO" (StefanBrain's alternative, the voice's own words) instead of its first pick "$150+ Y NO AGUANTAN".
5. **H2 adds one existing shot** the brief's list does not name (the Hoka Bondi unboxing) so the line "esos tenis de más de $150" has a matching picture without slow motion.
6. **Length** 2:18-2:19, inside the brief's range, with the end card shortened to 5.4 s.
7. **Claims to look at in the brief's own words** (kept word for word, not changed): "Más de 500,000 mujeres de talla grande" (the approved figure is 500,000+ customers, not plus-size women; the English original says the same), "Las cinco terminaron sin dolor" / "no duelen los pies" (as the English).
8. StefanBrain's read of the brief's Spanish (nothing changed): no Spain usage; a few literal turns ("bajo nuestro peso", "ya hicieron el cambio", "pero mis Hokas también al principio") listed in `stefanbrain/titles_endcard.md`.
9. Four captions carry a lone short word on one line ("Y la punta angosta / no", "Prueba Comfortwear / sin", "de / Sk*chers y Orthofeet", "y cada / par se aplastaba") because that line covers a line of the English label under it.
10. File names: `COM579_H{1,2,3}_v1.mp4` (the Frame.io naming); the card's long naming convention is not used.

## Spend
- Kie: 114 credits of the 1,200 cap (lip-sync H1 48, H2 24, H3 24; end-card plate 18). Quoted before each job. No retries.
- Revana $0 and VidLab $0 (neither can pay a job, per the dispatcher; Revana also has no lip-sync of an existing clip). Voice on ElevenLabs: about 27,000 characters (13 test clips, 9 pace tests, 234 takes).
- StefanBrain: 1 turn.

## Rebuild
`reference/COM472_H1_atria.mp4` (Atria link in the brief comment) → demucs two-stems → `edit/ocr_ref.py` (x3) → `edit/states.py` → `edit/states2.py` → `edit/voicetest.py` → `edit/make_takes.py <seed>` (579-581 calm, 679-681 brisk) → `edit/select_takes.py` → `edit/plan.py` → `edit/render.py H1 --alloc` → `edit/plan.py` → `edit/hooks.py src H1 H2 H3` → `edit/lip_seq.sh H1 H2 H3` → `edit/hooks.py paste H1 H2 H3` → `edit/render.py <V>` → `edit/mix.py H1 H2 H3` → `edit/qa.py <V>`. Media is not in git.

## Delivery
Drive folder "COM579 - COM472 Spanish (in review)", id `1I4t90lRQdyg0Zy0jsIIz8rSOD6r980sP`: COM579_H1_v1.mp4 (148,385,423 bytes), COM579_H2_v1.mp4 (145,573,722), COM579_H3_v1.mp4 (145,728,508) and the three .srt files. Frame.io upload and Frame Link are the dispatcher's (frameio.md → Who does what). Checks: `edit/checks.md`.
