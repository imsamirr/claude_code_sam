> Code change 2026-12-14 (user): this ad is now **COM514** (script tracker). It was built as COM511; that code now belongs to the COM55 recut. File names inside still say COM511.

# COM514 (built as COM511): Podiatrist rates top shoes for heavier women with knee pain (v2)

Card: https://app.notion.com/p/43123caff44481fd92f1dc7069acd849 · Brief: https://app.notion.com/p/42f23caff44480068c25fd2f2387d384 · Reference: HIKE "The Best & Worst Shoes for Aching Knees" (Atria m1847967939539768), study in `reference/REF_breakdown.md`.

- **Format:** live action (the reference is a podiatrist on camera plus photoreal b-roll), dr-video-editing skill. 3 hooks, one shared body, 4:48.
- **Copy:** StefanBrain wrote every word (`edit/sb/COM511_script.md`, chat chat_4da4ea8003d04577b5a8219406c5a620, 1 turn), project "Comfortorthowear Launch", persona 6 (plus-size / heavy-weight woman).
- **Presenter:** a fictional podiatrist character, "Dr. Sara Adams, Podiatrist, DPM" (the brand's recurring character, named in the brief's Hook 2/3). Face generated (nano-banana-pro), holding each shoe (keyframes `gen/keys/`), lip-synced with OmniHuman 2.0 on Revana to our VO (`gen/doc/`). Not a real doctor.
- **Voice:** ElevenLabs eleven_v3 "Jessica", picked by measurement (178 Hz / 18.8 st against the reference narrator's 181 Hz / 21.4 st; Sarah 213 Hz, Matilda 219 Hz). Speed 1.0, no tempo push, pauses capped at 0.6 s. Four body takes + three hooks (`edit/make_vo_v3.py`).
- **Edit:** `edit/build.py` + `edit/edl511.py` (hard cuts on the phrase, reference-style captions black on white boxes, score labels, numbered feature supers, headline 0-3 s on H1/H2, name lower third on H2/H3, flash into the reveal, zoom-blur into each rival and feature, sticker + end card). 102 shots, median 2.7 s.
- **Skechers:** logo blurred (template tracking, `edit/logos.py` → `build/logo_tracks.json`) on the presenter's Skechers, the creator try-on clip and the hook still; checked on gridded sheets and on frames of the preview.
- **Music:** the reference has a continuous quiet bed (never below -45 dB for 0.25 s); Suno via Kie instrumental (`gen/music.py`), two takes crossfaded, -20 dB.

## v2 (2026-12-15, user notes in chat)
| Note | Change |
|---|---|
| "remove the blur off the logos here. Only keep the blur for skechers" | No library clip carried a non-Skechers blur; the "blurred" logos were our generated shoes (Hoka with no logo, soft NB N and Crocs badge in motion) plus a zoom-blur accent on each rival score shot. New keyframes K1/K3/K4 with the real logos sharp (`gen/keys2/`, Kie nano-banana-pro edit with a real-product frame as reference), presenter clips re-lip-synced from them, hook burst stills and the Hoka sole close-up remade from the new keys (v1 copies in `gen/stills/v1/`), zoom-blur removed from the four rival score shots. Skechers keeps its blur (re-tracked on the new d3). |
| "make the text bigger" | Captions 66 -> 84 px, score labels 94/180 px (moved under the shoe so the logo shows), supers 74 px, headline 82 px, lower third 66/52 px; all inside the 4:5 safe area; captions on the score shots sit above her head. The price/HSA card and the guarantee card were re-captured from the live product page at 320 px and 4x (`gen/site/site_shot_v2.js`, 2026-12-15) so their text shows about twice as big ("Save an average of 30%" left out, as in v1). |
| "no glitches when AI avatar is speaking" | v1 OmniHuman clips over ~8 s jumped every 1-2 s (frame-diff scan). d1, d3, d6, d8, d11, d16 re-lip-synced on Kie kling/ai-avatar-pro (`gen/make_avatar.py`, `gen/doc2/`), same audio, 0 ms offset; max frame diff now 5-7 (normal motion). Revana had $0.05, so the jobs moved to Kie. |
| "Use this endcard instead" | The user's `CW_Endcard_2.mp4` (`gen/endcard/`, gitignored) plays whole (9.95 s) from "Tap the link below", nothing drawn over it. Ad length about 4:54. |
Masters: `out/COM514_H1|H2|H3_final.mp4`. 2026-12-21 upscale pass (user: "upscale with your own tools, make sure it's 1080p"): 1080x1920, every enlarged shot (27 sources under 1080, plus punch-ins) resampled Lanczos with a mild unsharp in `build.py`, CRF 15 (~17 Mbps, ~630 MB each), -15.6 LUFS, replaced in Drive in place. Paid upscalers not used (Kie Topaz failed 3 times; Revana and VidLab empty); local Real-ESRGAN tested and rejected (12 s/frame, waxy faces). Spend v2: Kie 1,484.7 credits (`gen/SPEND.md`).

## Competitor lines: what each claims and how it was checked
| Rival | Line in the ad | Check |
|---|---|---|
| Hoka Bondi 4/10 | "max-cushion, tall stack of ultra-soft foam ... compresses much faster under extra weight ... loses the ability to properly absorb impact" | Bondi is Hoka's max-cushion model (reviews: RTINGS, Tom's Guide, Doctors of Running). Midsole wear 300-500 miles, sooner for heavier runners (podiatrist quoted by Well+Good; rundreamachieve Bondi 10 durability). Brief's "within an hour or two it goes flat" was removed as not supportable. |
| Skechers memory foam 2/10 | "Standard memory foam is simply too soft and offers very little arch structure ... compresses and packs down ... losing whatever support it started with" | Michigan Foot Doctors (DPM clinic): standard memory-foam Skechers too soft, little arch support, compress with use; customer reviews of packed-down insoles. Brief's "a few weeks in, it's uneven/lopsided" removed (no timeline evidence). |
| New Balance walking 5/10 | "sturdy and supportive ... if you wear a wide size, some styles can still feel snug across your toes" | Opinion with "some styles"; NB sells wide widths. Kept as written in the brief. |
| Crocs 3/10 | "Your foot slides around inside and your toes have to clench just to keep the shoe on. Because your heel isn't held in place, every step feels sloppy and unstable" | Podiatrists quoted in Healthline / PureWow / SheKnows / AOL: backless, heel not held, toes grip to hold the shoe on. Brief's "zero arch support" removed (podiatrists disagree; some say the classic clog has decent arch support) and "soft foam flattens under extra weight" removed (not checkable). |
Scores are the character's opinion ratings, as the brief gives them.

## Offer audit (live site 2026-12-13)
Holiday Sale 60% off sitewide + free shipping (VO, sticker, end card, home-page card cropped to "HOLIDAY SALE 60% OFF"; its "+ FREE GIFTS / BUY 2 PAIRS" second offer and the countdown bar are out of frame), $59.95 (was $150) on the product card, HSA/FSA eligible (row cropped without "Save an average of 30%"), 30-day money-back guarantee (VO, site line, end card). No end date, no ship dates, no stock counter.

## Spend
`gen/SPEND.md`. Revana $11.92 (presenter keyframes $0.28, OmniHuman 11 clips $10.08, b-roll keyframes $0.36, 4 b-roll clips $1.20) until its available balance hit $0.06; then Kie 362 credits (11 b-roll clips + 4 keyframes, veo3_lite / nano-banana-2) + Suno music ~13 credits; VidLab $0; ElevenLabs ~6,100 characters (5 voice tests ~1,000 + takes ~5,100); StefanBrain 1 turn; Atria 2 credits (MCP call fees).

## Rebuild
Footage: `build/pull.py` names (see build/pull*.log) from the Drive library index `build/libindex.json`; generated clips from the URLs in `gen/doc/batch.json`, `gen/broll_*.json` (Revana ids) and `gen/clips/_kie_log.json`. Then `python edit/build.py docaudio` (only if the VO changes), `python edit/logos.py`, `python edit/build.py render H1|H2|H3`.
