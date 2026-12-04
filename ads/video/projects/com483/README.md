# COM483: STOP packing Hokas, Skechers, On Clouds for Disney (v1)

Iteration of COM387 H2 (TOFV1_QG2, "Kyro369v2 Avatar Iteration", travel) for Disney. Reference study: `reference/REF_breakdown.md`.
User notes on the brief (2026-12-03): "Generate same AI avatar doctor, and also apply same editing style." / "USE VISUAL INFORMATION AS A REFERENCE, BUT NOT NECESSARY TO FOLLOW."

- Format: live action (the original is an AI avatar podiatrist over real phone footage). 3 hooks, one shared body, about 5:00.
- Script: the brief's, word for word (`edit/vo_script.json`). On-screen words (hook headlines, brand + price labels, feature names, end card) are the brief's own.
- Voice: ElevenLabs eleven_v3, male (matches the original's male doctor), speed 1.0, no tempo push; hooks + three body takes (problem / solution / offer).
- Avatar: `gen/keys.json` (keyframes from frames of the original), `gen/make_doc.py` (kling/ai-avatar-pro lip-sync to our VO). Cut-out over B-roll in the hook, full frame at each turn, holding our shoe at the reveal, offer and CTA.
- Scenes: `gen/scene_keys.json`, `gen/scene_vids.json`, `gen/scene_hsa.json`, `gen/scene_h3.json` (one tester in a generic park; no characters, ears or logos prompted).
- Music: `gen/music.py` (Suno via Kie, matched to the original's bed: about 62 BPM, C major, soft pad/piano), 15 dB under the voice.
- Edit: `edit/edl483.py` + `edit/engine4.py` (hard cuts, min shot 1.5 s, reference-style white subtitles and yellow labels in `edit/text483.py`).
- Skechers: `edit/logo_seeds.json` (insole wordmark, tongue tag, heel tags), checked with `edit/logo_frames.py --check`.
- Rebuild: footage with `build/libget.py` (owned Drive clips), `scripts/tt_pull.sh` on `tiktok/sources.tsv`, generated clips from the URLs in `gen/*/_kie_log.json` and `gen/doc/tasks.json`; then `textscan.py H1 H2 H3`, `engine4.py <H>`, `deliver.py <H>`.
