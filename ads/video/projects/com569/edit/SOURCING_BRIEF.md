# COM569 clip sourcing brief (one sourcing agent)

Project root: `/home/user/claude_code_sam/ads/video/projects/com569`
- **The ad:** ComfortWear (women's stretch-knit walking shoe) "Steps as the New Year's resolution". Persona: women 60+ and heavier/plus-size women whose New Year's resolution is a daily step goal (10,000 steps). A podiatrist (AI avatar, already made) narrates; you source the real b-roll behind her.
- **Brief rules:** WOMEN ONLY on screen (no men wearing shoes). No visible watermarks. Brands named in the line should be visible where the shot asks for them. Do not show ComfortWear in any of these shots.

## Shots to find (2-3 candidates each where possible)
| id | line it covers | what the shot must show |
|---|---|---|
| H1_bg | "We asked 1,000 women whose New Year's resolution is to walk more..." | senior woman (60+) walking briskly outdoors (neighborhood/park, morning), checking the step count on her smartwatch; over-the-shoulder or close on the watch face ideally. Also any close-up of a watch/phone step counter (10,000 steps). |
| H2_bg | "Thick running shoes like Hokas are the worst footwear a heavier woman can wear..." | feet/legs of a heavier or older woman in bulky thick-soled running shoes (Hoka-style) walking on concrete pavement; tracking shot at foot level. |
| H3_closet | "$165 for Hokas, $180 for On Clouds, $140 for New Balance, plus Skechers, all sitting in my closet" | closet floor / shoe rack with rows of name-brand running sneakers (Hoka, On, New Balance, Skechers), slow pan. A woman's hand pulling one out is a plus. |
| H3_watch | "Four pairs bought for a 10,000-step resolution, useless by step 5,000" | woman over 60 outdoors looking at her smartwatch/phone step count, disappointed or stopping because her feet hurt. |
| P2_press | "Memory foam compresses and goes flat under your weight" | thumb pressing a memory-foam insole or Skechers sole until it bottoms out, extreme close-up. |
| P2_heel | "by step 5,000, you are standing on flat rubber" | mature woman on a walk (concrete) stopping to rub a sore heel / foot. |
| P4_rocker | "Those thick rocker soles change the way your foot naturally rolls" | close tracking of feet in ultra-thick rocker sneakers (Hoka Bondi/Clifton) walking, ideally side view showing the roll. |
| P5_knee | "A lot of women said their knees hurt more than their feet by the end of the walk" | heavier or older woman on a walk/park path slowing down with a hand on her knee. |
| P7_lace | "that standard fit can become a real problem as your feet start swelling" | woman loosening the laces of tight running sneakers, or swollen feet/ankles after a walk. |
| P9_toes | "how narrow the toe box is" | woman (ideally 60+) taking off a tapered running shoe and rubbing her cramped, red toes. |
| P15_walk | "If your resolution is to walk more this coming year" | heavier or senior woman walking happily outdoors in morning light, New Year vibe welcome (sneakers, not ComfortWear-branded is fine). |
| NY_fx | optional: "New Year's resolution" | a woman writing "walk 10,000 steps" as a New Year's resolution, or a 2027 / New Year's resolutions list. |

## Hard rules
- One continuous take per shot: the window (`in` -> `in + usable_s`) has no cut; `usable_s` >= 2.0 s. Verify on a 0.5 s contact sheet.
- Real organic phone UGC, vertical preferred. Avoid big burned-in captions mid-frame (top/bottom text OK). No watermarked stock.
- Never use YouTube or any workaround for blocked downloads. If TikTok refuses, skip.
- About 30 downloads max in total. Delete clips you won't use and remove their lines from `tiktok/sources.tsv`.

## How
1. Discovery: WebSearch with `allowed_domains: ["tiktok.com"]`; collect `tiktok.com/@user/video/<id>` URLs.
2. Download: write a fresh `/tmp/claude-0/src569_urls.txt` with `<shot id>\t<url>` lines, then `/home/user/claude_code_sam/ads/video/scripts/tt_pull.sh /tmp/claude-0/src569_urls.txt /home/user/claude_code_sam/ads/video/projects/com569/tiktok`. Files land in `tiktok/<shot id>/<uploader>_<id>.mp4`.
3. Check each with ffmpeg tiles, e.g. `ffmpeg -v error -i <clip> -vf "fps=2,scale=160:-2,tile=8x4" /tmp/claude-0/<name>.jpg`, and look at them.
4. Free stock alternative for walking / watch shots: Mixkit `https://mixkit.co/free-stock-video/<query>/` pages list clip ids; download `https://assets.mixkit.co/videos/<id>/<id>-720.mp4` into `stock/mix_<id>.mp4`.
5. After 3-4 searches with nothing usable for a shot, mark it missing with a fallback idea.

## Output
Write `edit/sourcing_tt.json`: a list of `{"shot": "H1_bg", "file": "tiktok/H1_bg/<file>.mp4" or "stock/mix_<id>.mp4", "in": 3.2, "usable_s": 2.6, "what": "...", "text_band": null or "top"/"bottom"/"mid", "creator": "@user", "url": "..."}`; `{"shot": ..., "status": "missing", "fallback": "..."}` when nothing fits. Final message <= 15 lines: filled/missing counts and the 3 best finds.
