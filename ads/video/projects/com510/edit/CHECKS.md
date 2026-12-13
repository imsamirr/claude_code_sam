# COM510 delivery checks (drama-ads references/checks.md), v1, 2026-12-13

Run on `out/COM510_H{1,2,3}_final.mp4` (body shared; H2/H3 checked on their openings and joins).

| # | Check | Result |
|---|---|---|
| 1 | Opening | Dialogue at 0.0 s (H1), no narrator, no logo. The hook badge from StefanBrain (`3RD 12 IN A ROW` / `THREE BACK-TO-BACK 12s?` / `REFUSING SHIFT HANDOFF`) sits on the live opening shot; the skill's "no headline" default was overridden by the brief + StefanBrain (decision for the user). |
| 2 | Beats | All eight present in the reference's skit shape: refusal → escalation → Denise and failed fixes → "my work shoes" (39 % of runtime) → the reason (flattened foam, toe box) → shoe named and shown (~48 %) → offer speech → walk-off. Feet insert at 6.7 % because the brief asks for it inside 15 s (brief wins). |
| 3 | Faces | Contact sheets of every long talk clip (0.33 fps) and of all 16 silent clips: same face, hair, earrings, scrubs per character throughout; no drift over 76 s. |
| 4 | Voices | One ElevenLabs voice per character by construction. Every take ASR-checked against the script before video (1 bad take regenerated). Full H1 mix ASR vs script: 96 % word match; the only differences are numerals ("$200", "$165") and the tail cut found below (fixed). |
| 5 | Lips | OmniHuman clip audio vs the track we sent: lag 0.00 s on all 12 clips; the dialogue track is placed at the same offsets. Spot-checked frames at the hook, 26, 37, 48. Silent cutaways have closed mouths (prompted "no speech"). |
| 6 | Screen direction | Sarah faces camera-left, Maya camera-right, Denise and Lisa camera-left in every single (bible.md). Establishing wide (sil_W_EST) at line 03; the three-shot opens Denise's scene. |
| 7 | Continuity | Sarah seated with coffee, Maya standing with the binder in the All Black shoes, Denise with clipboard, Lisa at the monitor in every shot. Sarah's sneakers are generic grey/white with no logo. |
| 8 | Glitches | sil_W_3 came back with 3 internal cuts: cutaways re-pointed to single internal shots. No extra limbs or garbled text seen; monitor screens face away; locker boxes plain. Badge clip IDs on lanyards are blurred/small. |
| 9 | Product | Our All Black Ortho Stretch Cushion matches the product photo in the feet, side-profile and walk inserts (knit upper, toggle laces, wavy black sole). The full-body shot (M_FULL) shows plain black shoes at distance. |
| 10 | Pacing | pacing.py on the draft: median 1.43 s (reference 1.57 s), no soft transitions, longest shot 5.5 s; one set, as in the reference. |
| 11 | Captions | One style (Inter ExtraBold, white, dark outline), 2–3 words, bottom at y ≈ 1560 (inside 285–1635). Moved down after the first check put a caption on Maya's mouth in the extreme close-up. Spelling = StefanBrain's script. |
| 12 | Claims and tone | 30-day money-back guarantee, HSA card, podiatrist-recommended, 60 % off (live "HOLIDAY SALE: 60% OFF" on 2026-12-13). No cure, instant relief, named doctors or rival brands (StefanBrain removed Hoka/Dansko/Brooks). Line 40 reworded by StefanBrain to remove instant relief. No profanity. |
| 13 | Sound | Integrated -16.4 LUFS. Bug found and fixed: loudnorm feeding a second amix dropped the last 3 s (end of line 49); padded before loudnorm, tail verified at -14 to -17 dB. Room tone under every scene; no music (as in the reference). |
| 14 | Copy source | Every spoken and written word is in `edit/sb_COM510_script_final.md` (StefanBrain). |
| 15 | Cut pairs | All hard cuts; each cut changes setup/size (one intentional pair inside sil_W_3: Denise close-up → legs POV). Cuts land inside sentences on the cutaways. |
| 16 | Frame quality | Real skin texture, one cool motivated light, same grade throughout. Sources are 716x1284 upscaled to 1080x1920; push-ins (1.08–1.4x) on D_DOOR/D_MED/OTS soften those shots slightly. |

## Compared with the reference breakdown
1. Opens mid-confrontation inside 1.5 s on an OTS, one nurses' station, the same four faces throughout — yes.
2. Fast cutting with listener reactions and feet/locker/foam/binder inserts between faces — yes (median 1.43 s vs 1.57 s).
3. Shoe shown through a person: Maya's feet planted early, the flattened sneaker, our shoe on her foot in close side profile, the brand said aloud, Maya walks off — yes. Difference: nobody tries the shoe on (the StefanBrain script has Denise only look at them); flagged as an option for v2.
