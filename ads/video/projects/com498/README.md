# COM498 OCTWK4_VID4_JACK_GeneralOverweightParkDay SPANISH (v1)

Card: https://app.notion.com/p/43923caff444812cb649d841eaeb2844 · Brief: https://app.notion.com/p/42923caff44481cea2c4dc733abb2c68 (Strategist Mica, Evergreen)
Skill: `.claude/skills/spanish-ads`. Original: `2026s_Favorite_Shoes_For_Disney_Trips_4_SOURCE.mp4` (Drive DISNEY4 folder 1AwVt-kfz6Sj2BSa1MoplW_3I4XZuwX32), 720x1280, 136.4 s, 50 cuts, ~190 wpm, one female voice (the podiatrist). Study: `reference/ORIGINAL_breakdown.md` (DISNEY4 `reference/REF_breakdown.md` covers the same ad).

Two videos, as the brief asks:
- **COM498-H1-ES** = the original, same shots in the same order, Spanish voice and text (2:54.5).
- **COM498-H2-ES** = the same with the original hook (0:00-0:16.4) replaced by a new Spanish opener on three AI shots, and the card's H2 first line for the doctor (2:50.1).

## Words
- The card's Spanish word for word (StefanBrain copy, per the card). Nothing was translated, tightened or rewritten. `edit/script_es.py` and `edit/rows.md` map every sentence to the English span it replaces.
- Two labels not on the card were written by StefanBrain (project Comfortorthowear Launch, chat chat_f31c64d3e72f496395e9c6675a264ee2): "LA ESPUMA SE APLASTA" (FOAM FLATTENS) and "TU ARCO CAE" (ARCH DROPS).
- Persona: the plus-size woman planning a Disney trip (Everyday User).
- Claims: everything on the card is on the approved list (60% off, free shipping, HSA/FSA, 30-day money back, podiatrist-recommended). The original's "For Black Friday only", "free gifts" and "UP TO 60%" are gone from the voice and screen.

## Voice
ElevenLabs eleven_v3, stock voice Laura with a "[warm, natural Mexican Spanish accent]" tag, chosen by measurement from four voices × two tags (`edit/voice.md`). It is not confirmed by ear. One take per sentence, 1.12x tempo (rubberband).

## Timing (decision for the strategist)
The card's Spanish is 568 words. At a natural Spanish pace it runs ~185 s of speech; the original picture is 136 s, and the brief asks for 2:15-2:30. Nothing was cut or rewritten (skill rule and card rule). The picture is slowed per beat (`edit/timeline.py`; groups of 1-4 sentences anchored to their English spans). H1 lands at 2:54.5 and H2 at 2:50.1.
Slowed spans (H1, source seconds → factor): hook 0-16.4 ×1.27 · doctor 16.4-23.1 ×1.05 · 23.1-36.4 ×1.20 · 36.4-48.6 ×1.38 · 48.6-60.3 ×1.34 · 60.3-65.2 ×1.23 · 65.2-71.6 ×1.26 · 71.6-83.1 ×1.35 · 95.4-104.8 ×1.47 · 104.8-113.2 ×1.42 · 120.6-127.7 ×1.25 · 127.7-136.4 ×1.64 (closing line, the card's extra "Toca el botón aquí abajo" and the end card). 83.1-95.4 and 113.2-120.6 are unchanged.
To reach 2:30, StefanBrain would have to cut about 20 % of the card's words; that needs the strategist's OK.

## Picture
- Same shots, order and cuts as the original (`edit/warp.py`); nothing added or dropped. Hard cuts kept.
- **Doctor mouths the Spanish:** every podiatrist shot is re-mouthed on the original footage with Kie `volcengine/video-to-video-lip-sync` (lite). Face, framing and gestures stay the original's (`gen/mk_lip.py`): full-frame D1 (H1 and H2 versions), D2, D3, D4, plus the small doctor under the shoe animation (S1, S2; cropped and upscaled 2x for the model). `edit/qa_lip.py`: lengths match the spans; the only frame jumps are the original's own punch-in cuts and caption changes. In S1/S2 the caption label covers her mouth on most frames, exactly as in the original.
- **Hook 2 visuals (H2):** Kie nano-banana-pro keyframes (hotel room, morning light; one heavier woman; women only), cleaned of a lens streak with nano-banana-2, then three Veo 3.1 Lite clips (`gen/h2/`): feet onto the carpet → pain grimace on the first step → hands massaging the heel, worn sneakers on the floor.
- Blurs: the original has no Skechers on screen. Two burned-in blurs from the original stay, because no clean source could be used: the black shoe in the unboxing (1:16-1:19 of the original, looks like a Hoka; the source is the only copy, COM505 used it too) and the tongue of the worn pair in the thumbs-down shot (0:46-0:50; Drive has the unblurred original, but the half-hidden logo could not be identified as non-Skechers). The other blurs in the original hide creators' own burned-in text, not logos.

## Text
- Captions: the original's system (white rounded label, black Arial-type bold ~36 px at 720 = 54 px at 1080, red/blue key words, same positions), every Spanish label sized to cover the union of the English labels under it, so no English shows (`edit/capboxes.py`, `edit/captions.py`, `edit/render.py`). Kept at the original's size per the Spanish skill (smaller than the dr-video-editing house minimum).
- Headline label in the original's navy design: "DOLOR DE PIES / EN TU VIAJE A DISNEY" (H1, 2 lines like the original; the card's words, its 3-line break folded into 2), "LO PEOR DE DISNEY / PARA UNA MUJER GORDA" (H2).
- Added because the brief lists them (the original has none): lower third "Dra. Evans, DPM / PODÓLOGA" on the doctor's first shot, and the end card over the closing fireworks (PIDE TU TALLA HOY / SIGUE CAMINANDO HASTA LOS FUEGOS ARTIFICIALES / 60% OFF + ENVÍO GRATIS / Garantía de 30 días / Elegible HSA / FSA / Recomendado por podólogos / TOCA ABAJO). There are no captions under the card; the English captions there are inpainted under a light scrim.
- The "FREE GIFTS" pill on the packshot is replaced by the card's "60% OFF" sticker + "ENVÍO GRATIS + ELEGIBLE HSA/FSA" ribbon. The animation labels are repainted on their cream ground.
- Masters 1080x1920 (source 720x1280, upscaled 1.5x, text drawn at 1080).

## Audio
Spanish voice at the original voice stem's loudness. The original's music stem (Demucs htdemucs) keeps its own tempo and is lengthened by repeating a middle stretch with a 2 s crossfade, 19 dB under the voice as in the original. The mix is at -14.1 LUFS like the original (`edit/mix.py`).

## Rebuild
`python edit/study.py` → `edit/make_vo.py` → `edit/timeline.py H1|H2` → `edit/warp.py H1|H2` → `gen/mk_lip.py prep && run` → `edit/capboxes.py` → `edit/captions.py H1|H2` → `edit/render.py H1|H2` → `edit/mix.py H1|H2` → mux (ffmpeg, copy video + AAC 256k). Hook 2: `kie.py jobs gen/h2/keys.json|fix.json|vids.json gen/h2`. Media is not committed (build/, gen/*.mp4|png, out/*.mp4, lib/, reference/*.mp4).

## Spend
- Kie: 524 credits (cap 1,000), from each job's creditsConsumed.
  - Lip-sync 344: D1_H1 48, D1_H2 56, S1 16, S2 80, D2 64, D3 16, D4 64. Four jobs answered "server busy" on first submit and went through on the retry.
  - Hook 2 180: 3 nano-banana-pro keys 54, 3 nano-banana-2 cleanups 36, 3 Veo 3.1 Lite clips 90.
- Revana: $0. Balance ~$0.05 (dispatcher), treated as empty, so every job went to Kie.
- VidLab: $0.
- ElevenLabs: ~12,000 characters (8 voice tests, 39 sentences, 6 re-takes).
- StefanBrain: 1 turn.

## Ready to Launch (2026-12-19)
The board moved the card to Ready to Launch: v1 (H1 2:54, H2 2:50) is approved as delivered, with no re-cut. The Drive folder is renamed to "COM498 - OCTWK4_VID4_JACK_GeneralOverweightParkDay SPANISH" (same link: https://drive.google.com/drive/folders/1pk7ti9VD0w7RBjwJ7d2VePihzFLPC7tG; final masters + SRTs, sizes verified). Review rows COM498-H1-v1 and H2-v1 are approved (handled, drive_url = folder). The card thread has a comment with the final links. Kie spend for this step: 0.
