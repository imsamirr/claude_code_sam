date: 2026-12-21
task: COM572 (v1, chat)
source: chat
quote: "Please improve the quality of the video"
fix: v2: 30 fps high-bitrate avatar clips (see avatar note), low-resolution sources (under 1000 px wide) replaced where a sharper take exists or upscaled with lanczos plus a light sharpen, master encoded at CRF 16 (slow preset).
rule: Before render, list every source under 1080 px wide and every generated clip under ~5 Mbps; replace or treat them, and never let one clip in a cut look visibly softer than its neighbours.
scope: all
