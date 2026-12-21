# DECWK2-VID1-ES and DECWK2-VID2-ES: Spanish versions of the DECWK2 CWRC72 "GeneralHeavierLongDay" Hook2 ads

User (2026-12-21): "Can you translate these to spanish?" Skill: `.claude/skills/spanish-ads/SKILL.md` (no Spanish provided → StefanBrain).
No Notion card exists for DECWK2 / CWRC72 Spanish (board searched): delivered without a card.
Drive "DECWK2 Spanish (in review)": https://drive.google.com/drive/folders/111CPm21FzlglIr22ufO9iFOiKnFJy3cp (ORIGINAL_ files kept).
Review rows: https://claude.ai/artifact/SDqfxCRYqNgyitms2iK6ss#DECWK2-VID1-ES-v1 and #DECWK2-VID2-ES-v1 (Drive-linked: asset store full).

| ad | master (Drive) | SRT | length | voice | lip-sync |
|---|---|---|---|---|---|
| VID1 podiatrist scorecard | https://drive.google.com/file/d/14fMHcXRZcIfRik3-HrNcyAMtrAmrMfQ_/view | https://drive.google.com/file/d/15_PGYMn6xcojY9IZPAxx77NA2y560ecR/view | 169.7 s, same 5,090 frames | Sarah (F) | 10 shots, 38.3 s |
| VID2 voice-over explainer | https://drive.google.com/file/d/19mg-mp6o8eL2jetOUxLP4qh1QcQC9SFd/view | https://drive.google.com/file/d/1CQ8uvnUDsxB03nbgJdmlWTlaZMNvYEwU/view | 107.4 s, same 3,221 frames | Sarah (F) | none needed (no on-camera narrator) |

Masters 1080x1920 from 720x1280 originals (Lanczos + unsharp, text drawn at 1080). No picture slowed, no shot changed.

## Pipeline (`tools/`, run from this folder)
gdl.py (Drive download) → transcribe_ref.py → sentences.py → cuts.py → separate.py (Demucs) → run_ocr.sh → StefanBrain (stefanbrain/) →
voicetest.py → make_vo.py → fit.py → mix.py → numcheck.py → lip.py prep/seq/conv (VID1) → jumpscan.py → capboxes.py → topgfx.py →
cleanband.py → render.py (STILLS=... for test frames) → qa_english.py → sbs.py → gup.py (Drive) → rows.py.

## Words (StefanBrain, chat_d2487dd2bf104e5c9eb9e54a235a9aeb, project Comfortorthowear Launch)
Run 1 wrote both ads + graphics; run 2 tightened 13 VID1 lines after recording (and moved VID1-38 out of the podiatrist's first person:
"te devolvemos" → "te reembolsan todo"); run 3 tightened VID2 and merged 25+26 and 29+30. `vid*/edit/rows.md` has every line with its
first draft. Persona: plus-size / heavier women on their feet all day.
Changes in meaning (StefanBrain's, all to fit the slot or the claims list):
- VID1-35 drops "a 4.8 star rating" (not approved). VID1-33 drops "for a wide foot" (no wide-fit promise). VID1-14 "Comfy and plenty of
  us own a pair" → "Cómodos y populares"; scores said without "de 10" in VID1-14/22/24/28 (the pill shows /10).
- VID1-37 adds free shipping to the sticker, VO keeps "Por fiestas: 60% de descuento". VID2-24 drops "for a limited time"; VID2-26
  "No questions asked" → merged into "¿No te encantan? Los devuelves."; VID2-27 the 60% is no longer tied to "taking the guarantee" and
  becomes the holiday sale + free shipping; VID2-18/19 "any amount of weight/wear" → "bajo más peso" / "tras horas de uso";
  VID2-16 "fix this" → "había que cambiar esto"; VID2-21/28 "people" → "clientas".
Kept as in the English and flagged (StefanBrain and me): "1,200" survey women (VID1-01) and the scores, not on the approved claims list;
competitors named (New Balance, Brooks Ghost, On Cloud, Hoka Bondi, as in the picture); VID2-14 names plantar fasciitis as a cause.

## Graphics
Brand names now spelled correctly on the pills (the original wrote "N*w B*lance", "Br00ks Gh0st", "OnCl0ud", "H0ka B0ndi") and in
captions ("Hoka", "On Cloud" for "H0kas", "0nCl0ud"). Hooks: three lines at 80 px (original two/three lines at ~45 px at 1080), boxes
widened to cover the English. Sticker text: VID1 "OFERTA DE FIESTAS · 60% DE DESCUENTO / ENVÍO GRATIS · GARANTÍA DE 30 DÍAS" (60 px),
VID2 "60% DE DESCUENTO · ENVÍO GRATIS / GARANTÍA DE DEVOLUCIÓN 30 DÍAS" (60 px; StefanBrain's alternative line 1). Captions 86 px (VID1)
and 84 px (VID2), up from ~54 / ~51 px: floors over the original's look. Pills 62 px.

## Credits
Kie: 344 credits by balance (98,858.96 → 98,514.96), all lip-sync (volcengine): 296 logged for the 10 clips used, the rest from jobs of the overlapping retry runs that also completed. Lite mode was busy ~45 times; basic mode made 9 of the 10 clips. Cap was 2,000.
Revana: $0.05 balance, could not pay (the order's first generator). VidLab: $0.00. ElevenLabs eleven_v3: about 9,500 characters
(10 voice tests + 70 lines + 20 re-records). StefanBrain: 3 asks in one chat.

## Not confirmed
Voice by ear (Latin American accent, real-person feel). Basic-mode lip-sync checked on frames and the jump scan, not in motion by a person.

## v2 (user note 2026-12-21: "Can you make the borders for the text thinner? The text has a lot of white space in it. Can you watch the original video and ensure it is EXACTLY the same, but in spanish")
- Banners, stickers and pills: the original's face (Inter Tight Bold, tight tracking, matched letter by letter), its size (fitted to the English ink widths: hook 62-66 px, sticker 59-60 px, pills 66 px at 1080), one white box per line with the English line's height and place, hugging the text with the original's ~20 px padding (no more widened boxes).
- Captions: the original's size and outline: VID1 58 px Poppins Bold Italic, VID2 60 px Montserrat SemiBold, 3 px outline (was 86/84 px with 5-6 px). This overrides the house-style floors for these two ads at the user's word.
- Text the length of the English (StefanBrain run 4): VID1 hook "DE PIE TODO EL DÍA EN CUERPO / GRANDE, DOLOR A LAS 5"; both stickers "60% MENOS · REEMBOLSO 30 DÍAS / GARANTIZADO", red where the original is red. The stickers now carry the original's content only (60% + 30-day guarantee; no holiday or free-shipping words, which the VO still says).
- Rule written into spanish-ads SKILL.md step 6 + check 2 and house_style Precedence 2; feedback `.claude/skills/spanish-ads/feedback/2026-12-21_DECWK2-ES_text-exactly-like-original.md`.
- Full-size comparisons: `qa/fb1_cmp_*.jpg` (v1 vs original), `qa/fb1_v2_vid1.jpg`, `qa/fb1_v2_vid2.jpg` (v2 vs original).

## v3 (dispatcher relaying the user's decision, 2026-12-21: Spanish versions copy the original's brand spellings, "Copy the original")
- Brand names now written exactly as each original writes them (read at full size, `qa/brand_spellings.png`): VID1 pills and captions
  "N*w B*lance", "Br00ks Gh0st", "0nCl0ud" (one word), "H0ka B0ndi"; VID2 captions "H0ka", "H0kas", "0nCl0ud". SRTs the same.
  Title case leaves words starting with a digit alone (first VID2 render capitalised "0NCl0ud"; fixed and re-rendered).
- Masters and SRTs replaced in place on Drive (same links as above). Review rows #DECWK2-VID1-ES-v3 and #DECWK2-VID2-ES-v3; v2 rows
  marked superseded. Check sheet: `qa/v3_spellings.jpg` (original | v3). Only Skechers is ever blurred; none in these ads.
