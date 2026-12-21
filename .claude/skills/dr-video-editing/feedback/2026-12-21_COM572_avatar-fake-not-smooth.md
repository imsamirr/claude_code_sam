date: 2026-12-21
task: COM572 (v1, chat)
source: chat
quote: "The AI avatar doctor looks really fake, not smooth"
fix: v1 re-mouthed COM483's avatar clips with Kie volcengine lip-sync (lite); its output is 25 fps at ~2.2 Mbps against the 30 fps, 6-7 Mbps originals, so the doctor stuttered and went soft. v2 regenerates every new doctor line with kling/ai-avatar-pro from COM483's keyframes (the method COM483 shipped with).
rule: Do not use volcengine lip-sync (lite) for an on-camera AI presenter; check every lip-sync clip's fps and bitrate against the timeline (30 fps, similar bitrate to its neighbours) before cutting.
scope: all AI presenters and lip-sync
