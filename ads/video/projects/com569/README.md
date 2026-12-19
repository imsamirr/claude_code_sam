# COM569 "Steps as the New Year's resolution" (Net New, Christmas Sale), v1

Card: https://app.notion.com/p/43823caff444819e9362e222915148f6 · Brief: https://app.notion.com/p/43723caff4448182bdbdfe77d3573aed (Strategist Mica)
Base ad (mandatory structure): our COM284_HO1 "We asked 500 plus-size women who've been to Disney" (Atria analytics ad 120250163666800335, 162 s). Study: `reference/REF_breakdown.md`.

- **Format:** live action mash-up, dr-video-editing skill, the base ad's layout: survey hook with Dr. Rodriguez keyed bottom-left + her name card, four rivals introduced by the doctor holding each shoe full frame (Skechers, Hoka, New Balance Fresh Foam 880, On Cloud), literal b-roll, "THE SAME ANSWER KEPT COMING UP" typed over a dim shot, doctor holding ComfortWear, features, doctor in the corner for the close, the user's Christmas end card (CW_Endcard_2). 3 hooks, one body: H1 3:21, H2 3:23, H3 3:27 (the brief's ~2:42 assumed the base ad's ~190 wpm; our reads are a natural 162-173 wpm and the brief says not to speed the voice).
- **Copy:** StefanBrain (project "Comfortorthowear Launch", chat chat_7b814b4756104badb1be3a07e1350530, 2 turns). The brief's script is StefanBrain's; its claims pass changed P5 (Hoka "twice the weight" cut), P9 ("wide fit shoe" -> "a shoe with a wide toe box"), P10 ("without pain" -> "more comfortably"), P15 ("full refund"). It first dropped "Hokas" from H2 citing a rule we do not have; sent back with the card's wording, it returned H2 as written. `edit/sb/COM569_script.md`. Persona: P7 active senior (60-80+) with P6 plus-size woman.
- **Brief rules followed:** captions only, word for word (no supers, no sticker, no buttons); the only extra text is the name card "Dr. Rodriguez, DPM / PODIATRIST PHYSICIAN" in each hook (base-ad look); women only on screen; no ComfortWear in the hooks; H3 two voices with a hard cut to the doctor on her line.
- **Presenter (AI):** Dr. Rodriguez from the base ad's own frames: Kie nano-banana-pro edits of seven base-ad frames (captions removed; clinic, green screen, holding Skechers / Hoka / New Balance (replaces the base ad's Nike) / On / ComfortWear), `gen/keys.json`; lip-synced with Kie kling/ai-avatar-pro, one job per span (`gen/make_avatar.py`, 12 spans, 75.8 s). Skechers S blurred on the keyframe before lip-sync. Jump scan (`edit/jumpscan.py`): 11 clean; d8 flagged a fast hand lift (no glitch frame), cut to a punch-in before it anyway. Corner cut-outs: chroma key (hooks), rembg isnet-general-use keeping the held shoes (close), `gen/pip569.py`.
- **Voice:** ElevenLabs eleven_v3 "Laura" for the doctor, closest of 19 voices to the base ad's narrator (`edit/voice_match.py` on the Demucs voice stem: 0.536 similarity, 205 Hz vs 205 Hz). H3 first-person woman: "Grace" (lowest pitch, 145 Hz, furthest from the doctor). Chosen by measurement, not heard. Takes: H1 11.2 s, H2 13.7 s, H3 14.6 + 2.9 s, body 83.7 + 96.0 s.
- **Footage:** owned Drive library (`edit/pull1.txt`, `pull2.txt`; many of the base ad's own b-roll originals are in "Youtube/Tiktok Content"), one TikTok creator clip (@kayladrobles) and two Mixkit clips from the sourcing agent (`edit/sourcing_tt.json`; licences: `out/COM569_H*_asset_sources.csv`).
- **Edit:** `edit/build.py` (COM555 builder, base-ad caption system at 86 px, corner presenter, name card, typed title, user end card) + `edit/edl569.py`. Hard cuts; flash into the reveal; zoom blur into the toe-box, foam and stretch lines. Music = the base ad's own music stem (Demucs no_vocals), ~18 LU under the voice as in the base ad.
- **Skechers:** logos blurred on the doctor's Skechers (keyframe), the Skechers 180 clip, the pink Skechers try-on (side S + outsole S) and the store Skechers in H3 (S, tongue, side tag, box wordmark): `edit/logos.py` template tracks. Hoka, New Balance, On and Brooks logos stay sharp.

## Offer audit (live site 2026-12-17 per COM500: Christmas hero, 60% off, free shipping, HSA/FSA, 30-day money-back)
VO P14 "Christmas Sale ... 60% off with free shipping ... fully HSA and FSA eligible"; P15 "30 days ... full refund"; end card CW_Endcard_2: CHRISTMAS SALE / 60% OFF / HSA/FSA Eligible / 30 DAYS MONEY BACK / FREE SHIPPING. No end date, no 45 days, no Black Friday, no delivery-before-Christmas promise, no shipping speed. Library screen recordings: none used. Doctor name: "Dr. Rodriguez, DPM" only (named by the brief; the base ad's character).

## Rebuild
`python edit/libindex.py` -> `python edit/pull.py edit/pull1.txt` (+ pull2) -> TikTok/Mixkit from `edit/sourcing_tt.json` -> `reference/REF.mp4` from the Atria URL, Demucs -> `build/music.wav` -> avatar clips from the URLs in `gen/avatar/tasks.json` -> `python gen/pip569.py dH1 dH2 dC1 dC2` -> `python edit/logos.py` -> end card: last 9.93 s of Drive 1MBQgF6uCUn-DV2JLFn5eCj2TIz1M5s6E -> `python edit/build.py render H1|H2|H3` -> `python edit/finish.py H1 H2 H3`.

## Spend
Kie 1,656.6 credits of the 2,500 budget: 7 keyframe edits (nano-banana-pro 2K) 126.0; 12 lip-sync spans (kling/ai-avatar-pro, 75.8 s) 1,530.6. Revana $0 (balance $0.05: empty, skipped). VidLab $0. ElevenLabs ~8,400 characters (19-voice match + 8 takes). StefanBrain 2 turns. Atria 2 credits (MCP call fees).

## Checks
- Pacing (scripts/pacing.py, H1 master): median 1.63 s (base ad 1.67 s), 123 cuts incl. punch-ins, 0 % soft transitions.
- Whole-ad sheet (1 frame / 2 s) of H1 and the first 20 s of H2/H3 against `reference/REF_breakdown.md`: fixed before delivery a readable Skechers S at the end of the pink try-on (window replaced), creator text burned into two On shots (punch-ins past it), the Nike toe-box clip on the On line, frozen presenter frames after short lip-sync clips.
- Loudness: H1 -15.0, H2 -15.0, H3 -15.1 LUFS. End card whole from "Tap the link below", captions stop at its first frame.
- Known small items: the H2 "a heavier woman" shot has a Disney castle in the background; the H1 hook's "what shoes are you wearing" is a 1.0 s list shot.

## Delivered (v1, 2026-12-17)
- Drive "(in review)": https://drive.google.com/drive/folders/16iWdsdwZMpcvTfQG8671ufwdVXz2uTPE (COM569_H1/H2/H3_final.mp4 1080x1920, 200.6 / 203.1 / 207.2 s, SRTs, licence sheets; sizes match local).
- Review platform rows COM569-H1/H2/H3-v1 (in_review) carry the Drive file links: the asset upload was refused (store full at 1 GB); nothing deleted.
- Card: In Review, Frame Link = the Drive folder, comment posted (+ licence correction reply).

## v2 (2026-12-18, Mica's card comment of 2026-12-17)
- Body trimmed by StefanBrain to one failure per rival from the recorded sentences (`edit/sb/f2_answer.md`, `edit/cut_body.py` -> vo3/bodyA2/bodyB2, pauses over 0.30 s shortened outside presenter spans; `gen/avatar/segments_v2.json` re-places the same lip-sync clips; "That is the difference" span dropped with its line). ComfortWear at 1:12 / 1:15 / 1:19; lengths 140.1 / 142.6 / 146.7 s.
- ComfortWear shots after the reveal: black/purple only (purple-pixel scan of Drive thumbnails; `edit/pull3.txt`, `pull4.txt`). Clips once per ad; phone clip never split. H1 opens on a mid-shot walker; corner doctor and first caption from frame 0.
- Captions: <= 26 characters, clause-aware breaks, product names kept whole (build.py chunks()).
- Skechers: logo strokes inpainted + light blur (build.py logo_blur), hand-read boxes for the store and pink try-on clips (edit/logos.py), doctor's Skechers patch re-softened.
- Delivered: Drive "(in review)" COM569_H*_v2_final.mp4 (H1 1:11p4C4TAt4qglKGFNeIB79n8xe4yghFKX, H2 1SYq4tSJQpj2qd8cbav0k2uL8lWyK7Yf9, H3 1GM6lpIAknTAwDZvuejvNx90DtjI-w6g_), -15.0 LUFS, sizes verified; review rows COM569-H*-v2 (in_review), v1 superseded; card In Review, Revision Round 1, reply on Mica's comment. Pacing H1 median 1.57 s.
- Spend v2: Kie 0 credits (no generation), StefanBrain 1 turn, ElevenLabs 0.

## Ready to Launch (2026-12-19)
Mica approved v2 on the card (2026-12-18 15:47 UTC: "this is ready to launch, disregard the first versions. V2 are final"). Drive folder renamed to "COM569 - Steps as the New Year's resolution" (same link: https://drive.google.com/drive/folders/16iWdsdwZMpcvTfQG8671ufwdVXz2uTPE); final files = COM569_H1/H2/H3_v2_final.mp4 + v2 SRTs + licence sheet; v1 files moved to the "v1 (superseded)" subfolder (nothing deleted). Review rows COM569-H*-v2 approved (handled, drive_url); review-page assets untouched. Card thread: final links + open licence (@kayladrobles). Card left at Ready to Launch (Done is the media buyer's). Kie 0.
