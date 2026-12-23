# COM467: While every other retired woman (3D animated neighbour story), v1

Brief: Notion COM467 (Samir), https://app.notion.com/p/42423caff44480499073e31a3c57ad19. Reference: Orthofit "Frank", Atria m1141395942109227 (reference/REF_breakdown.md).
User on the brief, 2026-12-22: "Should be ONLY women in this script. Make sure you make it VERY ssimilar to the reference. In terms of quality."

- **Format:** the reference is Pixar-style 3D animation, so the ad is animated; the brief's "UGC / phone-held creator" lines were reported to the dispatcher before generation, not followed (user on COM469, COM507).
- **Only women:** every character and background figure is a woman (the keyframe style line says so); the podiatrist is a woman in StefanBrain's script; the voice is a woman.
- **Script:** StefanBrain, project Comfortorthowear Launch, chat_74b283949e714999b5374b531defde04, two turns (edit/vo_script.json). Its changes to the brief's script: podiatrist "she", Brenda's story in her own words, "rocker sole" replaced by "the cushioned heel absorbs the pavement shock", "plus free shipping" added, Hook 3 no longer names Brenda before "Let's call her Brenda", Hook 2 shortened to 32 spoken words so it can be read at 175 wpm. Name tag: BRENDA.
- **Voice:** ElevenLabs eleven_v3, Matilda, stability 0.3, plain text. Three takes per part, picked by numbers and re-paced with atempo (pitch unchanged) to the reference's 164 wpm: build/voice_gate.md. Not heard by ear. No music (the reference has none audible).
- **Picture:** 58 shots (edit/scenes467.py): sheets on Nano Banana Pro, keyframes on Nano Banana 2, motion on Veo 3.1 Lite (56 clips, 8 s, 720p) and Kling 3.0 pro (2 clips Veo refused twice), all on Kie (Revana and VidLab had no balance for the job). Clip log: edit/takes.md.
- **Edit:** edit/edl467.py (cut on the words, hard cuts inside a place, 5-frame dissolves at place changes, clean windows per clip), edit/engine4.py (Lanczos + light unsharp to 1080x1920), captions text376.cap467 (83 px, white with dark outline, low band), name tag text376.nametag467. No end card (the reference has none).
- **Gates:** qa/side_by_side.md + qa/sbs_*.jpg, edit/checks.md, build/checks.json.
- **Rebuild:** `python edit/scenes467.py`; `python ../../scripts/kie.py jobs gen/jobs_sheet.json gen`, then jobs_kf.json, then jobs_vid.json; `for i in 1 2 3: VO_DIR=vo$i VO_SPEED=0.88 VO_SEED=<467+11i> python edit/make_vo.py H1 H2 H3 A B`; `python edit/pick_vo.py`; `python edit/make_vo.py tl`; `cd edit && python engine4.py H1 && python deliver.py H1`.
