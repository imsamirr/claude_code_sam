# House style (WearOrtho long-form video ads)

Sources: our $20k+ spenders (ads/video/research/breakdowns/wearortho_W01-W26.md, scene_pacing_top_ads.md), COM376 (the caption system), user notes (feedback_ledger.md).

## Format
- 1080×1920, 30 fps, 9:16. Long-form story ads: 90 s – 6 min (our winners: median ~140 s; recent briefs 4–6 min).
- Three hook versions (H1–H3) share one body. Each hook = its own VO take; the body is one or two continuous takes.
- Master: H.264 CRF 17–19, AAC 192k, two-pass loudnorm to −15 LUFS / −1.5 dBTP (deliver.py). Also a 540p preview and an SRT.

## Pacing (user: "slow down the transition of the scenes")
- About 5 VO words per shot. Median shot 1.5–1.9 s, no shot under 1.2 s unless it's a deliberate burst. Measure with `scripts/pacing.py`.
- Every shot is one continuous take of the source (engine `clean_inpoint` + `segments`): never a creator's jump cut inside a shot.
- The cut lands in the pause before the word, with a 4-frame dissolve.
- Hold longer (3 s+) on emotional beats: the confession, "you deserve to be heard", the payoff.

## Captions (COM376 system, `text376.py`)
- Black bold text in white rounded boxes, 2–4 words, at y ≈ 1320 (moved over a cleaned band when a source had burned-in text). 83 px at 1080 wide or larger.
- Captions follow the VO word timings exactly; no captions over the hook card or the end card.
- Burned-in creator captions are removed: OCR scan (`textscan.py`), then crop-zoom ≤ 1.5× or inpaint.

## Hook card
- White rounded card mid-frame: first line(s) red caps, rest black caps (`text376.hook_box`), on screen for the hook's first 3–5 s.
- Frame it as a quote, confession or callout. Never open with a red line that asserts a negative personal attribute about the viewer ("IT'S A WEIGHT PROBLEM"): Meta personal-attribute policy, and it insults her before the turn.
- Name the audience in line one ("plus-size", "over 60", "nurses").

## Supers (top-third headlines, `text376.section`)
- One per beat, never two at once (engine truncates overlaps), max ~3.6 s.
- Only real beats: section titles (#1 HOKA), the quote, the 4 needs, timeline steps (DAY 3 / WEEK 1 / WEEK 2), the offer. No feature word floating on every shot.
- An emoji goes at the end of a line with a space before it (a line that is only an emoji renders as a box).
- When a super names products, show those products within the next 1–2 shots.

## Story rules that win (see performance_learnings.md)
- Show OUR shoe early when possible (winners reveal by 0:15–0:36; late reveals at 1:30–2:30 leak). In story VSLs where the brief places the reveal late, never show our shoe before the reveal line.
- Real people over AI drama. Expert on camera (podiatrist, nurse) helps.
- Literal B-roll: every shot shows the noun in its own VO words (grocery store → a grocery store, not back pain).
- Payoff shots show OUR shoes on her feet (not clogs, not a competitor).
- Competitor teardown: the brand named in the VO is the brand on screen (never a Skechers in the New Balance section).

## Aggressive DR (user, 2026-11-24 and 2026-11-30: "as aggressive as possible", "be an aggressive direct response video editor")
- Hit hard: name the villain (brands, "the shoes in your closet"), fear of loss (independence, the Disney trip, the grandkids), hard reframes, blunt teardowns, urgency (deadline offers, FSA Dec 31), dramatized stories and Pixar dramas with twists.
- Lead with every claim we can back: doctor-recommended, podiatrist-recommended, 30-day money-back guarantee, 500,000+ customers. Experts on camera recommend the shoe outright.
- The hard edge: a fact presented as real must be real. No invented stats/studies/percentages, no fake reviews or named "customers" presented as real, no "cures/treats" claims. Dramatized or fictional characters are fine when it's clearly a story. Meta rejects asserting the viewer's personal attributes ("you're overweight"), so frame it as "if you're plus-size…" or a character's story.

## Offer, claims, compliance
- One offer per ad. Guarantee = 30 days everywhere (never 45). Free shipping where the brief says so.
- No treatment or cure claims ("zero pain", "plantar fasciitis doesn't get better"), no invented rankings ("#1 recommended"), no invented stats, no invented reviews. "Doctor-recommended" / "podiatrist-recommended" are approved claims.
- Real reviews only: use the library's "5 star reviews" screen recording or real review screenshots.
- Skechers logos patched in every frame (skechers_blur.md).
- Real, named people's faces never presented as our narrator. TikTok creator clips need a licence before launch (asset_sources.csv lists them).

## End card
- Last shot: our shoes (pairs on a rug) with a white hook_box card "40% OFF + FREE SHIPPING / 30-DAY MONEY-BACK GUARANTEE / TAP BELOW 👇" (offer from the brief) and the pulsing red arrow sticker, held ~3 s.
- Library "CTA animation.mp4" shows "45 days" and an old offer: do not use.

## Music
- Voice-led ads: a quiet bed under the VO (−17 dB vs VO RMS for confessional pieces, −13 dB for energetic ones). Atria `ad_maker_video_ad_media_music_generate` (instrumental) works; ElevenLabs music is not enabled on our key.
