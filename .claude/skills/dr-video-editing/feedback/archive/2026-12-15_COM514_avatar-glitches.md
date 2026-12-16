date: 2026-12-15
task: COM514 (v1 -> v2)
source: chat
quote: "Make sure there are no glitches when AI avatar is speaking"
fix: A frame-difference scan of the v1 presenter clips found the glitch: OmniHuman 2.0 (Revana) clips longer than about 8 s jump every 1-2 s (pose and shoe snap; frame diff 11-15 against a median of 2.5) in d1, d3, d11, d16 and lightly in d8. Clips under 8 s were clean. Revana had $0.05, so per the media order the six clips (d1, d3, d6, d8, d11, d16; 70.8 s of voice) went to Kie kling/ai-avatar-pro, one job per segment with the same audio (offset measured 0 ms in all six). New max frame diff 5-7 (normal motion), and the 3 fps sheets show no morphs.
rule: Run a frame-difference jump scan (any frame diff > 4x the clip median and > 8) on every lip-sync clip before cutting, not only a 3 fps sheet: the sheet hid these jumps. OmniHuman on Revana: keep segments under 8 s. Kling ai-avatar-pro on Kie held 16 s cleanly.
scope: all (AI presenter / lip-sync)
