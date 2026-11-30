# Cartoon / Pixar-style / animation tasks (Kie.ai)

User rule (2026-11-29): "use Kie.Ai to generate these scenes. Use the best quality but most cost efficient model."
Prices from kie.ai on 2026-11-29 (1 credit ≈ $0.005; Kie marks them beta, so re-check kie.ai/pricing before a big batch).

## Defaults
**Budget rule (user, 2026-11-30: "We need to be more efficient with the credits" + "Make sure it is still high quality… similar to the reference"): ≈450 credits (~$2.25) per ad, at reference quality.** Everything moves like the reference (no slideshow of stills): stage each 8 s Veo 3.1 Lite clip (30 cr) with 2–3 actions/angles and cut it into 2–3 shots (median ~1.6 s), ~10 clips per ad; real library footage carries the second half (Hybrid Bridge). One Nano Banana Pro character sheet per ad; keyframes on Nano Banana 2 (8 cr) if a side-by-side test on one scene matches Pro, else Pro. Contact-sheet every keyframe before animating. Upgrade a single shot to Veo Fast/Kling only after it failed on Lite. Quote the cost before going over ~$2.50 per ad. The table below is the price list, not the default mix.

| Job | Default | Cost | Fallback (cheaper) | Upgrade (hero shots) |
|---|---|---|---|---|
| Character sheet / keyframes | **Nano Banana Pro** `nano-banana-pro` (up to 8 reference images) | $0.09 per image (1K/2K) | Nano Banana 2 `nano-banana-2` $0.04, Seedream 5.5 $0.018 | — |
| Scene clips | **Veo 3.1 Fast** (`model: "veo-3-1"`, `input.model: "veo3_fast"`), first frame = the Nano Banana keyframe, 9:16, 720p or 1080p, 4/6/8 s, audio included | ~$0.30 per clip (720p), $0.325 (1080p) | Veo 3.1 Lite `veo3_lite` $0.15, Hailuo 2.3 std $0.15 / 6 s | **Kling 3.0 Pro** (`kling-3.0/video`, mode pro) $0.10/s silent at 1080p, 3–15 s, `kling_elements` keep up to 3 characters consistent |

Not worth it on Kie: Seedance 2.x (3–10× the price per second), Kling 4.0 (pricier than 3.0). Sora and Runway are not offered.

## API
- Create: `POST https://api.kie.ai/api/v1/jobs/createTask`, header `Authorization: Bearer $KIE_AI`, body `{"model": ..., "input": {...}}`.
  - Veo 3.1: `input = {model: "veo3_fast", prompt, image_urls: [first_frame_url], generation_type: "FIRST_AND_LAST_FRAMES_2_VIDEO" | "REFERENCE_2_VIDEO", duration: 8, resolution: "1080p", aspect_ratio: "9:16"}`.
  - Kling 3.0: `input = {prompt, image_urls: [first, last?], mode: "pro", sound: false, duration: "5", kling_elements: [...]}`; name characters `@name` in the prompt.
  - Nano Banana Pro: `input = {prompt, image_input: [refs], aspect_ratio: "9:16", resolution: "2K", output_format: "png"}`.
- Poll: `GET https://api.kie.ai/api/v1/jobs/recordInfo?taskId=...` every 3 s; `data.state` = success/fail; `json.loads(data.resultJson)["resultUrls"]`. Errors come back as HTTP 200, so check `code`. Files expire after 14 days, so download at once.
- Image inputs must be public URLs: upload local files to a temp host first (e.g. redpanda tempfile, used before), or use Atria media URLs.
- **Balance first:** `curl -s -H "Authorization: Bearer $KIE_AI" https://api.kie.ai/api/v1/chat/credit`. The key is shared with other routines that drain it (it fell from 1,560 to 102 in Nov 2026). If it's too low, say so at the top of the report and fall back to Atria (Kling 4.0 Flash ~52 credits per 5 s clip; Nano Banana image 3–6 credits) rather than stopping.

## Two proven formats (studied 2026-11-30, ads/video/research/animation/)
- **A. Pixar mechanism explainer** (BREAKDOWN_elias_pimple_cartoon.md; "$47K in 6 days"):
  - ~80 s, female VO at ~190 wpm over a quiet bed; small white uppercase captions mid-frame; hard cuts, median 1.6 s.
  - Beats: callout + failure hook → reframe ("isn't X, it's Y") → why every fix fails (one cross-section set, swap the treatment) → the cycle → the mistake → new mechanism + product → how it works → proof → identity close.
  - The enemy is a cute character with emotions inside a cross-section. Literal visual metaphors for every line (a carousel for "keeps it going"). One consistent hero character in 3 outfits.
- **B. Pixar emotional drama / "singing ad"** (BREAKDOWN_elias_youtube_ai_drama_tutorial.md; creator claims €200k+/month):
  - 2–3 min story with twists; the product is the resolution; music-led (Suno song), sometimes no VO.
  - The creator's own fixes: add subtitles, faster pacing, more B-roll.
- Both: build a style bible first, "tweak with your eyes" until the frames look right (prompts are only guidance), and show our real shoe (it must look exactly like the product). Go aggressive on story, stakes and villains (see house_style.md "Aggressive DR"); fictional characters are fine because they are clearly a story; never present invented stats, studies or reviews as real.

## Playbook
`pixar_playbook.md` (StefanBrain): the 9-beat blueprint with % timings for 60/75/90 s, character archetypes (sufferer / villain / hero), the visual-metaphor law, the Hybrid Bridge Rule (morph the 3D shoe into real product footage at ~50% and cut in real women walking), the audio and caption specs, 3 ComfortWear concepts, a 75 s shot-by-shot master script ("The Theme Park Collapse") and its style bible with generation prompts.

## Workflow
1. StefanBrain: script + scene list from the brief/reference (as for live action), plus a **style bible**: character descriptions, palette, lens, lighting, 3D/2D look.
2. Character sheets with Nano Banana Pro (front/side/expressions) → approve them yourself against the style bible (consistency first).
3. One keyframe per scene (Nano Banana Pro with the character sheets as references) → look at all of them on a contact sheet and re-roll misses before spending on video.
4. Animate each keyframe (Veo 3.1 Fast; Kling 3.0 Pro for the 3–5 hero shots with the main character in motion). Generate 1 take per scene, re-roll only the ones that fail.
5. Edit in the engine like any project (gen/ clips are exempt from the continuous-take check); the VO, captions, supers, end card and QA are the same.
6. Log credits per scene in the project README; report the total.
- Note from the account: AI-illustrated explainers (COM405/COM406) revealed the product late and underperformed. Show our real shoe (library product shots) early, even inside a cartoon.
