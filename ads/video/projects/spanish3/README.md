# SPANISH3: Spanish versions of COM454_HO3, Favorite Shoes For Seniors, Favorite Shoes For Traveling

Notion: https://app.notion.com/p/43023caff444811da4dcc0005091a9e3 · Drive (masters + SRTs): https://drive.google.com/drive/folders/1XziUC_dCv5LPggLcJe7DB07BzAODqX51
Skill: `.claude/skills/spanish-ads/SKILL.md` (+ feedback 2026-12-08: no Spanish provided, StefanBrain writes it).

## What was made
| ad | master | length | voice | captions |
|---|---|---|---|---|
| COM454_HO3 | `com454_ho3/out/SPANISH3_COM454_HO3_ES_final.mp4` | 87.5 s (same frames as the original) | Laura (female) | 56 |
| Seniors | `seniors/out/SPANISH3_Seniors_ES_final.mp4` | 149.0 s (same frames) | George (male) | 101 |
| Traveling | `traveling/out/SPANISH3_Traveling_ES_final.mp4` | 169.9 s (same frames) | George (male) | 136 |

Picture = the original file frame for frame (no shot added, dropped, swapped or slowed; no span stretched). Music + effects = the original's own stem (Demucs). Only the voice and the text changed.

## Pipeline (run from this folder)
get_ref.py → transcribe_ref.py → sentences.py → ocr_ref.py (run_ocr*.sh) → cuts.py → separate.py → elements.py (every caption: words, lines, box, frames, style) → StefanBrain (stefanbrain/) → voicetest.py → make_vo.py → mix.py → render.py (+ gfx.py, gfx_specs.py: titles, banners, bubble, stickers, end cards) → deliver.py → qa_english.py → checks.py → docs.py.

## Words
All Spanish by StefanBrain (chat_26157498c0e049deb171e789426990d2; runs in stefanbrain/). Run 1 wrote everything; I checked each line against the English and sent back: English left in graphics ("60% OFF", "SALE", website bar, "Dr."), 56 lines too long for the picture (the Spanish ran 20-28 % longer; StefanBrain shortened them to word limits), and three lines that read unnaturally (SEN03, TRA34, TRA35). `<k>/edit/rows.md` shows each line with its first draft.

### Where the Spanish differs in meaning from the English (all from the shortening, judged minor)
- SEN03 drops "soft" and "under weight" (keeps wide toe box, firm arch that doesn't give way, stretch knit).
- SEN07 "Con sobrepeso, ..." drops "an older woman" (the persona is clear from the picture and the line before).
- SEN22 "en el trabajo" for "on cafeteria duty"; SEN25 "viajes" for "holiday travel" (holiday dropped).
- SEN15 drops "actually"; SEN17 drops "own"; SEN19 "funciona perfecto" for "works so well".
- TRA05 drops "So"; TRA09/TRA10 drop "long"/"uphill steps" -> "Caminatas en Italia" / "Cuestas en Lisboa".
- TRA23 "tracción sobre mojado" for "a non-slip grip for wet surfaces"; TRA24 "resbalosos" (slippery) for "wet".
- TRA33 adds "la ciudad" ("exploring the city"); TRA35 "No les dolían nada" ("didn't hurt at all").
- COM06 keeps the loanword "memory foam" (common in US Spanish; it is the one English term in the Spanish copy).

## Offer and claims
- Stale offer in the originals (changed by StefanBrain with the smallest change, per the skill):
  - Traveling VO "on sale for Black Friday" -> "oferta navideña" (TRA38).
  - Traveling end card "BLACK FRIDAY / sale is here / 60% OFF + 2 FREE GIFTS / 45 DAYS" -> "VENTA NAVIDEÑA / ya disponible / 60% DTO. / 30 DÍAS"; the 2 free gifts were dropped (not confirmed as current).
  - COM454 website bar "UP TO 40% OFF" -> "HASTA 60% DE DESCUENTO". The rest of that product-page screenshot (0-16 s) is footage and still says "Early Black Friday Sale discount applied", "EARLY BLACK FRIDAY - LIMITED STOCK", "Ships by Nov 13" in small print: reported, not changed.
- Live offer: the site (comfortorthowear.com) answered with a bot check; not worked around. The offer used is the brief's: Holiday/Christmas Sale, 60 % off, free shipping, 30-day guarantee.
- Claims in the English originals, translated as they are and reported (StefanBrain flagged them too): COM02 "medical-grade, pain-relieving"; COM05 a named doctor "Dr. Sarah Adams" (a character; CLAUDE.md bars named real doctors); COM10 "500,000 healthcare workers" (approved claim is 500,000+, the "healthcare workers" qualifier is not); COM11 "under $60" (price not confirmed); SEN20 pressure off knees and lower back; SEN24 slip on without bending (StefanBrain: older customers report the sock collar is tight); SEN25 "pain-free mobility"; SEN30 refund "if her feet do not feel completely relieved"; TRA14 "cheap shoes like Skechers"; TRA17 named competitors "breaking down by day two"; TRA24/TRA30 no slips or falls; TRA35/TRA36 "their feet didn't hurt".

## Voice (edit/voice.md per ad)
Tested 5 ElevenLabs stock multilingual voices per ad (the key cannot read the voice library, so no native-Latino library voice could be tried), chosen by measurement: COM454 Laura (pitch movement closest to the original, every word transcribed), Seniors and Traveling George (pitch closest to the male presenters, every word transcribed). **Not confirmed by ear**: whether they sound native US-Latino and like a real person needs a listener.
Timing: Spanish sentences start where the English ones did; sped up to at most 1.15x where needed (COM454 13/16, Seniors 29/31, Traveling 31/41); the latest any sentence starts after its English one is 0.93 s. Numbers and HSA/FSA are spelled for the voice ("sesenta por ciento", "H S A").

## Text
- Captions: every English caption replaced by the Spanish words said in the same part of the sentence, same place, line count, colour, label/outline and timing; labels grow sideways when the Spanish is longer; font reduced only where it would not fit the frame (COM454 2, Traveling 13 captions; list in build/es_elements.json).
- Graphics rebuilt in Spanish in the original's design: COM454 title box, website bar, lower third ("Dra. Adams, DPM / MÉDICA PODIATRA"), "60% DESCUENTO" sticker, "ENVÍO GRATIS" burst, Christmas end card (headline, ticket, OFERTA ribbons, seal, shipping badge, incl. its animated intro); Seniors comment bubble, holiday banner, two "60% DESCUENTO" stickers, gold 30-day seal, end card; Traveling sticker + "ENVÍO GRATIS" corner ribbon, end card.
- Design differences to know: the seal and the shipping badge are redrawn whole (same shape and colours, Anton/Montserrat type); the end-card headline uses Montserrat Black instead of the original's brush script; the "OFERTA" ribbons scroll in my own spacing.
- English left on screen (edit/checks.md, check 3): only text printed in the footage (website screenshot, FSA card, calendars, DECEMBER block, shoe boxes, whiteboard, brand logos), plus one frame (33 ms) at Traveling 128.2 s where "all day" pops in blurred.
- Lip movement: all three presenters speak English on camera (COM454 0-24 s, Seniors hook and doctor sections, Traveling PIP throughout); no lip-sync was asked.

## Credits
ElevenLabs eleven_v3: about 14,000 characters (15 voice tests + 88 sentences + 55 re-records). StefanBrain: 4 asks in one chat. No Kie/Atria generation.

## Blockers
- Review platform asset store full (1.0 GB of 1.0 GB): the review copies (ads/video/review/media/SPANISH3-*-ES-v1.mp4) could not be uploaded; nothing was deleted there.
- comfortorthowear.com bot check: offer not confirmed on the live site.

## 1080x1920 versions (user note 2026-12-08: "kind of blurry, can you upscale it?")
The originals are 720x1280 at 1.4-2.2 Mbps. `run_1080.sh` (render.py with UPSCALE=1.5) enlarges the finished frame (Lanczos + light unsharp) and draws the Spanish captions at 1080; same mix. Files `*/out/SPANISH3_*_ES_final_1080.mp4`, in the same Drive folder beside the 720 masters. Spot-checked on 5 frames per ad; the full checks (OCR, cut list) were run on the 720 masters only. Graphics (end cards, stickers, banners) are enlarged with the picture, not redrawn.

## v2 (user note 2026-12-08: "Only 1 issue was the blur effect that you left on the Traveling Spanish ad where we can visibly see the blur")
All three re-rendered (`run_v2.sh`: 720 + 1080 in one pass) and replaced in Drive under the same names; review copies `SPANISH3-*-ES-v2`.
- Outline captions (Traveling, Seniors hook): `cleanband.py` clean plate from other frames (Traveling: 26 % of the letter pixels came from other frames, the rest grain-matched spatial fill), Spanish with the original's soft shadow and the English caption's width.
- COM454 hook dark labels: letters inpainted inside the label (no English ghost), label kept inside the frame; lower-third box inpainted.
- "DESCUENTO" on the 60 % stickers: clean white pill. Seniors banner: redrawn with its dark glow.
- Check 8 (`qa_cover.py`): no caption on footage scores as a soft patch in any of the three; worst six of Traveling looked at at full size, clean. A faint soft area can remain where a short Spanish caption replaces a much wider English one over moving b-roll.
