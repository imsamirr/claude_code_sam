# COM429 clip sourcing brief (for sourcing agents)

Project root: `/home/user/claude_code_sam/ads/video/projects/com429`
- **The ad:** "If you want to avoid assisted living" for ComfortWear (an orthopedic knit slip-on for women 60-75+ with heel pain, plantar fasciitis and bunions). Shot direction comes from StefanBrain: `edit/STEFANBRAIN_DIRECTION_COM429.md`.
- **The reference:** Hike Footwear. Its look is gritty and real: seniors grimacing as they stand, gripping counters, walkers, daughters helping, care-home hallways, worn shoes. It is NOT happy stock seniors.
- **Your shot list:** `edit/sourcing_list_<GROUP>.md`. It gives each shot's id, VO words, visual, and StefanBrain's TikTok query.

## Hard rules
- **One continuous take per shot.** The window you pick (`in` → `in + usable_s`) must have no cut inside it. `usable_s` must be ≥ 2.0 s (≥ 2.5 s preferred). Check consecutive frames on a 0.5 s contact sheet.
- **Real organic phone UGC.** Vertical 9:16 preferred. No big burned-in captions mid-frame (top/bottom text is OK; the editor crops or erases it). No watermarked stock or news broadcasts with lower thirds when you can avoid them.
- **Women only wear the shoe.** For senior pain/mobility shots, prefer older WOMEN (60-80). A family member can appear as a helper or observer.
- **Never download from YouTube or use any workaround for blocked downloads.** If a TikTok says "IP blocked", skip it.
- **Download limits.** About 40 clips max. Check each clip before downloading more for the same shot. Disk is tight: delete any clip you won't use and remove its line from `tiktok/sources.tsv`.

## How
1. **Discovery:** `WebSearch` with `allowed_domains: ["tiktok.com"]`, mode standard. Use the shot's query, then variants. Collect `tiktok.com/@user/video/<id>` URLs.
2. **Download** (plain public downloads only):
   `printf "<category>\t<url>\n" > /tmp/claude-0/<you>_urls.txt` (use a fresh file each batch), then
   `/home/user/claude_code_sam/ads/video/scripts/tt_pull.sh /tmp/claude-0/<you>_urls.txt /home/user/claude_code_sam/ads/video/projects/com429/tiktok`
   Files land in `tiktok/<category>/<uploader>_<id>.mp4`; creator/url go to `tiktok/sources.tsv`.
3. **Check:** `python3 -I /tmp/claude-0/dense.py <video.mp4> /tmp/claude-0/<you>_<name> 0.5 160`, then Read the jpgs.
4. **Reuse first.** COM458/COM459 already downloaded Hoka/On/toe-box/runner clips: `ls /home/user/claude_code_sam/ads/video/projects/com458/tiktok/{hoka,oncloud,toebox} /home/user/claude_code_sam/ads/video/projects/com459/tiktok/*`. Use them as `../com458/tiktok/...` when they fit.
5. **Missing shots.** After 3-4 searches with nothing usable, mark the shot missing and suggest a fallback.

## Output
Write `edit/sourcing_<GROUP>.json`, a list of objects:
`{"shot": "P1_05", "vo": "...", "file": "tiktok/<cat>/<file>.mp4", "in": 3.2, "usable_s": 2.6, "continuous": true, "crop_hint": "...", "text_band": null, "creator": "@user", "url": "...", "note": "..."}`
`file` is relative to the com429 root. Use `"status": "missing"` with `"fallback"` when nothing fits.
Your final message is ≤15 lines: filled / missing counts and the 3 best finds.
