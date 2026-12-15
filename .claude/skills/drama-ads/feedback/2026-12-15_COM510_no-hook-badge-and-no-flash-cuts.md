# 2026-12-15 COM510 v1 → v2: hook badge removed, flash cut removed

Source: review platform notes on COM510-H1-v1, relayed by the nightly dispatcher.

## Notes (quoted)
1. @0:00.5: "Can you remove 3RD 12 IN A ROW from the top here"
2. @0:08.1: "The transition to this scene is a bit glitchy."

## What was wrong
1. The hook badge (StefanBrain's in-scene headline, asked for by the brief) sat at the top of the opening shot. H2 ("THREE BACK-TO-BACK 12s?") and H3 ("REFUSING SHIFT HANDOFF") had the same top text.
2. The EDL cut to the speaker 0.12 s before her line, and a cutaway (the establishing wide) began exactly at the line start, so Maya flashed for 4 frames between Sarah and the wide. Same pattern at two other places in each hook.

## Fix (v2, all three hooks)
1. No hook badge on any hook. The other badges (clip 26, 37, 48) stay: no note on them.
2. `edit/edl.py`: any shot shorter than 0.35 s is absorbed by the next shot (which starts earlier in its own source). H1 111 → 108 shots, shortest shot 0.38 s.

## Rules (folded into SKILL.md)
- The opening is a scene: no headline over the hook, even when the brief or StefanBrain asks for one (the user removed it; reference had none). Keep the skill's default.
- No shot shorter than 0.35 s: check the EDL's shortest shot before render (a cutaway placed at a line start after a speaker lead makes a flash).

Scope: all drama ads.
