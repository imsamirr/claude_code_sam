# House style (WearOrtho long-form video ads)

Sources: our $20k+ spenders (ads/video/research/breakdowns/wearortho_W01-W26.md, scene_pacing_top_ads.md), COM376 (the caption system), user notes (feedback_ledger.md).

## Format
- 1080×1920, 30 fps, 9:16. Long-form story ads: 90 s – 6 min (our winners: median ~140 s; recent briefs 4–6 min).
- Three hook versions (H1–H3) share one body. Each hook = its own VO take; the body is one or two continuous takes.
- Master: H.264 CRF 17–19, AAC 192k, two-pass loudnorm to −15 LUFS / −1.5 dBTP (deliver.py). Also a 540p preview and an SRT.

## Pacing (user: "slow down the transition of the scenes")
- About 5 VO words per shot. Median shot 1.5–1.9 s. Measure with `scripts/pacing.py`.
- Lists run as bursts: when the voice lists things (rival brands, places, symptoms), each item gets its own 0.4–1.0 s shot. Outside a list no shot is under 1.2 s. Our editor's COM451: median 1.65 s with 19 % of shots under 1 s, all of them in lists (study: `ads/video/research/editors/COM451_HO1_study_2026-12-06.md`).
- Every shot is one continuous take of the source (engine `clean_inpoint` + `segments`): never a creator's jump cut inside a shot.
- Hard cuts on the phrase: the picture changes on the noun or verb it shows, and the caption stays the same across the cut. No dissolves (engine `DISSOLVE = 0`). The user's "slow down" note is met by continuous takes and the median, not by dissolves (COM451: 96 % hard cuts; the 12-01 and 12-02 studies found the same in every winner).

## Section accents (from our editor's COM451, 2026-12-06)
One accent per section change, nowhere else; never two in a row:
- Into the product reveal: a warm light flash of about 8 frames (engine `flash` on the first reveal shot), after a typed-on white caps title over a dim shot ("THE SAME ANSWER KEPT COMING UP"). That title is the one section title an ad may carry.
- Into a new feature or the guarantee: 3–4 frames of zoom or whip blur across the cut.
- Offer: freeze and blur the last shot (`blur`), scale the "60% OFF" sticker in from oversize over ~8 frames, then add the "FREE SHIPPING" ribbon; no caption while the sticker is up. Then the end card.
- Hold longer (3 s+) on emotional beats: the confession, "you deserve to be heard", the payoff.

## Captions (COM376 system, `text376.py`)
- Highlighted words are a solid colour with clear contrast on their box: no glow, blur or overlay behind text, even when the reference has one; check them at phone size (user on COM389, 2026-12-07: "The overlay is making it hard to see the words").
- Default for new live-action ads (our editor's COM451, which the user called great editing, 2026-12-06): white lowercase bold sans, at least 83 px at 1080 wide (size floor below; COM451 ran about 74 px, the ledger floor wins), black outline plus soft shadow, no box, 2–5 words, at most two lines, centred at ~72 % of the height (y ≈ 1385). If the project's `text376.py` has no outlined caption, add one (DejaVu Sans Bold, 6 px black stroke) and check it against `ads/video/research/editors/COM451_HO1/full_cap.jpg`. The task's reference video still decides when it shows a different system; the COM376 boxes (black bold in white rounded boxes, 83 px, y ≈ 1320) stay for iterations of ads built with them.
- When the subject is low in frame (shoes, feet, the floor), the caption moves to the upper third (~27 %, `cap_y` ≈ 520) for that shot. Moving the text is preferred to reframing the picture.
- One style from the first caption to the offer. The only coloured word is the brand name on the reveal (blue). Prices and rival names go in the caption itself ("$160 Hoka's").
- 4:5 safe area (user on COM483, 2026-12-06: "within the safety zone of 4:5 within 9:16"; same note on COM469): every caption, hook text, label, sticker and end-card line sits between y = 285 and y = 1635 at 1080×1920. Check one frame per text element before delivery.
- Captions follow the VO word timings exactly; no captions over the hook card or the end card.
- Size floor: captions at least 83 px at 1080 wide, hook text at least 78 px, whatever size the reference or parent ad uses. Matching a reference means its system (position, box or outline, case), never a smaller size; measure a reference only to go bigger (user on COM511, 2026-12-15: "Text caption is too small"; on COM514, 2026-12-15: "Can you make the text bigger size here"). When text grows, re-check every overlay pair for collisions in each hook.
- Brand and product names are spelled correctly on screen (Hoka Bondi, Brooks, Vionic, Orthofeet); never copy a parent's look-alike spellings (H0ka, Vion1c). On-screen numbers are digits: "3 out of 10", "$200", "60%", "30-day"; the voice may say them in words (user on COM511, 2026-12-15: "You can write the full name names correctly" / "instead of writing "Ten" or "two hundred", write the full number 10 out of 10, $200, etc.").
- Burned-in creator captions are removed: OCR scan (`textscan.py`), then crop-zoom ≤ 1.5× or inpaint.

## Hook text (user, 2026-11-30: "you are hiding the important scene with a massive hook caption… the user is watching the video, not reading")
- Hook scenes: before choosing them, rank our last 90 days of videos by hook rate (spend $1k+) and copy the scene order of the top ads of the same angle; this outranks the base ad's own opener (user on COM389, 2026-12-07; table in ads/video/research/hooks90/).
- Size: readable at a glance on a phone and never over the subject. The user has sent hook text back both ways: too big when it hid the scene (2026-11-30) and too small on COM483 (2026-12-06: "The hook font size should be 1x bigger", shadow 30 % lighter). Aim for a cap height of about 60 px at 1080 wide in a compact 2–3 line block (the size of COM451's headline), a light shadow, and do not copy a reference whose hook text is smaller than that.
- The hook SCENE is the hook. Hook text never covers the subject; it is on screen from 0:00 to 0:03 only, then scene + normal subtitles.
- The picture changes by 3 s whatever the text does: no hook shot over 3 s, no static stack of page recording + headline + keyed presenter. Evidence (weekly study 2026-12-07): COM454_HO3 held one static stack for 15.5 s (36 % hook, 7.5 % left at 0:22); COM408 6 s (32 %). JULYWK3 kept its headline ~6 s but changed the shot four times (42 % hook, the cheapest new customers of the week); the 3-second text rule above still applies to our cuts.
- Its look (position, size, box or no box) is copied from the task's reference video, not from a house template. No reference → a compact 2-line label in the top safe area, ≤ 60 % of the frame width.
- Exception, the presenter-over-b-roll hook (our editor's COM451; hook_learnings.md → "Presenter over b-roll"): a compact headline box in the top safe area (15–27 % of the height, three short lines, the condition or persona in red) may stay for the whole hook, up to ~8 s, because it covers nothing and the picture under it changes every 2–3 s. It leaves with the presenter. Any other hook text keeps the 3-second rule.
- Never show the same words as hook text and as subtitle at once. While hook text is up, no subtitle (or use the subtitle only).
- Rating / scorecard / list ads: the hook is on-screen text on its own shot that ends before the first item, not a spoken line (unless the brief's script asks for it spoken). Never lay hook text over a score or a named item, and never let the rule above hide a score's caption: every score gets its caption from its first word (user on COM511, 2026-12-15: "the podiatrist does not need to read the hook, it should transition directly into rating shoes"; after v3: "Can you ensure the hook is seperate from when the AI character is giving the rating").
- Never open with a red line that asserts a negative personal attribute about the viewer (Meta personal-attribute policy).
- Read references/hook_learnings.md (our 45 %+ hook-rate ads) before designing a hook.

- Hook built after a reference: match the reference hook's intensity and camera type. If it opens on a shock clip (a fall, CCTV, doorbell camera), ours does too; a calm scene on the same topic is not a match (user, 2026-12-09, COM509: "the hook does not seem extreme enough").
- Check, added 2026-12-14 (hook scene choice drew user notes on two ads in one week: COM389 on 2026-12-07, "improve the scene selection for the hook", and COM509 on 2026-12-09): before the first render, put our first 3 s of each hook beside the reference's first 3 s on one 2 fps sheet and write one line per hook in the plan: camera type (phone, CCTV, studio, drone), intensity (what happens to the person), and where the persona is. Any line where ours is calmer or a different camera type is fixed before render, not after the user sees it. No reference: compare with the top hook of the same angle in `ads/video/research/hooks90/`.
- The reference decides the format: an animated reference means an animated ad, whatever the brief's editor note says (user, 2026-12-09, COM507).

- Master at 1080x1920 even from a 720p source: captions, buttons and end cards are redrawn at master resolution in the original style, never copied as burned-in pixels from a lower-resolution source (user on COM552/COM553, 2026-12-14: "around the text there is some blur from the previous video ... quality needs to match the original"; method in presenter_swap.md). Recutting a parent with burned-in captions: paint them all out and redraw the whole caption track in one style; never mix the parent's captions with new ones (COM511, 2026-12-15).
- A shoe the presenter rates is shown big and sharp: about 60-65 % of the frame width, from a 1K/2K cut-out, in the chest band below the chin, with the caption just below it (same notes: "the shoe style look too small").

## Top text / supers (user, 2026-11-30: "You keep adding features/captions at the top of the video that's repetitive to the subtitle")
- Prefer none: our editor's COM451 has no top labels at all; features are counted by the words "first / second / and third" in the caption and rival names sit in the caption.
- If used, allowed ONLY for: (a) a numbered feature list ("1. ARCH SUPPORT", "2. WIDE TOE-BOX") and (b) a competitor brand name when the VO names it ("#1 HOKA"). Then show that product within the next 1–2 shots.
- Everything else stays in the subtitle: claims, guarantee, offer, quotes, section titles, "meet ComfortWear". No exceptions without a note asking for it.
- Never two at once; an emoji goes at the end of a line with a space before it.

## Subtitles vs picture (user, 2026-11-30)
- The subtitle never covers the main element. Keep the caption where it is and reframe the shot (shift/scale the picture up, `fy`/`z`) so the action sits above the caption band; generated shots are composed with the subject in the upper two-thirds.
- A caption wider than ~80 % of the frame is shrunk (long words like "podiatrist-recommended").

## Story rules that win (see performance_learnings.md)
- Show OUR shoe early when possible (winners reveal by 0:15–0:36; late reveals at 1:30–2:30 leak). In story VSLs where the brief places the reveal late, never show our shoe before the reveal line.
- Real people over AI drama. Expert on camera (podiatrist, nurse) helps.
- Literal B-roll: every shot shows the noun in its own VO words (grocery store → a grocery store, not back pain). A named competitor type shows that shoe's recognisable design; a named place shows the place (the Colosseum line shows the Colosseum).
- Mark the footage instead of cutting to a card: red arrows on the part being named, a red X over a desaturated shot of the bad option, a green tick on ours, red "???" over a thinking face on the question line, an anatomy or pressure overlay tracked onto the walking shoe for the mechanism (COM451, 12 such marks in 154 s).
- The reveal is an action, not a packshot: a hand pulls the shoe out of our bag or box on the brand's name.
- If a shot needs explaining, replace it: anatomy reads as ONE foot from the side, comparisons show both shoes side by side, walking shows real steps.
- Animation/mechanism inserts are a winning pattern in our account: plan them in every long-form edit (user, 2026-11-30).
- Expert ads: keep the expert on screen while the picture changes, don't hold a static talking head and don't drop the expert for the whole body. Evidence 2026-12-13 (watched 2026-12-14): COM423_HO1 and COM336 share the script and the Europe footage; COM423 keeps a lab-coat presenter keyed at the bottom for the whole ad and made 2.56 at a $114 CPM, COM336 has no presenter and made 0.92 at $162 (one week, both under $1.1k). When an iteration's parent has no expert on screen (COM336, Kyro369v2), propose a cut with the expert keyed in as its own test; do not slip it into a card that changes something else. In the hook the expert can be a large keyed cut-out (bottom-left, half the frame height) over full-screen b-roll that cuts every 2–3 s while her take runs unbroken, with her credential typed on as a lower third for the first ~2.5 s (COM451; a personal name only when the brief or the user gives it, see Offer, claims, compliance); she then drops out and returns full frame at the turns (the price objection, the value line). In the body use a small picture-in-picture (~20% of frame height, bottom centre or bottom-left, below the caption band) over literal B-roll, or a split with the mechanism animation in the top 60% and the expert below. Evidence (weekly study 2026-12-01, editing_library.md): COM225 Spanish keeps the doctor as a cut-out over B-roll from 0:37 to 1:16 (hold 29.2%, p50 retention 17.5%, the best curve in the account, 1.73 ROAS); OCTWK4 ParkDay puts the podiatrist under the foot animation at 0:23–0:35 (hold 26.7%, 1.59). Counter-example: COM408 opens on one cluttered static expert frame for 6 s (32% hook, 10.7% hold).
- The foam-collapse line gets a hands-on proof shot: a thumb pressed into the worn rival foam and the same press on ours, both shoes in frame when possible. Real footage in live-action ads (request a pickup if the library has none; never a generated press shown as real); in cartoon dramas a character does it inside the story. Evidence (same study): three rising competitor ads stage it (Orthora m1966759870979131 at 2:15, Healthy Feet m5400400963519929 at 3:02 and 5:45, Healthy Feet m1881242109965910 at 0:34); the 11-29 deep dive found no foam-versus-ours press in any of our 9 top videos, a gap already listed on 11-22 (OCTWK4 presses a rival sole at 0:41, never ours beside it).
- No recognisable shot twice in one ad; drop any shot that can't hold ~1.5 s.
- Payoff shots show OUR shoes on her feet (not clogs, not a competitor).
- Competitor teardown: the brand named in the VO is the brand on screen (never a Skechers in the New Balance section).
- Rival shoes other than Skechers show their real logo, sharp and readable, generated shoes included: a logo-less or soft generated shoe reads as "blurred". Check each generated rival shoe at full size before lip-sync; no blur or zoom-blur accent on a shot whose job is to show a rival's logo (user on COM514, 2026-12-15: "Can you remove the blur off the logos here. Only keep the blur for skechers"); restated on COM562, 2026-12-17: "ONly shoe that needs logo to be blurred is Skechers. The rest are fine."). When an iteration reuses a parent's rival cut-outs, replace every non-Skechers blur and check the Skechers cut-out for a second logo the parent left sharp (COM55's "S SLIP-INS" heel badge).
- When a presenter names a rival shoe on camera, a background-free image of that shoe appears with its name and price, below the face and above the subtitle, never over the face (user on COM483, 2026-12-06). Skechers image without the logo.

## Aggressive DR (user, 2026-11-24 and 2026-11-30: "as aggressive as possible", "be an aggressive direct response video editor")
- Hit hard: name the villain (brands, "the shoes in your closet"), fear of loss (independence, the Disney trip, the grandkids), hard reframes, blunt teardowns, urgency (deadline offers, FSA Dec 31), dramatized stories and Pixar dramas with twists.
- Lead with every claim we can back: doctor-recommended, podiatrist-recommended, 30-day money-back guarantee, 500,000+ customers. Experts on camera recommend the shoe outright.
- The hard edge: a fact presented as real must be real. No invented stats/studies/percentages, no fake reviews or named "customers" presented as real, no "cures/treats" claims. Dramatized or fictional characters are fine when it's clearly a story. Meta rejects asserting the viewer's personal attributes ("you're overweight"), so frame it as "if you're plus-size…" or a character's story.

## Offer, claims, compliance
- A line that names the sale shows the home page's sale hero, captured live that day with the countdown bar out of frame; the product page is for a line that names the price (user on COM389, 2026-12-07).
- One offer per ad. Guarantee = 30 days everywhere (never 45). Free shipping where the brief says so.
- Current sitewide offer (user, 2026-11-30): "HOLIDAY SALE 60% OFF + FREE SHIPPING" / "Get 60% OFF Sitewide + Free Shipping". No "Black Friday", no end date. Write "500,000+".
- No treatment or cure claims ("zero pain", "plantar fasciitis doesn't get better"), no invented rankings ("#1 recommended"), no invented stats, no invented reviews. "Doctor-recommended" / "podiatrist-recommended" are approved claims.
- Real reviews only: use the library's "5 star reviews" screen recording or real review screenshots.
- Doctor names: no doctor's name in a lower third, caption or VO unless the brief or the user names that person (CLAUDE.md: never named real doctors or invented doctor counts). Use the credential ("Podiatrist", "DPM"). Flag any name found in a parent ad. Evidence: the 2026-12-06 deep dive flagged named doctors in COM284, COM454, COM458 and COM459; watched 2026-12-07 in COM284, COM320 and COM454_HO3.
- Offer audit on every iteration, remake and re-edit before render: list every place an offer, a percentage, a guarantee length, a sale name or a date appears (VO, captions, stickers, end card, borrowed end cards, website screen recordings including their banners and bars) and match each to the current offer above. Report the list in the delivery note. Evidence: four weeks of deep dives; watched 2026-12-07: 40 % + 45-day end cards in COM55 and Kyro390v1_H5, "UP TO 40% OFF" in JULYWK3, a Black Friday bar inside COM454_HO3's page recording.
- Skechers logos patched in every frame (skechers_blur.md).
- Real, named people's faces never presented as our narrator. TikTok creator clips need a licence before launch (asset_sources.csv lists them).

## End card
- Last shot: our shoes with the offer card (offer from the brief / current offer above, no end date unless the brief gives one) and the pulsing red arrow, held through the spoken CTA line plus 3–7 s (COM451: 10 s). The end card and the offer sticker just before it are the only places the offer appears as on-screen text.
- Library "CTA animation.mp4" shows "45 days" and an old offer: do not use.
- An end card the user hands over is used whole and untouched from the CTA line, with captions stopped at its first frame; check its offer against the claims list (user on COM514, 2026-12-15: "Use this endcard instead", CW_Endcard_2.mp4). That note was for COM514; it does not make CW_Endcard_2 the end card of other ads.
- Iterations of a parent with no end card get one (JULYWK3, COM284, OCTWK4 and COM447 end without one; deep dive 2026-12-06).

## Voice (user on COM483, 2026-12-06: "The doctor sounds too much like AI … make him sound more real")
- Before choosing a voice, measure the reference's or original's narrator: median pitch, pitch range, pace. Pick the closest match and an expressive setting. A deep announcer voice (COM483 v1: 95 Hz against the original doctor's 144 Hz) reads as AI. Voice cloning is not available on our key.
- A new voice changes every word time: rebuild the shot timings and re-sync any lip-synced clips before rendering.
- The delivery says the voice was chosen by measurement and not heard.

## Lip-sync on Kie (editor retros COM500, COM555, COM569, 2026-12-17)
- Kie `volcengine/video-to-video-lip-sync` (~7-8 credits/s, re-mouths a real take) answered "server busy" to every job for hours on 2026-12-17 (COM500 ~1.5 h, COM555 10+ rounds of retries; 5 of COM555's 8 presenter spans shipped as closed-mouth push-in stills). When it is busy, fall back to `kling/ai-avatar-pro` from a clean still (it ran all 12 of COM569's spans back to back with no "server busy"), at about 20 credits/s: price the spans first (seconds x ~20) and stay within the card's budget.
- Submit every lip-sync job in the first 10-15 minutes, before sourcing, and keep a still fallback for each span from the start.
- The Kie balance is shared with other editors (COM555 saw 899 fall to 28 in three hours): count your spend from each job's `creditsConsumed` in `_log.json`, not from the balance difference.

## Music
- Voice-led ads: a quiet bed under the VO (−17 dB vs VO RMS for confessional pieces, −13 dB for energetic ones). Atria `ad_maker_video_ad_media_music_generate` (instrumental) works; ElevenLabs music is not enabled on our key.
