# COM572 clip sourcing brief (for sourcing agents)

Project root: `/home/user/claude_code_sam/ads/video/projects/com572`
- **The ad:** a podiatrist tells plus-size women going to Disney to STOP packing Brooks, New Balance and On Clouds. He "tests" On Cloud, Brooks and New Balance against a full theme-park day (20,000+ steps on concrete, 75-minute ride lines, heat), then ComfortWear's Ortho Stretch shoe wins. Audience: plus-size women (roughly 40-65) on a family Disney trip.
- **Style:** real organic phone UGC, bright daylight, vertical 9:16. No stock look.
- **Your shot list:** `edit/sourcing_list_<GROUP>.md`.

## Hard rules
- **One continuous take per shot.** The window you pick (`in` -> `in + usable_s`) has no cut inside it and `usable_s` >= 2.5 s (>= 3.5 s preferred). Check on a 0.5 s contact sheet.
- Avoid big burned-in captions in the middle of the frame (small text at the very top or bottom is OK; note it in `text_band`). No watermarked stock, no news lower thirds.
- **The brand named for a shot is the brand visible in the clip.** A Brooks shot shows a Brooks shoe (Ghost, Adrenaline GTS, Glycerin; the BROOKS wordmark or chevron readable is ideal). A New Balance shot shows a New Balance (the big "N" readable is ideal; Fresh Foam / 880 / 1080 / 608 / 990 all fine). Never another brand, never ComfortWear, never Skechers.
- **Disney:** no Disney logos, no characters (costumed or printed), no cast-member costumes, no Mickey/Minnie ears or Disney-print shirts as a visible element, no castle as the main subject. A theme-park street, crowd, queue railing or ride area without those is ideal. If a crowd has a few ears far in the background that is acceptable; note it.
- **People:** adult women, ideally plus-size, 35-70. No close-ups of children's faces. A real, named expert's face (TikTok podiatrists, reviewers) must not be the subject: hands and shoes only, or skip the clip.
- **Downloads are plain public downloads only.** If TikTok or YouTube refuses (IP block, login wall, bot check, captcha), skip that URL. No cookies, no proxies, no third-party downloader sites.
- **Limits.** About 30 downloads max per group. Check each clip before downloading more for the same shot. Delete clips you won't use and remove their line from `tiktok/sources.tsv`.

## How
1. **Discovery:** `WebSearch` with `allowed_domains: ["tiktok.com"]`. Collect `tiktok.com/@user/video/<id>` URLs. COM483's earlier finds are listed in `../com483/edit/sourcing_A.json` and `sourcing_B.json` (park, queue, tired, night categories): reuse their URLs when they fit a shot here (re-download them; nothing is local).
2. **Download:** write `category<TAB>url` lines to a fresh file `/tmp/claude-0/<group>_urls.txt`, then
   `sh /home/user/claude_code_sam/ads/video/scripts/tt_pull.sh /tmp/claude-0/<group>_urls.txt /home/user/claude_code_sam/ads/video/projects/com572/tiktok`
   Files land in `tiktok/<category>/<uploader>_<id>.mp4`; creator/url go to `tiktok/sources.tsv`.
3. **Check:** `ffmpeg -v error -i <clip> -vf "fps=2,scale=160:-2,tile=8x6" /tmp/claude-0/<group>_<name>_%02d.jpg` and Read the sheets (keep it small: one sheet per clip unless needed).
4. Several shots can come from one long vlog when each window is a different place or action.
5. After 3-4 searches with nothing usable, mark the shot missing and say what you saw instead.

## Output
Write `edit/sourcing_<GROUP>.json`, a list of objects:
`{"shot": "B03", "file": "tiktok/<cat>/<file>.mp4", "in": 3.2, "usable_s": 3.6, "continuous": true, "what": "one line on what is on screen", "text_band": null or "top"/"bottom"/"mid", "creator": "@user", "url": "...", "note": "..."}`
Give 2 options per shot when you can (same shot id, different files). Use `"status": "missing"` when nothing fits.
Your final message is at most 15 lines: filled / missing counts and the best finds.
