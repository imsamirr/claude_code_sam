# Native long-copy ad images: background study (2026-12-14)

**Trigger:** Samir said the LF35V–LF40V scroll-video backgrounds were "way too dark" and asked for research into the
image style that native ads with 700+ character copy use. TrendTrack isn't connected to these sessions (no API key or
connector), so the study ran on the Atria library with the same filter.

**Method:**
- Atria `inspo_ad_search`: image ads, English, `min_body_length` 700 and 3000, sorted by impressions, 14–21+ days running.
- 24 top images downloaded and measured for mean brightness (luma 0–255).
- Contact sheet: `2026-12-14_native_longcopy_image_refs.jpg`.

**What the winners look like (3,000–32,000 character story ads):**
- Bright, flat, ordinary phone snapshots. Mean luma ranges 65–210, and most are 100–200.
- Daylight from a window or plain room light. No grading, no vignette, no moody low-key light.
- One clear subject, big and centred, in an everyday moment. Examples:
  - a man walking through his kitchen
  - bare feet in pink pajama pants on carpet
  - a podiatrist holding a patient's foot
  - a Ziploc bag with a sticky note
  - a handwritten note next to a ring
  - a dog with a parcel in a kitchen
- They look like a real person's camera roll, not an ad. Text overlays are rare on the story ads; the 700–2,000
  character "offer" ads use more designed graphics.

**Ours before:** luma 31–89. The cause was `IMG_STYLE` asking for "low-key, moody" light with "the lower half darker",
plus `eq=brightness=-0.06` in the render.

**Fix (ads/scroll_video.py):**
- New `IMG_STYLE`: a bright, ordinary, unedited daylight snapshot, flat exposure, true colours, one subject large and
  centred, no text, never a screenshot, no shop signs.
- Render brightness set to 0.
- The 5px black text stroke keeps the white text readable on bright images (checked on mock frames).
- LF35V's Shark Tank backgrounds were not changed in this pass.

**After:** the 15 LF36V–LF40V backgrounds measure luma 112–167. Each folder keeps the old image as `bg_dark.jpg`.
