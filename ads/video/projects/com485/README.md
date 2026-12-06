# COM485 "COM434 warehouse overstock mistake, as a cartoon" (v1, 2026-12-04)

Three hooks, one shared body, 2:01 to 2:07, 1080x1920, 74 animated clips plus a 0.6 s calendar insert and the end card. 100 % generated, original characters (Dana the warehouse lead, Gus the manager, Rosa the nurse, a podiatrist).
Review: https://claude.ai/artifact/SDqfxCRYqNgyitms2iK6ss#COM485-H1-v1 · Drive (in review): https://drive.google.com/drive/folders/1NIBy-G5WjQLF5MAeNvfN4XRutYBCAFqw

- **Original:** COM434_HO1 (fix).mp4 from Drive (107 s). **Format reference:** Resilia 3D cartoon, Atria m1054536687606292. `reference/REF_breakdown.md`.
- **Copy:** the brief's script word for word (`edit/vo_script.json`). R08 is the real nurse review used in COM434, read by the cartoon nurse. End card: the brief's five lines and button.
- **StefanBrain** (chat_935da1c7869d4731b828718c53f8e011, project Comfortorthowear Launch) checked claims; its flags are reported, not applied: "die on the couch" in captions (Meta sensational-content filter), the siren emoji (not used: the headline hangs as a banner), H3 "dealing with burning heel pain" (personal attribute), "This is not a marketing trick" (spam heuristics), guarantee without "full refund" in R10, "production manager" in R03 against "warehouse manager" elsewhere, clinical terms in R06, December 31st means the ad must stop that night. Full answer: build/sb_answer.md (not committed), summary in the Notion comment.
- **Voice:** ElevenLabs eleven_v3, speed 1.0, no tempo change; Laura (lead) and Matilda (nurse). 165 words a minute.
- **Music:** Suno V4_5 instrumental at 122 BPM (the reference reads about 123), riding the story: up in the hook, down under the foot scenes and the review, up for the close.
- Built under `.claude/skills/cartoon-ads/` after the user's Loom review of 2026-12-03 landed mid-build: gate files `edit/script_table.md`, `edit/scene_bible.md`, `edit/checks.md`; previews A (storyboard) and B (hook + first scene) went to the review platform before the full cut.

## v2 (2026-12-06)
Ten review notes fixed (edit/remarks_v2.md): 7 new scenes, the foot scenes rebuilt as continuous camera moves (first-frame/last-frame clips, `edit/tools/chain.py`), soft dissolves at every change of world, end card = White Blue + Black Purple on a cloud with the user's line. Masters: out/COM485_H{1,2,3}_v2_final.mp4, in the same Drive folder; v1 is in its "old versions" subfolder. v2 spend: about 1,900 credits (7 keyframes 56, 8 Veo/Kling scene clips about 1,130, 7 chain clips 707).

## Kie credits (no cap on cartoon ads since 2026-12-03)
| Item | Count | Credits |
|---|---|---|
| Character sheets (Nano Banana Pro 2K) | 2 | 36 |
| Keyframes (Nano Banana 2, 1K), final takes | 76 | 608 |
| Keyframe re-rolls (stray characters, split pictures, waist-up framing, certificate, tread) | about 14 | about 112 |
| Clips, final takes: 62 Veo 3.1 Lite (8 s) and 12 Kling 3.0 pro (5 s) | 74 | 3,102 |
| Clips replaced after review (deformed sole, extra phone, arch shape, re-keyed shots) | about 12 | about 400 |
| Music (Suno, 2 takes) | 1 | 13 |
| Total | | **about 4,270** |
The log (`gen2/_kie_log.json`) holds the last take per id (3,746); the replaced takes are counted from the run logs. The key is shared, so the balance fell by more than this over the same hours.
Why Kling on 12 shots: Veo 3.1 (Lite and Fast) refused nine face shots at its audio step whatever the wording, and deformed the shoe or added objects on three close-ups; Kling 3.0 makes silent video and held the first frame.

## Files
`edit/scenes485.py` scenes, prompts, model per shot · `edit/edl485.py` shot list anchored on voiceover words · `edit/make_vo.py` · `edit/engine4.py`, `edit/text376.py` (caption pill, end card) · `edit/checks485.py` · `edit/tools/storyboard.py`, `stills.py`, `sheet.py`, `vsheet.py` (run from the project folder).
