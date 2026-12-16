# COM527 "As the podiatrist at ComfortWear": podiatrist confession + Dec 31 sale and FSA deadline (v1)

Card: https://app.notion.com/p/43723caff444815692b5e010ff699747 · Brief: https://app.notion.com/p/43223caff444802cbd32ce7dce2a96ee · Reference: OrthoFit founder confession (Atria m1010419265329623), study in `reference/REF_breakdown.md`.

- **Format:** live action, dr-video-editing skill. 3 hooks, one body, about 1:56 (body ~1:42 + the user's end card 9.9 s).
- **Copy:** StefanBrain (project "Comfortorthowear Launch", chat chat_5097e9c63c4245f2a59df0384b3e0776). The brief's script is StefanBrain's; this task's pass checked the date, FSA and hook lines against the live site and changed four lines (`edit/sb/COM527_script.md`). Persona: women 50-65+ on their feet all day (nurses, teachers, retail).
- **Presenter:** a real licensed actor from our Drive ("New Content/2025/Female Actor #6 (Debra Finerman)", doctor script take, 1080x1920), as the brief asks ("cast a real woman actor, not an AI avatar"). Her own take is re-mouthed to our VO with Kie `volcengine/video-to-video-lip-sync` (lite), 6 segments, 29.7 s (`gen/mk_lip.py`, `gen/lip_seq.sh`, jobs one at a time; Kie answered "server busy" to parallel jobs). No personal name on screen or in the VO; lower third "Podiatrist / ComfortWear" on H2/H3, the brief's headline "AS THE PODIATRIST AT COMFORTWEAR" on H1 0-2.3 s.
- **Voice:** ElevenLabs eleven_v3 "Matilda", picked by measurement against the actor's own voice (Debra 172 Hz, pitch range 150; Matilda 213 Hz / 144 with the smallest MFCC distance of six American stock voices; Jessica 196/98, Laura 187/93 flatter). Not heard. Hooks recorded with "[speaking slowly and calmly]" and ellipses at commas: H1 172 wpm, H2/H3 ~204 wpm (the reference's narrator runs ~200 wpm).
- **Edit:** `edit/build.py` (COM514's builder) + `edit/edl527.py`: hard cuts on the phrase, captions black heavy text on white rounded boxes at 84 px (the reference's system at the house size), top captions on low subjects, red X / green tick marks on footage (narrow shoe, hospital shoe, toe box), $165 tag drawn on a generated running shoe, offer sticker, the user's end card whole.
- **Footage:** owned Drive library (48 clips, `edit/pull1.txt`, `edit/pull2.txt`); live-site cards captured 2026-12-16 (`gen/site/`): home "HOLIDAY SALE 60% OFF" (the "+ FREE GIFTS / BUY 2 PAIRS" second offer and the countdown bar cropped out) and the product page price + "HSA/FSA eligible" ("Save an average of 30%" left out); a drawn December calendar with 31 circled; two Kie nano-banana-2 stills (chunky running shoe, velcro hospital shoe).
- **End card:** the user's CW_Endcard_2.mp4 (Christmas Sale, 60% OFF, HSA/FSA Eligible, 30 days money back, free shipping), cut from the last 9.93 s of COM514_H1_final.mp4 in Drive (it plays there untouched); plays whole after the last word, nothing drawn over it, no captions.
- **Music:** Suno via Kie (`gen/music.py`), soft acoustic bed like the reference, two takes crossfaded, -20 dB under the voice.
- **Logos:** no Skechers on screen (StefanBrain removed the Skechers line); the Hoka shot keeps its real logo, sharp (rule: only Skechers is blurred).

## Offer audit (live site 2026-12-16)
| Where | What | Matches |
|---|---|---|
| VO P1, P9 | "holiday sale ends December 31st", "everything ends on December 31st" | Brief/strategist angle. NOT on the live site (no end date shown; only a rolling free-shipping countdown). Decision for the user (see script file, option B) |
| VO H2, H3, P1 | FSA "many plans expire at the end of the month" / "expiring FSA money" | Live HSA/FSA page: "many expire December 31!" |
| VO P1, P9; product card; end card | HSA/FSA eligible | yes |
| VO P9; sticker; home card; end card | 60% off sitewide + free shipping, Holiday / Christmas Sale | yes |
| VO P10; end card | 30-day money-back guarantee | yes |
| VO P8; tag | running shoes $140 to $165 | brief's account benchmark, no brand named |
| Product card | $150.00 -> $59.95 | live price |
No 45 days, no Black Friday, no shipping speed, no stock counters, no doctor name.

## Checks
- Lip-sync jump scan (`edit/jumpscan.py`, ledger 12-15): d8, dH1, dH2 clean; d7, d10, dH3 flagged one frame each, head-region phase shift 0.4-0.7 px at 270 wide (hand gestures, not jumps).
- Every source clip scene-cut checked (lip-sync sources: 0 cuts).
- Hook vs reference: reference = phone mid shot, presenter holding the shoe, calm confession; ours = same camera type and intensity, presenter in a lab coat, picture changes at 2.1-2.3 s (punch-in or b-roll), as the house rule wants.

## Spend
Kie: lip-sync 224 credits (dH1 32, dH2 64, dH3 56, d7 16, d8 32, d10 24), 2 stills 16, music ~13 (balance 1,376.48 -> ~1,124). Revana $0 (balance $0.05, cannot pay any job). VidLab $0. ElevenLabs ~5,200 characters (6 voice tests ~1,000, takes ~4,200). StefanBrain 1 turn. Atria 2 credits (MCP call fees).

## Rebuild
`python edit/libindex.py` (Drive index) -> `python edit/pull.py edit/pull1.txt` and `pull2.txt` -> actor take `python edit/dl.py 1ZQWIXgo9d7Ty3Z_ZlZzJy9_A7-lfzloR gen/actors/debra_pf.mov` -> end card (last 9.93 s of Drive COM514_H1_final.mp4, id 1MBQgF6uCUn-DV2JLFn5eCj2TIz1M5s6E) -> `python edit/mk_still.py` -> lip-sync clips from the URLs in `gen/doc/_log.json` -> `python edit/build.py render H1|H2|H3` -> `python edit/finish.py H1 H2 H3`.
