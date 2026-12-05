# Images, videos and the main gallery image (lessons from the SolaSculpt build)

Source build: `landing-pages/solasculpt/` (HANDOFF.md rounds 1–6). Kie.ai key is in env `KIE_AI`.

## Kie.ai images (`landing-pages/retra/tools/kie.py`, copy at `landing-pages/solasculpt/tools/kie.py`)

- **Product consistency:** pass the user's product photos as `refs` (raw.githubusercontent URLs pinned to a pushed
  commit SHA) and say "exactly as in the reference" for the device, packaging and print.
  - AI still garbles small print (e.g. "2.82 fl oz / 80g" came back "2.02 fl oz / 00g"). Zoom in on labels and say so in the report.
- **Recreating a competitor image** ("make it exactly like theirs"):
  - Save their image to `refs/user/` and pass it as the first ref ("same composition, scale, camera angle").
  - Our products go in the other refs.
  - Then add the text in HTML (below), not in the AI image.
- **Rate limits:** submit with ≥ 2 s between jobs, or Kie returns 429.
- **"Sensitive" refusals:** underwear, bra-and-briefs and bare thighs or bellies close up get flagged, even for a
  body-care product.
  - Use leggings, cycling shorts, sports bras or athletic tops. A calf or forearm works instead of a thigh.
  - Rerun only the failed job.
- **Before/after placeholders:**
  - Generate them only as clearly temporary placeholders, without a "sample" watermark if the user asks.
  - Say in every report that they must be replaced with real customer photos (FTC).
  - Decline "more drastic" fake results.
- **Gitignore raw PNGs** (`images/gen/`). Commit the JPGs the theme uses (`tools/tojpg.py`).

## Main product image (gallery slide 1) in a competitor's layout

Build it as HTML + Playwright, not as one AI image:
- an AI product shot as the base;
- the badges, benefit pills, headline, tech line and offer strip as HTML/SVG;
- copy from StefanBrain.

Source: `landing-pages/solasculpt/gallery-src/hero2.html`; render it with a 1600×1600 element screenshot.

- **Product shot:** generate it on a **flat, plain studio background** ("seamless plain light grey, crisp lighting,
  NO light rays, NO haze, NO glow, NO blur"). Then set the page background to the photo's exact edge colour (sample the
  corner pixels).
  - The user called light rays, radial masks, blurred backdrops and fade gradients "cloudy" and asked for them gone.
  - If the photo's floor or one side is a shade darker, blend only that edge with a 70–110 px linear mask. Never blur
    anything behind the product.
- **Badge replacements:** replace badges we can't claim (e.g. "third-party lab tested") with a claim we can make;
  ask StefanBrain for the wording.
- **Offer strip %:** check that it matches price and compare-at ($109.95 vs $369.95 = 70%).
- **Swapping slide 1 without touching the rest of the gallery** (`productSet` with `files` replaces ALL media):
  1. `fileCreate` the new image, using a new file name to avoid CDN caching.
  2. `fileUpdate` with `referencesToAdd: [product]` on the new image and `referencesToRemove: [product]` on the old one.
  3. `productReorderMedia` the new image to position "0".

## Kie.ai video (Veo 3.1): `scripts/kie_video.py`

- **Job shape:** `{"name","prompt","image","duration":4|6|8,"aspect_ratio":"16:9"|"9:16","tier":"veo3_fast"}`.
  - `image` is one URL (start frame) or two (first and last frame).
  - Each clip costs about 60 credits (≈ $0.30).
  - It skips names already downloaded, so a rerun only does what's missing.
- **Silent B-roll:** end the prompt with "Silent: no speech, no voices, no music, no text."
- **Talking presenter:** start from one still of the presenter (generate it with refs of the competitor's frame for
  framing and of our product in her hands). Then make one 8 s clip per script line:
  - put the exact line in the prompt in quotes;
  - describe the same voice every time ("warm, calm, clear, friendly American female voice, natural mid-pitch");
  - finish with "static camera … lips in sync … no music, no subtitles".
  - **Make 2 test clips first.** Check the speech against the script with faster-whisper (`small.en`, pass a numpy
    array from `ffmpeg -f s16le -ar 16000`; the av file path is buggy). Then run the rest in the background.
  - Check voice consistency across clips (median pitch per clip within about ±25 Hz) and tell the user to listen.
- **Gallery or section loops:** silent H.264, `-movflags +faststart`, no audio track.

## Presenter video like a competitor's ("make the exact video but with a different person")

1. **Study theirs.**
   - Download it, then transcribe it with Whisper.
   - Tile one frame every 6 s to see the structure: presenter vs B-roll, caption style, name lower-third, labels.
   - Save these in the scratchpad.
2. **Script from StefanBrain.** Ask for:
   - numbered lines of ≤ 20 words (fits 8 s), each marked PRESENTER or B-ROLL with the visual;
   - an on-screen label of ≤ 18 characters;
   - an honest lower-third.

   Don't copy their lines.

   **Honesty rules:**
   - The presenter is not a doctor or specialist. Ours was "Elena, SolaSculpt Team" with "AI-generated presenter" in
     the lower-third.
   - No study, lab or numbers we don't have: drop that segment.
3. **Presenter clips:** one Veo clip per line, all from the same still. B-roll stills come from Kie images with
   product refs; animate them with Veo, 6 s each. Graphics (cost table, week calendar, guarantee) are HTML screenshots
   with a slow zoom.
4. **Assembly** (`scripts/presenter_build.py`):
   - Every line's **audio comes from its presenter clip** (trimmed at the last word + 0.3 s), so the voice is
     continuous. On B-roll lines the picture is swapped and slowed to fit.
   - Crop 9:16 to 4:5 (720×900, presenter `crop=720:900:0:175`).
   - Captions are 3–4-word chunks from the Whisper word timings. Fix brand-name spellings in them ("Sola Sculpt" →
     "SolaSculpt").
   - Burn in an ASS file with libass (Inter is installed): white bold captions with a black outline; boxed labels on
     B-roll only, not on graphics that already have a title.
   - Keep `tmp/raw.mp4`: it is the same video with no text. Users ask for it. If you hand it over, mention that the
     AI disclosure goes with the captions.
   - About 24 lines ≈ 2:45; 34 clips ≈ $10.
5. **On the page:** a section video with sound needs `controls: true, autoplay: false, muted: false,
   preload: 'metadata'` plus a big play-button overlay that hides once the video plays. In the SolaSculpt feature
   section these are the "Video has sound and a play button" and "Dark background" settings. Test that `currentTime`
   advances and `muted` is false after clicking play.

## Uploading videos to Shopify

1. `stagedUploadsCreate` with `resource: VIDEO`, `httpMethod: POST` and `fileSize` = **exact** current byte count
   (`stat -c %s`).
   - The policy range is [size, size]. "EntityTooLarge" or "EntityTooSmall" means the file changed after staging, for
     example after a re-encode. Stage again.
2. POST it with `scripts/stage_upload.py target.json file.mp4` (expects 204).
3. `fileCreate` with `originalSource` = `resourceUrl`, `contentType: VIDEO`.
4. Wait for `fileStatus: READY`, then reference it in sections as `shopify://files/videos/<filename>`.

## Deliverables users asked for along the way

Keep each in `deliver/` (gitignored except SVGs) and send with SendUserFile (absolute paths; images taller than
8000 px arrive scaled, so offer a zip):
- device alone, gel alone, logo (PNG + SVG, plus a white version), kit with packaging;
- each bundle tier as one image;
- the presenter video with and without text;
- a zip of every asset.
