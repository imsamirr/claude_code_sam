# COM578: COM55 in Spanish (3 openers, v1)

Card: https://app.notion.com/p/43923caff444813cad3becfc3de01f2f · Brief: https://app.notion.com/p/43923caff444802d9cf1ccefac9c692b · Strategist: Mica · Persona: seniors, women over 60 (Seniors angle).
Skill: `.claude/skills/spanish-ads`. Original: COM55 "Podiatrist Rates Safest Shoes For Seniors" (live Meta ad 120249091946750335, pulled with Atria analytics_ad_get; 1080x1920, 75.8 s). Study: `reference/REF_breakdown.md` (COM562's study of the same ad, re-checked on a 1 fps sheet, the hook at 4 fps and the ending frames).

Deliverables: `out/COM578-ES-A.mp4` (original silent opener, 1:31.6), `-B` (women over 60 warning, 1:33.6), `-C` (plantar fasciitis, 1:34.9), each with an .srt. Same body in all three.

## What changed and what did not
- **Picture = COM55's own picture**, same shots in the same order: opener (her pointing take + the whip), the six rivals on one continuous take, the Comfortwear reveal, the b-roll (insole glow, shoe, park walk, toe box arrows, sore feet, scale, slip test, garden), reviews screen, offer shots, chair shot, end card. Nothing added or dropped.
- **Doctor mouths the Spanish** in every on-camera shot: her own COM55 takes, re-mouthed with Kie `volcengine/video-to-video-lip-sync` (lite), mouth only (`edit/mk_lip.py`, `edit/lip_seq.sh`). Rivals S/H/N/B/V/O and the reveal (CW) are full frames; hooks B and C use the opener's pointing take ping-ponged, her face cropped and upscaled 2x for the model and pasted back with a feathered edge. Audio sent to the model is the doctor only (silence while the man names the brand), so her mouth stays closed on the brand names. Jump scan: the only jumps are COM55's own cut-out swaps. Outputs come back at 25 fps; the compositor resamples to 30.
- **Rival cut-outs**: COM562 v2's method (clean plate of her scrubs + sharp cut-out). Only Skechers keeps a blur (COM55's own blurred Skechers cut-out + the heel badge blurred); Hoka, New Balance, Brooks, Vionic, Orthofeet and Comfortwear show real logos (user: "Only shoe that needs logo to be blurred is Skechers"; this overrides the brief's "logo blurred" line). `$200` tag on the Orthofeet from "Doscientos dólares" (brief rule 8).
- **Captions** (v1.2, user on DECWK2-ES 2026-12-21: "ensure it is EXACTLY the same, but in spanish"): COM55's own size and look: TikTok Sans 52 px (measured on "Under $60"), white with a thin dark edge and soft shadow, no box, y 1385 on every shot, one line no wider than COM55's widest English caption (720 px; the Spanish is cut into 3-5-word chunks that fit, words unchanged), the score as its own caption ("2/10"). Rival names in COM55's own spellings (Skech*rs GoWalk, H0ka Bondi, New Bal*nce, Bro0ks, Vion1c, Orth0feet), as the brief asked (user, 2026-12-21: "Copy the original"). v1.1 had used 84 px and moved four captions off the subject; both undone.
- **English removed** without a blur: on the doctor shots by inpainting the burned caption (it sits on her plain scrubs/lap); on the b-roll and offer shots with a clean plate (`edit/capfill.py`: OCR box per frame, letters + soft shadow masked, Telea fill with real grain copied from the picture above); on the reviews screen from nearby frames aligned by homography (`edit/revfill.py`; the caption is fixed while the screenshots scroll).
- **Offer** (brief rule 9): 60% off, free shipping, HSA/FSA, 30-day money back only. COM55's "Under $60", "40% off" and the 45-day seal are gone: the seal on the chair shot is replaced by a gold seal in the same design and place, "GARANTÍA DE / REEMBOLSO / DE 30 DÍAS"; the brief's "60% DE DESCUENTO / ENVÍO GRATIS / ELEGIBLE HSA / FSA" badges were in the first render and are out of the delivered one: COM55 has no offer badges (house_style precedence 3 > the brief); the voice, captions, seal and end card carry the offer. No price for Comfortwear, no holiday words.
- **End card**: COM55's card, English letters inpainted on its soft ground, Spanish on top in the same places and style: "APROVECHA / LOS DESCUENTOS", banner "60% DE DESCUENTO", gold seal (30 días), round "ENVÍO / GRATIS" badge, "RECOMENDADO POR MÉDICOS", and a red pointer to the link (brief part 8). Labels not in the brief's Spanish are StefanBrain's (`stefanbrain/endcard_labels.md`). The "Comfort Wear" logo is the brand mark and stays.
- **Supers** (openers, v1.2): COM55's title box measured and copied (white, x 112-971, y 393-570, radius 16, black bold ~72 px, 2 lines). The brief's supers needed 3 lines at that size, so StefanBrain fitted them to 2 lines of at most 23 characters (`stefanbrain/endcard_labels.md`): A "Podóloga Califica Tenis / Más Seguros Para +60", B "Podóloga: Peores Tenis / Para Mujeres De +60", C "Tenis Que Empeoran / Tu Fascitis Plantar".

## Voice
- Doctor: ElevenLabs eleven_v3, stock voice **Laura** + "[warm, natural Mexican Spanish accent]" (`edit/voicetest.py`: 5 female voices x 2 tags; 204 Hz vs COM55's doctor ~190-203 Hz, every word heard; the voice COM498 shipped with). Not confirmed by ear.
- Brand names (man): stock voice **Brian** (93 Hz vs COM55's man 99 Hz), no accent tag. Hoka written "Hóhka" for the voice; the take used transcribes "Hocabondi" (HOH-kah). Brooks reads "Brux" (the Spanish way).
- One take per line, pauses capped, tempo per line toward 195 wpm within 1.08-1.22 (`edit/make_vo.py`, `vo/vo_report.json`). Whisper medium on every final take (`vo/words_check.txt`): all words match; differences are digits for spelled numbers. Retakes: O ("una posición" → "la"), P7a (dropped "la").
- Numbers spoken in words ("quinientas mil", "sesenta por ciento", "doscientos dólares", "treinta días"); HSA/FSA spelled in Spanish letters. Comfortwear sent as one word.
- Not confirmed by ear: accent (no Castilian "th"), and P7f "duelan": Whisper writes "duelen" on all four takes (could be the transcriber).

## Timing (user's decision 2026-12-21: "Keep 92-95 s", no trim)
The brief asks for 76-85 s. At a natural pace (≤ 195 wpm, voice tempo up to 1.22) the brief's Spanish needs 88.8 s of body: A 1:31.6, B 1:33.6, C 1:34.9. Nothing was cut or rewritten. Getting to 85 s needs StefanBrain to trim about 8 % of the words (Mica's OK).
Picture stretched to the Spanish (COM55 source → factor): rivals S x1.27, H x1.24, N x1.36, B x1.13, V x1.13, O x1.17 (lip-synced, so the mouth follows); reveal unchanged. B-roll: 43.50-44.80 x1.30, 45.73-48.03 x1.32, 48.03-52.17 x1.07, 52.17-54.60 x1.04, 54.60-57.37 x1.16, 57.37-59.87 x1.31, 59.87-62.77 x1.13, reviews x1.37. Offer shots 65.40-66.63 (x1.58), 68.00-69.47 (x1.99) and the chair shot 69.47-72.63 (x2.12) play at 0.8x and bounce (ping-pong) instead of crawling in slow motion; the tie-dye shot 66.63-68.00 is trimmed to 0.8 s. Music: COM55's stem, lengthened by repeating 12-60 s with 1.5 s crossfades, its last 3.2 s on the end card.

## Reference-match gate (usage_budget.md, 2026-12-21)
`qa/side_by_side.md` + `qa/sbs_1_open_rivals.jpg`, `qa/sbs_2_reveal_broll.jpg`, `qa/sbs_3_offer_end.jpg` (COM55 top row, ours bottom, beat-matched).

## Brief lines not followed (for Mica)
1. Rule 3 "Final length about 76 to 85 seconds": 92-95 s; the Spanish at a natural pace needs it. The user decided on 2026-12-21: "Keep 92-95 s".
2. Rule 4b / Part 1-6 "logo blurred": only Skechers blurred (user rule; house_style precedence 2).
4. Openers A/B/C supers: StefanBrain's 2-line versions instead of the brief's longer capitals, so they fit COM55's box at its size (user: text EXACTLY as the original).
5. Part 8 "On-screen badges: 60% DE DESCUENTO, ENVÍO GRATIS, ELEGIBLE HSA / FSA": not built (COM55 has no offer badges; precedence 3). GARANTÍA DE 30 DÍAS is on the gold seal, as in COM55.
6. Rule 5 / openers B-C "Regenerate every doctor clip ... warning look": her own COM55 takes re-mouthed, not regenerated (spanish-ads step 5; regenerating changed the doctor on COM391); B and C keep her smiling pointing take.
7. Rule 6 "neutral US Spanish": Latin American (Mexican-accent) voice (user rule 2026-12-09).
8. Part 7 "the doctor alone full screen for Comfortwear 10/10": COM55 shows the Comfortwear cut-out on her chest there; kept as COM55.

## Rebuild
1. `reference/COM55_notion.mp4` (Atria URL in this README's history / analytics_ad_get), `python3 -m demucs --two-stems=vocals -n htdemucs` → `build/demucs/htdemucs/com55`.
2. Cut-outs: Kie URLs in `../com562/gen/cut*/_kie_log.json` → `stock/clean/g_*.png`, `python edit/key_cut.py`.
3. Voice: `python edit/make_takes.py 578` (+ retakes 579-581), `python edit/make_vo.py`, `python edit/words.py`.
4. Lip-sync: `python edit/mk_lip.py`, `bash edit/lip_seq.sh S H N B V O CW HB HC`.
5. Clean plates: `python edit/capfill.py`, then `save_into_clean()` in `edit/revfill.py`.
6. `python edit/build.py body`, `python edit/build.py opener A|B|C`, `python edit/build.py mux A|B|C`. Checks: `edit/checks.md`, `python edit/qa_english.py A`.
Media is not in git.

## Spend
- Kie: 432 credits (cap 1,500), from each job's creditsConsumed: lip-sync S 48, H 48, N 56, B 48, V 48, O 56, CW 56, HB 32, HC 40. No retries needed.
- Revana: $0 (balance $0.05, empty). VidLab: $0.
- ElevenLabs: ~5,500 characters (voice tests 20 clips, 31 takes, 15 retakes).
- StefanBrain: 1 turn (end-card labels).

## Revision 1 (v1.3, 2026-12-22): user notes on v1.2 (timestamps in opener B; body shared)
1. "0:44, why is $200 appearing on a red tag?" → tag removed (COM55 has none); caption "Doscientos dólares" as COM55.
2. "1:16, there's a weird glitch happening around the text here" → reviews screen: the homography fill from other frames tore the review text; now filled from the same frame only (`edit/revfill2.py`), frames 1884-1961 (the v1.2 range also missed the last frame before the cut). Checked with a 5 fps strip through the shot and OCR on B.
3. "0:25 new balance looks like its missing a sole?" → the black-soled cut-out vanished on her navy scrubs; new grey/white New Balance with a full white sole like COM55's (`gen/cut3`, Kie nano-banana-pro, 18 credits; keyed to `stock/clean/nb32.png`).
4. "Can you make the text captions bit bigger" → 64 px (was COM55's 52), same face, edge, shadow and position; one line, chunks ≤ 890 px.
Rules: `.claude/skills/spanish-ads/SKILL.md` (lines 21, 56, 61, 78, 88, 95) and `feedback/2026-12-22_COM578_v12-notes.md`. Kie total now 450 credits.

## Revision 2 (v2, 2026-12-23): Mica's three review notes on v1.3 A, applied to A, B and C
1. 0:05 "can we make the podiatrist's voice a little deeper in all the variations? right now she sounds too young" → doctor voice is now ElevenLabs stock **Charlotte** + "[warm, natural Mexican Spanish accent]" (`edit/voicetest2.py`: 10 voices x 2 tags against COM55's doctor, 192.6 Hz median; Charlotte 169 Hz in the test, 167 Hz body median on the final lines = 2.4 semitones under the original doctor, 3.4 under v1.3's Laura; spectral centroid 1,551 vs the original's 1,557 Hz). Four takes per line (seeds 590-593), picked by exact words then pitch (`edit/score_takes.py`, `gen/vo/scores.json`); every line within 1.1 st of her median except the offer line P8b (+1.9 st). Tempo capped at 1.10x (was up to 1.22). "hinchen" is sent to the voice as "inchen" (she sounded the h); caption unchanged. Not confirmed by ear: accent, "duelan" (Whisper: "duelen"), "envío gratis" (Whisper: "en biogratis" on the take used). Male brand names: Brian again (new takes).
2. 0:11 "the podiatrist looks glitchy" → her footage was stretched and converted by repeating frames: 335 of 1,266 doctor frames in v1.3 A were repeats (26.5 %; COM55 itself 21.8 %). Now `edit/smooth.py` + `edit/mk_lip.py`: burned captions painted out first (`build/ref_clean.mp4`), COM55's repeats dropped, stretch + motion interpolation to 25 fps, Kie lip-sync 1:1, one interpolation to 30 fps (`gen/lip/*_30.mp4`, `build/hook_*_30.mp4`, `build/open_30.mp4`). Master A doctor section: 62 of 1,407 frames (4.4 %). Jump scan: only COM55's own take changes. The whip into the first rival uses COM55's own frames (interpolating it smeared the English title).
3. 0:17 "podiatrist looks glitchy at the chest zone again. Can we fix when this happens at any time of the ad?" → `patch_rival` is COM562 v3's: one sharp frame of her alone, aligned and grade-matched once per clip, only on the edge the new cut-out leaves; all seven cut-outs are static layers (Skechers = a static lift of COM55's own cut-out, logo and heel badge blurred). Checked on full-size chest crops, 6 consecutive frames in each of the 7 doctor shots.
Not changed: b-roll, reviews screen, offer shots, end card, captions (64 px), supers, words. The b-roll is still stretched by frame repeat (factors in `python edit/build.py plan`); it was not interpolated because motion interpolation on hands and walking can add artefacts of its own.
Lengths: A 1:32.0, B 1:33.9, C 1:35.7 (C is 0.7 s over the user's 92-95 s: its hook line is no longer sped up to 1.22x).
Checks: loudness -15.3 LUFS; OCR on B: brand caption "H0ka Bondi" and the reviews-screen footage text only.
Rebuild adds: `python edit/smooth.py clean` before `edit/mk_lip.py`; after the lip jobs `python edit/smooth.py conv S H N B V O CW`, `opener`, `hook HB HC`. Old job log: `gen/lip/_log_v1.json`.
Spend: Kie 480 credits (cap 1,200): lip-sync S 40, H 56, N 56, B 48, V 48, O 56, CW 56, HB 32, HC 40 + HC again at the calmer pace 48. Revana $0 (balance $0.05, cannot pay a lip-sync job). VidLab $0. ElevenLabs about 12,500 characters (20 test clips, 4 x 25 takes). Atria 1 credit (pulling COM55). StefanBrain: none (no words changed).
Rules: `.claude/skills/spanish-ads/SKILL.md` step 3 ("The voice's age fits the person on screen ..."), step 5 ("No repeated frames on a speaking shot ..."), checks 10 and 11; `feedback/2026-12-23_COM578_r2-voice-too-young-glitchy-chest.md`.
