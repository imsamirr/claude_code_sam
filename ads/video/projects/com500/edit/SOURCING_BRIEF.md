# COM500 clip sourcing brief (for sourcing agents)

Project root: `/home/user/claude_code_sam/ads/video/projects/com500`
- **The ad:** ComfortWear (orthopedic knit sneaker for women). A podiatrist tells plus-size women that holiday shopping on hard mall floors in soft running sneakers (Hoka, Brooks, On Cloud) wrecks their feet. Persona: plus-size women 30-60, real, candid, not models.
- **The look:** real organic phone UGC (TikTok), like our winning base ad: real plus-size women in the place the line names. Not glossy stock, not news.

## Hard rules
- **One continuous take per shot.** The window you pick (`in` -> `in + usable_s`) must have no cut inside it; `usable_s` >= 2.0 s (2.5+ preferred). Check consecutive frames on a 0.5 s contact sheet.
- Vertical 9:16 preferred. No big burned-in captions mid-frame (small top/bottom text is OK; the editor crops it). No watermarked stock.
- Women only (men may pass in the background). Plus-size women where the shot list says so.
- No Skechers shoe as the hero of a shot (only its logo would need a blur; avoid).
- **Never download from YouTube or use any workaround for blocked downloads.** If a TikTok fails, skip it.
- **Download limit:** about 25 clips for your group. Delete clips you will not use (and their line in `tiktok/sources.tsv`).

## How
1. Discovery: WebSearch (load it with ToolSearch "select:WebSearch" if needed) with `allowed_domains: ["tiktok.com"]`, mode standard. Use the shot's query, then variants (e.g. "plus size mall haul", "mall bench tired feet", "christmas shopping mall vlog plus size"). Collect `tiktok.com/@user/video/<id>` URLs.
2. Download: `printf "<category>\t<url>\n" > /tmp/claude-0/<you>_urls.txt` (fresh file per batch), then
   `/home/user/claude_code_sam/ads/video/scripts/tt_pull.sh /tmp/claude-0/<you>_urls.txt /home/user/claude_code_sam/ads/video/projects/com500/tiktok`
   Files land in `tiktok/<category>/<uploader>_<id>.mp4`; creator/url go to `tiktok/sources.tsv`.
3. Check: `python3 -I /tmp/claude-0/dense.py <video.mp4> /tmp/claude-0/<you>_<name> 0.5 160`, then Read the jpgs. Keep tool output short.
4. Missing shots: after 3-4 searches with nothing usable, mark the shot missing and suggest a fallback.

## Output
Write `edit/sourcing_<GROUP>.json`, a list of objects:
`{"shot": "A1", "file": "tiktok/<cat>/<file>.mp4", "in": 3.2, "usable_s": 2.6, "continuous": true, "what": "plus-size woman on mall bench with 3 bags rubbing her heel", "text_band": "top|bottom|none", "creator": "@user", "url": "...", "note": "..."}`
Give 1-3 candidates per shot (best first). `file` is relative to the com500 root. Use `"status": "missing"` with `"fallback"` when nothing fits.
Your final message is <= 12 lines: filled / missing counts and the best finds.
