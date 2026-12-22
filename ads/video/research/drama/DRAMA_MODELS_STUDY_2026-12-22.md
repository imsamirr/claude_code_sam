# Drama ads: quality spec and model test (2026-12-22)

The user's request (2026-12-22): "Can you review these drama ads and learn how you can create similar drama ads for me? And what model is best? Check StefanBrain and then Kie to see which one can give us this exact quality at the best price", with four Atria ads.

**Answer in short.** On one identical two-person hand-over shot, nine models were tested. Seedance 2.6 and Seedance 2.6 Flash held both faces best; Veo 3.1 Lite on Kie was close behind, sharper, and costs $0.15 per 8-second clip, about a seventh of Seedance 2.6 Flash on Kie. Veo 3.1 Lite on Kie is the cheapest model that met the references' picture quality on this shot. Two limits: nobody listened to the audio (words and mouths were checked by script and frames), and one clip cannot show whether a character keeps the same voice and face across a whole film. That needs a second, small test before a full build.

Files: transcripts, shot lists and tools in `2026-12-22/`. Test clips: Drive folder "Drama model test 2026-12-22 (in review)", https://drive.google.com/drive/folders/1KtVFiXR9MW-4ewR6YFgZx9UTiY5X9IGN. Sheets and media stay outside git.

## 1. The four ads

| # | Ad | Length | Status |
|---|---|---|---|
| 3 | Koriderm "Who is he?" (m961904260112720) | 3:02 | in the 12-19 study; re-opened for generation quality only |
| 2 | Resilia "prisoner doctor" (m27155539177477057) | 8:25 | in the 12-19 study; re-opened for generation quality only |
| 8 | Smooche colour-changing foundation (m1488759289879895) | 3:53 | new, full study |
| 9 | Koriderm "Are you Linda's daughter?" (m1672887394425637) | 4:57 | new, full study |

Method for 8 and 9, as on 12-19: scene detection (PySceneDetect plus ffmpeg scene scores), contact sheets of every shot and every 2 s, a 2 fps hook sheet, Whisper medium with word times mapped onto shots, loudness and silence scans. Nobody listened.

### Ad 8, Smooche, "the foundation in his suit" (3:53; 22 days running, rank 67 of 3,523)
- **Numbers:** 55 shots, median 3.87 s (quarters 3.6 / 3.7 / 3.7 / 4.2), 27 % over 5 s, longest 9.7 s, none under 1.6 s. 53 hard cuts and one soft join into the pack shot. Speech covers 65 % at 136 words a minute; 36 of 54 cuts fall in a pause, 12 inside a sentence. First word at 0.78 s.
- **Shots are clips.** Almost every shot holds exactly one line, and the shot ends where the line ends. This is one generated clip per line, trimmed, not coverage cut from longer takes.
- **Story beats:**
  - 0:00 tailor's shop. She collects her husband's suit for Saturday's wedding; at 0:04 the tailor hands her a pink tube "he left in the jacket". **The product is in her hands at 2 % of the runtime, as evidence, unnamed.**
  - 0:19–0:59 phone call, cut between her kitchen and his office: "Her name is Jen". The deadline is said: "We go, we smile, and Sunday you're gone."
  - 1:02 mirror, card "Monday": "every foundation I own makes me look ten years older"; she tries the rival's ("Smoosh, whatever that is", brand first said at 30 %). Inserts: the white cream, "It's turning into my color". Cards "Tuesday", "Wednesday" on live picture, top left, small.
  - 1:29 the wedding (38 %): two guests, "is that a lift? Botox?"; the husband, "You look amazing tonight." "I know."
  - 1:51–3:15 café with a friend (48–84 %): the friend recognises the tube, explains it after the proof ("Regular foundation ... sits on top of your skin and settles into every line"), one mechanism insert, a split-face insert, a review count, and the reframe: "It was never your age."
  - 3:17–3:53 close to camera in her bathroom, holding the product: name, how it works, reviews, 60 % off, 30-day guarantee. Pack shots between her lines. Tag: "My dog found mine in my husband's pocket. You get to just order yours." No end card.
- **Captions:** white sentence-case sans, no box, 1–3 words, centred at about 57 % from the top.
- **Hand-over:** a stranger gives it to her as a found object; the second hand-over is the friend pushing it back across the café table ("Order your own. You do not need his").
- **Not usable for us:** the affair plot; "350,000 reviews"; a younger-looking face as the result.

### Ad 9, Koriderm, "Are you Linda's daughter?" (4:57; 26 days running, best rank 3 of 3,639)
- **Numbers:** 95 shots, median 2.83 s (quarters 2.8 / 3.2 / 3.0 / 2.8), 4 % over 5 s, longest 5.6 s, shortest 0.9 s. All 94 cuts hard. Speech covers 62 % at 124 words a minute; 64 of 94 cuts in a pause. First word at 1.86 s.
- **One set.** A restaurant at night, three people (Linda, 64; her date; the waitress, 58), three or four camera setups per person, plus inserts (phone photo, water jug, the hand, the tube).
- **Story beats:**
  - 0:00 the date arrives and takes her for her own daughter: "Linda's 64." "I'm 64." He holds up her dating-profile photo: the phone photo is the "before".
  - 0:37 he sits. The waitress, pouring water, takes over the questions: "What did you get done? Surgery? Botox? Fillers?" and gives her own wound in one speech ("the regulars stopped flirting with me years ago").
  - 1:29 Linda's back-story in dialogue ("I looked older than my mother ever did"). "It was a cream." The date scoffs: "My ex-wife spent a fortune on creams."
  - 2:06–2:28 (43–50 %) the demo: "Now give me your hand", cream on the back of the waitress's hand, "Count to ten", "Where'd it go?" "In." Product first seen at 2:10 (44 %).
  - 2:32–3:47 the mechanism as a story told at the table (a volcano, an herb), the waitress reading the tube ("This says Centella"), brand first said at 3:33 (72 %).
  - 3:48 results over weeks, said aloud; no time cards.
  - 4:06 (83 %) the hand-over: "That one's yours. Give it two months."
  - 4:18 the date arc closes: "I think I'm done with the apps." "Good. Then order dessert."
  - 4:37 voice-over over pack shots, then a 2.3 s text card (buy one get one, 90 days).
- **Captions:** white sentence-case sans, no box, 1–2 lines, centred at about 60 % from the top.
- **Hand-over:** twice. First onto the skin of the bystander (demo), then the tube itself as a gift.
- **Not usable for us:** results claims, the ingredient story, the end card.

### What 8 and 9 add to the skill
- The product can open the film as the inciting object (ad 8) and the explanation can come after the proof.
- A full-length drama can be one room and three people if a bystander asks the viewer's questions (ad 9).
- Both are built as one generated clip per line. Both keep hard cuts, small white captions at 57–60 %, and no headline.
These are now in `beat_map.md` (Variants) and `examples.md`.

## 2. Generation quality spec: what "this exact quality" means

Measured on the four delivered files and judged on full-size frames.

| | 3 Koriderm 3:02 | 2 Resilia 8:25 | 8 Smooche 3:53 | 9 Koriderm 4:57 |
|---|---|---|---|---|
| Delivered file | 720x1280, 30 fps, 0.48 Mbps | 720x1280, 30 fps, 0.69 Mbps | 720x1280, 30 fps, 0.62 Mbps | 720x1280, 30 fps, 0.49 Mbps |
| Sharpness | soft; pores only in close-ups | the sharpest: cloth weave, stubble, badge detail | sharp in close-ups, bright and clean | soft-cinematic, shallow focus |
| Skin and faces | real texture, slightly waxy in wides; glossy "after" | very real: pores, redness, weight | real wrinkles and foundation texture in macro inserts; "after" face smoothed | real age lines on the waitress; the lead is beautified |
| Lip-sync (proxy r, see below) | 0.34–0.44 | 0.39–0.43 | 0.29–0.61 | 0.37–0.45 |
| Character consistency | drifts between "before" and "after" looks | holds across about 134 shots; one deliberate slimmer "after" | holds across 55 clips; "after" look is a restyle | holds across 95 shots, same outfit throughout |
| Camera and clip length | moves inside the clip; whole clips of 8, 10, 15 s and 20–26 s extensions | mostly locked or slow push; median 3.1 s | locked or slow push; one clip per line, 1.6–9.7 s | locked; shot and reverse shot, 0.9–5.6 s |
| Light and grade | one look per place, dusk kitchen, teal bathroom | cinematic, cool prison and warm home | bright daylight commercial look | warm candle-lit restaurant, one grade |
| Audio (measured) | −14.1 LUFS, 3 silences | −14.4 LUFS, 4 silences | −14.3 LUFS, no silence, quiet bed (−36 dB in gaps) | −14.1 LUFS, no silence, quiet bed (−40 dB in gaps) |
| Visible AI tells | prop jumps, face drift | garbled name tag and car sticker text | very few; pack text only partly readable in wides | tube text unreadable in hand inserts; apron name tag soft |

The bar, in one paragraph: a 720p vertical file is enough. What makes these look expensive is not resolution but (1) faces that stay the same person for the whole film, (2) age-true skin in close-ups, (3) mouths that match the words in every clip, (4) one motivated light and one grade per place, (5) a clean, correct product in the close inserts, and (6) a continuous quiet bed under clean dialogue. Loudness was measured at about −14 LUFS here (the 12-19 study reported −17 with a different measurement; our house master stays at −15).

**Lip-sync proxy.** `2026-12-22/tools/lipsync.py` correlates the loudness of the voice with motion in the picture, block by block. The references score 0.29–0.61. It is a rough number: it shows that a mouth follows the voice, not how good it looks.

**Native or dubbed audio: not known.** Nobody listened, so whether the voices are the video model's own or a dubbed voice cannot be stated. The one-line-per-clip structure of ads 8 and 9 fits native dialogue.

**Which models made them: guesses only.** No file carries a model mark.
- Ad 3: whole clips of 8, 10 and 15 s with camera moves and two speakers inside one clip point to a multi-shot model with 15 s clips (Seedance 2.0 or Kling 3.0 class, possibly Sora 2).
- Ads 8 and 9: one short clip per line from a keyframe, with a clean product in the frame, points to image-to-video with native speech from stills (Veo 3.1 or Seedance 2.x class) on top of an image model that takes product references.
- Ad 2: the sharpest and most filmic, with long consistency: a top-tier model (Veo 3.1 or Seedance 2.x class) with reference images.

## 3. Models and prices

Prices read on 2026-12-22: StefanBrain `list_video_models` (Video Minutes; $12 a minute at the pack price in `stefanbrain_director.md`), Kie's public price list (1 credit = $0.005), Revana `list_models`. VidLab's price list was not read: its balance is $0 and the skill file holds no prices. Revana's balance is $0.05. Kie's balance was 88,219 credits before the test.

Drama cost uses COM604's take ratio (26 takes for 20 scenes, 1.3x): 234 generated seconds for 3 minutes, 390 for 5.

| Model | Where, price per second | Resolution | Max clip | Native speech and lip-sync | Reference images | 3-min drama | 5-min drama |
|---|---|---|---|---|---|---|---|
| Veo 3.1 Lite | Kie $0.15 per 8 s clip ($0.019/s; 1080p upsample +$0.025 a clip); Revana $0.05/s | 720p (1080p, 4K upsampled) | 8 s | yes | first/last frame, up to 3 refs | $4.50 (Kie) | $7.35 (Kie) |
| Muse 2 | Kie $0.03/s; StefanBrain 0.211x = $0.042/s; Revana $0.05/s | 720p | 30 s | yes | up to 20, plus voice refs | $7.00 (Kie) | $11.70 (Kie) |
| Wan 2.6 Flash | Kie $0.04/s with audio; Revana $0.055/s | 720p, 1080p | 15 s (5/10/15) | yes | first frame only | $9.40 | $15.60 |
| Seedance 2.0 Mini | Kie $0.041/s; Revana $0.05/s | 720p | 15 s | yes | up to 9 | $9.60 | $16.00 |
| Gemini Omni 1.2 Flash | Kie $0.05/s (1080p); StefanBrain 0.327x = $0.065/s; Revana $0.119/s | to 4K | 15 s | yes | up to 8–10 | $11.70 | $19.50 |
| Wan 4 (HappyWan) | StefanBrain 0.33x = $0.066/s (720p), 0.51x = $0.102/s (1080p); Kie $0.10/s; Revana $0.10/s | to 1080p | 45 s | yes | up to 50 | $15.40 (SB 720p) | $25.70 (SB 720p) |
| Seedance 2.6 Flash | Revana $0.07/s; Kie $0.1375/s (1080p $0.2825); StefanBrain 0.75x = $0.15/s | 720p, 1080p | 30 s | yes | up to 10–30, plus voice refs | $16.40 (Revana list) / $32.20 (Kie) | $27.30 / $53.60 |
| Kling 3.0 | Kie $0.1135/s (720p), $0.151/s (1080p), with audio; Revana $0.13–0.17/s | to 4K | 15 s | yes | elements, up to 3 characters | $35.30 (1080p) | $58.90 |
| Seedance 2.6 | StefanBrain 1.0x = $0.20/s; Revana $0.20/s; Kie $0.3325/s | 720p (1080p, 4K on Kie and Revana) | 30 s | yes | up to 30, plus voice refs | $46.80 | $78.00 |
| Seedance 2.5 | StefanBrain 1.0x = $0.20/s (720p), 2.0x (1080p); Kie $0.315/s; Revana $0.21/s | to 1080p | 30 s | yes | up to 9–30 | $46.80 | $78.00 |
| Route B today: ElevenLabs voice + OmniHuman 2.0 | Kie $0.07/s; Revana $0.09/s (talking seconds only) | 720p | 5 min | lip-sync to our audio | one keyframe per setup | COM510 measured $33.61 for 3:38 | – |
| StefanBrain Director (Wan 4 720p, whole film) | measured on COM604–608 | 720p | – | yes | cast and room sheets | – | $27–28 |

Not on Kie's list today: Sora 2, Veo 3.1 Fast and Veo 3.1 Quality (Kie now lists Veo 3.1 Lite only; Revana lists Veo 3.1 Fast at $0.10/s and Veo 3.1 at $0.40/s with audio). Kling avatar ($0.05–0.10/s on Kie) and InfiniteTalk are lip-sync-to-audio tools like OmniHuman, not native dialogue.

## 4. The test

**One shot on every model:** a locker room, two women in their early sixties, the friend hands over her spare navy ComfortWear shoe. Matched to the Koriderm (ad 3) bathroom two-shot where the peer holds out the tube.
- **Line (StefanBrain, one ask, project Comfortorthowear Launch, chat 386c4866):** FRIEND: "Here, try mine. I keep an extra pair, and I miss walking with you." LEAD: "Wait, really?" Persona named by StefanBrain: the Active Retiree and Daily Walker.
- **Keyframe:** Kie Nano Banana Pro, 2K, 18 credits, with `ads/brands/comfortwear/reference/shoe_navy_blue.png` as the product reference. The shoe came back correct on the first try. The product photo came from the repo's brand references, not from a fresh Drive pull.
- **Same prompt on all models:** camera and action, each line in quotes with its speaker, and "Audio: the two voices and quiet room tone only".
- **Checks:** `score_clip.py` (ffprobe, jump scan at 4x the clip median and over 8, scene cuts, Whisper words against the line), `who_speaks.py` (which face moves during which line, plus frames), `lipsync.py`, and five frames per clip at full width. Nobody listened.

| Clip | Price paid | File | Words right | Right mouth on each line | Jumps / cuts | Lip proxy | Faces | Shoe | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| StefanBrain Seedance 2.6 | 0.134 VM (about $1.61) | 720x1280, 60 fps, 14 Mbps | 16/16 | yes | 0 / 0 | 0.48 | both hold to the last frame | holds | **matches the references**; best identity |
| StefanBrain Seedance 2.6 Flash | 0.100 VM (about $1.20) | 720x1280, 60 fps, 14 Mbps | 16/16 | yes | 0 / 0 | 0.55 | both hold | holds | **matches**; hard to tell from 2.6 |
| Kie Veo 3.1 Lite | 30 credits ($0.15) | 720x1280, 24 fps, 4.3 Mbps | 16/16 | yes | 0 / 0 | 0.36 | both hold; liveliest acting | holds | **matches**; sharpest 720p; loudest audio (−14.6 LUFS) |
| StefanBrain Muse 2 | 0.029 VM (about $0.35) | 720x1280, 24 fps, 9.8 Mbps | 16/16 | yes | 0 / 0 | 0.48 | friend holds; lead shifts slightly when she turns | holds | close; usable for second-tier shots |
| StefanBrain Wan 4 (the Director's model) | 0.045 VM (about $0.54) | 720x1280, 24 fps, 6.6 Mbps | 16/16 | yes | 0 / 0 | 0.54 | hold, but the softest picture | side panel fades after the hand-over | below the references on sharpness and product |
| Kie Kling 3.0 Pro, sound | 241.6 credits ($1.21) | 1080x1920, 24 fps, 20 Mbps | 16/16 | yes | 0 / 0 | 0.58 | lead becomes a different, younger woman by 6 s | holds | fails consistency; soft for 1080p |
| Kie Seedance 2.0 Mini | 65.6 credits ($0.33) | 720x1280, 24 fps, 5.7 Mbps | 16/16 | yes | 0 / 0 | 0.50 | lead drifts (hair, age) | holds | fails consistency |
| Kie Wan 2.6 Flash, audio, 10 s | 80 credits ($0.40) | 720x1280, 30 fps, 7.9 Mbps | 16/16 | yes | 0 / 0 | 0.49 | over-sharpened skin; lead drifts late | holds | below; audio very loud (−9.7 LUFS) |
| StefanBrain Omni 1.2, 1080p (two tries) | 0.088 VM (about $1.06) | 1920x1080 landscape both times | 16/16 | – | 0 / 0 | 0.41 | cropped by the wrong shape | – | **could not be tested in 9:16 through this door** |

Notes from the run:
- StefanBrain refused `image_mode: first_frame` for Wan 4 and both Seedance models ("invalid inputs"). Wan 4 ran with the mode left out and Seedance with `reference`; both still opened on the keyframe.
- Veo 3.1 Fast and Quality, Sora 2 and Seedance 2.6 at 1080p were not tested: the first three are not on Kie, and the caps were kept for like-for-like 720p clips.
- Every model placed both lines on the right speaker from a plain prompt. That was the largest unknown going in.

**Spent on the test:** Kie 435.2 credits (18 keyframe + 417.2 clips; cap 1,000). StefanBrain 0.396 Video Minutes (cap about 0.5) and one ask. Atria 4 MCP calls (4 workspace credits).

## 5. Recommendation

1. **Which model matches the references:** Seedance 2.6, Seedance 2.6 Flash and Veo 3.1 Lite all met the spec on this shot. Seedance 2.6 holds faces best; Flash is nearly identical at three quarters of the price.
2. **Cheapest at that quality:** Veo 3.1 Lite on Kie, $0.15 per 8-second clip: about $4.50 for a 3-minute drama and $7.35 for 5 minutes in video, plus about $5 of keyframes and the music and edit we already do. Seedance 2.6 Flash for the same film is $32–54 on Kie or $16–27 at Revana's list price.
3. **Pipeline to use:** StefanBrain script → character sheets and one master frame per set (Nano Banana Pro, product photo as reference) → one keyframe per camera setup → image-to-video with the line in the prompt, one clip per line or two-line exchange of 8 s or less (Veo 3.1 Lite on Kie) → Seedance 2.6 Flash for any shot over 8 s or any clip where Veo drifts → our engine for the cut, captions, music bed and checks. This is how ads 8 and 9 are built.
4. **Before a full build, one more small test:** the same two characters across three setups and six clips, to see whether faces and voices hold from clip to clip, and whether a voice reference fixes the voice (Seedance 2.6 and Muse 2 accept one). About 200–400 Kie credits. If voices do not hold on Veo, the fallback is Seedance 2.6 Flash with voice references for dialogue, or today's Route B (ElevenLabs + OmniHuman) for the talking shots.
5. **The generator order in CLAUDE.md (Revana, then Kie, then VidLab) is not contradicted.** Revana's balance ($0.05) cannot pay for a job, so drama video falls to Kie, where Veo 3.1 Lite is the recommended model. Two things for the user to weigh: Seedance 2.6 Flash is cheapest at Revana's list price ($0.07/s against Kie's $0.1375/s), so a Revana top-up would halve the cost of the Seedance fallback; and the StefanBrain Director (which made COM604–608) is not in the order at all and its Wan 4 720p picture was the softest of the photoreal set here.

## 6. Open questions for the user

1. Watch the clips in the Drive folder, with sound: do Veo 3.1 Lite and Seedance 2.6 Flash both sound natural to you? Nobody on our side has listened.
2. May we run the six-clip consistency test (about 200–400 Kie credits) before the next drama build?
3. Should new dramas move from the StefanBrain Director to this keyframe-and-clip pipeline on Kie, or stay in the Director until the consistency test is in?
4. Do you want Revana topped up for Seedance 2.6 Flash ($0.07/s there), or keep everything on Kie?
5. Ad 8's "product as the object that starts the story" and ad 9's "one room, a bystander asks" are now variants in the beat map. Do you want one of them for the next ComfortWear drama?

## 7. What could not be checked

- Audio was never heard: voice quality, accents, room tone and whether a voice fits a face are unknown for the references and the tests.
- One take per model. A second take can differ; the table is not a reliability rate.
- VidLab prices were not read. Veo 3.1 Fast and Quality, Sora 2 and 1080p Seedance were not tested.
- Model families for the four ads are guesses.
