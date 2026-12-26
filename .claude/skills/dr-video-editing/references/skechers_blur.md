# Skechers logo patching

> Brand: ComfortWear. This is ComfortWear's competitor-logo rule. Another brand follows the rule in its own profile (`ads/brands/<brand>/video/brand.md`); the engine method below (boxes, tracking, sheets, checks) works for any logo a profile says to hide.

User rule (2026-11-29): "Everytime the brand skechers is mentioned, you will need to blur their logo (ONLY their logo, so like a small blurry part that covers their logos). Do NOT hide their shoes."

User rule (2026-12-14, COM511 recut): "you do not need to blur other brands. ONLY skechers". Hoka, Brooks, Vionic, Orthofeet, Crocs, Clove and all other brands stay readable; if a source has a burned-in blur on another brand, cover it with a clean cut-out. Script pages that say "logos on competitor cut-outs blurred" mean Skechers only.

User note (2026-12-15, COM514): "Can you remove the blur off the logos here. Only keep the blur for skechers". A generated rival shoe with no logo or a soft one reads as blurred: generated rivals carry their real logo, sharp (image edit with a real product frame as the second reference), checked at full size before lip-sync, and no zoom-blur accent sits on a rival's logo shot.

What counts as a logo: the "S" swoosh mark on the shoe, the SKECHERS wordmark (heel, collar, insole, hang tags, boxes, shelf price labels, store signs). Product-line words (STRETCH FIT, MEMORY FOAM) are not logos. The shoe stays fully visible.

## Engine support (engine4.py)
- `blur_rect`: pixelates (÷14) then gaussian-blurs, inside a feathered ellipse, so the logo is unreadable while the shoe's shape and colour stay.
- Boxes are in **base-clip coordinates** (1080×1920, before the engine's zoom), so the zoom carries them with the picture.
- Two sources, merged per frame (`logo_frames`):
  1. **Dense OCR** (automatic) for any shot whose source path contains `skech`/`skx`, or with `"logo_ocr": True`: every 4th frame is OCR'd and any text matching `sk?ch|skecher` is blurred ±4 frames. Cached in build/logo_ocr.json.
  2. **Manual seeds** for the "S" mark and anything OCR misses: in the EDL, `LOGO = {shot_id: {track: [[t, x0, y0, x1, y1], ...]}}` (t = seconds from the shot's start). Between seeds the box follows the picture by optical flow (`_lk_step`); a bare `[t]` entry ends or starts a track (logo leaves/enters the frame).

## Workflow (do it for every Skechers shot)
1. `python edit/logo_sheet.py H1 --step=0.33 [--only P5_01,P5_04]`: sheets of each candidate shot (source mentions skechers, OCR found the word, or the VO section names Skechers) with a labelled 100 px grid.
2. Read the logo boxes off the grid and write seeds every ~0.33 s while the shoe moves (fewer if static). Pad 20–40 px around the logo.
3. `python edit/logo_check.py H1 P5_01 0.17`: red boxes drawn on frames every 0.17 s. Fix seeds wherever a box misses the logo; repeat until every logo is inside a box in every tile.
4. Render, then make a 0.2 s contact sheet of the Skechers section and confirm no readable "S" or SKECHERS anywhere, including the background (store walls, boxes).
5. Applies to every hook version and to Spanish versions, remakes and avatar swaps: a reused Skechers cut-out or shot gets the blur even when the original showed the logo; check every one before the first review (user on DOCSWAP1, 2026-12-15: "Can you blur skechers go walk the S in the logo"). Blur on the cut-out itself so it stays blurred through a pop-in. Also check non-Skechers sections for a stray Skechers (e.g. a creator wearing them).
7. A blur burned into a parent ad's Skechers cut-out is never reused (strategist on COM562 v3, 2026-12-23: "Make the Skechers blur cleaner, as it currently looks like a smudge"; the same note as COM569 v1, six days after step 6 was written, because COM562 kept COM55's own blurred cut-out and step 6 only spoke of patches we make). Re-cut the shoe whole on chroma green with an image edit that leaves plain fabric where the logos were (side mark, heel badge, tongue tag), then a light feathered blur exactly over those places (`ads/video/projects/com562/edit/key_cut.py`, `sk2`); check it at full size on the presenter beside the other cut-outs.
6. The patch must not read as a patch: inpaint the logo strokes from the fabric around them, then a light feathered blur over the inpainted area; hand-read boxes where tracking drifts; check every logo frame at full size (strategist on COM569 v1, 2026-12-17: "Skechers is blurred in H2/H3 with a visible smudge"). Still Skechers only: rival logos stay sharp even when a reviewer finds them "inconsistent" (user rule 2026-12-14).
- Tracked blur boxes copied from a parent end with the parent's shot lengths: when the new cut holds the shot longer, the logo shows after the track ends. Run `logo_grid.py` on every reused shot at its new length and extend the keyframes (COM616 retro, 2026-12-25, boxes from COM556).
