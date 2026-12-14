# COM369 clip sourcing brief (for sourcing agents)

Project root: `/home/user/claude_code_sam/ads/video/projects/com369`
- **The ad:** "I owe every patient an apology", a ComfortWear ad (orthopedic stretch-knit shoe for women). The angle is **plus-size / overweight women** who were told "you need to lose weight" when their feet hurt.
- **The narrator:** a 52–58-year-old female podiatric doctor confessing she dismissed patients over their weight.
- **Shot direction:** StefanBrain's, in `edit/STEFANBRAIN_DIRECTION_COM369.md`.
- **Your shot list:** `edit/sourcing_list_<GROUP>.md`. It gives each shot's id, VO words, visual, the must-see element, and StefanBrain's TikTok query.
- **Strategist hard rule:** real people only, NO AI footage. Want 50–60-year-old doctors in their offices, and plus-size women. Show overweight women struggling in the opener.

## Hard rules
- **One continuous take per shot.** The window (`in` → `in + usable_s`) must contain no cut. `usable_s` must be ≥ 2.0 s (≥ 2.5 s preferred). Verify on a 0.5 s contact sheet.
- **Real organic phone UGC.** Vertical 9:16 preferred. Avoid big burned-in captions mid-frame (top/bottom text is OK; the editor crops or erases it). Avoid watermarked stock and news lower-thirds.
- **Plus-size women** are the struggling heroes (40–65). The **doctor** must look 50–60, female preferred (male 50–60 OK for consult or over-the-shoulder shots), in an office or clinic. Prefer shots where the doctor is listening, writing, examining or reacting, not mid-sentence to camera with big mouth movement. Our VO is laid over the shot, so heavy lip movement on a face looking at the camera reads as dubbing. For "talking to camera" shots, pick moments where she nods, pauses, or looks down at a chart.
- **Never use YouTube or any workaround for blocked downloads.** If TikTok says "IP blocked", skip that clip.
- **Disk is tight.** About 25 clips max per group. Check each clip before downloading more for the same shot. Delete clips you won't use and remove their lines from `tiktok/sources.tsv`.

## How
1. **Discovery:** `WebSearch` with `allowed_domains: ["tiktok.com"]`. Collect `tiktok.com/@user/video/<id>` URLs. Use StefanBrain's query and your own variants.
2. **Download:**
   `printf "<category>\t<url>\n" > /tmp/claude-0/<you>_urls.txt` (fresh file each batch), then
   `/home/user/claude_code_sam/ads/video/scripts/tt_pull.sh /tmp/claude-0/<you>_urls.txt /home/user/claude_code_sam/ads/video/projects/com369/tiktok`
   Files land in `tiktok/<category>/<uploader>_<id>.mp4`.
3. **Check:** `python3 -I /tmp/claude-0/dense.py <video.mp4> /tmp/claude-0/<you>_<name> 0.5 160`, then Read the jpgs.
4. **Reuse first.** Earlier projects already downloaded clips:
   - Hoka: `../com458/tiktok/hoka`, `../com459/tiktok/hoka`, `../com429/tiktok/hoka429`
   - New Balance: `../com429/tiktok/newbalance` (a podiatrist on NB)
   - Skechers / memory foam: `../com429/tiktok/skechers` (12 clips)
   - Toe box: `../com458/tiktok/toebox`
   - Senior pain/walk: `../com429/tiktok/sr_*`
   Reference these as `../com429/tiktok/...` when they fit.
5. **Missing shots.** After 3–4 searches with nothing usable, mark the shot missing with a fallback idea.

## Output
Write `edit/sourcing_<GROUP>.json`, a list of objects:
`{"shot": "P1_05", "vo": "...", "file": "tiktok/<cat>/<file>.mp4", "in": 3.2, "usable_s": 2.6, "continuous": true, "crop_hint": "...", "text_band": null, "creator": "@user", "url": "...", "note": "..."}`
`file` is relative to the com369 root. Use `"status": "missing"` with `"fallback"` when nothing fits.
One clip may serve several shots (use different `in` windows that don't overlap).
Final message ≤ 15 lines: filled / missing counts and the 3 best finds.
