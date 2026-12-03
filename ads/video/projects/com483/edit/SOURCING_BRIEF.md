# COM483 clip sourcing brief (for sourcing agents)

Project root: `/home/user/claude_code_sam/ads/video/projects/com483`
- **The ad:** a podiatrist tells women going to Disney to STOP packing Hokas, Skechers and On Clouds: he "tests" On Cloud, Hoka and Skechers Memory Foam against a full theme-park day (20,000+ steps on concrete, long queues, heat), then ComfortWear's Ortho Stretch shoe wins. Audience: moms, plus-size women, women over 60 on a family Disney trip.
- **The original we iterate (Europe version):** real phone UGC of the place (streets, crowds, feet on stone) plus real close UGC of each named shoe (in hand, on feet, sole, insole). Bright daylight, organic, no stock look.
- **Your shot list:** `edit/sourcing_list_<GROUP>.md`.

## Hard rules
- **One continuous take per shot.** The window you pick (`in` → `in + usable_s`) must have no cut inside it and `usable_s` ≥ 2.5 s (≥ 3.5 s preferred). Check consecutive frames on a 0.5 s contact sheet.
- **Real organic phone UGC**, vertical 9:16. Avoid big burned-in captions in the middle of the frame (small text at the very top or bottom is OK; note it in `text_band`). No watermarked stock, no news lower thirds.
- **The brand named for a shot is the brand visible in the clip** (an On Cloud shot shows On Cloud's hollow "cloud" pods; a Hoka shot shows the thick Hoka midsole; a Skechers shot is a Skechers). Never a different brand, never ComfortWear.
- **People:** women (adult, ideally 35-70). No close-ups of children's faces. No costumed characters as the subject of the shot, and no shot whose subject is a logo, merchandise or mouse ears; a castle or a park street in the background is fine.
- A real, named expert's face (TikTok podiatrists, reviewers) must not be the subject: hands and shoes only, or skip the clip.
- **Downloads are plain public downloads only.** Never work around a block: if TikTok or YouTube refuses (IP block, login wall, bot check, captcha), skip that URL. No cookies, no proxies, no alternative downloader sites.
- **Limits.** About 35 downloads max. Check each clip before downloading more for the same shot. Delete any clip you won't use and remove its line from `tiktok/sources.tsv`.

## How
1. **Discovery:** `WebSearch` with `allowed_domains: ["tiktok.com"]`. Use each shot's query, then variants. Collect `tiktok.com/@user/video/<id>` URLs. Earlier projects' URL lists may help for Hoka / On Cloud close-ups: `../com459/edit/tiktok_urls_com458.tsv` and `tiktok_urls_com459.tsv` (category<TAB>url; the files themselves are not in this container, re-download the ones you want).
2. **Download:** `printf "<category>\t<url>\n" > /tmp/claude-0/<group>_urls.txt` (fresh file each batch), then
   `/home/user/claude_code_sam/ads/video/scripts/tt_pull.sh /tmp/claude-0/<group>_urls.txt /home/user/claude_code_sam/ads/video/projects/com483/tiktok`
   Files land in `tiktok/<category>/<uploader>_<id>.mp4`; creator/url go to `tiktok/sources.tsv`.
3. **Check:** `python3 /home/user/claude_code_sam/ads/video/projects/com483/build/dense.py <video.mp4> /tmp/claude-0/<group>_<name> 0.5 160`, then Read the jpgs.
4. **Several shots can come from one long vlog** when each window is a different place or action.
5. **Missing shots.** After 3-4 searches with nothing usable, mark the shot missing and say what you saw instead.

## Output
Write `edit/sourcing_<GROUP>.json`, a list of objects:
`{"shot": "A03", "file": "tiktok/<cat>/<file>.mp4", "in": 3.2, "usable_s": 3.6, "continuous": true, "what": "one line on what is on screen", "text_band": null or "top"/"bottom"/"mid", "creator": "@user", "url": "...", "note": "..."}`
Give 2 options per shot when you can (same shot id, different files). Use `"status": "missing"` when nothing fits.
Your final message is at most 15 lines: filled / missing counts and the best finds.
