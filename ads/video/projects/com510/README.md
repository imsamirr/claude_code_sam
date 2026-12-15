# COM510 — Nurse "third 12 in a row" drama ad

Card: https://app.notion.com/p/43123caff4448193ae22d755ed5777f5 · Brief: https://app.notion.com/p/42f23caff4448039a725c815467bfa94 · Reference: Nurse Babes https://app.tryatria.com/ad/m2307281213147126
First drama ad built with `.claude/skills/drama-ads`. Retro: `.claude/skills/drama-ads/feedback/2026-12-13_COM510_first-build-retro.md`.

## Files
- `reference/REF_breakdown.md` — reference study (gate 1)
- `edit/script.md`, `edit/sb_COM510_script_final.md`, `edit/lines.json` — StefanBrain script (gate 2)
- `edit/bible.md` — cast, set, screen direction (gate 3)
- `edit/shots.md`, `edit/edl.py` → `edit/timeline_H{1,2,3}.json` — shot list / EDL (gate 4)
- `gen/keyframes.json` — every Revana keyframe, clip and upload id + link (re-download with `edit/tools/dl.sh`)
- `gen/setup_plan.json` — which lines sit at which offset inside each OmniHuman setup clip
- `edit/render.py H1` — renders `out/COM510_H1_final.mp4` + `.srt` (needs `gen/clips/*.mp4` and `gen/vo/*.wav`; `python3 edit/tools/make_vo.py` regenerates VO)
- `edit/CHECKS.md` — delivery checks (gate 8)

## Pipeline as built
ElevenLabs v3 voice per character (Sarah = Matilda, Maya = Cassidy, Denise = Jessica Anne Bogart, Lisa = Lucy) → ASR check of every take → lines of each camera setup joined into one track (0.4 s lead, 1.6 s gaps) → Revana nano-banana-pro keyframes → Revana omnihuman-2.0 one clip per setup (12 setups) → Revana seedance-2.0-mini silent inserts/reactions (16) → EDL cuts the dialogue picture from the setup clips, lays listener/insert cutaways over running lines → captions from ASR word times on the script's words, StefanBrain badges → room tone, loudnorm -16 LUFS → 1080x1920.

## Spend
| Generator | What | Spent |
|---|---|---|
| Revana | 27 keyframes (nano-banana-pro 2K) | $1.08 |
| Revana | route test (veo-3.1-lite, seedance-2.0-mini, omnihuman-2.0) | $1.00 |
| Revana | 12 OmniHuman dialogue clips (≈ 300 s) | $27.63 |
| Revana | 16 Seedance Mini silent clips (78 s) | $3.90 |
| **Revana total** | balance $52.84 → $19.23 | **$33.61** |
| Kie.ai | not needed (Revana could pay for every job) | 0 credits |
| VidLab | not used | $0 |
| ElevenLabs | 52 lines + 2 regenerated + voice tests | ≈ 4,650 characters |
| StefanBrain | script + one follow-up (claims fixes) | 2 turns |
| Atria | reference ad + transcript | 2 workspace credits (MCP calls past plan) |

## v2 (2026-12-15, revision round 1)
User notes on COM510-H1-v1: hook badge removed (all hooks), 4-frame flash cuts absorbed (edl.py MIN_SHOT 0.35 s). Re-cut only, no generation: $0. Review previews: v1 assets deleted from the platform to make room (1 GB asset store was full).
