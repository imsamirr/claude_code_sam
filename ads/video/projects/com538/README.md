# COM538 "Podcast: why not to bring Hokas to Disney if you're plus-size" (v1)

Card: https://app.notion.com/p/43f23caff44481d1b399c4f222b39484 · Brief: https://app.notion.com/p/43623caff44481018f68f24d86942de8 · Reference (user's comment on the brief, 2026-12-22): Atria m940561661936635 (CUURT pickleball podcast clip), study in `reference/REF_breakdown.md`.

- **Format:** podcast clip, dr-video-editing skill (mini-VSL density with two full-frame presenters). 3 hooks, one body, about 2:27 (H1 147.0 s, H2 141.9 s, H3 149.0 s) including the user's end card (9.9 s).
- **Persona:** plus-size women planning a Disney / theme-park trip (brand.json "plus-size / theme park").
- **Copy:** the strategist's script, checked by StefanBrain (project "Comfortorthowear Launch", chat chat_c54015e9bd774bd7be0c6562aa5b60dd). It changed six lines and left the rest word for word (`edit/vo_script.json`):
  | Line | Was | Now | Why |
  |---|---|---|---|
  | Hook 2 | "women over 250lbs are making their foot pain worse by wearing Hokas, Brooks, and OnClouds" | "plus-size women are wearing the wrong shoes if they pack Hokas, Brooks, or On Clouds" | a weight number (Meta personal attributes) and a "makes pain worse" claim about named rivals |
  | P1 | "200lbs pounds" | "two hundred pounds" | typo, written for the voice |
  | P4 | "12 hours" | "twelve hours" | written for the voice |
  | P5 | "so your arch never collapses ... a roomy toe box ... so your toes never get squeezed" | "so your arch stays supported ... a flexible stretch-knit sock upper that moves with your foot instead of pressing on your toes" | absolute claim; no wide-fit promise |
  | P7 | "I've been working with the ComfortWear team to develop this shoe. It's the exact shoe I tell patients that come in with foot pain to pack" | "ComfortWear's Ortho Stretch Cushion Shoe is built for this. It's the shoe I recommend packing" | a character cannot claim to have developed it or to have patients |
  | P8 | "keeps your feet from aching all day" | "actually keeps your feet supported all day" | pain-prevention claim |
  Also "Is there a particular brand" (the brief's missing "a", which StefanBrain flagged and the voice read in). StefanBrain's note left open: Hook 3 "a woman carrying extra weight" passes as a conditional; "plus-size woman" is the safer fallback if Meta flags it.
- **Presenters:** two AI characters made for this ad (Kie nano-banana-pro keyframes, `gen/keys.json`, `gen/keys2.json`): "Dr. Paul" (the brief names him; a podiatrist character, white coat, no lower third, no credential on screen) and a plus-size host. Lip-sync: Kie kling/ai-avatar-pro, 19 spans, 92 s (`gen/avatar.py`, one job per worker, two workers), all 1072x1920, 30 fps, 6.4-7.4 Mbps, jump scan clean on every clip. Kling drew a sliver of a second person at the frame edge in five clips (hP6, hP8, hH3a, hP10, dP11): that edge is cropped away (`EDGE` in `edit/edl538.py`).
- **Voices:** ElevenLabs eleven_v3, one call per speaker turn, 3 takes each, plain text, no tags (`edit/make_vo.py`, `edit/tts.py`). Host "Jessica", Dr. Paul "Eric", chosen by measurement from 4 and 5 candidates against the reference's speakers (reference expert 195-206 Hz, range 94-121 Hz, 170-224 wpm; host 198-228 Hz). Finals (Whisper medium, `edit/vo3/voice_gate.json`): hooks 175 / 178 / 176 wpm; body 169 wpm overall (host turns 178-218, Dr. Paul 159-189); host pitch range 144 Hz, Dr. Paul 102 Hz; every take word-exact. Hooks slowed with atempo 0.90-0.91, pauses capped at 0.6 s. Not heard by ear.
- **Edit:** `edit/build.py` (COM527's builder) + `edit/edl538.py`. Hard cuts on the phrase, jump-zooms on the presenters at phrase breaks, literal b-roll on every noun, list bursts on the rival brands. Captions: the reference's system (white bold sentence case, 2-3 words, outline, no box) at 84 px, y 1470 (lower than the reference's 66 % so they sit on the table and under the shoes). No hook text, supers, stickers, cards, marks or music (the reference has none).
- **Footage:** Drive library 33 clips (`edit/pull1.txt`, `edit/pull2.txt`), 19 TikTok creator clips (`edit/tt_urls.txt`; licences needed before launch, listed in `out/*_asset_sources.csv`), one generated shot (hotel pool, Kie veo3_lite, interpolated 24 to 30 fps). Our shoe after the reveal is navy only.
- **End card:** CW_Endcard_2 (last 9.93 s of Drive COM514_H1_final.mp4), whole, nothing drawn on it, its own audio muted (it carries COM514's CTA voice). It starts on the host's "And they're running their holiday sale right now, right?" and Dr. Paul's "Exactly. You get 60% off sitewide and they're HSA and FSA eligible" plays over it; no captions over it.
- **Logos:** no Skechers on screen. Hoka, Brooks, On and Nike logos sharp.

## Offer audit
| Where | What | Matches |
|---|---|---|
| VO P9 | "full 30-day money-back guarantee ... full refund" | yes |
| VO P10-P11 | "holiday sale ... 60% off sitewide ... HSA and FSA eligible" | yes |
| End card | Christmas Sale, 60% OFF, HSA/FSA Eligible, 30 days money back, free shipping | yes (free shipping is on the card only) |
No end date, no 45 days, no Black Friday, no shipping speed, no price. Doctor name: "Dr. Paul" spoken once in Hook 3 only, as the brief writes it (a fictional character; no real doctor, no credential or count).

## Decisions
- Reference hook is an expert monologue; the brief's hooks are the host's question, so each hook opens on the host. H1 keeps her on camera for the whole hook like the reference (jump-zooms at 3.2 s and 6.9 s); H2 and H3 cut to b-roll inside the hook.
- Captions at 84 px (floor) and lower than the reference; end card kept (user rule 2026-12-21) though the reference has none.
- "benched at the hotel pool": no library or creator shot existed, one generated POV shot (no faces).
- Rival model: the hook names Hokas, so every "running shoe" shot in the body is a Hoka (creator @mayganhi's Bondi on a plus-size woman, a worn Clifton); Brooks, On and Nike appear only where they are named (H2, H3) and in one sole-press shot (Brooks, "squishy foam").
- The lip-sync clips for the last two lines (hP10, dP11, 175 credits) are not on screen: the end card would otherwise have played 10 s in silence.

## Spend
Kie 1,955 credits of the 3,000 cap: lip-sync 1,866 (92 s at about 20/s), keyframes 54, pool clip 35. Revana $0 (balance $0.05, cannot pay any job, so the order moved to Kie). VidLab $0. ElevenLabs about 9,500 characters (9 voice tests, 42 takes). StefanBrain 1 turn. Atria 3 credits (3 MCP calls: reference transcript, one failed metrics call, top spenders).

## Rebuild
`python edit/libindex.py` -> `python edit/pull.py edit/pull1.txt` and `pull2.txt` -> TikToks from `edit/tt_urls.txt` (yt-dlp, `<creator>_<id>.mp4` into tiktok/) -> end card (last 9.93 s of Drive 1MBQgF6uCUn-DV2JLFn5eCj2TIz1M5s6E) -> `python edit/make_vo.py gen|pick|build` -> keyframes and `python edit/build.py docaudio` -> `python gen/avatar.py <segs>` -> `python edit/build.py render H1|H2|H3` -> `python edit/finish.py H1 H2 H3`. Checks: `edit/shotcheck.py`, `edit/ocr_master.py`, `edit/sbs.py`, `edit/jumpscan.py`.

# v2 (2026-12-24, from the user's Frame.io notes)

Notes, causes and rules: `.claude/skills/dr-video-editing/feedback/2026-12-24_COM538_frame-notes.md`.

| Note | What changed |
|---|---|
| Studio not a proper podcast studio / different behind the doctor | One wide studio master (`gen/keys2/S_wide.png`), both singles derived from it; all 16 lip-sync spans regenerated on the new keyframes. |
| Voiceover sounds like a robot | Whole voice redone: one ElevenLabs v3 dialogue generation per section (`edit/make_vo2.py`), no time-stretch, no pause cutting, `ads/video/scripts/voice_gate.py` must exit 0. Dr. Paul's voice changed (Eric -> Chris). |
| Scene of Hokas | `lib/hoka.mp4` at "Thick running shoes", OCR reads HOKA. |
| Insole going flat | `lib/BROKEN_INSOLES_1.mov` at "When soft foam squishes flat". |
| Woman walking with overpronation | `lib/Broll_4.0` at "your ankles can feel wobbly". |
| Arch support of the shoe; "arch support insole" | Insole in the shoe, foot on the insole, arch animation; caption reads "arch support insole". |
| Why a zoom | No punch-ins on the presenters anywhere. |
| Cushioned heel | Heel-cushion animation on the first frame of "a cushioned heel". |
| H3: host + product images | Host stays on screen; Hoka, Nike, Brooks cut-outs pop in on the name. H2 treated the same (Hoka, Brooks, On). |

Generator defects fixed in the edit: two host clips (hH3a, hH3b) came back with fake subtitles; covered with a plate from each clip's own first second (`edit/patch_text.py`, originals kept as `*_raw.mp4`).

Not checked: nobody listened to the voice. No naturalness scorer could be installed here; the gate removes the known causes (stretching, cut pauses, flat pitch, even pauses) only.

Spend v2 (Kie, cap 2,000): keyframes and cut-outs 162, lip-sync 1,598.8 (79.2 s), total about 1,761. ElevenLabs: voice only.

Rebuild v2: `python edit/make_vo2.py build chris H2=brian H3=roger`, `python gen/avatar.py <spans>`, `python edit/build.py render H1|H2|H3`, `python edit/finish.py`.
