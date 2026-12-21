# COM572: STOP packing Brooks, New Balance, On Clouds for Disney (iteration of COM483), v2

Card: https://app.notion.com/p/43923caff444812a8dd1fcf26757b0f3 · Brief: https://app.notion.com/p/43823caff44480568f76c80de4e85009 · Parent: our COM483 (2.89 ROAS, $35 CPA week ending 12-13; `../com483`). The brief comment's attached reference video cannot be read through the Notion connector (comment attachments are not exposed), so the reference is COM483 itself (its H1-H3 masters from Drive, studied at 1 fps + hooks at 2 fps) and COM483's own study of COM387 H2 (`../com483/reference/REF_breakdown.md`).

Reference format: live action, AI avatar podiatrist (COM483's) over real park/phone UGC. Brief editor note: "UGC + Existing Footage", no Disney logos, Mickey ears or character prints. No format conflict.

## What changed against COM483 (one variable: the rivals)
- **Copy:** every word from StefanBrain (chat chat_ccb40a8de0bb469e926df5722cd66c62, project Comfortorthowear Launch; `sb/r1..r3_answer.md`). Persona: plus-size woman ~40-65 planning a family Disney trip. Its claims pass: rocker-sole line replaced ("cushioned shock-absorbing sole ... protecting your heels"), "your heavy body weight" -> "hours of full body weight on concrete" (Meta personal attributes), H3 reworded ("half their weight" unprovable, New Balance added), "the toe box is genuinely wide" -> "the toe box gives your toes plenty of room to spread" (deep dive flag: we sell no wide widths), Christmas Sale (live site hero) instead of holiday sale.
- **Hooks:** three new spoken hooks + hook text (H1 "THEME PARK MISTAKE / 3 POPULAR SNEAKERS / TO LEAVE AT HOME", H2 "DOCTOR WARNING / OVERRATED PAIRS / FAILING AT PARKS" with the three shoes lining up above the doctor as he names them, H3 "THEME PARK ALERT / POPULAR SNEAKERS / QUIT AFTER NOON").
- **Body:** P1-P3 (walking problem, On Cloud), P6 (reveal), feature 1 and the guarantee keep COM483's recorded voice (demucs stem of its H1 master) and its doctor clips. New ElevenLabs reads in the same voice (Eric) for: Brooks (P4), New Balance (P5), features 2-3 (P7b), payoff (P8, with the brief's new "mom or grandma on a bench" lines), offer (P9), last CTA line (P10x).
- **Doctor:** COM483's own avatar clips re-mouthed to the new lines with Kie volcengine lip-sync (3 hooks + Brooks, New Balance, offer, CTA openers). Jump scan clean on all 7.
- **Footage:** COM483's sources restored (Drive library, TikTok, Kie URLs). New: Brooks (Drive "brooks.mp4" Ghost Max unboxing; TikTok @alastair.running Ghost 18 side view / sole bend / sole press, @thefashionjogger, @thisiowamom, @katstickler, @kayxct_), New Balance (Drive "new balance.mp4" 530; TikTok @isabellaskoc1c, @xannnne13, @holleygabrielle, @mishagrimes1), On Cloud (@christinemillana4), Drive knee/back pain b-roll. Sourcing notes: `edit/sourcing_A.json`, `edit/sourcing_B.json`.
- **Disney rule:** COM483 shots with a Minnie-print shirt, a Stitch backpack and an ears-silhouette sunset were replaced; COM483 had a "Happiest Place on Earth" Mickey sign in its Hoka section, which is gone. Mouse ears still appear on some park guests in kept and new UGC (no characters, logos or costumes as the subject).
- **Text:** captions redrawn at 86-88 px (COM483 ran 62 px, under today's 83 px floor); rival labels "Brooks ($140)" / "New Balance ($120)" / "On Clouds ($150)" with the rival shoe cut-out; numbered features; the brief's two supers (SOFT FOAM COMPRESSES FLAT, ENGINEERED FOR 20,000+ STEPS). Only Skechers would be blurred; no Skechers appears in COM572.

## Offer audit
VO: P9 "Christmas Sale with 60% off sitewide and free shipping ... HSA and FSA eligible"; P10 "30-day money-back guarantee ... within 30 days for a full refund ... claim your 60% Christmas discount". End card: CHRISTMAS SALE: / 60% OFF SITEWIDE + FREE SHIPPING / 30-DAY MONEY-BACK GUARANTEE / HSA/FSA ELIGIBLE. No end date, no 45 days, no Black Friday, no shipping speed. Website recordings: none. Doctor name: none (credential only).

## Spend
- Revana: $0 (balance about $0.05, treated as empty). VidLab: $0.
- Kie: 432 credits of the 800 cap (volcengine lip-sync: H1 88, H2 112, H3 120, P4 24, P5 24, P9 40, P10 24).
- ElevenLabs: 9 lines x 2 takes. StefanBrain: 3 turns. Atria: 0.

## Rebuild
`python edit/libindex.py` -> `python edit/pull483.py` (COM483 sources) -> TikToks in `edit/sourcing_*.json` with `scripts/tt_pull.sh` -> COM483 masters from Drive (`edit/gd.py`), `demucs --two-stems=vocals` -> `python edit/words_master.py m1` -> `python edit/vo572.py <takes>` -> `python edit/takes572.py` -> lip-sync clips from `gen/lip/_log.json` URLs into `gen/doc/N_*.mp4` -> `python edit/cuts572.py` -> `python edit/textscan.py H1 H2 H3` -> `python edit/engine4.py H1 && python edit/deliver.py H1` (H2, H3).

## v2 (user notes in chat, 2026-12-21; feedback/2026-12-21_COM572_*.md)
1. "1 hook should be the EXACT same as the reference": H1 is now COM483's running hook (its H2) shot for shot (plus-size woman at the park, third-brand shot, crowd on STOP, rival in hand, sore woman; same red label; doctor's stop palm). The user chose "same hook, brands swapped"; StefanBrain swapped the names only ("If you're a plus-sized woman packing Brooks, New Balance or On Clouds...", label "plus-sized women / STOP packing / Brooks for Disney"). H2 and H3 keep their v1 hooks.
2/4. Shoe images cut off: new whole-shoe Brooks and New Balance cut-outs (Kie nano-banana-pro 2K on chroma green from real product photos, keyed; `gen/cut2/jobs.json`); H2's row of three moved inside the frame.
3. "The AI avatar doctor looks really fake, not smooth": v1's volcengine re-mouths were 25 fps at ~2.2 Mbps. All seven new doctor lines regenerated with kling/ai-avatar-pro from COM483's own keyframes (frame 0 of its kling clips; the keyframe links had expired): 30 fps, 6-7.5 Mbps, jump scan clean (`gen/make_doc572.py`).
5. Source text: rival-shoe clips are cleaned like every other clip; only printed brand words (BROOKS, N, On, DNA LOFT...) are protected (engine SCENE list). The NB squeeze shot moved past the creator's "THICC GIRLS" caption. `edit/qa_text.py` OCRs the final master every 0.5 s; what remains is park signs and shoe printing.
6. "ENGINEERED FOR 20,000+ STEPS" removed.
7. Ends on the Holiday Sale end card CW_Endcard_2 (last 9.93 s of COM514_H1_final.mp4), whole and untouched, after the doctor's CTA line; nothing drawn over it.
8. Quality: lanczos scaling plus a light sharpen on the 21 sources under 1000 px wide, master CRF 16 slow, the doctor at 30 fps; COM483's black-framed inset shot in P1 replaced with a real woman rubbing her foot (Drive, Heather B-roll).

v2 spend: Kie 1,188 credits (kling avatar 1,152; two cut-outs 36). Revana $0 (balance $0.05). VidLab $0. StefanBrain 1 turn. ElevenLabs 1 line x 2 takes.
