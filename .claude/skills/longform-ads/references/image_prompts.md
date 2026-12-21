# Story images (Kie.ai): style, prompt recipe, QA

## The style (from long-form winners saved in Atria)

Almost every winning long-form static uses an **amateur phone snapshot of one moment or object from the story**:
- foamy toilet water, swollen feet on a rug, dentures on a sidewalk, a flashlight in a washer drum, a couple on a couch

**What they don't have:** studio polish, ad layout or overlaid text. The product rarely appears.

**Native ad image types that work:**
- the domestic-shame moment, which doubles as the hook (Orthora: "The Peas Were Supposed to Be Dinner.")
- photo misdirection ("Nobody punched me")
- a hand-drawn split diagram

## Bright native look (user feedback + study, 2026-12-14): applies to static images AND scroll-video backgrounds

**Feedback:** Samir: "The background images are way too dark… look at the style of images they are using for their native
ads [ads with copy longer than 700 characters]. We are video scrolling long form native ad, but it's the same concept."

**Evidence:** the top-impression Atria image ads with 3,000+ character copy, running 21+ days. The contact sheet is in
`ads/brands/comfortwear/research/2026-12-14_native_longcopy_image_refs.jpg`; the full note is `2026-12-14_native_background_study.md`.
- **Brightness:** mean luma (0–255) runs 65–210, and most are 100–200. Our moody backgrounds were 31–89.
- **Light:** daylight from a window, open shade or plain overhead room light; flat, even and slightly overexposed.
  Never golden hour, night, candle or lamp glow, vignette or colour grading.
- **Subject:** one clear subject, large and centred or near-centred, in an ordinary moment at home, at work or out.
  Examples:
  - a man mid-step in his kitchen
  - bare feet in pink pajama pants on a carpet
  - a podiatrist holding a patient's foot in a bright clinic
  - a Ziploc bag with a sticky note on a granite counter
  - a handwritten note beside a ring on a table
  - a dog nosing a parcel in a kitchen
- **Feel:** a real person's camera roll, not an ad: cluttered real rooms, ordinary clothes, a slightly crooked frame.
- **Text:** story ads almost never put text on the image. The 700–2,000 character "offer" ads do use designed graphics
  (a price, a quote card), but that is a different format; don't copy it for story images.

**Rules for every long-form image and scroll background:**
1. **Bright by default.** Daytime or a well-lit interior. A night story moment is shot indoors under plain room light,
   or moved to the next morning. Fireworks, sunsets and dark bedrooms become daytime equivalents (for example a family
   photo in a sunny plaza, a nurse with her feet up on a couch on a bright afternoon).
2. **Brightness QA:** both scripts print each image's mean luma. Re-render anything under 95, and aim for 110–200.
   Check with `python -c "from PIL import Image,ImageStat;print(ImageStat.Stat(Image.open('bg.jpg').convert('L')).mean[0])"`.
3. **Scroll-video text stays readable without darkening the photo:** the 5px black outline on the white text carries
   it. Render brightness is 0 (it was -0.06). Don't ask for a "darker lower half"; check one mock frame instead.
4. **A person in the scene beats an empty object shot** for story ads: the narrator or the persona, plainly dressed and
   matching the persona's age and size, mid-action. Object close-ups (worn-out sneakers held up, a cut-open shoe) are
   fine as one of the set.
5. **Research refresh:** when the format or brand changes, repeat the study.
   - Use **TrendTrack** if it is connected; the user prefers it. It needs a login or API key, and these sessions had neither on 2026-12-14.
   - Otherwise use Atria `inspo_ad_search`:
     - `media_format=["image"]`, `min_body_length` 700 (offer ads) or 3000 (story ads)
     - `order=most_impressions`, `min_days_running` 14+, `language=["en"]`
     - `fields=["advertiser_name","body_length","preview_image_url","days_running"]`
   - Download 20–25 `preview_image_url`s, make a contact sheet, measure luma, and note the light, subject and framing patterns.

## Competitor image ideas that are running long (Atria study, 2026-12-15)

**HIKE (insider-world statics, "Fall Prevention Tips" page):** the main image is an OLD film print of the narrator in her past job, matching line 1 of the story: the florist beside a decorated Christmas tree, the florist at her workbench, a 1990s line-dance hall (m2282934529162188 15.5k at 31 days, rank 5; m1729743512047270 14.6k, rank 3). The payoff images are present-day daylight snapshots (an older woman walking outdoors, grandson and grandma by a Christmas tree). For these, set `"style": "archival"` in the spec: `ads/longform_images.py` then swaps in `ARCHIVE_STYLE` (1980s–90s point-and-shoot print, flash or daylight, warm faded colours, grain, no border or date stamp; still bright). Use it for the A image of an insider-world concept only; the other three stay phone photos.

**Cuurt (witness statics, "Active Court Community"):** the image is the witness's point of view on an evidence moment, never a posed product shot: the wife in the truck's passenger seat with her paddle and his hand on her knee (12.6k, 63 days), taped toes and a dented water bottle, bare feet on a garage floor beside a paddle, a sign-up clipboard on the court fence, the wife asleep seen through a half-open door. Build the A image of a witness concept the same way: the behavior the narrator noticed, shot from where the narrator stood.

## Image roles in long-running wellness statics (10-story study, 2026-12-20)

None of the 10 images explains the product, and only 1 shows it. Each image plays **one role in the story**, and line 1 or the story points back at it. Pick the role first, then the scene. File: `ads/brands/comfortwear/research/learning/2026-12-20_longform_breakdown_10_stories.md`; contact sheet `img/2026-12-20_longform_10_stories.jpg`.

| Role | Seen in | What it shows | Comfort Wear version (ideas) |
|---|---|---|---|
| **The "after", as the narrator's profile photo** | BioRoot sleep m913289891856089 (luma 161) | the narrator rested and smiling, café, daylight | the narrator laughing at a market stall or on a walk, shoes not the subject |
| **Same-place before/after diptych** | BioRoot liver m1830986591645853 | the same woman at the same terrace with the same wine glass: wrecked, then fresh | the same bench or hospital corridor months apart: sitting with shoes off, then standing; two frames in one 4:5 image |
| **The "before" moment from line 1** | BioRoot knees m1090758670090885 (989k reach in 23 days) | the old farmer leaning on the gate, dog at his feet | mum leaning on the shopping trolley or the kitchen counter, taking weight off her feet; **write the hook to point at it ("this photo")** |
| **The setting, no person** | Kaori cabin m967019179392643 (216 days) | an empty lakeside lawn, a hula hoop, kayaks | the empty Disney bench, the hospital locker room, the cruise-ship deck |
| **The villain or witness at a low point** | Kaori Tulum m991794330383847 (206 days) | the sunburned husband on his phone by the pool | the sister-in-law who said "you'll slow us down", now sitting out at the theme park |
| **The feared future** | Nova m2114285166124636 (X-ray of hardware) | a medical image of where this leads | *not for Comfort Wear*: implies a medical outcome; skip |
| **Evidence on a screen** | MendMD m4894283014132342 (barium swallow) | a monitor photo of a test with an arrow | a step counter or a phone photo of the shift schedule; never a fake app UI or a medical scan |
| **Result plus package** | Healthy Petz m3155988194602637 (278 days) | the happy dog, the bottle, the opened box | the opened box on the porch with the shoes beside it, the narrator's feet up; a product shot is allowed here because the hook is about the purchase |
| **A symbolic object** | Auniva m1450228956570288 (chili pot) | the thing the narrator lost, then got back | the unworn walking boots by the door, the wedding-dance shoes in the closet, the theme-park ticket on the fridge |
| **The problem close-up** | Aurlux m2734853706894512 (194 days, stubble close-up) | the problem exactly as the copy describes it | feet at the end of a shift (red marks, a swollen ankle, sock lines), shot flat and unflattering; check it against the Meta personal-attributes rule (the narrator's feet, not "your feet") |

Rules from the set:
- Use one role per image, and say the role in the spec (`"role": "before|after|diptych|setting|villain|evidence|result|symbol|problem"`).
- The 4 images of a concept use 4 different roles.
- 6 of 10 are bright daylight (luma 110–161). The darker ones are screens and food (77–111). The bright-native rule above still applies to people and places.
- The image of the strongest new ad *is* line 1, so write the A image and the hook together.

## Image ideas from this week's long-form launches (market study 2026-12-21)

All of these are launches, except where the advertiser's earlier ads give run proof. Main images were checked by eye.

| Ad | Image | Role (2026-12-20 table) | Comfort Wear version (ideas) |
|---|---|---|---|
| HIKE Disney m1695824521896356 (skeleton at 37 d) | Main Street at night, crowded; a woman sitting on the curb rubbing her knees while her family walks on | **the villain or witness at a low point**: a *guest* from the story, not the narrator | the cruise-port pier or the airport moving walkway with one woman sitting on her suitcase while the group walks on |
| HIKE salon m1789415892139921; flight attendant m3126672794343505 | the narrator today: at a scenic overlook at sunset; in a navy lace dress beside a wedding cake | **the "after" as a profile photo** | the narrator at the overlook on a Europe trip, or at a daughter's wedding, shoes not the subject |
| Volosso m1487215600285154 | an empty hospital room: a bed with the rail up and a takeaway coffee cup on the tray table | **the setting, no person** | the empty staff break room at 3 p.m. with a pair of shoes kicked off under the table |
| Luvana m1170722532434402 | a tidy living room with a lit candle on the coffee table | **a symbolic object** (the candle "in every room" from line 1) | the ice-pack drawer in the freezer, or the foot-soak tub by the couch |
| Dr. Woof m3115647132106584 | POV in an airplane seat: her legs and white sneakers on the floor | **the "before" moment from line 1** (point of view) | POV of her feet under the seat in front before landing in Lisbon or Rome |
| Auniva m1635200981242245 (#1 of 237) | a glass of sweet tea and a water glass on a diner table | **the trigger object from line 1** | the travel-day step counter at 21,000 on her wrist resting on a café table |
| YouthRite m4806099622942246 | a sepia archival photo of a woman walking on a beach in a skirt | archival "past" (HIKE's style, see the 2026-12-15 section) | a 1980s film print of the narrator in her nurse's whites or her first classroom |

**Rule this week adds:** the image may show **a stranger from the story at their low point** rather than the narrator (HIKE Disney). It works when line 1 or an early paragraph describes that moment ("I watched a mother… sit down on a bench… She could not stand up").

## Tooling

**Script:** `python ads/longform_images.py --brand <brand> <IDs>`

**Model:** Kie.ai `nano-banana-pro`, called with `aspect_ratio` "3:4" and `resolution` "1K". It was chosen in a side-by-side test:
- `google/nano-banana` looked too polished.
- `seedream/4.5` added Polaroid borders and theme-park castles.

**Finish:** a 3:4 render is centre-cropped to 4:5, sized 1080×1350, and saved as a JPEG at quality 84, like a phone photo uploaded to Facebook.

**Specs** go in `<output_dir>/images/specs.json`:

```json
{"LF05_A": {"copy": "what moment this is", "prompt": "...", "size": "3:4",
            "overlay": {"type": "imessage", "time": "Today 7:42 PM",
                        "bubbles": [{"text": "Wish you were here.", "me": false},
                                    {"text": "I'm 200 feet below you. In my socks.", "me": true}]}}}
```

Use `overlay` for any text the story depends on. Never ask the model to write it, and avoid emoji in overlays (the font may not render them).

**Credits:** check the balance with `GET https://api.kie.ai/api/v1/chat/credit`.

## Prompt recipe

The script prepends the iPhone style automatically: camera roll, edge to edge, no UI, deep focus, flat HDR, noise, crooked framing, no logos. Each spec prompt adds:
1. **Who took it, from where, and when.** For example "taken by her daughter from about 10 feet away with the flash", or "from the driver's seat".
2. **The scene in concrete nouns.** Name the people (age, build, clothes matching the season), the objects, and the light.
3. **The story detail that must be right,** marked IMPORTANT. For example "her feet are only in socks; her sneakers sit empty on the pavement".
4. **Shoes or products:** "plain smooth side panels in a single solid color, no stripes, swooshes, letters or logos".
5. **Places:** "no castle, no characters, no recognizable landmarks", when relevant.

**A set of 4:** A is the hook moment. B, C and D are other moments: a failed fix, the mechanism prop or self-test, and the payoff (opening image reversed). Vary indoor and outdoor, day and night, people and objects.

## QA: failures seen and their fixes

| Failure | Fix |
|---|---|
| Fake Instagram or app UI, captions, "iPhone 13 · 3:26 AM" bar | Don't write "posted to Facebook" or "taken on an iPhone 13". The style already says "no captions, timestamps, camera labels, borders or interface". Re-render. |
| Competitor logo on shoes (N, S, swoosh) | Add the "plain smooth side panels…" line. Name a generic type ("nurse clogs", "mesh work sneakers"). |
| Car or brand emblem | "Steering wheel centre pad smooth and blank", or reframe so the wheel is mostly out of frame. A blur patch looks fake; re-render instead. |
| Cartoon character on a backpack or toy | "plain solid-pink backpack with no characters or prints". |
| Shoes still on feet that should be bare | Put the empty shoes in the foreground, or remove the person (an empty café table, kicked-off sneakers, untouched wine). |
| Open-toe socks | Avoid "compression socks"; use "thick white crew socks covering every toe". |
| Wrong season or clothing (winter coats at a spring-break park) | State the weather and clothing explicitly. |
| Narrator doesn't read as the persona (plus-size, age) | Be explicit: "clearly US size 22, round face, heavy arms". |
| Too cinematic, golden glow, bokeh | Remove "golden hour", "warm glow" and "sunset light" wording; add "ordinary light, slightly overexposed sky". |
| Too dark or moody (luma under 95): night scenes, lamp light, "low-key" | Move the moment to daylight or a bright interior; drop night, lamp, moody and shadow wording. The style line already says bright and evenly lit. |
| Image comes back as a Facebook or Instagram post screenshot (feed UI, likes bar) | Never mention Facebook, posting or sharing in the prompt. The style says "never a screenshot of a social media post". Re-render. |
| Shop signs or storefront lettering (theme-park cafés, street shops) | Add "blank facades, no signs" for that scene, or reframe away from shopfronts. |
| A finger over the lens, or an awkward point-of-view limb | Say who took it and from where ("photographed by her friend from across the table"). Avoid first-person point of view. |

**Always:**
- **Contact sheet:** build one with PIL and Read it before uploading.
- **Re-render:** a failure gets at most 2 retries, after which reframe the scene.
- **Report:** the number of renders.
