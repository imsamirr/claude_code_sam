date: 2026-12-08
task: SPANISH3 (Spanish versions of COM454_HO3, Seniors, Traveling), after delivery
source: user, chat (editor thread)
quote: "They're good, but kind of blurry. Can you upscale it?"
cause: the three originals are 720x1280 at 1.4-2.2 Mbps, and the Spanish masters were delivered at the same 720x1280 (the skill says "the ad stays exactly the same").
fix: render.py takes UPSCALE=1.5 (run_1080.sh): the finished frame is enlarged to 1080x1920 (Lanczos + light unsharp) and the Spanish captions are drawn at 1080 on top, so the caption type is truly sharp. Masters named *_ES_final_1080.mp4, added to the same Drive folder beside the 720 ones.
rule: Deliver Spanish masters at 1080x1920 even when the original is smaller: enlarge the picture and draw the Spanish text at the output resolution. Say in the delivery what the source resolution was; enlarging cannot add detail the source does not have.
scope: spanish
