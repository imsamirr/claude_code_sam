# COM562: COM55 iteration, podiatrist ranks rival shoes (arthritis angle), v1

Card: https://app.notion.com/p/43823caff4448116a8d8d22b4152a677 · Brief: https://app.notion.com/p/43723caff44481478859c7c7a26dedf7 · Source: COM55 (the brief page's attached video, 75.8 s) · Study: `reference/REF_breakdown.md`.

- **Copy:** StefanBrain's script from the brief, with its claims pass applied (`edit/sb/COM562_claims_pass.md`, chat chat_fbfaa7795b66416eb603216ce896eec0). Persona: nurses, teachers and anyone on their feet all day, arthritis angle.
- **Hooks:** a silent 2.5 s opener (COM55 frames 0-74: the doctor pointing, cut out with rembg u2net_human_seg) over a blurred real product photo from the live store (`stock/prod`): H1 Arthritis = navy/blue side view (25), H2 Neuropathy = burgundy (27), H3 Flat Feet = grey/pink top view (36). The super is a white rounded box (82 px).
- **Body (identical in all three):** COM55's recorded lines where the words match. The new doctor lines use a Kie seed-audio clone of her voice (`edit/make_vo.py`, `edit/eq_vo.py`, picked by speaker similarity 0.84-0.90 plus exact words) and are lip-synced on her own COM55 takes with Kie volcengine (S, H, N, B, V; clean on a jump scan). The male brand names are COM55's own audio. "Ortho Stretch" is cut (brand = Comfortwear).
- **Rivals:** COM55's burned cut-outs are filled with her scrub navy, then sharp cut-outs with real logos go on top at 700-760 px. Hoka, NB and Brooks come from `../sciatica_v1/edit/gfx`; Vionic and Orthofeet are COM55's own cut-outs with the wordmark restored (Kie nano-banana-pro). Skechers is COM55's cut-out with only the logo blurred (the heel badge `SK_BADGE` too). The score label sits under the shoe; captions are 86 px white with an outline.
- **B-roll:** COM55's owned b-roll (insole press, park walk, toe-box arrows, cramped feet, scale, slip test, garden) plus the Drive library (senior putting on CW shoes, Susan stepping in and arch close-up, happy dance, Brenda stretching knit, park walk toward the camera, thumbs-up, holding the shoe). Women only.
- **Offer:** 60% OFF + FREE SHIPPING sticker, HSA/FSA card, 30-day seal, own end card (no holiday wording, no price).
- **Masters:** `out/COM562_H{1,2,3}_final.mp4` (-15 LUFS, 107.4 s) + SRT; Drive "(in review)": https://drive.google.com/drive/folders/1WJugbjucpba3G8nKCgodC1vrOGvkZ3HL. Review rows COM562-H1/H2/H3-v1 point to the Drive files because the platform's 1 GB store refused the upload.

## Spend
- Revana: $0 (about $0.05 left, treated as empty). VidLab: $0.
- Kie: about 432 credits of the 2,500 budget. Voice clone, 39 takes: 140. Lip-sync: 256 (5 spans plus one Skechers redo after a jump scan caught the cut-out switch in the source). Logo edits: 36.
- StefanBrain: 1 turn. ElevenLabs: 0.

## Rebuild
`python edit/build.py plan`, then `python edit/build.py render H1|H2|H3`, then `python edit/deliver.py H1 H2 H3`. Media is not in git: get COM55 from the brief page, the stems with `demucs --two-stems=vocals`, b-roll with `edit/pull_lib.py`, and the generated files from the URLs in the `gen/*/_log.json` files.

## v2 (2026-12-18, Mica's review of v1)
- Cut-outs: Hoka, NB, Brooks and ComfortWear re-cut as single complete shoes on chroma green (`gen/cut2`, Kie nano-banana-pro, 90 credits), keyed with speck removal (`stock/clean/*2.png`). The old burned cut-out is filled from a clean plate of her scrubs (`plate()`: median of COM55 40.3-43.3 s, phase-correlated per frame on the collar band, grade-matched), not a navy fill, so the V-neck stays. The ComfortWear cut-out is replaced too, with its 10/10 under it.
- `$200` tag on the Orthofeet from the spoken "$200". Part 4: Heather pressing the arch, COM55's arch press, a top-view foot stepping down. Part 5: outsole tread, then the nurse stepping on a wet floor (+0.85 s). "HSA and FSA eligible" on one caption. H3 opener: the whole black/purple pair (prod/00), blur 11.
- Masters `out/COM562_H{1,2,3}_v2_final.mp4` (108.2 s) in the same Drive "(in review)" folder; review rows COM562-H*-v2 (v1 superseded). v1 masters kept in `out/v1/` (local only).
- Spend v2: Kie 90 credits (4 cut-outs + Hoka redo). Total for COM562: about 522 credits.

## v3 (2026-12-22, user in chat: "a lot of glitches ... the quality gets shaky and you can see blurred footage on the doctors body")
- Shaky: COM55's avatar is 24 fps with every 5th frame repeated, and Kie volcengine returned the lip-sync at 25 fps / 2.2 Mbps, resampled to 30 by repeating frames. Now `reference/COM55_smooth.mp4` (0-41 s: decimate=cycle=5 + minterpolate mci, timing within 1 frame) feeds every doctor shot, and `gen/lip/*_30.mp4` are the lip-sync clips motion-interpolated to 30 fps with a light unsharp. Repeated face frames in the doctor section: 293 -> 55.
- Soft: the punch-in (now 1.08x) sits on COM55's own takes, never on the lip-sync spans.
- Blurred body: the scrub patch is one sharp matching frame aligned and grade-matched once per clip (not a per-frame-aligned median), filling only the edge the new cut-out leaves (feather 2.5 px); the old cut-out mask adds every pixel that differs from her clean scrubs inside its box (not skin); cut-outs are drawn before the punch-in. Skechers is a static lift of COM55's own cut-out (logo blurred), so the lip-sync cannot bend it. Interpolated caption changes are masked from the neighbouring original frames (`clean_caption_smooth`).
- Masters: CRF 16 slow, 108.2 s. Drive: the v2 files were replaced in place (same ids/links, renamed `*_v3_*`). Review rows COM562-H*-v3 in_review, v2 superseded. Kie: 0 credits.
