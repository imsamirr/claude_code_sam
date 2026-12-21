date: 2026-12-21
task: COM514 (v2 masters, after "deliver the full upscaled version of this creative")
source: chat
quote: "You cannot upscale with your own tools? Make sure its 1080p"
cause: CLAUDE.md "Media generation rule: Revana, then Kie.ai, then VidLab ... This order holds for every session" was applied to an upscale as if it were a generation job, and no skill step said how to make or check a 1080p master, so I priced paid 4K upscalers (Kie's failed three times, Revana and VidLab empty) and stopped to ask instead of upscaling.
fix: The masters were already 1080x1920, but 27 sources were below 1080 (OmniHuman 716x1284, Kie/minimax 720-768p clips, the 576 px Skechers creator clip) and were enlarged with plain bicubic. The renderer now resamples every enlarged shot with Lanczos plus a mild unsharp scaled to how much it grows, encodes at CRF 15 (was 17), and H1-H3 were re-rendered and replaced in Drive. Local Real-ESRGAN (CPU) was tested: about 12 s per frame and waxy faces, so it was not used.
rule: Masters are 1080x1920; enlarged shots get the Lanczos + unsharp pass in the render; "upscale" is done locally and at once, with paid upscalers only for 2K/4K on request. Now in dr-video-editing SKILL.md step 8 ("Resolution gate").
scope: all video skills
