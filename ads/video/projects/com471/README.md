# COM471 "Pixar Europe Travel" v3 (2026-12-05)

Pixar-style 3D first-person story (Margaret, 61, Rome and Florence), three hooks on one body, 1:55, 1080x1920, 71 shots. Rebuilt from v2 on `.claude/skills/cartoon-ads` after the user's notes.
Review: https://claude.ai/artifact/SDqfxCRYqNgyitms2iK6ss#COM471-H1-v3 · Drive (final, approved 2026-12-10 via Ready to Launch): "COM471 - Pixar Europe Travel" https://drive.google.com/drive/folders/1XZ5Oxf0AbBrmlr_9ldFqYcphlvDH2D4-

- Copy: StefanBrain's v2 script, unchanged (`../pixar3/v2/PIXAR_V2_COPY.md`, `edit/vo_script.json`); end-card lines are StefanBrain's. Voice: ElevenLabs eleven_v3, Matilda, new take. Music: the v2 Suno bed.
- Gates: `edit/checks_v2.md` (the 14 checks on v2) → `edit/remarks_v3.md` (28 remarks) → `edit/script_table.md`, `edit/scene_bible.md` (from `edit/scenes471v3.py`) → sheets and 76 keyframes (`gen3/jobs_*.json`) → 76 clips, one per shot → `edit/edl471v3.py` + `edit/ov471v3.json` (in and out points from watching each clip) → `edit/checks.md` (14 pass).
- Tools: `edit/make_vo471.py`, `edit/storyboard471.py`, `edit/engine4.py` (from com485; captions `text376.cap471`), `edit/checks471.py`, `edit/deliver.py`, `edit/tools/kfsheet.py`, `edit/tools/clipsheet.py`.
- Models: Nano Banana Pro (sheets, 12 master keyframes), Nano Banana 2 at 2K (coverage keyframes), Veo 3.1 Lite 1080p 8 s (73 clips), Kling 3.0 pro 5 s (h1b, p6c, p6d: Veo refused them five times with "Audio generation failed").
- Kie credits: 3,932 for the takes in the cut (sheets 90, keyframes 984, clips 2,858) plus about 550 for re-rolled keyframes and clips: about 4,500.
